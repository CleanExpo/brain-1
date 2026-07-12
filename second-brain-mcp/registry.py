"""Wiki registry: wikis.toml + auto-detection, merged with override precedence.

Model
-----
- ONE engine, many scoped wikis. Each wiki is a WikiScope resolved here.
- `wikis.toml` (project root) declares wikis explicitly and configures
  auto-detection. Auto-detected wikis get sensible defaults; a registry
  entry for the same path ALWAYS wins over auto-detected defaults.
- Exactly one wiki has role="main". Project wikis inherit the main wiki
  (read-only downward flow) unless `inherits = ""` opts out.
- A brand-new folder matching the detect globs becomes a working scope on
  next start with ZERO config changes — hard requirement.

Failure is loud: two mains, zero mains, unknown inherit targets and
inheritance cycles all raise RegistryError with a message that names the
offending wikis.
"""

from __future__ import annotations

import os
import re
import tomllib
import unicodedata
from dataclasses import dataclass, field
from pathlib import Path

DEFAULT_INCLUDE_GLOBS = ["Wiki", "Projects/*/Wiki"]
DEFAULT_EXCLUDE_GLOBS: list[str] = []

# MCP tool names must match ^[a-zA-Z0-9_-]{1,64}$ (Anthropic guidance);
# wiki ids are used as tool-name prefixes, so they obey the same alphabet.
# Declared ids may use up to 48 chars (48 + '_find_similar' = 61 <= 64);
# DERIVED ids cap at 40 to leave margin for path-derived fallbacks.
_ID_RE = re.compile(r"^[a-z][a-z0-9_]{0,47}$")
_DERIVED_ID_CAP = 40

VALID_ROLES = ("main", "project")


class RegistryError(Exception):
    """Configuration is invalid — refuse to start rather than mis-scope."""


def wiki_id_from(name: str) -> str:
    """Derive a tool-name-safe wiki id from a folder name (or path)."""
    name = unicodedata.normalize("NFKD", name).encode("ascii", "ignore").decode()
    name = re.sub(r"[^a-zA-Z0-9]+", "_", name).strip("_").lower()
    name = re.sub(r"^[^a-z]+", "", name) or "wiki"
    return name[:_DERIVED_ID_CAP]


def _path_key(path: Path) -> tuple:
    """Identity key for a directory that survives case-insensitive
    filesystems and symlinked paths: (st_dev, st_ino), falling back to the
    resolved path string when the directory does not exist."""
    try:
        st = path.stat()
        return (st.st_dev, st.st_ino)
    except OSError:
        return ("path", str(path.resolve()))


@dataclass
class WikiScope:
    """A fully resolved wiki: identity, location, role, inheritance chain."""

    id: str
    label: str
    root: Path                      # absolute
    role: str                       # "main" | "project"
    inherits: str | None            # wiki id or None
    origin: str                     # "registry" | "detected"
    chain: list[str] = field(default_factory=list)  # read order: [self, parent, ...]
    vault_root: Path | None = None  # resolved vault root, stamped by load_registry


def _load_toml(config_path: Path) -> dict:
    if not config_path.is_file():
        return {}
    try:
        with open(config_path, "rb") as fh:
            return tomllib.load(fh)
    except tomllib.TOMLDecodeError as exc:
        raise RegistryError(f"wikis.toml is not valid TOML: {exc}") from exc


def _detect_wikis(vault_root: Path, include_globs: list[str],
                  exclude_globs: list[str]) -> dict[Path, tuple[str, str]]:
    """Scan the vault for wiki folders.

    Returns {abs_path: (derived_id, path_derived_id)} — the second id is
    the deterministic fallback built from the FULL vault-relative path
    (Projects/Alpha One/Wiki -> projects_alpha_one_wiki), used when two
    folders' short ids collide. Ids must be stable across restarts: a new
    colliding folder must never silently re-bind an existing id.
    """
    found: dict[Path, tuple[str, str]] = {}
    excluded: set[Path] = set()
    for pattern in exclude_globs:
        for path in vault_root.glob(pattern):
            excluded.add(path.resolve())
    for pattern in include_globs:
        for path in sorted(vault_root.glob(pattern)):
            resolved = path.resolve()
            if not resolved.is_dir():
                continue
            if any(resolved == ex or resolved.is_relative_to(ex) for ex in excluded):
                continue
            # Label/id derive from the parent folder (Projects/Alpha/Wiki -> alpha);
            # a top-level Wiki has the vault itself as parent -> "main".
            parent = resolved.parent
            base = "main" if parent == vault_root.resolve() else parent.name
            rel = path.relative_to(vault_root).as_posix()
            found[resolved] = (wiki_id_from(base), wiki_id_from(rel))
    return found


def load_registry(project_dir: str | os.PathLike,
                  vault_root: str | os.PathLike | None = None,
                  config_path: str | os.PathLike | None = None) -> dict[str, WikiScope]:
    """Load wikis.toml, run auto-detection, merge, validate, resolve chains.

    Pure library semantics: NO environment lookups here — precedence
    (flag > env > toml) is the CLI layer's job (server.main). This keeps
    test suites and library callers hermetic from operator shells.

    Returns {wiki_id: WikiScope}, insertion-ordered with main first.
    """
    project_dir = Path(project_dir).resolve()
    config_path = Path(config_path).resolve() if config_path \
        else project_dir / "wikis.toml"
    config = _load_toml(config_path)

    vault_cfg = config.get("vault", {})
    if vault_root is None:
        # [vault].root resolves relative to the config file's own directory.
        vault_root = config_path.parent / vault_cfg.get("root", "..")
    vault_root = Path(vault_root).resolve()
    if not vault_root.is_dir():
        raise RegistryError(f"vault root does not exist: {vault_root}")

    detect_cfg = config.get("detect", {})
    include_globs = detect_cfg.get("include_globs", DEFAULT_INCLUDE_GLOBS)
    exclude_globs = detect_cfg.get("exclude_globs", DEFAULT_EXCLUDE_GLOBS)

    # --- 1. Registry entries (explicit wins) ---------------------------- #
    scopes: dict[str, WikiScope] = {}
    registry_keys: set[tuple] = set()   # inode-based: case/symlink robust
    for wid, entry in config.get("wikis", {}).items():
        if not _ID_RE.match(wid):
            raise RegistryError(
                f"wiki id '{wid}' is not tool-name safe (want ^[a-z][a-z0-9_]*$)"
            )
        if "root" not in entry:
            raise RegistryError(f"wiki '{wid}' has no root in wikis.toml")
        role = entry.get("role", "project")
        if role not in VALID_ROLES:
            raise RegistryError(
                f"wiki '{wid}' has unrecognized role '{role}' "
                f"(valid: {', '.join(VALID_ROLES)})"
            )
        root = (vault_root / entry["root"]).resolve() \
            if not Path(entry["root"]).is_absolute() else Path(entry["root"]).resolve()
        if not root.is_dir():
            raise RegistryError(f"wiki '{wid}' root does not exist: {root}")
        scopes[wid] = WikiScope(
            id=wid,
            label=entry.get("label", wid.replace("_", " ").title()),
            root=root,
            role=role,
            inherits=entry.get("inherits"),  # None => default later; "" => standalone
            origin="registry",
        )
        registry_keys.add(_path_key(root))

    # --- 2. Auto-detected wikis (defaults; registry overrides same path) - #
    detected = _detect_wikis(vault_root, include_globs, exclude_globs)
    short_id_counts: dict[str, int] = {}
    for _, (short_id, _) in detected.items():
        short_id_counts[short_id] = short_id_counts.get(short_id, 0) + 1
    for path, (short_id, path_id) in detected.items():
        if _path_key(path) in registry_keys:
            continue  # registry entry ALWAYS wins for the same directory
        # Ids must be deterministic AND stable across restarts: when the
        # short id is contested (by a sibling folder or a registry entry),
        # fall back to the full-path id, which no new folder can steal.
        wid = short_id
        if short_id_counts[short_id] > 1 or wid in scopes:
            wid = path_id
        if wid in scopes:
            raise RegistryError(
                f"wiki id collision: detected '{path}' derives id '{wid}', "
                f"already taken by '{scopes[wid].root}' — add a [wikis.{wid}] "
                f"registry entry (or rename the folder) to disambiguate"
            )
        scopes[wid] = WikiScope(
            id=wid,
            label=wid.replace("_", " ").title(),
            root=path,
            role="project",
            inherits=None,  # default resolved below
            origin="detected",
        )

    if not scopes:
        raise RegistryError(
            f"no wikis found: nothing matched {include_globs} under {vault_root} "
            f"and wikis.toml declares none"
        )

    # --- 2b. No wiki root may equal or nest inside another --------------- #
    items = list(scopes.values())
    for i, a in enumerate(items):
        for b in items[i + 1 :]:
            if _path_key(a.root) == _path_key(b.root):
                raise RegistryError(
                    f"wikis '{a.id}' and '{b.id}' resolve to the same "
                    f"directory: {a.root}"
                )
            if a.root.is_relative_to(b.root) or b.root.is_relative_to(a.root):
                raise RegistryError(
                    f"wiki roots overlap: '{a.id}' ({a.root}) and "
                    f"'{b.id}' ({b.root}) — scopes must be disjoint"
                )

    # --- 3. Exactly one main -------------------------------------------- #
    mains = [w.id for w in scopes.values() if w.role == "main"]
    if len(mains) > 1:
        raise RegistryError(f"multiple wikis declare role='main': {', '.join(mains)}")
    if not mains:
        raise RegistryError(
            "no wiki declares role='main' — declare exactly one in wikis.toml "
            f"(candidates: {', '.join(scopes)})"
        )
    main_id = mains[0]

    # --- 4. Default + validate inheritance ------------------------------ #
    for scope in scopes.values():
        if scope.role == "main":
            if scope.inherits:
                raise RegistryError(
                    f"main wiki '{scope.id}' must not inherit (got '{scope.inherits}')"
                )
            scope.inherits = None
        elif scope.inherits is None:
            scope.inherits = main_id          # project default: inherit main
        elif scope.inherits == "":
            scope.inherits = None             # explicit opt-out
        elif scope.inherits not in scopes:
            raise RegistryError(
                f"wiki '{scope.id}' inherits unknown wiki '{scope.inherits}'"
            )

    # --- 5. Resolve chains, reject cycles -------------------------------- #
    for scope in scopes.values():
        chain, seen, cursor = [scope.id], {scope.id}, scope.inherits
        while cursor is not None:
            if cursor in seen:
                raise RegistryError(
                    f"inheritance cycle: {' -> '.join(chain + [cursor])}"
                )
            if cursor not in scopes:
                raise RegistryError(
                    f"wiki '{chain[-1]}' inherits unknown wiki '{cursor}'"
                )
            chain.append(cursor)
            seen.add(cursor)
            cursor = scopes[cursor].inherits
        scope.chain = chain

    # Stamp the resolved vault root so downstream consumers (stores that
    # need vault-level assets like skills-lock.json) never re-derive it.
    for scope in scopes.values():
        scope.vault_root = vault_root

    # Main first, then the rest sorted by id — deterministic tool ordering.
    ordered = {main_id: scopes[main_id]}
    for wid in sorted(scopes):
        ordered.setdefault(wid, scopes[wid])
    return ordered

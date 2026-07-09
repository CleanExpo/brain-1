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
_ID_RE = re.compile(r"^[a-z][a-z0-9_]{0,47}$")


class RegistryError(Exception):
    """Configuration is invalid — refuse to start rather than mis-scope."""


def wiki_id_from(name: str) -> str:
    """Derive a tool-name-safe wiki id from a folder name."""
    name = unicodedata.normalize("NFKD", name).encode("ascii", "ignore").decode()
    name = re.sub(r"[^a-zA-Z0-9]+", "_", name).strip("_").lower()
    name = re.sub(r"^[^a-z]+", "", name) or "wiki"
    return name[:48]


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


def _load_toml(config_path: Path) -> dict:
    if not config_path.is_file():
        return {}
    try:
        with open(config_path, "rb") as fh:
            return tomllib.load(fh)
    except tomllib.TOMLDecodeError as exc:
        raise RegistryError(f"wikis.toml is not valid TOML: {exc}") from exc


def _detect_wikis(vault_root: Path, include_globs: list[str],
                  exclude_globs: list[str]) -> dict[Path, str]:
    """Scan the vault for wiki folders. Returns {abs_path: derived_id}."""
    found: dict[Path, str] = {}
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
            found[resolved] = wiki_id_from(base)
    return found


def load_registry(project_dir: str | os.PathLike,
                  vault_root: str | os.PathLike | None = None) -> dict[str, WikiScope]:
    """Load wikis.toml, run auto-detection, merge, validate, resolve chains.

    Returns {wiki_id: WikiScope}, insertion-ordered with main first.
    """
    project_dir = Path(project_dir).resolve()
    config = _load_toml(project_dir / "wikis.toml")

    vault_cfg = config.get("vault", {})
    if vault_root is None:
        vault_root = os.environ.get("SECOND_BRAIN_VAULT") \
            or (project_dir / vault_cfg.get("root", ".."))
    vault_root = Path(vault_root).resolve()
    if not vault_root.is_dir():
        raise RegistryError(f"vault root does not exist: {vault_root}")

    detect_cfg = config.get("detect", {})
    include_globs = detect_cfg.get("include_globs", DEFAULT_INCLUDE_GLOBS)
    exclude_globs = detect_cfg.get("exclude_globs", DEFAULT_EXCLUDE_GLOBS)

    # --- 1. Registry entries (explicit wins) ---------------------------- #
    scopes: dict[str, WikiScope] = {}
    registry_paths: dict[Path, str] = {}
    for wid, entry in config.get("wikis", {}).items():
        if not _ID_RE.match(wid):
            raise RegistryError(
                f"wiki id '{wid}' is not tool-name safe (want ^[a-z][a-z0-9_]*$)"
            )
        if "root" not in entry:
            raise RegistryError(f"wiki '{wid}' has no root in wikis.toml")
        root = (vault_root / entry["root"]).resolve() \
            if not Path(entry["root"]).is_absolute() else Path(entry["root"]).resolve()
        if not root.is_dir():
            raise RegistryError(f"wiki '{wid}' root does not exist: {root}")
        scopes[wid] = WikiScope(
            id=wid,
            label=entry.get("label", wid.replace("_", " ").title()),
            root=root,
            role=entry.get("role", "project"),
            inherits=entry.get("inherits"),  # None => default later; "" => standalone
            origin="registry",
        )
        registry_paths[root] = wid

    # --- 2. Auto-detected wikis (defaults; registry overrides same path) - #
    for path, derived_id in _detect_wikis(vault_root, include_globs, exclude_globs).items():
        if path in registry_paths:
            continue  # registry entry ALWAYS wins for the same path
        wid = derived_id
        n = 1
        while wid in scopes:  # id collision with a registry entry or earlier detect
            n += 1
            wid = f"{derived_id}_{n}"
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

    # Main first, then the rest sorted by id — deterministic tool ordering.
    ordered = {main_id: scopes[main_id]}
    for wid in sorted(scopes):
        ordered.setdefault(wid, scopes[wid])
    return ordered

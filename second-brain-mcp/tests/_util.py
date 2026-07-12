"""Shared test harness: check counter + fixture vault builder.

Each suite is a standalone script: run `python tests/<suite>.py`, it prints
one line per check and a PASS/FAIL summary, exit code 0 only if all green.
"""

from __future__ import annotations

import os
import sys
import tempfile
from pathlib import Path

# Make the project root importable when running `python tests/foo.py`.
PROJECT_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_DIR))

# Hermetic suites: an operator's exported server config must never leak
# into fixtures — with these set, registry resolution (and therefore
# WRITES) could target the real vault instead of the tmp fixture.
for _var in ("SECOND_BRAIN_VAULT", "SECOND_BRAIN_WIKI_ID", "SECOND_BRAIN_CONFIG"):
    os.environ.pop(_var, None)

_passed = 0
_failed = 0
_failures: list[str] = []


def check(name: str, condition: bool, detail: str = "") -> bool:
    """Record one named check. Returns the condition for chaining."""
    global _passed, _failed
    if condition:
        _passed += 1
        print(f"  ok {_passed + _failed:3d}  {name}")
    else:
        _failed += 1
        suffix = f"  [{detail}]" if detail else ""
        print(f"FAIL {_passed + _failed:3d}  {name}{suffix}")
        _failures.append(name)
    return condition


def raises(fn, exc_type) -> bool:
    """True if fn() raises exc_type."""
    try:
        fn()
    except exc_type:
        return True
    except Exception:
        return False
    return False


def summary(suite: str, expected_checks: int | None = None) -> None:
    """Print totals and exit non-zero on failure or check-count drift."""
    total = _passed + _failed
    print(f"\n{suite}: {_passed}/{total} checks passed")
    if _failures:
        print("failed checks:")
        for name in _failures:
            print(f"  - {name}")
    if expected_checks is not None and total != expected_checks:
        print(f"CHECK-COUNT DRIFT: expected {expected_checks} checks, ran {total}")
        sys.exit(3)
    sys.exit(0 if _failed == 0 else 1)


def tree_fingerprint(root: Path) -> str:
    """Content hash of every file under root — proves 'nothing changed'."""
    import hashlib
    digest = hashlib.sha256()
    for path in sorted(root.rglob("*")):
        if path.is_file():
            digest.update(path.relative_to(root).as_posix().encode())
            digest.update(path.read_bytes())
    return digest.hexdigest()


def make_vault(base: Path | None = None) -> Path:
    """Build a fixture vault mirroring the real structure:

    vault/
      Wiki/                       <- main (unite_group)
      Projects/Alpha/Wiki/        <- project, inherits main
      Projects/Beta/Wiki/         <- project, inherits main
      2nd Brain/Wiki/             <- excluded by config
      second-brain-mcp/wikis.toml
      skills-lock.json
    """
    vault = Path(base) if base else Path(tempfile.mkdtemp(prefix="sbm-vault-"))
    main = vault / "Wiki"
    alpha = vault / "Projects" / "Alpha" / "Wiki"
    beta = vault / "Projects" / "Beta" / "Wiki"
    human = vault / "2nd Brain" / "Wiki"
    for d in (main, alpha, beta, human):
        d.mkdir(parents=True, exist_ok=True)

    (main / "restoration-playbook.md").write_text(
        "---\ntitle: Restoration Playbook\ntags: [playbook, restoration]\n---\n\n"
        "Shared Unite-Group restoration playbook. Water damage triage, drying "
        "standards, moisture mapping. The main wiki owns cross-brand doctrine.\n",
        encoding="utf-8")
    (main / "brand-voice.md").write_text(
        "---\ntitle: Brand Voice\n---\n\nUnite-Group brand voice: direct, "
        "evidence-based, no filler. Applies across every portfolio brand.\n",
        encoding="utf-8")
    (main / "sources" ).mkdir(exist_ok=True)
    (main / "sources" / "iicrc-s500.md").write_text(
        "---\ntitle: IICRC S500\ntags: [standard]\n---\n\nWater damage restoration "
        "standard reference. Drying, moisture, categories of water loss.\n",
        encoding="utf-8")

    (alpha / "alpha-scope.md").write_text(
        "---\ntitle: Alpha Scope\n---\n\nProject Alpha scope: moisture sensor "
        "rollout pilot for restoration fleet. Alpha-only secret detail: kestrel.\n",
        encoding="utf-8")
    # Deliberate slug collision with main: project page must win in Alpha scope.
    (alpha / "brand-voice.md").write_text(
        "---\ntitle: Alpha Brand Voice Override\n---\n\nAlpha speaks in pilot-"
        "program voice, overriding the shared brand voice for this project.\n",
        encoding="utf-8")

    (beta / "beta-scope.md").write_text(
        "---\ntitle: Beta Scope\n---\n\nProject Beta scope: training platform "
        "content sprint. Beta-only secret detail: osprey.\n",
        encoding="utf-8")

    (human / "human-note.md").write_text(
        "---\ntitle: Human Note\n---\n\nHand-curated Obsidian note. Agents must "
        "never index or touch this subtree.\n", encoding="utf-8")

    (vault / "skills-lock.json").write_text(
        '{"skills": {"wiki-ingest": {"version": "1.0"}, "analyst": {"version": "2.1"}}}\n',
        encoding="utf-8")

    project = vault / "second-brain-mcp"
    project.mkdir(exist_ok=True)
    (project / "wikis.toml").write_text(
        '[vault]\nroot = ".."\n\n'
        '[detect]\ninclude_globs = ["Wiki", "Projects/*/Wiki"]\n'
        'exclude_globs = ["2nd Brain/Wiki"]\n\n'
        '[wikis.unite_group]\nlabel = "Unite-Group (main)"\nroot = "./Wiki"\n'
        'role = "main"\n', encoding="utf-8")
    return vault

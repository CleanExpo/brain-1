"""Isolation suite (critical): a project scope can NEITHER read NOR write a
sibling project — proven at the engine level and through BOTH runtime modes.

Alpha's fixture contains the secret 'kestrel'; Beta's contains 'osprey'.
If either word ever crosses scopes, isolation is broken.
"""

from __future__ import annotations

import json
import sys

from _util import (  # noqa: E402
    PROJECT_DIR, check, raises, summary, make_vault, tree_fingerprint,
)
from registry import load_registry  # noqa: E402
from scope import ScopedStore  # noqa: E402
from store import ReadOnlyStore, ScopeViolation  # noqa: E402
from smoke_real_fastmcp import StdioClient, payload  # noqa: E402


def main() -> None:
    vault = make_vault()
    scopes = load_registry(vault / "second-brain-mcp")
    alpha = ScopedStore(scopes["alpha"], scopes, vault_root=vault)
    beta_root = scopes["beta"].root

    # ---------------- engine level ---------------- #
    check("alpha search cannot see beta's secret",
          alpha.search("osprey") == [])
    check("alpha find_similar cannot see beta pages",
          all(s["wiki"] in ("alpha", "unite_group")
              for s in alpha.find_similar("training platform content sprint")))
    check("alpha cannot read a beta page via id traversal",
          raises(lambda: alpha.own.get("../../Beta/Wiki/beta-scope"), ScopeViolation)
          or alpha.own.get_safe("../../Beta/Wiki/beta-scope") is False)
    check("alpha import into a traversal folder raises",
          raises(lambda: alpha.import_page("x", title="esc", folder="../../Beta/Wiki"),
                 ScopeViolation))
    check("alpha deliver of traversal id raises or misses",
          raises(lambda: alpha.deliver("../../Beta/Wiki/beta-scope"), ScopeViolation)
          or "error" in alpha.deliver("../../Beta/Wiki/beta-scope"))
    check("inherited store is hard read-only",
          raises(lambda: alpha.inherited[0][1].capture("sneaky"), ReadOnlyStore))

    beta_before = tree_fingerprint(beta_root)
    alpha.capture("alpha writes a lot", title="Alpha Note")
    alpha.regenerate()
    check("alpha writes leave beta byte-identical",
          tree_fingerprint(beta_root) == beta_before)

    # ---------------- namespaced single-server mode ---------------- #
    server = str(PROJECT_DIR / "server.py")
    client = StdioClient([sys.executable, server, "--vault", str(vault)],
                         cwd=str(vault / "second-brain-mcp"))
    try:
        client.handshake()
        hits = payload(client.call("alpha_search", {"query": "osprey"})) or []
        check("all-wikis: alpha_search cannot see beta content", hits == [])

        beta_before = tree_fingerprint(beta_root)
        client.call("alpha_capture", {"text": "server-mode alpha note"})
        result = client.call("alpha_import_page",
                             {"content": "escape attempt", "title": "esc",
                              "folder": "../../Beta/Wiki"})
        check("all-wikis: alpha_import_page traversal is refused",
              result.get("isError") is True)
        check("all-wikis: alpha tools left beta byte-identical",
              tree_fingerprint(beta_root) == beta_before)

        hits = payload(client.call("beta_search", {"query": "server-mode alpha note"})) or []
        check("all-wikis: beta_search cannot see alpha's new page", hits == [])

        hits = payload(client.call("beta_search", {"query": "kestrel"})) or []
        check("all-wikis: beta_search cannot see alpha's secret", hits == [])
    finally:
        client.close()

    # ---------------- per-wiki process mode ---------------- #
    client = StdioClient([sys.executable, server, "--wiki", "alpha",
                          "--vault", str(vault)],
                         cwd=str(vault / "second-brain-mcp"))
    try:
        client.handshake()
        hits = payload(client.call("search", {"query": "osprey"})) or []
        check("per-wiki: alpha process cannot see beta content", hits == [])

        beta_before = tree_fingerprint(beta_root)
        client.call("capture", {"text": "per-process alpha note"})
        result = client.call("import_page",
                             {"content": "escape attempt", "title": "esc2",
                              "folder": "../../Beta/Wiki"})
        check("per-wiki: traversal import is refused",
              result.get("isError") is True)
        check("per-wiki: alpha process left beta byte-identical",
              tree_fingerprint(beta_root) == beta_before)
    finally:
        client.close()

    # SECOND_BRAIN_WIKI_ID env selector must behave exactly like --wiki.
    import os
    env = dict(os.environ, SECOND_BRAIN_WIKI_ID="beta")
    client = StdioClient([sys.executable, server, "--vault", str(vault)],
                         cwd=str(vault / "second-brain-mcp"), env=env)
    try:
        client.handshake()
        names = client.tool_names()
        check("env selector picks per-wiki mode (un-prefixed beta tools)",
              "search" in names and len(names) == 10)
        hits = payload(client.call("search", {"query": "kestrel"})) or []
        check("env-selected beta process cannot see alpha's secret", hits == [])
    finally:
        client.close()

    # ...but an EXPLICIT --all-wikis flag beats the env var: an exported
    # selector must never silently shrink the namespaced tool surface.
    client = StdioClient([sys.executable, server, "--all-wikis",
                          "--vault", str(vault)],
                         cwd=str(vault / "second-brain-mcp"), env=env)
    try:
        client.handshake()
        names = client.tool_names()
        check("explicit --all-wikis overrides SECOND_BRAIN_WIKI_ID env",
              "unite_group_search" in names and "alpha_search" in names
              and "search" not in names)
    finally:
        client.close()

    # Symlink planted in one wiki pointing into a sibling: the read scan
    # must refuse to cross the boundary (same rule as out-of-vault links).
    link = scopes["alpha"].root / "peek.md"
    os.symlink(scopes["beta"].root / "beta-scope.md", link)
    try:
        check("symlink into sibling wiki does not leak through search",
              alpha.search("osprey") == [])
    finally:
        link.unlink()

    summary("test_isolation")


if __name__ == "__main__":
    main()

"""second-brain-mcp server — one engine, many scoped wikis.

Two launch modes, same codebase (choose per deploy):

  --all-wikis (default)   One server exposes EVERY wiki from the registry,
                          tools namespaced per wiki id: unite_group_search,
                          project_alpha_import_page, ...
  --wiki <id>             Single-wiki process bound to one registry entry,
                          exposing UN-prefixed tools for just that wiki
                          (+ its read-only inheritance). Use for OS-level
                          process isolation / per-project remote endpoints.
                          (env: SECOND_BRAIN_WIKI_ID)

Isolation is enforced in the engine (scope.py / store.py), not by naming:
a tool scoped to wiki X is structurally incapable of writing outside X, or
of reading outside X + X's declared inheritance.
"""

from __future__ import annotations

import argparse
import os
import sys
from pathlib import Path

from fastmcp import FastMCP

from registry import RegistryError, load_registry
from scope import ScopedStore

PROJECT_DIR = Path(__file__).resolve().parent

# The canonical 10-tool set. Every wiki scope gets exactly these.
TOOL_NAMES = [
    "capture", "search", "find_similar", "import_page", "enhance",
    "regenerate", "deliver", "health", "stats", "skills",
]


def make_tools(store: ScopedStore) -> dict[str, callable]:
    """Build the 10 tool callables bound to ONE ScopedStore.

    A factory (not a loop closure) so each wiki's tools capture their own
    store — no late-binding leaks between scopes.
    """

    def capture(text: str, title: str | None = None) -> dict:
        """Capture a raw note into this wiki's inbox."""
        return store.capture(text, title)

    def search(query: str, limit: int = 10) -> list[dict]:
        """Search this wiki (+ inherited parent). Results tag their source wiki."""
        return store.search(query, limit)

    def find_similar(page_id_or_text: str, limit: int = 5) -> list[dict]:
        """Find pages similar to a page id or free text, across the read scope."""
        return store.find_similar(page_id_or_text, limit)

    def import_page(content: str, title: str, folder: str = "imported") -> dict:
        """Import external markdown as a page in THIS wiki."""
        return store.import_page(content, title, folder)

    def enhance(page_id: str) -> dict:
        """Refresh a page's Related links (reads full scope, writes locally)."""
        return store.enhance(page_id)

    def regenerate() -> dict:
        """Rebuild this wiki's index.md."""
        return store.regenerate()

    def deliver(page_id: str) -> dict:
        """Export a page to this wiki's _deliver/ staging folder."""
        return store.deliver(page_id)

    def health() -> dict:
        """Integrity check for this wiki scope (and its inherited parents)."""
        return store.health()

    def stats() -> dict:
        """Page/word/folder counts for this wiki scope."""
        return store.stats()

    def skills() -> dict:
        """List vault skills (skills-lock.json)."""
        return store.skills()

    return {
        "capture": capture, "search": search, "find_similar": find_similar,
        "import_page": import_page, "enhance": enhance, "regenerate": regenerate,
        "deliver": deliver, "health": health, "stats": stats, "skills": skills,
    }


def build_server(vault_root: str | None = None, wiki_id: str | None = None,
                 project_dir: Path | None = None,
                 config_path: str | None = None) -> FastMCP:
    """Construct the FastMCP server for either mode. Fails loudly on bad config."""
    project_dir = project_dir or PROJECT_DIR
    scopes = load_registry(project_dir, vault_root=vault_root,
                           config_path=config_path)

    if wiki_id is not None:
        # ---- per-wiki process: un-prefixed tools for ONE wiki ---------- #
        if wiki_id not in scopes:
            raise RegistryError(
                f"unknown wiki '{wiki_id}' — registry has: {', '.join(scopes)}"
            )
        scope = scopes[wiki_id]
        mcp = FastMCP(f"second-brain:{wiki_id}")
        store = ScopedStore(scope, scopes, vault_root=vault_root)
        for tool_name, fn in make_tools(store).items():
            mcp.tool(fn, name=tool_name)
        return mcp

    # ---- namespaced single server: every wiki, prefixed tools ---------- #
    mcp = FastMCP("second-brain")
    for wid, scope in scopes.items():
        store = ScopedStore(scope, scopes, vault_root=vault_root)
        for tool_name, fn in make_tools(store).items():
            mcp.tool(fn, name=f"{wid}_{tool_name}")
    return mcp


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--all-wikis", action="store_true", default=False,
                      help="serve every registry wiki, namespaced (default)")
    mode.add_argument("--wiki", metavar="ID", default=None,
                      help="serve ONE wiki with un-prefixed tools "
                           "(env: SECOND_BRAIN_WIKI_ID)")
    parser.add_argument("--vault", metavar="PATH",
                        default=os.environ.get("SECOND_BRAIN_VAULT") or None,
                        help="vault root override (env: SECOND_BRAIN_VAULT; "
                             "default: wikis.toml [vault].root, else project parent)")
    parser.add_argument("--config", metavar="PATH",
                        default=os.environ.get("SECOND_BRAIN_CONFIG") or None,
                        help="wikis.toml override (env: SECOND_BRAIN_CONFIG; "
                             "default: wikis.toml next to server.py)")
    parser.add_argument("--list-wikis", action="store_true",
                        help="print the resolved wiki registry and exit")
    args = parser.parse_args(argv)

    # Mode precedence, explicit-beats-implicit: --wiki > --all-wikis >
    # SECOND_BRAIN_WIKI_ID env > default all-wikis. An exported env var
    # must never silently override an explicit --all-wikis flag.
    env_wiki = os.environ.get("SECOND_BRAIN_WIKI_ID") or None
    if args.wiki:
        wiki_id = args.wiki
    elif args.all_wikis:
        if env_wiki:
            print(f"second-brain-mcp: ignoring SECOND_BRAIN_WIKI_ID={env_wiki} "
                  f"because --all-wikis was passed explicitly", file=sys.stderr)
        wiki_id = None
    else:
        wiki_id = env_wiki

    try:
        if args.list_wikis:
            scopes = load_registry(PROJECT_DIR, vault_root=args.vault,
                                   config_path=args.config)
            for scope in scopes.values():
                inherits = f" inherits={scope.inherits}" if scope.inherits else ""
                print(f"{scope.id:24} role={scope.role:7} [{scope.origin}]"
                      f"{inherits}  {scope.root}  ({scope.label})")
            return
        server = build_server(vault_root=args.vault, wiki_id=wiki_id,
                              config_path=args.config)
    except RegistryError as exc:
        print(f"second-brain-mcp: registry error: {exc}", file=sys.stderr)
        sys.exit(2)

    server.run()  # stdio transport


if __name__ == "__main__":
    main()

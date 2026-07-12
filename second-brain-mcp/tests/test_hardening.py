"""Hardening suite — regression checks for every defect confirmed by the
adversarial review (2026-07-10): TOCTOU capture races, shared-tmp crashes,
enhance data destruction, frontmatter round-trip loss, symlink read leaks,
unicode snippets, NUL input, title injection, deliver collisions.
"""

from __future__ import annotations

import concurrent.futures as cf
import os

from _util import check, summary, make_vault  # noqa: E402
from store import WikiStore  # noqa: E402


def main() -> None:
    vault = make_vault()
    store = WikiStore(vault / "Wiki", vault_root=vault)

    # --- TOCTOU: concurrent same-title captures may never lose a note ---- #
    N = 30
    with cf.ThreadPoolExecutor(max_workers=10) as pool:
        results = list(pool.map(
            lambda i: store.capture(f"body {i}", title="Daily Log"), range(N)))
    ids = [r["page_id"] for r in results]
    files = [p for p in (vault / "Wiki" / "inbox").glob("daily-log*.md")]
    check("concurrent captures: N successes -> N distinct page ids",
          len(set(ids)) == N)
    check("concurrent captures: every reported note exists on disk",
          len(files) == N)

    # --- shared-tmp: concurrent regenerate must not crash or interleave -- #
    with cf.ThreadPoolExecutor(max_workers=8) as pool:
        regen = list(pool.map(lambda _: store.regenerate(), range(16)))
    index = store.get("index")
    check("concurrent regenerate: no crashes, index intact",
          len(regen) == 16 and index is not None and "# Index" in index.body)

    # --- enhance: user content after Related survives --------------------- #
    imp = store.import_page(
        "Intro paragraph.\n\n## Related\n- [[hand-made-link]]\n\n"
        "## Important Notes\nDO NOT LOSE THIS.\n", title="Precious Doc")
    store.enhance(imp["page_id"])
    body = store.get(imp["page_id"]).body
    check("enhance preserves user content below a hand-written Related",
          "DO NOT LOSE THIS." in body and "hand-made-link" in body)
    store.enhance(imp["page_id"])
    check("enhance still idempotent with marker-bounded section",
          store.get(imp["page_id"]).body.count("second-brain-mcp:related") == 1)

    # --- enhance: raw frontmatter (incl. block-style YAML) is untouched --- #
    page_path = vault / "Wiki" / "obsidian-style.md"
    page_path.write_text(
        "---\ntitle: Obsidian Style\ntags:\n  - restoration\n  - site-12\n"
        "aliases:\n  - N1\n---\n\nWater drying restoration standards body.\n",
        encoding="utf-8")
    store.enhance("obsidian-style")
    raw = page_path.read_text(encoding="utf-8")
    check("enhance preserves block-style YAML frontmatter verbatim",
          "  - restoration\n" in raw and "  - N1\n" in raw)

    # --- symlink escape: scan path must not leak out-of-root content ------ #
    secret = vault / "outside-secret.md"
    secret.write_text("TOPSECRET payload zanzibar\n", encoding="utf-8")
    link = vault / "Wiki" / "leaked.md"
    os.symlink(secret, link)
    check("symlinked page escaping the root is invisible to search",
          store.search("zanzibar") == [])
    check("symlinked page is not indexed by regenerate",
          store.regenerate() is not None
          and "leaked" not in store.get("index").body)
    link.unlink()

    # --- unicode: snippet offsets must not drift --------------------------- #
    store.import_page("İ" * 100 + " the drilldown target sentence here.",
                      title="Unicode Heavy")
    hits = [h for h in store.search("drilldown") if h["title"] == "Unicode Heavy"]
    check("unicode-heavy page yields a non-empty, on-target snippet",
          hits and "drilldown" in hits[0]["snippet"].lower())

    # --- NUL input: tools must not crash on path-illegal free text --------- #
    try:
        result = store.find_similar("some text with \x00 nul byte")
        check("find_similar tolerates NUL in free text", isinstance(result, list))
    except ValueError:
        check("find_similar tolerates NUL in free text", False)

    # --- title injection: frontmatter cannot be forged --------------------- #
    cap = store.capture("body", title="Plan\ntags: [pwned]\nx: y")
    meta = store.get(cap["page_id"]).meta
    check("newline title cannot inject frontmatter keys",
          "x" not in meta and meta.get("tags") != ["pwned"])

    # --- deliver: same-named pages in different folders don't collide ------ #
    a = store.import_page("INBOX CONTENT", title="Report", folder="inbox2")
    b = store.import_page("PROJECT CONTENT", title="Report", folder="projects")
    store.deliver(a["page_id"])
    store.deliver(b["page_id"])
    staged = {p.name for p in (vault / "Wiki" / "_deliver").glob("*.md")}
    check("deliver stages same-named pages under distinct names",
          len(staged) == 2)

    summary("test_hardening")


if __name__ == "__main__":
    main()

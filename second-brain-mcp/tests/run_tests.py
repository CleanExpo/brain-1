"""Core engine suite — exactly 39 checks over WikiStore + helpers.

Covers: slugify, frontmatter round-trip, capture, search, find_similar,
import_page, enhance, regenerate, deliver, health, stats, skills, atomic
writes, and the wiki-root write boundary.
"""

from __future__ import annotations

from _util import check, raises, summary, make_vault  # noqa: E402  (sys.path)
from store import (  # noqa: E402
    ScopeViolation, ReadOnlyStore, WikiStore, parse_frontmatter,
    render_frontmatter, slugify,
)


def main() -> None:
    vault = make_vault()
    store = WikiStore(vault / "Wiki", vault_root=vault)

    # --- slugify (4) --------------------------------------------------- #
    check("slugify basic", slugify("Hello World") == "hello-world")
    check("slugify strips punctuation", slugify("Q3: Water/Fire — plan!") == "q3-water-fire-plan")
    check("slugify unicode folds to ascii", slugify("Café Résumé") == "cafe-resume")
    check("slugify empty falls back", slugify("!!!") == "untitled")

    # --- frontmatter (5) ----------------------------------------------- #
    meta, body = parse_frontmatter("---\ntitle: X\ntags: [a, b]\n---\nBody here\n")
    check("frontmatter parses title", meta.get("title") == "X")
    check("frontmatter parses list", meta.get("tags") == ["a", "b"])
    check("frontmatter body preserved", body.strip() == "Body here")
    check("frontmatter absent -> empty meta", parse_frontmatter("plain text")[0] == {})
    meta2, _ = parse_frontmatter(render_frontmatter({"title": "Y", "tags": ["t"]}) + "b")
    check("frontmatter round-trips", meta2 == {"title": "Y", "tags": ["t"]})

    # --- pages / get (3) ------------------------------------------------ #
    ids = {p.page_id for p in store.pages()}
    check("pages scans recursively", "sources/iicrc-s500" in ids)
    check("get returns page by id", store.get("brand-voice").title == "Brand Voice")
    check("get missing returns None", store.get("no-such-page") is None)

    # --- capture (5) ---------------------------------------------------- #
    cap = store.capture("Moisture meter readings from site 7\nAll within range.")
    check("capture creates in inbox", cap["page_id"].startswith("inbox/"))
    check("capture derives title from first line",
          cap["title"].startswith("Moisture meter readings"))
    page = store.get(cap["page_id"])
    check("capture writes frontmatter", page.meta.get("source") == "capture")
    cap2 = store.capture("different body", title=cap["title"])
    check("capture collision suffixes, never overwrites",
          cap2["page_id"] != cap["page_id"])
    check("capture explicit title wins",
          store.capture("body", title="Exact Title")["title"] == "Exact Title")

    # --- search (5) ------------------------------------------------------ #
    hits = store.search("restoration playbook")
    check("search finds by content", any(h["page_id"] == "restoration-playbook" for h in hits))
    check("search ranks title match first",
          hits and hits[0]["page_id"] == "restoration-playbook")
    check("search returns snippet", hits and len(hits[0]["snippet"]) > 0)
    check("search empty query -> no hits", store.search("") == [])
    check("search respects limit", len(store.search("the", limit=2)) <= 2)

    # --- find_similar (3) ------------------------------------------------ #
    sim = store.find_similar("restoration-playbook")
    check("find_similar by page id excludes itself",
          all(s["page_id"] != "restoration-playbook" for s in sim))
    check("find_similar surfaces related standard",
          any(s["page_id"] == "sources/iicrc-s500" for s in sim))
    check("find_similar by free text works",
          any("iicrc" in s["page_id"] for s in store.find_similar("water damage drying standard")))

    # --- import_page (3) -------------------------------------------------- #
    imp = store.import_page("---\ntitle: External Doc\ntags: [ext]\n---\nImported body.",
                            title="fallback", folder="imported")
    check("import_page lands in folder", imp["page_id"].startswith("imported/"))
    check("import_page keeps source frontmatter title", imp["title"] == "External Doc")
    check("import_page preserves tags", store.get(imp["page_id"]).meta.get("tags") == ["ext"])

    # --- enhance (3) ------------------------------------------------------- #
    enh = store.enhance("restoration-playbook")
    body1 = store.get("restoration-playbook").body
    check("enhance adds Related section", enh["related_count"] > 0 and "## Related" in body1)
    store.enhance("restoration-playbook")
    body2 = store.get("restoration-playbook").body
    check("enhance is idempotent", body2.count("## Related") == 1)
    check("enhance missing page -> error dict", "error" in store.enhance("nope"))

    # --- regenerate (2) ------------------------------------------------------ #
    reg = store.regenerate()
    index = store.get("index")
    check("regenerate builds index.md", index is not None and reg["pages_indexed"] > 0)
    check("regenerate lists pages as wikilinks", "[[restoration-playbook]]" in index.body)

    # --- deliver (2) ---------------------------------------------------------- #
    dlv = store.deliver("brand-voice")
    check("deliver exports to _deliver/", "_deliver" in dlv["delivered_to"])
    check("deliver returns content", "brand voice" in dlv["content"].lower())

    # --- health / stats / skills (3) ------------------------------------------- #
    check("health ok on good tree", store.health()["ok"] is True)
    st = store.stats()
    check("stats counts pages and words", st["pages"] > 0 and st["words"] > 0)
    check("skills reads skills-lock.json", "wiki-ingest" in store.skills()["skills"])

    # --- write boundary (1) ------------------------------------------------------ #
    check("path traversal write raises ScopeViolation",
          raises(lambda: store._atomic_write(store.root / ".." / "escape.md", "x"),
                 ScopeViolation))

    summary("run_tests", expected_checks=39)


if __name__ == "__main__":
    main()

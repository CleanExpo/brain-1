#!/usr/bin/env python3
"""Push the Academy knowledge pages into the Margot Gemini File Search corpus.

RUN THIS ON THE MARGOT HOST — the machine where ~/.margot/ (gemini-api-key.txt
+ .env with MARGOT_FILE_SEARCH_STORE) and the `swarm` package live. It reuses the
vetted swarm.wiki_ingest._corpus_reupload() code path, so behaviour matches the
normal wiki-ingest flow.

Usage:
    python3 scripts/push_academy_to_corpus.py            # dry-run: list files, no upload
    python3 scripts/push_academy_to_corpus.py --upload   # actually upload all 101 pages
    python3 scripts/push_academy_to_corpus.py --upload --domain ai-llm   # one domain only

Idempotency note: the underlying upload keys documents by filename (display_name).
Basenames are globally unique across the Academy, but re-running --upload will add a
SECOND copy of each doc (the helper does not delete-before-upload). Run --upload once.
"""
import argparse, os, sys
from pathlib import Path

WIKI_KNOWLEDGE = Path.home() / "2nd-brain" / "Wiki" / "knowledge"
SWARM_ROOTS = [Path.home() / "Pi-CEO", Path.home() / "Pi-Dev-Ops"]

def find_swarm():
    for root in SWARM_ROOTS:
        if (root / "swarm" / "wiki_ingest.py").exists():
            return root
    return None

def collect_pages(domain=None):
    base = WIKI_KNOWLEDGE / domain if domain else WIKI_KNOWLEDGE
    out = []
    for f in sorted(base.rglob("*.md")):
        n = f.name
        # exclude scaffolding (_TEMPLATE/_domain), README/index, Academy MOC+Dashboard,
        # and threads/ — only evidence-graded source pages are grounding content.
        if n.startswith("_") or n in ("README.md", "index.md") or n.startswith("Academy"):
            continue
        if "threads" in f.relative_to(WIKI_KNOWLEDGE).parts:
            continue
        out.append(f)
    return out

def resolve_store_key():
    """Resolve (store_name, api_key) from env or ~/.margot, exiting on failure."""
    root = find_swarm()
    if not root:
        sys.exit("ERROR: swarm package not found under ~/Pi-CEO or ~/Pi-Dev-Ops. Run on the Margot host.")
    sys.path.insert(0, str(root))
    try:
        from swarm import config  # noqa
    except Exception as exc:  # noqa: BLE001
        sys.exit(f"ERROR importing swarm from {root}: {exc}")
    store = config.MARGOT_FILE_SEARCH_STORE or ""
    if not store:
        env_file = Path.home() / ".margot" / ".env"
        if env_file.exists():
            for line in env_file.read_text().splitlines():
                if line.strip().startswith("MARGOT_FILE_SEARCH_STORE="):
                    store = line.split("=", 1)[1].strip()
    key = os.environ.get("GEMINI_API_KEY", "").strip() or (
        (Path.home() / ".margot" / "gemini-api-key.txt").read_text().strip()
        if (Path.home() / ".margot" / "gemini-api-key.txt").exists() else "")
    if not store:
        sys.exit("ERROR: MARGOT_FILE_SEARCH_STORE unset (env or ~/.margot/.env).")
    if not key:
        sys.exit("ERROR: no Gemini key (GEMINI_API_KEY or ~/.margot/gemini-api-key.txt).")
    return store, key


def verify(pages, user_query=None):
    """Verify the corpus: count docs in the store, match against our pages, and
    attempt one live File Search retrieval query (best-effort). Pass user_query
    to test a specific question (e.g. a new domain)."""
    store, key = resolve_store_key()
    from google import genai
    client = genai.Client(api_key=key)

    expected = {p.name for p in pages}
    names = []
    try:
        for doc in client.file_search_stores.documents.list(parent=store):
            if getattr(doc, "display_name", None):
                names.append(doc.display_name)
    except Exception as exc:  # noqa: BLE001
        sys.exit(f"ERROR listing store documents: {exc}")

    matched = sum(1 for n in names if n in expected)
    print(f"Store: {store[:48]}…")
    print(f"Documents in store: {len(names)}")
    print(f"Academy pages on disk: {len(expected)}")
    print(f"Matched (store doc name == an Academy page): {matched}/{len(expected)}")
    dupes = len(names) - len(set(names))
    if dupes:
        print(f"WARNING: {dupes} duplicate display_names in store (a re-run of --upload duplicates docs).")
    sample = [n for n in names if n in expected][:5]
    if sample:
        print("Sample matched docs:", ", ".join(sample))

    # Best-effort live retrieval query (API shape varies by google-genai version)
    print("\n--- live retrieval test ---")
    q = user_query or "According to IICRC S500, what are the three categories of water in water damage restoration?"
    model = os.environ.get("MARGOT_TEXT_MODEL", "gemini-2.5-flash")
    try:
        from google.genai import types
        tool = types.Tool(file_search=types.FileSearch(file_search_store_names=[store]))
        resp = client.models.generate_content(
            model=model, contents=q,
            config=types.GenerateContentConfig(tools=[tool]))
        txt = (resp.text or "").strip()
        print(f"Q: {q}")
        print("A:", (txt[:600] + "…") if len(txt) > 600 else txt)
        # list which corpus docs were retrieved (proves grounding source)
        retrieved = []
        try:
            gm = resp.candidates[0].grounding_metadata
            for ch in (getattr(gm, "grounding_chunks", None) or []):
                rc = getattr(ch, "retrieved_context", None)
                nm = getattr(rc, "title", None) or getattr(rc, "uri", None) if rc else None
                if nm:
                    retrieved.append(nm)
        except Exception:  # noqa: BLE001
            pass
        if retrieved:
            print("Retrieved from:", ", ".join(dict.fromkeys(retrieved))[:400])
            print("grounded/cited: YES")
        else:
            print("grounded/cited: (no grounding chunks surfaced — answer may still be grounded)")
        print("VERIFY RESULT: corpus queryable=True")
    except Exception as exc:  # noqa: BLE001
        print(f"(live query skipped — File Search query API mismatch on this genai version: {exc})")
        print(f"VERIFY RESULT: docs-present={matched>0} (count verified; retrieval-query not run)")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--upload", action="store_true", help="perform the upload (default: dry-run)")
    ap.add_argument("--verify", action="store_true", help="verify the corpus (count docs + retrieval query)")
    ap.add_argument("--query", default=None, help="custom retrieval-test question for --verify")
    ap.add_argument("--domain", default=None, help="restrict to one domain folder")
    args = ap.parse_args()

    if not WIKI_KNOWLEDGE.exists():
        sys.exit(f"ERROR: {WIKI_KNOWLEDGE} not found. Pull latest brain-1 first.")

    pages = collect_pages(None if args.verify else args.domain)  # verify always matches full set
    print(f"Academy pages found: {len(pages)}" + (f" (domain={args.domain})" if args.domain and not args.verify else ""))

    if args.verify:
        verify(pages, args.query)
        return

    if not args.upload:
        for p in pages:
            print("  ", p.relative_to(WIKI_KNOWLEDGE))
        print("\nDry-run only. Re-run with --upload to push, or --verify to check the corpus.")
        return

    root = find_swarm()
    if not root:
        sys.exit("ERROR: swarm package not found under ~/Pi-CEO or ~/Pi-Dev-Ops. Run on the Margot host.")
    sys.path.insert(0, str(root))
    try:
        from swarm.wiki_ingest import _corpus_reupload  # noqa
    except Exception as exc:  # noqa: BLE001
        sys.exit(f"ERROR importing swarm from {root}: {exc}")
    store, key = resolve_store_key()
    print(f"Store: {store[:40]}…  Key: present  Uploading {len(pages)} pages…")
    ok = _corpus_reupload(pages)
    print("RESULT:", "corpus_synced=True (uploaded)" if ok else
          "corpus_synced=False — check logs (key/store/deps).")
    sys.exit(0 if ok else 2)

if __name__ == "__main__":
    main()

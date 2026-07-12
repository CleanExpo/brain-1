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
        if n.startswith("_") or n in ("README.md", "index.md"):
            continue
        out.append(f)
    return out

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--upload", action="store_true", help="perform the upload (default: dry-run)")
    ap.add_argument("--domain", default=None, help="restrict to one domain folder")
    args = ap.parse_args()

    if not WIKI_KNOWLEDGE.exists():
        sys.exit(f"ERROR: {WIKI_KNOWLEDGE} not found. Pull latest brain-1 first.")

    pages = collect_pages(args.domain)
    print(f"Academy pages found: {len(pages)}" + (f" (domain={args.domain})" if args.domain else ""))

    if not args.upload:
        for p in pages:
            print("  ", p.relative_to(WIKI_KNOWLEDGE))
        print("\nDry-run only. Re-run with --upload to push to the Gemini corpus.")
        return

    root = find_swarm()
    if not root:
        sys.exit("ERROR: swarm package not found under ~/Pi-CEO or ~/Pi-Dev-Ops. "
                 "Run on the Margot host.")
    sys.path.insert(0, str(root))
    try:
        from swarm.wiki_ingest import _corpus_reupload  # noqa
        from swarm import config  # noqa
    except Exception as exc:  # noqa: BLE001
        sys.exit(f"ERROR importing swarm from {root}: {exc}")

    # Preflight: surface whether store + key are resolvable (helper fails soft otherwise)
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
        sys.exit("ERROR: MARGOT_FILE_SEARCH_STORE unset (env or ~/.margot/.env). "
                 "Cannot upload — set the store id first.")
    if not key:
        sys.exit("ERROR: no Gemini key (GEMINI_API_KEY or ~/.margot/gemini-api-key.txt).")

    print(f"Store: {store[:40]}…  Key: present  Uploading {len(pages)} pages…")
    ok = _corpus_reupload(pages)
    print("RESULT:", "corpus_synced=True (uploaded)" if ok else
          "corpus_synced=False — check logs (key/store/deps).")
    sys.exit(0 if ok else 2)

if __name__ == "__main__":
    main()

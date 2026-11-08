---
type: outcome
title: Second Brain index-integrity repair — 12/08/2026
status: complete
date: 2026-08-12
owner: Margot
---

# Second Brain index-integrity repair — 12/08/2026

## Result

Repaired the full deterministic-retrieval drift backlog without deleting source material or weakening the integrity gate.

- Founder-reported starting state: 620 issues.
- Captured repair baseline: 619 issues (409 unindexed files, 210 dead index links).
- Final state: 0 issues.
- `brain.js check`: exit 0 — every indexed line resolves and every Markdown file is indexed.
- `okf-index.py --check`: exit 0 — every generated index is fresh.

## Repairs

1. Backed up all index files and Claude `MEMORY.md` before mutation.
2. Rebuilt 177 generated `index.md` files with the canonical OKF generator.
3. Removed 210 dead links by regenerating indexes from files that actually exist.
4. Added 10 valid root Wiki pages to the hand-authored Wiki index.
5. Added four Academy root/navigation pages to the hand-authored Academy index.
6. Corrected `brain.js` memory parsing so every Markdown link in packed catalogue bullets is indexed, not only the first link.

## Safety and evidence

- No source notes were deleted.
- Hand-authored indexes were preserved and repaired explicitly.
- Pre-repair backup: `/Users/phillmcgurk/.hermes/profiles/empire/backups/second-brain-indexes-pre-repair-20260812-2114.tar.gz`
- Backup SHA-256: `0df0eba2073bb050a43f56ce41bf675b371ff36a56c5b1b90b8c7d697159a4c5`
- Claude memory backup: `/Users/phillmcgurk/.hermes/profiles/empire/backups/claude-MEMORY-pre-repair-20260812-2116.md`
- Claude memory backup SHA-256: `ed807be0d1e349ac62a288489704c96883326936bbcaab27abdf985de0ced847`

## Prevention

Use the existing deterministic gates after any bulk Wiki or Outcome write:

```bash
python3 "2nd Brain/_system/okf-index.py" "/Users/phillmcgurk/2nd-brain"
node "2nd Brain/_system/brain.js" check
python3 "2nd Brain/_system/okf-index.py" "/Users/phillmcgurk/2nd-brain" --check
```

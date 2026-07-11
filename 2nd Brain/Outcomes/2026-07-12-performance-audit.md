---
type: outcome
status: audit
created: 2026-07-12
---

# Outcome - Performance audit 2026-07-12

## What was done

Measured the Brain-1 markdown corpus for performance-regression risk after the 2026-07-01 automation baseline failed to persist a complete result. The audit separated repo-wide corpus size from the actual Obsidian vault, because `.obsidian/` lives under `2nd Brain/` and `2nd Brain/.obsidian/app.json` already ignores `Sources/Completed/`.

## Evidence

- Prior comparable git baseline: `c1c9689178349cc8bcbd4889ed05e022ce044141`, the latest commit before `2026-07-01T07:06:56Z`.
- Tracked repo markdown count: `2651` at baseline -> `2801` at HEAD.
- Repo filesystem count: `2808` markdown files, `8328` wikilinks, `39M` total checkout size.
- Obsidian-visible vault count, respecting current `Sources/Completed/` ignore: `1434` markdown files at baseline -> `1684` at HEAD.
- Obsidian-visible wikilinks: `7529` at baseline -> `8007` at HEAD.
- Current Obsidian-visible markdown bytes: `9226290` bytes.
- Shell/git latency was not the bottleneck in this checkout: `rg --files -g '*.md'` took `0.02s`, `find . -type f -name '*.md'` took `0.03s`, `git status --short` took `0.03s`, and `git grep` for `Nexus` took `0.18s`.

## Hotspots

- `process/sessions/`: `618` markdown files, `617` wikilinks, `2.6M`. Machine-generated session digests, not hand-edited.
- `Outcomes/`: `354` markdown files, `855` wikilinks, `2.8M`. Durable evidence, but mostly cold chronological archive.
- `Wiki/analyst/`: `128` markdown files, `127` wikilinks, `524K`. Generated analyst/evidence pages.
- `Wiki/_archive-may-2026/`: `79` markdown files, `1989` wikilinks, `1.2M`. Cold archive with high link density.
- `Sources/`: `48` currently visible markdown files after `Sources/Completed/` is ignored. Keep this visible as the active inbox unless source-ingest traces prove otherwise.

## Highest-leverage fix

Extend `2nd Brain/.obsidian/app.json` ignore filters to hide cold/generated buckets from Obsidian:

```json
[
  "Sources/Completed/",
  "process/sessions/",
  "Outcomes/",
  "Wiki/analyst/",
  "Wiki/_archive-may-2026/"
]
```

Measured impact: this would reduce the Obsidian-visible corpus from `1684` markdown files to `505`, and wikilinks from `8007` to `4419`, without deleting content or breaking git/history evidence.

## What is still missing

No live Obsidian startup/indexing trace was available in this run, so the user-facing speedup is inferred from corpus and wikilink reduction, not measured from the app. The next measurement should capture Obsidian startup/index rebuild time before and after the ignore-filter change.

## Next action

Patch `2nd Brain/.obsidian/app.json` with the four additional ignore filters, then measure Obsidian startup/index rebuild time. Defer repo-level archival or deletion because current shell/git timings are already fast.

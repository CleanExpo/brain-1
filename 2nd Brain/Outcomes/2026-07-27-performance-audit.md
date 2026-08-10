---
type: outcome
date: 2026-07-27
automation: performance-audit
status: implemented
---

# Outcome - Performance audit 2026-07-27

## Measurements

- Automation memory was missing at `$CODEX_HOME/automations/performance-audit/memory.md`, so this run remeasured the current worktree and used prior rollout memory only as context.
- Worktree state after rebase: branch `codex/performance-audit-2026-07-27` on fresh `origin/main` `f4d896c`.
- Repository-wide markdown count: `3990` files.
- Disk size: full checkout `307M`; nested Obsidian vault `19M`.
- Base nested-vault corpus on `origin/main`, excluding hidden folders and respecting the previous `Sources/Completed/` ignore only: `1719` markdown files, `8366` wikilinks, `8778721` markdown bytes.
- Applied cold-bucket ignore set (`Sources/Completed/`, `process/sessions/`, `Outcomes/`, `Wiki/analyst/`, `Wiki/_archive-may-2026/`) leaves `509` visible markdown files, `4719` wikilinks, `4358263` markdown bytes.
- Shell/Git timings remain fast: `rg --files -g '*.md'` `0.01s`, `find . -type f -name '*.md'` `0.03s`, `git status --short` `0.02s`, `git grep Nexus -- '*.md'` `0.07s`.
- `node 2nd Brain/_system/brain.js check --root '2nd Brain'` is the local OKF drift gate for this audit.

## Hotspots

- `process/sessions/`: `618` visible markdown files, `617` wikilinks, `1141321` markdown bytes.
- `Outcomes/`: `362` visible markdown files, `889` wikilinks, `1900943` markdown bytes.
- `Wiki/analyst/`: `151` visible markdown files, `150` wikilinks, `233409` markdown bytes.
- `Wiki/_archive-may-2026/`: `79` visible markdown files, `1991` wikilinks, `1144785` markdown bytes.

## Fixes applied

- Added `process/sessions/`, `Outcomes/`, `Wiki/analyst/`, and `Wiki/_archive-may-2026/` to `2nd Brain/.obsidian/app.json` `userIgnoreFilters`.
- Recorded this audit in `Outcomes/2026-07-27-performance-audit.md` and added it to `Outcomes/index.md`.

## Remaining uncertainty

- This run did not measure live Obsidian startup or index rebuild time. The next performance proof should time Obsidian startup/indexing before and after this ignore-filter patch inside the running app.
- The repo-wide checkout is much larger than the nested vault (`307M` vs `19M`), so separate worktree/Git storage cleanup may be useful, but the measured user-facing Obsidian lever is still visible-corpus reduction.
- A detached-parent precheck saw one analyst index drift item, but that source note is absent from fresh `origin/main`; carrying the index entry into this PR would create drift, so it was not included.

---
type: outcome
created: 2026-08-26
updated: 2026-08-26
status: draft
---

# Linear cleanup pass — 2026-08-26

## What was done

- Audited the Pi-Dev-Ops Linear backlog for stale, repeated, and old-style tasks.
- Verified that **RA-7307** was complete and moved it to **Done**.
- Canceled repeated watchdog tickets that were safe to prune as noise.
- Kept live items that still represent current blockers or useful recovery work.
- Added a write-through/read-back guard issue to stop future local/Linear drift.

## Evidence paths

- Wiki forward layer:
  - `Wiki/authority-intelligence/industry-future-watchlist-and-capability-map-2026.md`
  - `Wiki/authority-intelligence/restoreassist-market-signal-radar.md`
- Wiki log:
  - `Wiki/log.md`
- Linear verification:
  - `RA-7307` read back as Done
  - `RA-7365` created as the write-through guard
- Cleanup actions:
  - repeated Vercel watchdog issues were canceled in batches

## What is still missing

- Full semantic classification of every remaining backlog item into:
  - keep live
  - close as done
  - cancel as obsolete/noise
  - convert into a better-shaped parent issue
- A canonical cleanup rubric so future backlog reviews do not rely on manual judgment alone.

## Next action

- Build a cleanup rubric for Linear that marks real tasks only, and downgrades junk noise to canceled only when the live state proves it is obsolete.

## Approval requirement

- No external approval required for this cleanup pass.
- Any high-risk closure should still be re-verified before mass status changes.

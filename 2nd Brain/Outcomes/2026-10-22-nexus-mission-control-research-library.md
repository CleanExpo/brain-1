---
type: outcome
component: nexus-mission-control-research-library
status: shipped
created: 2026-10-22
---

# Nexus Mission Control research library (22/10/2026)

**What was done**
- Founder brief pulled apart into 11 parts, 8 duplicate families and 4 breaks: [[nexus-mission-control/00-brief]].
- Ten research councils (D1–D10) wrote sourced pages into `Wiki/nexus-mission-control/`; the Board ("Musk"/"Trump" lenses, sourced emulations) ruled one survivor per duplicate: [[nexus-mission-control/11-consolidation-recommendations]].
- New official vendor digests: `Wiki/vendor-docs/deepseek.md`, `xai.md`, `mistral.md` (indexed in `vendor-docs/index.md`).
- Canonical tree decision (recommended, not executed): [[nexus-mission-control/12-canonical-brain-tree]].
- `_system/brain.js` scoring changed to rarity-weighted (IDF). Before: 12/20 test questions, 6/9 held-out. After: 20/20, 9/9. `brain-bench.json` unchanged at 1/5 on this MacBook (3 of its 4 misses name memory files that only exist on the Mini).

**Evidence**
- Done contract `w_a4d6fc248d4e` (repo `.claude/done/`), checks in `.claude/done/checks/nmc_research_phase.py`: pages, vendors, consolidation, hub, recall — all PASS locally 22/10.

**Still missing**
- Mini vault clone is 35 behind with 553 uncommitted files on the internal drive — not synced (needs a bundle-then-reclone step).
- `brain.js check` reports 281 pre-existing drift issues (same count before and after this change).
- `brain-bench.json` is machine-specific; re-run on the Mini.
- `nexus-recall` freshness warning + source/date on answers (D5 recommendation) not yet added.
- Nothing pushed to `CleanExpo/brain-1`.

**Next action**: founder answers the Board's three yes/no decisions (first idea-to-live test this week; freeze list with deletes held 30 days; ask Anthropic about unattended `claude -p` on Max).

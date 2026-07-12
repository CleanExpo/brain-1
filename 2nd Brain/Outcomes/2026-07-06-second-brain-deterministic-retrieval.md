---
type: outcome
component: second-brain-architecture
status: shipped
created: 2026-07-06
---

# Outcome — Second-Brain upgrade from the ARMS source (2026-07-06)

**What was done**
- Ingested the RoboNuggets "Second Brain" source (PDF + YouTube transcript already in
  `Sources/`) into `Sources/2026-07-06-second-brain-arms-principles.md` (ARMS framework +
  5 principles, mapped to our estate).
- Built `_system/brain.js` — deterministic retrieval (principle 3): scores all estate
  index lines without opening files → opens one file → returns the answering section.
  Subcommands: `find`, `check` (drift lint), `bench` (prove-it gate, `brain-bench.json`).
  `--root` makes it reusable for any OKF-indexed project brain.
- Healed 116 index-drift issues found by `check`: reran OKF generator
  (`~/Unite-Group/apps/workspace/scripts/okf-index.py` — note: path in wiki-ingest
  SKILL.md is stale), rewrote 78 Wiki index links to `_archive-may-2026/`, dropped 2 dead
  lines, appended 27 uncatalogued Wiki pages, added 1 missing MEMORY.md line. Check now clean.
- Wrote `Wiki/second-brain-standard.md` — the standard for our brain AND every
  per-project brain Margot builds (retrieval ladder tiers 0–4, four non-negotiables,
  Margot's seeding + semantic-tier role, sync via margot-align).
- Routing notes added: vault `CLAUDE.md` ("check index first, open files second"),
  global `~/.claude/CLAUDE.md` §6 one-liner, memory
  `second-brain-deterministic-retrieval`.

**Evidence**
- `_system/brain.js bench` → 5/5 PASS, 1 file opened per question, 7–54ms, 2–6KB read
  (naive grep surface for the same question class: 39 candidate files in memory dir alone).
- `_system/brain.js check` → "Index clean: every line has a file, every file has a line."

**Still missing / next**
- Per-project `brain-bench.json` suites when Margot cuts the next project brain
  (standard §non-negotiable 4).
- `brain.js check` not yet wired into a routine — candidate for the weekly
  margot-align run so drift is caught on cadence.
- Margot semantic tier remains one shared store (`margotunitegroupcore`); split
  per-project only on isolation need (client-facing CCW first candidate).

**Approvals required:** none — all changes reversible, committed to brain-1.

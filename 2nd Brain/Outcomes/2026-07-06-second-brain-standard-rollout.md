---
type: outcome
component: second-brain-architecture
status: shipped
created: 2026-07-06
---

# Outcome — Second-Brain Standard rolled out estate-wide (2026-07-06)

Follow-on from [[2026-07-06-second-brain-deterministic-retrieval]]: applied the same
four principles (truthful index → deterministic code → one-file retrieval → prove-it)
everywhere they currently pay off.

**What was done**
- `_system/brain.js skills` — new 2-place-rule lint for the skills catalogue
  (215 skills: dirs ↔ README.md ↔ router, quarantine buckets must NOT be catalogued,
  deprecated-alias section exempt, symlinked skills followed). Catalogue verified clean.
- ARMS applications-layer audit: trued up `~/.claude/skills/library/connections.md` —
  Exa and Vercel claude.ai connectors were live but undocumented (now catalogued);
  aip-readonly and claude-in-chrome stale DEAD rows corrected to repaired/HEALTHY;
  Linear row now distinguishes working desktop MCP from unauthed claude.ai lane.
- Estate survey (read-only subagent): NO repo had any index layer. Applied where safe:
  - Unite-Group: 102 index.md across docs/, apps/empire/docs/, apps/web/docs/ —
    PR [#670](https://github.com/CleanExpo/Unite-Group/pull/670). `check` clean,
    smoke find = 1 file / 4ms / 178 entries.
  - RestoreAssist: 28 index.md across docs/ (+2 orphaned session-handoff docs the
    index references, secret-scanned clean) —
    PR [#1831](https://github.com/CleanExpo/RestoreAssist/pull/1831). `check` clean,
    smoke find = 1 file / 4ms / 262 entries.
- Deliberate skips: CCW-CRM (Margot team in-flight on feat/margot-p0, hands-off),
  Pi-Dev-Ops (md trees are machine-generated harness logs — indexing = autogit churn),
  Synthex (others' uncommitted WIP, no-writes directive).

**Evidence paths**
- `_system/brain.js` (`skills` subcommand), rollout map in [[../Wiki/second-brain-standard]]
- PRs: CleanExpo/Unite-Group#670, CleanExpo/RestoreAssist#1831 (CI pending at write time)

**Still missing / next**
- Merge the two PRs once CI is green (auto-mode classifier gates direct main pushes —
  PR lane is the sanctioned path).
- CCW-CRM gets its layer post-handback; per-project `brain-bench.json` suites when the
  next Margot project brain is cut.
- ~~Candidate routine: weekly drift gates alongside margot-align~~ DONE same day:
  margot-align Step 0 now hard-gates on `brain.js check` + `brain.js skills`.
- Adoption kit shipped for the in-flight knowledge bots (CARSI / RestoreAssist /
  CCW-ERP / MARGOT, building on other machines): `_system/ADOPTION.md` +
  `_system/okf-index.py` in brain-1; standing lane in memory
  `knowledge-bots-adoption-lane`.

**Approvals required:** PR merges (CI-gated), nothing else.

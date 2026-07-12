---
type: outcome
component: second-brain-architecture
status: shipped
created: 2026-07-06
---

# Outcome — second-brain-adopt first live run (RestoreAssist Margot brain)

**Trigger:** founder reported the RestoreAssist Margot second brain "should have
stopped pulling the data" and asked for identification + a live run of the new
`second-brain-adopt` skill.

**Identification (pull state)**
- The Margot brain's ingest is `/api/cron/ingest-standards` (RA-6934, merged in
  RestoreAssist #1830). Route header states it is **operator-invoked, not scheduled**
  — deliberately absent from `vercel.json` crons (verified: 20 crons listed, no ingest
  entry). With RA-7000 PRs #1825–#1830 merged, pulls stop when operators stop driving
  them. **Stopped-as-designed, not a fault.**

**Skill run (all 6 steps exercised)**
- Preflight: canonical `~/RestoreAssist`, no autogit, clean tree, no hands-off gate.
- Scope guard fired correctly: the RAG tier is Postgres/pgvector (`IicrcChunk`,
  `lib/knowledge` Prisma graph) → "adapter needed", not forced. Markdown scope only.
- Found + fixed a kit bug the skill's own Step 4 exposed: `brain.js bench` ignored
  `--root` (per-project benchmarks couldn't run). Fixed in `_system/brain.js`.
- Completed the adoption #1831 had left partial: `docs/brain-bench.json` (5 real
  questions, 5/5 pass, one file per question, 2–3ms) + `CLAUDE.md` routing note →
  PR [#1832](https://github.com/CleanExpo/RestoreAssist/pull/1832). Estate bench
  regression stayed 5/5.

**Verdict:** the skill works as required — it identified the pull state, refused the
out-of-scope tier, caught a real tooling gap, and shipped the completion through the
PR lane without touching the default branch.

**Still missing / next**
- Human merge of #1832.
- RAG-tier adapter (index/check/bench equivalents over pgvector chunks) if the founder
  wants the DB tier under drift gates too — new work, not kit reuse.

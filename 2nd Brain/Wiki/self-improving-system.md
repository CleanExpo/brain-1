---
type: wiki
name: self-improving-system
description: The B.U.I.L.D. self-improving loop running over the 2nd Brain vault — what each stage is, the skills that power it, and the operating rhythm (DRIVE).
updated: 2026-06-29
---

# Self-Improving System (B.U.I.L.D.)

The loop that compounds the knowledge base and output every week. Modelled on
Austin Marchese's B.U.I.L.D. framework ([[Sources/How to Build A Self-Improving System with Claude Code]]),
adapted to our existing OKF substrate. Spec:
`Pi-Dev-Ops/docs/specs/2026-06-29-self-improving-system-build.md`.

## The five stages, mapped to what we run

| Stage | Meaning | Our implementation |
|---|---|---|
| **Base** | Knowledge base + skills | OKF vault (`Sources/` raw, `Wiki/` distilled, `index.md` per folder), ~60 skills. Already exceeds the source. |
| **Upload** | Bulk-ingest historical data | `source-ingest` (research) + `sync-claude-sessions` (mines the 808-session lake for content). |
| **Inflow** | Continuous pipelines | `data-ingestion` routine (Tue/Fri 09:00): miner → OKF refresh → wiki→Supabase. Plus existing `plaud-ingest`, `repo-ingester`. |
| **Loop** | Improvement engine | `improve-system` routine (Tue/Fri 18:00): scans vault + digests → graded 3-bucket review file in `Outcomes/reviews/`. |
| **Drive** | Run it, own it | This page. The human signs off; the system does the lifting. |

## The skills

- **`sync-claude-sessions`** — redacted content digests of session history → `process/sessions/`.
- **`improve-system`** — broken-link / orphan / duplicate / session-signal scan → review file with `- [ ]` checkboxes. **Auto-apply OFF (review-first).**
- **`/data-ingestion`** (`scripts/data_ingestion.sh`) — orchestrates the AM pipeline.
- Routines: `scripts/launchagents/` (install after the PR merges).

## DRIVE — the operating rhythm (this is the part that matters)

1. **Slow is smooth, smooth is fast.** One stage at a time. Don't wire everything before the first run earns trust.
2. **You're the leader; the system serves you.** Every Tue/Fri, open the latest `Outcomes/reviews/` file in Obsidian and tick boxes. If a proposal is noise, reject it — the system learns the bar. If a skill stops earning its keep, delete it.
3. **Compress the feedback loop.** Don't wait for the weekly run. The moment you finish a back-and-forth that fixed something, say *"based on this conversation, improve this skill"* — that is the highest-bandwidth training signal there is.
4. **Bias to action.** The exact folder names and run times don't matter. Using it does. Action produces information.

## Current state (2026-06-29)

- Miner shipped: 583 digests in `process/sessions/`.
- First review file landed: 246 proposals, led by missing pages referenced 10–22× (e.g. `[[feedback-audit-verification]]`) — these feedback concepts live in the memory system but were never written as Wiki pages.
- Next: enable a provably-safe auto-apply category once a few review cycles prove the bar; add an LLM pass over `process/sessions/` to extract concrete per-session learnings.

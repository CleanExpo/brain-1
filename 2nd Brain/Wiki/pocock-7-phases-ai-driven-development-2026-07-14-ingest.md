---
type: wiki
updated: 2026-07-14
creator: Matt Pocock
source_url: https://www.youtube.com/watch?v=Ah9p7v7nJWg
---

# Pocock: The 7 Phases of AI-Driven Development

## Why this matters

Pocock's claim: whatever methodology you use (Ralph loops, GSD, Spec Kit), serious AI-assisted engineering converges on the same seven phases from idea to shipped code. The pipeline front-loads human judgment (research, prototype, PRD) so the execution loop can run AFK with good results, and closes with a human-driven QA loop. It maps almost one-to-one onto the estate's existing skill stack, so it doubles as a sanity check on that stack.

## The 7 phases

1. **Idea** — the trigger: whole app, narrow feature, bug fix, or refactor. Any size; the process scales both ways. The endgame is turning the idea into tickets an agent completes.
2. **Research** — only when the idea involves hard-to-explore dependencies (e.g. Stripe or an uncommon external API). Cache findings as a `research.md` asset in the repo, because every agent run re-explores in a fresh context window. Research lives only for the lifetime of the sprint/idea — stale research rots and steers agents wrong.
3. **Prototype** — where you impose taste before things get abstract. Have the LLM throw multiple variants on a throwaway route, iterate human-in-the-loop across a couple of sessions, commit the winner so the implementing agent can see it. Not just UI: also software architecture or testing an external service. Essential because a PRD written without concrete feedback is too abstract.
4. **PRD** — a document describing the end state (user-visible behaviour, not implementation decisions). Key move: prompt the agent to grill you down every branch of the decision tree. Pocock has a purpose-built "write a PRD" skill for this.
5. **Kanban breakdown** — a second skill turns the PRD into separate issues with blocking relationships (an implementation plan). Blocking metadata is what enables parallelization: spin up one agent per unblocked ticket. He uses GitHub Issues for PRD + board but notes GitHub lacks native blocking relationships — Linear does it better.
6. **Execution loop** — run a coding agent over the board; for Pocock this is a Ralph loop. Sequential single-agent is usually enough; parallel is optional. With research + prototype + PRD + board in place, the loop runs AFK reliably.
7. **QA** — agent produces a QA plan; a human walks it and also reads the produced code (less necessary with a "gray box" architecture). QA findings become new tickets, so phases 5–7 loop repeatedly toward the finished product.

## Structural points

- Phases 5–7 (board → execute → QA) are the iteration cycle; phases 1–4 are setup done once per idea.
- Admitted gap: no explicit code-review phase — he'd fold it into execution or QA and expects the list to grow to 8–9 phases.
- Research is deliberately ephemeral; PRD and prototype are committed assets the agent references during execution.

## Estate skill mapping

- Phase 2 (research) → `source-ingest` / research.md caching per sprint.
- Phase 3 (prototype) → `mobbin-ui-patterns` + `design-pressure-test` (taste-imposition before abstraction).
- Phase 4 (PRD grilling) → `grill-me` — already adapted from Pocock's own /grill-me skill.
- Phase 5 (PRD → blocked tickets) → `spm` / `technical-plan` + Linear (which he explicitly recommends over GitHub Issues for blocking relationships).
- Phase 6 (AFK execution loop) → `agentic-loop` / `afk-agent` / continuous Linear pull.
- Phase 7 (QA plan + human gate) → `qa-lead`, with `opus-adversary` covering the code-review gap he admits to.

## Related

- [[research-mattpocock-code-patterns-2026-05-15]] — earlier deep-dive on Pocock's coding patterns.
- [[agentic-engineering-over-loop-engineering-2026-07-14-ingest]] — the counterpoint: engineering discipline over raw loops.
- [[prompt-loop-engineering-2026-06]] — Ralph-style loop mechanics used in phase 6.
- [[autonomous-sdlc]] — the estate's own end-to-end autonomous dev lifecycle this maps onto.

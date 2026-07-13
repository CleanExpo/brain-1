---
type: wiki
updated: 2026-07-14
creator: Matt Pocock
source_url: https://www.youtube.com/watch?v=A8mokin_YOs
---

# Pocock Skills v1.1 — Wayfinder Pipeline (/wayfinder, /research, /implement, /to-spec, /to-tickets)

## Why this matters

Pocock's skills repo (160K stars, 7M downloads on skills.sh) v1.1 turns what was a planning-only toolkit into a full software development lifecycle: grill → spec → tickets → implement → code-review, with Wayfinder as a new pre-spec skill for ideas too big for one agent session. The estate already adapted his /grill-me into its own `grill-me` skill, so the v1.1 grilling fixes and the pipeline shape are directly relevant to our spm/grill/handoff flow.

## Renames: /to-prd → /to-spec, /to-issues → /to-tickets

- What /to-prd produced was never a PRD (a PRD describes the product); it was a **spec** — a specification for a thing to build, technical, non-technical, or blended.
- "Issues" was biased toward GitHub/Linear vocabulary; **tickets** is the neutral term: a spec defines the destination, tickets are the journey to enact it.
- The installer won't follow renames — delete the old skills and re-run `npx skills add mattpocock/skills`, then audit the skills folder for stale entries.

## The canonical flow (SDLC chain)

1. **Grill** (instead of plan mode) — agent interviews you; grill-with-docs maintains a glossary + architectural decision records for the non-obvious stuff.
2. **/to-spec** — grilling output becomes a spec: the destination.
3. **/to-tickets** — spec splits into tickets so development spreads across multiple agent sessions.
4. **/implement** — one ticket per coding session. Skill body is deliberately tiny: implement work from spec/ticket; TDD where possible **at pre-agreed seams**; type-check regularly, single test files regularly, full suite once at end; then invoke code-review; commit to current branch. Exists mainly because people kept asking "what's the flow?" — it relies on the agent's priors and the harness.
5. **code-review** — closes the loop (see below).

## /wayfinder — pre-spec mapping for too-big ideas

- Use when a loose idea is **too big for one agent session** — it would blow out of the agent's smart zone or context window. Default to Wayfinder over grill-with-docs in these cases.
- Charts the way as a **shared map on the repo's issue tracker** (a GitHub issue), with each open decision as a **sub-issue with blocking relationships** (key decisions block downstream ones). Each sub-issue is scoped to one agent session.
- Ticket types: **research** (AFK agent goes off, investigates, comes back), **grilling** (needs a user decision session), **prototype** (build a cheap rough artifact to react to), **task** (config, provisioning, data-shaping — no decision, not AI-automatable).
- When all tickets close, findings roll up onto the map (original tickets kept as primary sources); the finished map feeds straight into /to-spec.
- Payoff: no session-management anxiety or smart-zone hand-off worry — close a session, open the next Wayfinder ticket; state lives in GitHub so it's collaborative. Pocock uses it for everything, including non-coding work (planning a course).

## Supporting skills: /research and /prototype

- **/research**: spins up a background agent so you keep working while it reads; investigate against **primary sources**, write findings to a simple markdown file, save it where the repo already keeps such notes (match existing convention).
- **/prototype**: raises discussion fidelity via a cheap concrete artifact — choice of **logic prototype or UI prototype**. Now modeled so Wayfinder can invoke it itself. Use when "how should it look/behave?" is a key question — essential for almost anything touching front-end code.

## Grilling fixes (v1.1, central grilling reference skill)

- Sharpened one-question-at-a-time by stating **why**: "asking multiple questions at once is bewildering."
- Added a **confirmation gate**: "Do not enact the plan until I confirm we've reached a shared understanding" — stops models sliding from grilling straight into implementation.
- Fixed self-grilling (agent answering its own questions from the codebase — seen especially on Fable) by distinguishing **facts** (agent finds by exploring the codebase) from **decisions** (must come from the user). A couple of sentences made it markedly more consistent.

## code-review — two axes + Fowler smells

- Two parallel sub-agents: **standards axis** (conformance to the repo's coding-standards.md — Pocock argues standards belong outside agents.md, and code review is where they earn their keep) and **spec axis** (does the code faithfully implement the originating issue/PR/spec, walked part by part).
- New: ~10 lines naming **Martin Fowler's Refactoring smells** — mysterious name, duplicated code, feature envy, data clumps, primitive obsession, repeated switches, divergent change, speculative generality, message chains, middle man. These are deep in model priors, so naming them in one sentence each leads the agent to spot and call them out ("found message chains, removing them"). Weeks of testing: outrageously useful, nearly free.

## TDD skill: now reference-only, red-green (no refactor)

- Old step-by-step choreography (confirm tests, walk through) broke the "hand an AFK agent the TDD skill and it just works" expectation.
- Now reference material only: **red before green, one slice at a time**. Refactoring is split out of the loop entirely — it belongs in code review, so implementation isn't overloaded.

## Adoption notes

- Safest upgrade: clear skills, `npx skills update`, re-pick; or point an agent at the repo's release notes and say "pull down the good new stuff."
- Estate mapping: our `grill-me` skill carries the same one-question/confirmation-gate discipline; Wayfinder's decision-map-as-blocking-sub-issues pattern parallels our spm/Linear ticket flow and is a candidate pattern to port.

## Related

- [[research-mattpocock-code-patterns-2026-05-15]]
- [[claude-skills-patterns-2026-06]]
- [[building-great-agent-skills]]
- [[plan-skill-rebuild-mythos-indydevdan-2026-07-14-ingest]]

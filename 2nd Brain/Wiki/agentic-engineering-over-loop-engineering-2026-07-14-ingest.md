---
type: wiki
updated: 2026-07-14
source: Sources/Completed/FORGET Loop Engineering. Agentic Engineering is about THIS
---

# Agentic Engineering over Loop Engineering — AI Developer Workflows in a Software Factory

## Why this matters

IndyDevDan (2026-07-13) argues "loop engineering" (Boris Cherny/Anthropic, Peter Steinberger/OpenAI framing) is a misleading rebrand of the SDLC: the loop is one control-flow construct, not the system. The real unit of leverage is the **AI developer workflow (ADW)** — prompt in, a specific combination of code + agents runs, result out — scaled up into a "software factory" that operates your app better than you, your code, or your agents alone. This directly frames where our estate effort should go: the agentic layer, not the app layer.

## The three actors of value creation

- **Engineers, agents, code** — placing each at the right point is the whole game.
- Code is the unsung hero: fastest, most reliable, runs identically every time, **zero token cost**, no hallucination. Reliability ranking: code > engineers > agents.
- If "loop engineering" were valid naming, you'd also need condition/function/exception engineering — it's just the SDLC with AI bolted on.
- Engineers show up at the **two constraints**: planning (prompting) at the start, review (validation) at the end. The system handles everything in between.

## Scaling ladder for an ADW

1. Engineer prompts an agent, reviews the result (the atomic unit).
2. Add deterministic code gates — linter, formatter, type checker, tests — with pass/fail conditions routing failures back into the build agent (this routing is the "loop").
3. Collapse validation into a dedicated **test agent**: "scale your compute to scale your impact; add compute to add confidence."
4. Add a plan phase: plan → build → test → review → merge → ship — the workflow engineers always ran, now with AI.
5. Parallelise: code spins up multiple **git worktrees**, each running the full pipeline. Worktrees are "a great place to start, not a great place to end."
6. Upgrade to **agent sandboxes** — every agent gets its own computer; full isolation; you jump in to review, then merge and ship. Prediction: agent sandboxes will be the majority of computers in the world.

## The Kanban queue and the software factory

- Tickets from support/product/engineering flow into scout → plan → build → test agents in their own sandboxes; code (not agents) moves tickets between states and CI/CD failures route back to the build agent.
- Advanced teams **skip the engineer translating tickets into prompts** — the factory kicks off the moment a ticket lands; a **factory router agent** reads the codebase and picks the right ADW at the best price/performance/speed.
- Match model tier to workflow: scout/plan agents get state-of-the-art models so nothing is missed; build agents can be workhorse models; chores get a single lightweight agent + lint + CI.
- Specialised ADWs per job type: chore, bug, feature, hotfix — routed, not improvised.

## Production-down pattern (hotfix ADW)

- Support ticket → Slack → engineer prompts a scout agent routing into a specialised **hotfix agent** (agent expert: prioritised for fix-ASAP, not elegance).
- Human-in-the-loop approve/reject on the proposed fix, then fan out N sandboxes (3/5/10 by compute budget) **racing** to the solution — first passing agent wins; engineer validates and ships.
- The test: does your org have a pre-designed ADW for "production is down"?

## Building great ADWs — three rules

1. **Keep it simple, and separate code from agents.** Don't bury `run lint` at the bottom of a skill (that's an agent calling code). Use an agent SDK: run the build agent, run the linter as code, and on failure pass results back into the build agent **with the same session ID**. Skill-only workflows are fine to start; productionising requires moving code out of skills — for performance, reliability, and speed, not just token cost.
2. **Do it by hand first.** Run the workflow end-to-end yourself (agent-assisted is fine), step into each node, then diagram it (e.g. mermaid.live) before templating it.
3. **Use agents AND code.** Agents+code beats either alone. Classic engineering patterns (isolatable, decoupled, single interface) matter more, because a working ADW gets multiplied hundreds or thousands of times. Each node/edge (plan→build, build→test) is testable — big monolithic skills have massive testing/validation problems.

## Core thesis

- Effort moves to the **agentic layer** (agents, prompts, skills, system prompts wrapping the app); the app layer is for your agents. The best teams do meta-work: **build the system that builds the system**.
- Template your expertise into ADWs → repeatable results tens/hundreds/thousands of times. Specialisation beats out-of-the-box agents; "agent experts" outperform generic agents.
- Anti-vibe-coding definition: "Vibe coding is not knowing how your system works. Agentic engineering is knowing your system works so well you don't have to look."
- Best teams eventually drop engineering review (ZTE direction) once the system has earned that trust.

## Related

- [[wayfinder-x-agentic-engineering-2026-07-14]] — how this doctrine pairs with Matt Pocock's /wayfinder planning layer (founder thesis 2026-07-14)
- [[prompt-loop-engineering-2026-06]] — the loop-engineering framing this video pushes back on
- [[agentic-engineering-harness-2026-05-21]] — harness-level mechanics for the same layer
- [[fable-5-loops-ship-75-prs-rasmic-2026-07-11-ingest]] — a loop-heavy shipping practice this reframes as one ADW slice
- [[autonomous-sdlc]] — our estate's version of the plan→build→test→ship factory

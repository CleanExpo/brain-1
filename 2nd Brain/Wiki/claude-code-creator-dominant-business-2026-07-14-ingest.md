---
type: wiki
updated: 2026-07-14
source: Sources/Completed/Claude Code Creator Revealed The Business That Will DOMINATE The AI Revolution...
---

# Boris Cherny's Five-Archetype Business Structure (Claude Code creator)

**Why this matters:** Boris Cherny (Claude Code creator) published a viral framework claiming the winning AI-era business is organised around five role archetypes plus a silicon agent layer, not traditional job titles. It maps directly onto how this estate already runs — one orchestrating Claude per project spinning up sub-agents against a goal — and validates the "loops" + Claude-everywhere direction.

## The five archetypes (roles, not job titles)

- **Prototyper** — churns out many ideas fast; most never ship. Idea volume is the job.
- **Builder** — turns a prototype into production-grade product; what took 3 months–3 years now takes 3 minutes–3 hours, so building is commoditised.
- **Sweeper** — cleans UI, simplifies code/systems, unships what isn't working, optimises performance. The refinement step that makes commoditised builds valuable.
- **Grower** — iterates on the shipped product toward PMF: watches cohort retention, plugs drop-off points (e.g. re-engagement at the week-3 lull).
- **Maintainer** — owns the mature system: secure, reliable, fast, efficient at scale; keeps it from breaking as adoption grows.
- Archetypes are workflows, not headcount: one human can span 2–3 (a solo founder spans all five). At Anthropic they cut across designer/engineer/PM/DS titles.

## Where to focus by product stage

- **Pre-PMF:** archetypes 1–3 (ideas, build, sweep).
- **Growing / found PMF:** 2–4 plus some 5.
- **Strong PMF (e.g. Claude Code itself):** 3–5 (sweep, grow, maintain).
- Boris's bet: future product roles look like these archetypes, not today's domain-specific titles.

## The silicon agent layer ("loops")

- Every archetype's grunt work is done by tens/hundreds/thousands of AI agents; humans set goals.
- Boris's actual setup: 10–15 Claude Code sessions, one per project/goal. Each managing Claude spawns its own sub-agents — "you are not prompting the Clauds, your Claude is prompting Clauds." Headline "10,000 agents" = ~20 goals fanned out, not 10,000 hand-prompted sessions.
- He calls these **loops**: provide an overarching goal or routine; the project's Claude decomposes and dispatches.

## The sixth archetype: the orchestrator

- Community-named missing role: knowing which archetype to deploy, when, and how to transition as the product matures.
- Boris's reply: don't hire a central human coordinator — it works less well as change accelerates. Instead set up team + incentives so people self-organise through the archetypes, and let Claude do some of the coordination.

## Claude Tag / Claude Everywhere

- **Claude Tag** = Claude Code as a proactive, multiplayer bot in Slack: one shared Claude per channel with its own identity and memory, instead of everyone running private instances and passing files.
- Anthropic runs an internal version; ~65% of their product team's new code is created by it. Boris's 10–15 sessions are effectively 10–15 Slack channels, each with a Claude managing the agents below it plus the relevant humans collaborating in-channel.
- The point is ambient integration ("phone in your pocket vs telephone booth"): Claude embedded in every comms surface and app, holding current context, coordinating agents and humans — the orchestrator role in software form.

## Concrete moves for this estate

- Audit each product against the stage map: RA/CARSI (post-PMF-ish) weight sweeper/grower/maintainer; new bets weight prototyper/builder/sweeper.
- Formalise per-project "loops": one managing Claude per goal with a standing routine, not per-task human prompting — matches [[fable-5-loops-ship-75-prs-rasmic-2026-07-11-ingest]] and [[cmux-multi-agent-orchestration-2026-07-06]].
- Treat channel-resident shared Claude (Slack/Telegram) as the orchestrator surface — the estate's Telegram + [[hermes-agent]] setup is the same pattern; see also [[agents-building-agents-graziano-2026-07-08-ingest]] for the agent-spawning layer.

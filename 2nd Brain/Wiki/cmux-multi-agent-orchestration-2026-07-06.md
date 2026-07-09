---
type: wiki
source: "SEE CMUX SOLVE Multi-Agent Orchestration (Claude Code and Pi Agent) — IndyDevDan (Dan), YouTube WAFUMBLOjHo, published 2026-07-06"
original_url: "https://www.youtube.com/watch?v=WAFUMBLOjHo"
integrated: 2026-07-08
tags:
  - agentic-engineering
  - orchestration
  - multi-agent
  - cmux
  - tmux
  - fable-free
updated: 2026-07-08
---

# CMUX — visible multi-agent orchestration (IndyDevDan, 2026-07-06)

The thesis in one line: **an agent you can't SEE is an agent you can't improve.** Spinning up
20 agents in a loop and looking away is token-maxing, not agentic engineering. The differentiator
between the two is **agentic access** — programmatic, natural-language control of every terminal
your agents run in. If a tool doesn't have agentic access, Dan gives it no time.

CMUX ([cmux.com](https://cmux.com/), Mac-only) and the OG tmux both provide it. CMUX adds modern
DX (per-workspace colour/icon identity, tabs, banners, in-app browsers, custom action buttons,
notification events) on top of the same primitive. Learn-along repo:
[disler/learning-cmux-with-agents](https://github.com/disler/learning-cmux-with-agents).

## The three orchestration problems it solves

Every multi-agent approach hits the same big three — **how you start, interact with, and improve**
a growing fleet:

1. **No programmatic access.** Without it *you* are the bottleneck, permanently in the loop, so
   your agents never move at agentic speed. Agentic access to every terminal removes it.
2. **No way to monitor → improve.** You can't re-emphasise good agent behaviour (via the core-4:
   context, model, prompt, tools) or correct bad behaviour if you can't watch it. Prompting inside
   a sub-agent black box is a great place to *start*, a terrible place to *finish*.
3. **Slow manual boot.** Standing up an agent team by hand kills agentic speed at the thousandth
   run — not the first. Reusable session files + a one-tap launch fix it.

## The pattern: three-tier orchestration

**Orchestrator → team leads → specialist workers.** It replicates a traditional hierarchy
*without* the top-down cost, because the communication channel is **flat: any agent can prompt any
agent** — while orchestrator/lead/worker still keep their lanes. The extra tier (vs flat sub-agent
delegation) seems like overhead but buys a lot of organisational clarity at scale.

Mental model / unit hierarchy (CMUX treats the **workspace** as the primary navigation unit):
`window → workspace → pane → surface (tab)`. Dan puts one agent *team* per workspace, lead on the
left, workers on the right — so he can watch at the level he needs without losing depth into the
low-level workers.

## Agentic access = four moves

Agents drive CMUX with a scriptable service API of exactly four verbs:

- **send** — send keys/prompt text into a named surface
- **read** — read the screen back after the action completes
- **open** — open a workspace / pane / surface
- **close** — tear it down

Loop: send → read → (open/close) → repeat. You can also **push/pull CMUX lifecycle events** to
build an orchestration agent around the fleet's lifecycle (e.g. notify-on-completion).

## Two headline workflows

- **8-agent hot-fix race ("race and notify").** Production is down, you're losing money by the
  second. Boot 8 agents across teams — Claude Code (Opus/Sonnet), Codex, Pi running GLM-5.2 and
  minimax-m3 — and race them at the same needle-in-a-haystack / capture-the-flag task. **First agent
  to the goalpost wins, then notifies the orchestrator.** Different context/model/prompt/tool stacks
  each bring a distinct advantage, so heterogeneous compute beats one agent + sub-agents almost every
  time (if you'll pay for the compute). *Caveat from the live demo:* the notification event fired but
  the orchestrator didn't always register it — event wiring is the immature edge to get right.
- **8 agents, 4 teams, 4 browsers.** Two agents per workspace, agent-left / in-app-browser-right,
  massive coordinated scale with full visibility and per-workspace visual identity to get back "in
  the loop" only when you need to.

## Instant sessions (quick agentic launch)

A `just` file gives a one-tap command (`jfast cc <feature>`) that instantly boots a *fresh, unique*
three-tier team: orchestrator + one lead per workspace (Dan runs GLM-5.2 leads), each lead owning
worker agents (plan / build-backend / build-frontend / test). Solves problem 3 — booting the
thousandth team by hand is the tax that kills agentic speed.

## Verdict

Dan adopts CMUX and runs it beside tmux (dropping warp). The whole value is the **scriptable API /
agentic access** — theming and in-app browsers are extras. Biggest risk: it's a new, fast-moving,
Mac-only tool (immaturity, esp. event registration); on Linux/Windows/WSL use tmux. Agentic access
is one of the **five pillars of agentic engineering** (it's pillar #5) — the meta-level control that
lets you "rise with the ceiling of agentic engineering, not sink to the floor of vibe coding."

## Why this matters to the estate — the "Fable Free" hook

The race-and-notify pattern is **model-agnostic by construction**: the orchestrator fans a task out
across whatever coding agents/models are available and takes the first correct answer. That is
exactly the substrate the estate needs so it **stops depending on any single model — including
Fable 5** — which can go unavailable inside Max plans or refuse via its safety classifiers (see
[[claude-fable-5-launch-2026-06-10]] refusal/fallback wiring). Design worked in
[[fable-free-orchestration-2026-07-08]].

## Related

- [[oh-my-codex-orchestration-2026-06]] — multi-agent orchestration layer (Codex-side)
- [[model-stack-glm-minimax-2026-06]] — GLM-5.2 vs MiniMax-M3 vs Opus, the heterogeneous-fleet models
- [[research-nexus-orchestrator-upgrade-2026-07-05]] · [[nexus-agentic-operations-readiness-2026-06-28]] — the estate's own orchestrator surface
- [[agentic-engineering-harness-2026-05-21]] — harness patterns
- [[claude-fable-5-launch-2026-06-10]] — Fable 5 refusal/fallback the Fable-Free layer routes around

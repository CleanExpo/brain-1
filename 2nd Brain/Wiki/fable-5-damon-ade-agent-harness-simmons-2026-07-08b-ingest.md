---
type: wiki
source: "Claude Fable 5 Just Built the Ultimate Agent Harness — Pat Simmons / AI for Mortals (YouTube: https://www.youtube.com/watch?v=HhWwllcbc2g, pub 2026-07-07)"
integrated: 2026-07-08
tags: [fable-5, agent-harness, ade, damon, openrouter, hermes, electron, multi-agent-ui]
updated: 2026-07-08
---

# Fable 5 — "Damon" ADE (Agentic Development Environment) Build

**Tier 3** — creator build-along. Pat Simmons had Fable 5 build a full **Mac Electron app** ("Damon")
that runs any agent / any model in one organized UI on your existing subscriptions. Distinct from
[[agentic-engineering-harness-2026-05-21]] (which is a *doctrine/operating standard*, not an app) —
this is the concrete ADE artifact + the Fable build process that produced it.

## The problem it solves

Two pains with today's agents: (1) **lock-in** — pick a platform, you're stuck in its model; (2)
**chaos** — chat windows scattered across Telegram/Slack, repos across Claude Code/Codex, no system.
Goal: **one app to run all of them**, any agent, any model, no ToS gray areas — on subscriptions you
already pay for (explicitly *not* Hermes or OpenClaw as the runner).

## The architecture (mirrors existing ADEs)

Studied open-source ADEs — **Superset** (Conductor.build looked good but isn't open source) — and
duct-taped a custom version:

- **Rails/left column = categories** (e.g. "YouTube") → **agents** under each (script-writer, motion-
  graphics, analytics-monitor).
- **Terminal tabs across the top** (Chrome-tab style) — each tab is a live terminal session; multiple
  scripts/tasks per agent at once.
- **Each workspace is its own repo** — can clone an existing GitHub repo in, or spin a new empty
  local repo (opens `claude --dangerously-skip-permissions` in a `/worktree`, one-time trust prompt).
- **Onboarding = the whole UX**: on first open, create categories → agents → attach profile photos.

## Any model via OpenRouter

Native runtime = **Claude** (your Claude subscription, loaded through the Claude Code harness). To
reach other models, the "new tab" model-picker (Claude / OpenAI-Codex / Kimi K2.7 / MiniMax M3 /
GLM 5.2) uses an **OpenRouter API key**: it points the **Anthropic base URL** at the OpenRouter
endpoint and calls e.g. `moonshotai/kimi-k2.7` — so open-source models run *inside the Claude Code
harness*. (Hit a transient "401 missing authentication header" mid-build; Fable self-diagnosed.)

## Memory by forking Hermes

Closing a tab lost agent state → needed persistent memory. Fable was told to **read the Hermes
GitHub repo, learn its self-improving memory structure, and fork it over**: `agent.md` (who the
agent is / its role), `memory.md` (updated automatically after each session), plus a `CLAUDE.md`.
"Hermes has probably the best agent memory configured" — reuse the open-source structure rather than
reinvent. Ships as a signed `.dmg`; public repo: `github.com/per-simmons/damon-ade`. Orchestration
skill (built from Anthropic's "Prompting Fable 5" doc): `github.com/per-simmons/fable-orchestration`.

## On Fable as the builder

"Fable is not fast, but it is incredibly thorough" — spawned many sub-agents, **~1.5h for the full
Mac app**, **3 iterations, zero off-camera revisions**. "You give it feedback and it just does it."
Named the app itself (Damon ← *daemon* ← Greek *daimon*, a background guardian spirit).

## Why it matters to the estate

Two signals. (1) **Hermes is externally recognised as best-in-class agent memory** — the estate
already runs it; this validates the choice and shows the fork-the-structure pattern. (2) The **ADE
UI (categories → agents → terminal tabs, any-model-via-OpenRouter)** is a reference design for a
Mission-Control-style front-end over the estate's own multi-agent fleet — adjacent to
[[nexus-agentic-operations-readiness-2026-06-28]] and the model-routing thinking in
[[opus-fable-mode-skill-model-routing-herk-2026-07-08b-ingest]]. Caveat: consumer build-along, not a
production security review — the OpenRouter-through-Anthropic-base-URL trick and skip-permissions
worktrees need our own gating before adoption.

## Related

- [[agentic-engineering-harness-2026-05-21]]
- [[nexus-agentic-operations-readiness-2026-06-28]]
- [[opus-fable-mode-skill-model-routing-herk-2026-07-08b-ingest]]
- [[reference_hermes_update_runbook]]
- [[model-stack-glm-minimax-2026-06]]

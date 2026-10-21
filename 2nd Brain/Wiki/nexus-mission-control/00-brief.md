---
type: wiki
name: Nexus Mission Control — idea-to-live brief and goal
description: Founder vision for Mission Control: one idea box to live website, free machine and free model selection, the 11 parts, duplicates, four breaks, ten research councils, pathway and finish line
updated: 2026-10-22
---

# Nexus Mission Control — Idea-to-Live + Second Brain: the brief

Header (append-only): v1 2026-10-22 05:45 AEST · /spm full lane · understanding phase only, no build.
Machine clock reads 22/10/2026; founder said 27/10/2026 — dated by the clock.

## 1. What Phill said, in one paragraph

Mission Control is the single cockpit for the whole Nexus / Unite Group estate. Phill types one idea into
one box. The system finds a free machine (MacBook, Mac Mini or Windows PC — any of them) and a free model
(any vendor, within the cost rules), breaks the idea into parts, researches each part, builds it, tests it,
gets it independently reviewed, merges the PR and ships it to the live website — then proves it is live.
Every machine, model, run and dollar is tracked in one place. Underneath sits a second brain: a clean,
single-location library (market, competitors, every major LLM vendor's current developer docs) that agents
pull from **one section at a time** and drop afterwards, so context and token spend stay small.

## 2. The brief pulled apart (11 parts)

| # | Part | What it really asks for | Today (recon 22/10) |
|---|---|---|---|
| 1 | One idea box | single intake that starts real work | 4 intakes exist (PDO idea_pipeline, Telegram /idea, /control/goal, UG command-centre) — none goes all the way |
| 2 | Decompose + research each part | recursive: split → research section → bring back | PDO plan_lane + spec_pipeline; UG decompose.ts — two decomposers |
| 3 | Find a free machine | capacity-aware scheduling over 3 machines | mesh runner live on Mini; dispatch OFF; MacBook/PC runners last seen 12–13/10 |
| 4 | Find a free model | one selector over all vendors + live quota | Claude-only runner; 3 routing sources disagree 7/10 places; quota is manual env vars |
| 5 | Build | isolated worktree build | running (mesh runner, shipyard) |
| 6 | Test | CI + local mirror | running |
| 7 | Independent review | different model reviews | running (pr-release-gate, Codex lane) |
| 8 | Merge PR | auto-merge | deliberately founder-gated (except CARSI conveyor) |
| 9 | Live + proven | deploy, then prove the feature is live | partial — no record of which commit went live; "complete" fires on merge, not live proof |
| 10 | Track everything | machines, models, accounts, spend in one view | /control dashboard exists; spend is visibility-only; parts show synthetic data as real |
| 11 | Second brain | one library, pull-one-section-then-drop | exists: brain-1 vault + brain.js + nexus-recall — but two wiki trees, docs fetched in 3 places, Mini copy a month stale |

"dev" (D-E-V): most likely **Jev** (TypeSafe System One — the instant/small/Claude request sorter behind
Mission Control's box; founder-approved and paid 28/09). Default: Jev. Confirm with Phill.

## 3. The real problem (not the one it looks like)

Most of the pipeline is already built — **twice or three times**. Two Mission Controls (PDO `/control`,
UG `command-centre`), four intakes, two decomposers, two task queues, three model routers, three review
runners, two kill switches, three docs fetchers. The bloat Phill wants removed is mostly *our own
duplication*. The goal is therefore consolidation onto one pathway, plus closing four real breaks:
(a) idea box → executing build, (b) machine + model chosen together from live capacity, (c) live proof
before "done", (d) one honest cost/telemetry view. Research must serve those, not add a fifth version.

## 4. Hard boundaries that stay (founder law, not up for the Board)

- Spend: subscriptions or free only; $20/week law; every spend waits for Phill; fails loud, never falls back to paid.
- Ollama/Gemma and Higgsfield banned; OpenRouter `:free` only.
- Merge / production deploy / secrets / deletes: founder action-time approval (one tap), except existing scoped grants.
- Mini work on the external SSD only; MacBook drive kept clear.

## 5. Research programme (the "10 dimensions") — Board councils

Orchestrators: **"Musk" lens** (first principles: delete parts, then simplify, then speed up, then automate)
and **"Trump" lens** (deal-maker: who wins, what's the leverage, what's the one headline outcome). Sourced
reasoning emulations, not the real people. Each council returns sourced pages into the vault, never chat dumps.

| Dim | Council | Question it must answer |
|---|---|---|
| D1 | Market | Who already sells idea-to-live? (Devin, Factory, Replit Agent, Lovable, Bolt, v0, Cursor background agents, Codex cloud, Jules, Copilot coding agent, OpenHands, Sweep…) What do they do that we don't, and where do they fail? |
| D2 | Orchestration | Multi-machine / multi-agent schedulers (Temporal, Inngest, Vercel Workflow, Ray, Dagger, GitHub runners, Claude Agent SDK, OpenAI Agents SDK). Build vs adopt for our mesh. |
| D3 | Model fabric | Current dev docs: Anthropic, OpenAI, Google Gemini, DeepSeek, xAI, Mistral, Qwen. Models, limits, caching, batch, pricing, subscription vs API terms. |
| D4 | Token economy | Prompt caching, context compaction, retrieval-not-stuffing, small-model triage (Jev), batch APIs — measured savings, not claims. |
| D5 | Knowledge / second brain | Best practice for agent memory and docs retrieval (llms.txt, MCP docs servers, Context7-style, RAG vs index-scoring). Fix our two-tree split. |
| D6 | Quality gates | Autonomous testing, independent review, live-proof patterns (preview deploys, smoke-by-SHA, canary). |
| D7 | Safety and governance | Autonomy levels, kill switches, approval UX that's one tap not a wall. |
| D8 | Telemetry and cost | Per-machine/model/account tracking, quota APIs, observability. |
| D9 | Founder UX | What a one-box cockpit should look like (Mobbin references). |
| D10 | Contrarian | What would make this fail; what to delete instead of build. |

## 6. Pathway

1. **Understand** (this doc) → Phill confirms 3 decisions.
2. **Clean the brain first**: one canonical wiki tree, one docs fetcher, Mini synced. (Small, safe.)
3. **Research**: councils D1–D10 run in parallel on free/subscription lanes, write sourced pages into the
   vault `Wiki/` under one `nexus-mission-control/` area, each indexed so brain.js can serve one section.
4. **Deliver skill**: extend `nexus-recall` (not a new skill) so any agent pulls one section by question and
   cites it; no full-page loads.
5. **Board synthesis** → one consolidation spec: which of each duplicate survives, the 4 breaks, in order.
6. **Build by slices** through /spm + Done contracts; each slice proven live before the next.

## 7. The goal (finish line)

Phill types one idea into Mission Control. Without him touching a terminal, the system picks a free
machine and a free model from live capacity, researches using the vault one section at a time, builds,
tests, gets an independent review, asks Phill for **one tap** to merge, ships, and shows him proof the
change is live on the website — with every machine, model and dollar for that run visible on one screen,
and zero paid fallback. First proof: one small real change on one Unite Group site, idea → live.

Research-phase finish line (next step): vault holds sourced, indexed pages for D1–D10; every vendor-docs page
dated and linked to the official source; `brain.js find` answers 20 test questions from one section each;
one consolidation recommendation per duplicate.

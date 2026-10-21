---
type: sketch
component: durable-agent-harness
status: draft
rabbit_holes: [subscription-automation-terms, cross-machine-credential-refresh, claude-auth-on-mini-over-ssh, bare-mode-default, codex-app-server-experimental, railway-workspace-volume]
no_gos: [anthropic-or-openai-api-keys, hosted-cloudroom-as-production-substrate, auto-replay-of-side-effecting-turns, new-parallel-dashboard, merge-or-production-autonomy-changes]
linear_epic: P-UNI-50 (slices UNI-2963..UNI-2968; lane registry UNI-2969; Cloudroom UNI-2970)
created: 2026-10-14
---

# Durable Agent Harness — fat-marker sketch

Sources: [[Wiki/cloudroom-ondrej-2026-10-14-ingest]], session research 2026-10-14 (three read-only
agent reports; evidence class L until re-probed). Next step: `/grill-me` on this sketch. No code yet.

## In plain English

Today, when an agent crashes, times out or the Mini restarts, its half-finished work is usually thrown
away or left locked, and nobody notices. A **durable agent** keeps a written diary of every step
*before* it takes it. If anything dies, it picks up from the last finished step instead of starting over,
saves its work to GitHub as it goes, stops and waits (for hours if needed) when it needs your approval,
and when it runs out of quota on one subscription it waits or moves to another paid model rather than
failing. Everything it does can be read back later in two forms: the full machine record for agents,
and a short plain-English story for you ("explain run X like I'm the owner").

**Its first job is to finish the Unite-Group Nexus (Pi-Dev-Ops + Mission Control) and make it
operational** — starting by fixing the exact places where our own runners lose work today.

## Problem (what breaks today)

Recon of the live runtime (`/Volumes/Storage Unit/Application-Data/nexus-mesh/pdo-runtime`, not the
stale `~/Pi-Dev-Ops` checkout):

1. Nothing resumes mid-task. Every run is a fresh `claude -p` / `codex exec`; `--resume` is unused.
2. Mesh claim stuck in `working` forever after a hard kill — reaper only frees claims when the machine
   heartbeat is stale, and the heartbeat daemon keeps running.
3. Any mesh run that does not finish `done` loses uncommitted work (`worktree remove --force`); autogit,
   which the mesh design assumed, is not installed on the Mini.
4. Pi-CEO build resume is phase-level and partly broken (workspace path gone on a fresh container,
   session log never persisted, 2 s SIGTERM drain).
5. Mission Control continuous-runner is wedged (cycle 9 "running" since 9 Sep, stale lock dir, no
   launchd supervisor); ledger contradictions (receipted missions still `open`).
6. Hermes cron is "not a retry queue": missed runs collapsed, abandoned runs marked `unknown`,
   263 failures were out-of-credits.

## What "durable" means here (the contract every run must meet)

- Journal before act: every step is written and synced before the agent is started.
- One model turn = one step, with an idempotency key; a retry returns the recorded receipt.
- Harness-native resume holds the conversation (Claude `--resume`, Codex `exec resume`); we never
  rebuild context by hand.
- Git checkpoint every step, pushed to a per-run WIP branch — work survives any exit.
- Unknown is not replayed: a step that started with no recorded result triggers a "check the repo
  and continue" reconciliation turn, or escalation. Side-effecting turns are at-most-once.
- Approvals park, never block: the permission hook denies with "queued as approval N", the run sleeps
  durably, resumes with "approval N granted".
- Quota parks or reroutes: usage-limit signals park the run until reset or hand it to the next paid lane.
- Every step carries a machine record AND a one-line plain-English summary.

## Shape (boxes, not code)

```
 Linear / triggers ──▶ LEDGER (runs · steps · receipts · approvals · leases)
                          │            ▲
                          ▼            │ heartbeat per run, reconcile on startup
                     STEP ENGINE ──────┘
                          │  one turn per step, git checkpoint, park/resume
                          ▼
             HARNESS ADAPTERS (claude · codex · cursor · gemini · hermes/minimax · opencode/pi)
                          │
                          ▼
             WHERE IT RUNS: Mini worktrees on SSD │ (trial) Cloudroom Core backend
                          │
                          ▼
   EXPLAIN LAYER ──▶ Mission Control panel (agent detail ⇄ "plain English" toggle)
```

- **Ledger:** start from Mission Control's `mission_ledger.py` schema (fenced leases, once-only actions,
  single receipt, approvals bound to target/sha/env) — the best schema in the estate. Add step rows.
  Store: Supabase Postgres (already the mesh's shared store), so every machine sees the same truth.
- **Step engine — recommendation: DBOS (MIT, Python library, checkpoints steps in Postgres) on the
  existing Supabase.** Our six loss points are all hand-rolled durability bugs; a proven library removes
  that class. The adapters, approvals-park and quota-park are ours either way. Fallback if the spike
  fails: extend `agents/spm/lib/state.py` (append-only events + atomic state + live-owner check, the
  only `--resume RUN_ID` in the estate).
- **Harness adapters:** one small contract per CLI — start, resume, fork, stop, read events, detect
  `rate_limit` / `usage_limited` / `authentication_failed`. Subscription CLIs only for Claude and OpenAI.
- **Where it runs:** Mini, worktrees on the 2 TB SSD. Cloudroom Core (durable journal + native
  subscription harnesses, but 4 weeks old, Linux-only, one maintainer) is a *trial backend behind the
  adapter*, not the foundation.
- **Explain layer:** "explain run X" at three depths — owner (3 sentences), operator (step list),
  agent (raw events). Lives inside Mission Control; no new dashboard.
- **All paid models in the harness:** a lane registry (provider · plan · models · CLI · machine ·
  quota signal · reset time) drives routing. Inventory 2026-10-14 (Mini, read-only, class L):

  | Lane | Billing | Harness path today | Gap to close |
  |---|---|---|---|
  | Claude Max #1 (contact@unite-group.in) | subscription, **metered extra usage ON** | Claude Code — live | decide whether extra usage stays on |
  | Claude Max #2 (phill.mcgurk@gmail) | subscription | token present, not wired | prove liveness, add as second Claude lane |
  | Claude Max #3 (support@synthex.social) | subscription | none | founder `claude auth login` |
  | ChatGPT Pro (phill.mcgurk@gmail) | subscription | Codex CLI + Hermes — live | id_token says active-until 2026-09-15; confirm plan |
  | Cursor Pro+ (support@carsi.com.au) | subscription | cursor-agent — live; only Grok path, keyless Gemini Flash | full-size quota probe |
  | MiniMax | OAuth + API key | Hermes main model — live | confirm billing type |
  | OpenRouter | API key (allowed) | Hermes fallback; ~$0 balance | top up |
  | Gemini, Grok | — | reached only inside Cursor Pro+ | none — no separate key (founder 2026-10-14) |

  **Key policy (founder 2026-10-14):** subscriptions only, except the two API-key connections already
  held — MiniMax and OpenRouter, both reached through Hermes. Gemini/DeepSeek key lanes are dropped.
  **Cockpit:** Cloudroom providers = Claude Code (up to 10 Max accounts), Codex (Pro), Cursor (Pro+),
  Hermes via ACP (MiniMax + OpenRouter).

  RABBIT HOLE: Pi-Dev-Ops `swarm/model_router.py` routes only via a dead `ANTHROPIC_API_KEY`,
  OpenRouter and Ollama — it cannot reach any subscription lane. Slice 6 replaces it with the registry.

## First job — Nexus completed and operational (slices, thinnest first)

- **Slice 1 — stop losing work on the mesh runner.** Per-run heartbeat on the claim; startup reconcile
  of the runner's own `working` claims; push a WIP branch on *every* exit, not only `done`. Proof: a
  `kill -9` mid-run leaves a pushed branch and a released or resumed claim.
- **Slice 2 — resume instead of restart.** Capture Claude/Codex session IDs per step; resume on retry.
  Proof: kill mid-turn, restart, run continues from the last finished step.
- **Slice 3 — unwedge Mission Control.** launchd supervisor for the continuous-runner, stale-lock
  recovery, ledger reconcile (receipted ⇒ done, orphan leases reaped). Proof: runner survives reboot.
- **Slice 4 — approvals park.** Wire the existing (unused) approvals table to the permission hook.
- **Slice 5 — explain layer** in the Mission Control panel.
- **Slice 6 — all-paid-model lane registry** and quota park/reroute.
- Then point the harness at the Nexus backlog itself, one Linear ticket per run.

## NO-GOS:

- No Anthropic or OpenAI API keys — Claude and OpenAI only through Max / Pro subscriptions via CLI.
- Hosted Cloudroom with Full Mac access is not a production substrate.
- No automatic replay of a turn that may have pushed, opened a PR, sent a message or touched prod.
- No new parallel dashboard — Mission Control panel only (harness-wrapper contract).
- No change to merge, deploy or production authority; human merge stays.

## RABBIT HOLES

- RABBIT HOLE: Anthropic terms bar third-party products offering claude.ai login/limits, and OpenAI
  recommends API keys for automation — fine for internal runs, a boundary if this is ever sold. Confirm.
- RABBIT HOLE: credential refresh when a login is used on two machines (one side may need re-login);
  Claude cannot authenticate over SSH on the Mini today.
- RABBIT HOLE: `claude -p --bare` ignores subscription login and is slated to become the default —
  pin and test behaviour or runs silently break the no-API-key rule.
- RABBIT HOLE: Codex app-server (needed for Codex approvals) is labelled experimental.
- RABBIT HOLE: Pi-CEO on Railway has no declared volume — fresh containers lose the workspace.
- RABBIT HOLE: DBOS on Supabase pooled connections — spike before committing.

## Open questions for the grill

- Ledger on Supabase vs local SQLite with sync?
- Which machine is the primary runner — Mini only, or Mini + MacBook?
- Cloudroom trial scope: interactive cockpit only, or also a Core backend in a VM on the SSD?

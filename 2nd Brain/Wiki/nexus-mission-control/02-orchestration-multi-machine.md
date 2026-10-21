---
type: wiki
name: Orchestration — multi-machine agent scheduling, build vs adopt (D2)
description: Build vs adopt for scheduling Claude Code/Codex work across MacBook, Mac Mini and Windows PC — keep our Pi-Dev-Ops mesh (free-slot and free-model selection, durable run journal), borrow Temporal/Inngest/Vercel Workflow/Hatchet patterns, adopt nothing as the core.
updated: 2026-10-22
council: D2
---

# Orchestration: build vs adopt (D2)

Scope: schedule agent work (`claude -p` on Max, Codex CLI on an OpenAI subscription) across three personal machines, with a free-slot and free-model selector, at about $0 incremental cost. Evidence is from official docs fetched 2026-10-22. Anything a page did not state is marked [UNVERIFIED].

## Bottom line

- **Keep the mesh. Do not adopt a workflow engine as the core.** The mesh already has the hard, agent-specific parts: host claims, heartbeat, reaper, requeue, node health, quota and a run journal (file names observed on the Mini: `mesh/quota.py`, `node_health.py`, `run_journal.py`, `claim_lifecycle.py`, `app/server/mesh_reaper.py`, `mesh_requeue.py`).
- **No candidate gives capacity-aware routing for subscription-metered agents.** Engines route by queue, worker or resource labels. None knows "Max account B has 12% left" or "Codex is capped until the 25th". That selector is our code whichever engine sits underneath.
- **Durable-execution engines solve a problem we only half have.** They make code replay after a crash. Our unit of work is a whole `claude -p` process in a worktree; a crash restarts the process, not a function. Replay buys little.
- **Cheapest honest upgrade: borrow patterns, not products.** Idempotent step records, lease-and-heartbeat claims, per-key concurrency and a status API. These cost days, not a new service to run.
- **Hard constraint to confirm:** Anthropic says it does not allow third-party developers to offer claude.ai login or rate limits in products built on the Agent SDK unless previously approved ([Agent SDK overview](https://code.claude.com/docs/en/agent-sdk/overview)). Our own machines driving our own CLI is the likely safe reading, but a hosted multi-user product would not be. Keep to `claude -p` on the founder's own machines.

## Options compared

Legend: durability = resume after crash; Mac/Win = self-host workers on macOS and Windows; routing = capacity-aware placement; cost = incremental at our scale.

| Option | Durability / resume | Self-host Mac + Windows | Capacity-aware routing | Cost at our scale | Ops burden | Lock-in |
|---|---|---|---|---|---|---|
| **Our mesh (Supabase + runners)** | Run journal, claims, reaper (own code) | Runner on Mini today; MacBook/PC runners last seen 12-13/10 per recon | Least-loaded round-robin, dispatch OFF; quota is manual env vars | $0 (existing database) | Ours to maintain | None |
| **Temporal** | Strongest (event-history replay) | Server self-host is MIT-licensed ([repo](https://github.com/temporalio/temporal)); Docker/K8s/manual, with schema upgrades, TLS and metrics to run ([self-host guide](https://docs.temporal.io/self-hosted-guide)). Worker OS support [UNVERIFIED] | Task queues, not quota-aware | Self-host $0 plus ops; Cloud is $50 per million Actions after $150 credit for 90 days ([pricing](https://temporal.io/pricing)) | High (cluster, persistence, upgrades) | Medium (SDK model) |
| **Inngest** | Durable steps | Single binary, SQLite plus in-memory Redis by default; SQLite does not scale past one node; no support guarantee for self-host ([self-hosting](https://www.inngest.com/docs/self-hosting)). Server is SSPL; SDKs Apache-2.0 ([repo](https://github.com/inngest/inngest)) | Concurrency/priority keys [UNVERIFIED, not fetched] | $0 self-host | Low to medium; no auto-retention of old runs | SSPL server |
| **Vercel Workflow (WDK)** | Durable steps ("Worlds" backend) | Postgres World runs on Docker/VM/PaaS but is a "reference implementation", not optimised for scale or security, routes unauthenticated ([Postgres World](https://workflow-sdk.dev/worlds/postgres)) | None | $0 self-host | Medium (we harden it) | Low-medium; Vercel World is managed |
| **Trigger.dev** | Durable tasks | Containers: webapp + Redis + Postgres plus supervisor/runners; no autoscaling or checkpoints self-hosted; operator takes all risk ([self-host](https://trigger.dev/docs/self-hosting/overview)). Apache-2.0 ([repo](https://github.com/triggerdotdev/trigger.dev)) | Concurrency limits configurable | $0 self-host | Medium-high (many containers) | Low |
| **Hatchet** | Durable workflows | Postgres as durability layer, optional RabbitMQ; workers connect to your control plane ([self-host](https://docs.hatchet.run/self-hosting)). MIT ([repo](https://github.com/hatchet-dev/hatchet)) | Worker slots / rate limits [UNVERIFIED, page silent] | $0 self-host | Medium (fewest moving parts of the engines) | Low |
| **Restate** | Durable execution, durable agents ([docs](https://docs.restate.dev/)) | Pre-built binaries for macOS and Linux; Windows not stated ([repo](https://github.com/restatedev/restate)) | None stated | $0 self-host; licence [UNVERIFIED] | Medium | Medium |
| **Ray** | Task retries, not workflow history [UNVERIFIED] | Windows/macOS multi-node [UNVERIFIED] | Resource-based hard constraints ([scheduling](https://docs.ray.io/en/latest/ray-core/scheduling/index.html)): CPU/GPU, not subscription quota | $0 | High, built for data/ML clusters | Low |
| **Dagger** | Cached DAG, not a scheduler | Pipelines run locally or scale out via Dagger cloud ([docs](https://docs.dagger.io/)); cross-machine placement not described | None | Cloud paid [UNVERIFIED] | Low | Medium |
| **GitHub self-hosted runners** | Job re-queue if not picked up in 60s; queued jobs fail after 24h | Windows 10/11, macOS 11+, Linux; ARM64 in preview ([reference](https://docs.github.com/en/actions/reference/runners/self-hosted-runners)) | Label match only (`runs-on`) | No licence fee; you pay for machines ([about](https://docs.github.com/en/actions/hosting-your-own-runners/managing-self-hosted-runners/about-self-hosted-runners)) | Low | GitHub-bound |
| **Buildkite agents** | Pipeline retries | Agents self-hosted; free plan 10 concurrent jobs, 5 users ([pricing](https://buildkite.com/pricing)) | Queue tags | $0 within free tier | Low | Medium |
| **Nomad** | Reschedules failed allocations [UNVERIFIED] | "Supported on macOS, Windows, and Linux" ([docs](https://developer.hashicorp.com/nomad/docs/what-is-nomad)); client vs server split not stated | Bin-packs by CPU/memory, not quota | $0 | Medium-high for 3 hosts | Low |
| **Claude Agent SDK** | Session resume/fork, not cross-machine scheduling | Library; runs the Claude Code binary in your process | None | Per its terms, API-key auth is the documented path; claude.ai login not for third parties ([overview](https://code.claude.com/docs/en/agent-sdk/overview)) | Low | Anthropic-only |
| **OpenAI Agents SDK** | Sessions (SQLite, Redis, Dapr backends); no durable engine named | Library | None | Model-metered; non-OpenAI via LiteLLM adapters ([docs](https://openai.github.io/openai-agents-python/)) | Low | Low |
| **LangGraph Platform** | Checkpointed graphs | Self-hosted and BYOC are on the Enterprise plan ([options](https://docs.langchain.com/langgraph-platform/deployment-options)) | None | Enterprise pricing: fails the $0 rule | Low | High |

Agent-fleet products (Gastown, Conductor, Vibe Kanban, Claude Code Agent Teams) turned up in one search ([roundup](https://crystl.dev/blog/best-ai-agent-orchestration-tools/)). Nothing I found confirmed an open-source tool that runs both Claude Code and Codex across several machines. Conductor is described as macOS-only and commercial. I treat this as "none verified", not "none exist".

## Recommendation

**Path: keep and finish the mesh. Borrow four patterns. Revisit Hatchet only if the journal outgrows us.**

1. Keep Supabase as the single queue and state store. It is already paid for and already holds `mesh_machines`, `mesh_work_claims` and `mesh_run_records`.
2. Borrow from Temporal and Inngest: **a step ledger with idempotency keys**, so a re-claimed run skips finished phases (plan, build, test, review). The slice-1 run journal is the base.
3. Borrow from GitHub runners: **lease with a re-queue timeout and a maximum queue age** (60s pickup, 24h fail), and ephemeral per-job workspaces.
4. Borrow from Hatchet and Trigger.dev: **per-key concurrency limits** (per machine, per account, per model) as data in a table, not env vars.
5. Build the one thing nobody sells: **a capacity ledger**. For each (machine, agent, account) it stores slots free, last-seen, and a "known capped until" timestamp fed by real quota signals. The selector reads it, picks a free machine and a free model together, and fails loud when none exist. It never falls back to a paid lane.

Why not adopt: every engine adds a service to run on three machines for a durability model our unit of work (a CLI process) does not need. Temporal's own guide lists TLS, namespaces, schema upgrades and metrics as recurring duties ([guide](https://docs.temporal.io/self-hosted-guide)). Inngest's single node is SQLite ([self-hosting](https://www.inngest.com/docs/self-hosting)). Vercel's Postgres World calls itself a reference implementation ([Postgres World](https://workflow-sdk.dev/worlds/postgres)). Trigger.dev self-host drops autoscaling and puts uptime risk on us ([self-host](https://trigger.dev/docs/self-hosting/overview)).

Trigger to reconsider: if we need human-approval waits spanning days, fan-out of hundreds of runs, or a second author of workflows. Then Hatchet is the first candidate (MIT, Postgres durability, workers connect to our control plane). A 2-day spike is enough to decide.

## What this means for Nexus Mission Control

- **Break (a), idea box to executing build.** Today four intakes end before a build starts. The fix is one `mesh_work_claims` insert from the single intake, with dispatch switched on behind the kill switch. No engine is needed for this; it is wiring.
- **Break (b), machine and model chosen together from live capacity.** This is the capacity ledger above. It is the only genuinely new component, and it is also where an adopted engine would give no help.
- **Duplicate task queues.** Pick the mesh claim table as the survivor. Retire the second queue by making UG `command-centre` and PDO `/control` write and read that one table. Adopting an engine would create a third queue.
- **Machine coverage.** MacBook and PC runners were last seen 12-13/10. Before any scheduler work, prove all three heartbeat from the cockpit. A scheduler over one live machine is not a fleet.
- **Live proof (break c) and telemetry (d).** The run journal should record the deployed commit SHA and the smoke result, so "complete" means "proved live", not "merged".

## Musk lens: delete / simplify

- **Delete** the idea of a separate orchestration product. No new service enters the estate.
- **Delete** the second queue and any decomposer that does not write to the claim table.
- **Delete** env-var quota. Replace with the ledger table, one row per account.
- **Simplify** to three states a founder can read: queued, running on machine X with model Y, done and proved live.
- **Speed up** only after that: raise the dispatch default to ON for one low-risk repo.
- **Automate last:** auto-routing across the second Max profile and Codex, once the ledger is trusted.

## Trump lens: leverage / the win

- **The win:** type one idea, see it land on the machine with a free slot, running on a model with free quota, at $0 extra. Nobody sells that for subscription-metered CLIs.
- **Leverage:** the estate already owns the scarce parts (three machines on Tailscale, two Max accounts, Codex, a database). The deal is to use idle capacity, not to buy a platform.
- **No dependence:** no vendor can reprice, relicense (Inngest's server is SSPL) or end a free tier (Temporal's Cloud credit runs 90 days) under us.
- **Headline outcome:** "three machines, one queue, zero idle."

## Open questions

1. Does the Anthropic Agent SDK note on claude.ai login and rate limits ([overview](https://code.claude.com/docs/en/agent-sdk/overview)) affect our `claude -p` fleet if a second person ever uses it? Needs a founder or Anthropic answer.
2. Can we read real remaining quota per account without spending? Not established here; D8 owns it. Without it the ledger relies on observed caps.
3. Do Hatchet worker slots and rate limits fit per-account limits? The docs page I fetched was silent [UNVERIFIED].
4. Restate licence and Windows support, Ray multi-node on Windows, and Nomad client support on Windows and macOS were not confirmed by the pages fetched.
5. Why did the MacBook and PC runners stop heartbeating after 12-13/10 (launchd or Task Scheduler gap)?

## Sources (accessed 2026-10-22)

- Temporal pricing: https://temporal.io/pricing
- Temporal self-hosted guide: https://docs.temporal.io/self-hosted-guide
- Temporal repo (MIT): https://github.com/temporalio/temporal
- Inngest self-hosting: https://www.inngest.com/docs/self-hosting
- Inngest repo (SSPL server, Apache SDKs): https://github.com/inngest/inngest
- Vercel Workflow docs: https://workflow-sdk.dev/docs
- Workflow Postgres World: https://workflow-sdk.dev/worlds/postgres
- Trigger.dev self-hosting: https://trigger.dev/docs/self-hosting/overview
- Trigger.dev repo (Apache-2.0): https://github.com/triggerdotdev/trigger.dev
- Hatchet self-hosting: https://docs.hatchet.run/self-hosting
- Hatchet repo (MIT): https://github.com/hatchet-dev/hatchet
- Restate docs: https://docs.restate.dev/
- Restate repo: https://github.com/restatedev/restate
- Ray scheduling: https://docs.ray.io/en/latest/ray-core/scheduling/index.html
- Dagger docs: https://docs.dagger.io/
- GitHub self-hosted runner reference: https://docs.github.com/en/actions/reference/runners/self-hosted-runners
- GitHub about self-hosted runners: https://docs.github.com/en/actions/hosting-your-own-runners/managing-self-hosted-runners/about-self-hosted-runners
- Buildkite pricing: https://buildkite.com/pricing
- Nomad overview: https://developer.hashicorp.com/nomad/docs/what-is-nomad
- Claude Agent SDK overview: https://code.claude.com/docs/en/agent-sdk/overview
- OpenAI Agents SDK: https://openai.github.io/openai-agents-python/
- LangGraph/LangSmith deployment options: https://docs.langchain.com/langgraph-platform/deployment-options
- Agent orchestration tools roundup (secondary, unverified claims): https://crystl.dev/blog/best-ai-agent-orchestration-tools/
- Internal: Pi-Dev-Ops mesh file listing on the Mini, read-only via ssh, 2026-10-22.

---
type: wiki
source: "(5) Introducing Cloudroom — David Ondrej (YouTube FbKXvab-0yQ, clipped 2026-10-14)"
integrated: 2026-10-14
tags: [cloudroom, cloud-agents, sandboxes, meta-harness, software-factory, agent-orchestration, youtube]
updated: 2026-10-14
---

# Cloudroom launch (David Ondrej clipping, Oct 2026)

Raw source: [[../Sources/Completed/(5) Introducing Cloudroom]] (https://www.youtube.com/watch?v=FbKXvab-0yQ, ~60 min launch video).
Related: [[paperclip-networkchuck-2026-09-24-ingest]] (other meta-harness evaluated), [[pi-ceo-architecture]].

**Evidence class:** every claim below is the founder's own launch pitch (class L). Nothing here was
verified against the repos, pricing page or a running install.

## What it is

- Desktop app (macOS + Linux only) plus open-source core and GUI repos, Apache 2.0. Site: cloudroom.dev (blog at /blog).
- Harness-agnostic agent GUI: Claude Code, Codex, Cursor, Hermes, OpenCode, Pi agent, Grok Build, any ACP agent. Uses the
  user's existing subscriptions/CLI logins; no per-token resale.
- Each thread runs **local**, **local worktree** or **cloud**. Every cloud thread gets its own isolated Linux VM sandbox.
- Forked from an existing open-source agent GUI ("BB" in the transcript, spelling unconfirmed); ~78% Rust core; GUI, web app and
  core are separate repos.
- Free plan (cloud threads released in waves by capacity), Pro and Ultra paid tiers; Ultra gets a shared Slack channel with
  the founder. Founder bootstrapped, may raise Dec 2026/Jan 2027; Supabase-style "free tier subsidised by paid" model.

## Claimed features

| Feature | Claim |
|---|---|
| Per-thread sandbox | Isolated VM per cloud agent; scale to hundreds; ~10–15 Gbit network; near-local launch latency (~0.5 s) |
| Teleport | Move a live thread (context, repo, deps) Mac → cloud sandbox and back |
| Mac reach-back | Cloud agents can read/act on the user's Mac; permission levels off / read-only / ask-before-change / full |
| `room` CLI | Agent-first control plane: spawn sub-agents, rename/archive/move threads, create automations, send feedback |
| Automations | Scheduled cloud agents with chosen harness/model/effort (e.g. 30-min dependency-security watch that spawns a second-vendor reviewer and self-archives if the finding is noise) |
| Multi-account | Switch between several subscriptions of the same provider when one hits its limit; per-provider usage view |
| Thread "purpose" | Hover shows a thread's purpose and % complete, for managing 200+ open threads |
| Feedback loop | Agent files feedback via CLI → founder's Postgres → an automation opens an investigating thread within ~10 min |

## Argument made

- Models and harnesses are already good enough; the bottleneck to running many agents productively is the environment
  (laptop sleep, Wi-Fi, CPU contention, worktree collisions, agents stepping on a shared checkout).
- One machine per agent is the scalable and safer shape: a prompt-injected or compromised agent only owns its own VM.
- Future usage is trigger-launched (schedules, webhooks, outages, customer feedback), not human-unblocked one at a time.
- Lab-owned cloud agents (Claude Code cloud, Codex cloud, Cursor) lock you to one harness and are closed source.
- Suggested adoption: move one project/repo to cloud per week, not everything at once; ~90% cloud / 10% local predicted.

## Relevance to the estate

- Same problem space as our own stack: Mac Mini as shared agent host ([[mac-mini-external-storage]] disk pressure, worktree
  sprawl), autogit/worktree collisions, multi-vendor review lanes (Claude + Codex + Cursor), Hermes/Margot scheduled jobs.
- The "automation spawns a different-vendor reviewer, archive if noise" pattern mirrors our independent-review lane.
- Mac reach-back at "full access" is a large trust grant to a third-party control plane; would conflict with credential
  custody rules unless self-hosted.
- No adoption decision taken. Before any trial: verify repo, licence, self-host path, where subscription OAuth tokens live,
  and data handling of the hosted plane (founder paused his own automations on camera for leaking customer emails).

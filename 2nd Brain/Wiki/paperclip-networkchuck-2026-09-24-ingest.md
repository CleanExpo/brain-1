---
type: wiki
source: "you need to try Paperclip RIGHT NOW! — NetworkChuck (YouTube 7RVf25Rg0Mc, published 2026-09-24, Flare-sponsored)"
integrated: 2026-09-25
tags: [paperclip, agent-orchestration, meta-harness, hermes, pi-dev-ops, mission-control, youtube]
updated: 2026-09-25
---

# Paperclip, second look (NetworkChuck clipping, Sept 2026)

Raw source: [[../Sources/Completed/you need to try Paperclip RIGHT NOW!]]. Prior research:
[[_archive-may-2026/paperclip-integration-2026-05-14]] and
[[_archive-may-2026/board-deliberation-paperclip-2026-05-14]] (verdict WAIT-AND-RESEARCH).
The May board's action 1, a Margot deep-research answer file in `Sources/Completed/`, was never
filed: on 2026-09-25 no such file existed in that folder.

## What it is

An open-source (MIT) Node.js server with a React UI and embedded Postgres. It runs a team of AI
agents as a "company": org chart, tasks/issues, heartbeats (scheduled wake-ups), per-agent budgets
with hard stops, approval gates, routines (cron/webhook), audit log, and company export/import.
It is a "meta-harness". It hires Claude Code, Codex, Cursor, Gemini, Hermes, OpenClaw, Pi, and
HTTP bots through 12 adapters. The video shows a Claude Code CEO, remote Hermes agents, and Codex
and local-model agents working an IT ticket, plus a "watchdog" agent that checks whether a stopped
task is really done or blocked.

## Repo facts (gh api, 2026-09-25)

82,428 stars · 15,043 forks · **5,633 open issues** · created 2026-03-02 · last push 2026-09-24 ·
release v2026.916.1 (2026-09-21), releases roughly weekly · licence MIT · the GitHub org
was created 2026-02-27. The creator "Dotta" first showed his face in this video. Funding: UNVERIFIED.

## Install

`curl -fsSLO https://paperclip.ing/install.sh` + checksum + `bash install.sh`. It needs
Node 24.11 or newer and puts the CLI in `~/.paperclip/cli`. Then `paperclipai onboard`. You can
trial it without a permanent install: `npx paperclipai test-drive`. Default mode is
`local_trusted`, which is loopback-only with no login. There is also an `authenticated` mode
(lan/tailnet/public). The README says the checksum comes from the same origin as the script.

**What "100%" needs:** 7 bundled skills (`paperclip`, `paperclip-board`,
`paperclip-create-agent`, `paperclip-converting-plans-to-tasks`, `para-memory-files`, `slack`,
`agentmail`). You also need one adapter per agent runtime, a model login for each agent (Claude
Max / Codex subscription / API keys), and Tailscale for phone access. The NetworkChuck guide
adds a `flare` skill (paid Flare account). Skills use `SKILL.md` with name/description frontmatter,
the same shape as ours.

## May show-stopper questions, answered from primary sources

| # | Question | Answer 2026-09-25 |
|---|---|---|
| Q1 | Pricing | Free, self-hosted, MIT, no account needed |
| Q2 | Adapter shape | HTTP webhook adapter plus local CLI adapters, and a Hermes adapter |
| Q4 | Skill format | SKILL.md + frontmatter (compatible shape) |
| Q8 | Tenant isolation | App-level `company_id` scoping; database RLS UNVERIFIED |
| Q12 | Export / lock-in | Company export/import with secret scrubbing; self-hosted Postgres |
| Q13 | Founder signal | Pseudonymous solo creator, huge community, funding UNVERIFIED |

## Verdict: DO NOT ADOPT (now)

- **Duplicates what we already run.** Pi-Dev-Ops (TAO tiers, mesh claims, reaper, Linear queue),
  Mission Control `/founder/command-centre` (ActionQueue, AgentEventsWall, BlockedLanes,
  hermes-control-panel, operator-gateway) and the ceo-board skill already cover tasks, claims,
  approvals and board review. Paperclip would be a second control plane and a second approval
  surface, which the May board rejected.
- **Freeze.** It is harness/tooling work, and that is frozen while revenue is below break-even.
  No client revenue can be named that it serves. Licence $0; hosting and attention not $0.
- **Risk.** It moves fast (5.6k open issues, weekly releases). The default mode has no login.
  Agents get shell and secret access. First-party telemetry exists; opt-out UNVERIFIED.
- **Idea worth noting (no build):** the watchdog pattern, where an agent verifies a
  "done" or "blocked" claim, matches our known Pi-Dev reaper/Done drift problem.
- **Re-open trigger:** revenue at or above $3,233/week for 4 weeks. Then run a 1-hour
  `npx paperclipai test-drive` in a throwaway data dir, no estate credentials.

## Follow-up 2026-09-25

Read-only source review via `gh api` and raw GitHub files, default branch `master`, last push
2026-09-24T21:39Z. Nothing installed or run.

**1. Multi-company isolation: application code only.** One Postgres database, one `public`
schema, and every tenant table carries a `company_id` foreign key (164 of 282 migration files in
`packages/db/src/migrations/` mention it). A grep of all 282 migrations for `ROW LEVEL SECURITY`,
`CREATE POLICY`, `current_setting` or `SET ROLE` found **zero** hits. GitHub code search for
`pgPolicy`, `enableRLS` and `search_path` also found none (positive control: the same search found
`company_id` in migrations 0101/0174/0091/0082/0039). The boundary is `assertCompanyAccess()` in
`server/src/routes/authz.ts:75`, called route by route. Two notes. In the default `local_trusted`
mode the board user (`source === "local_implicit"`) skips the company check entirely
(`authz.ts:104`). The "agent acting for a user" denials can run in a log-only **shadow mode**
(`throwOrShadowResponsibleUserCompanyAccessDeny`, `authz.ts:7`). Migration
`0101_plugin_company_id_tenant_isolation.sql` shows isolation being retro-fitted to plugin tables.
This is the same class of design as RestoreAssist: one missed route means a cross-company leak.

**2. Telemetry: ON by default, opt-out.** Endpoints (`packages/shared/src/telemetry/client.ts:14-17`):
`https://telemetry.paperclip.ing/ingest`, falling back to an AWS API Gateway in `us-east-1`.
Payload: named product events only (install started/completed, agent created, first heartbeat,
task run/completed, company/skill imported, goal/project/routine created, interaction
created/resolved, handler-crash error code; the list is in `generated/paperclip-telemetry.ts`),
plus a random per-install `installId`. The contributor README forbids prompts, model output,
paths, secrets and PII in event fields. That is a stated policy; we did not test it. Switch-off
(`packages/shared/src/telemetry/config.ts:71-82`): `PAPERCLIP_TELEMETRY_DISABLED=1`, or
`DO_NOT_TRACK=1`, or any CI env var, or `telemetry.enabled: false` in the config file.
`PAPERCLIP_TELEMETRY_ENDPOINT` redirects it. The server uses the same logic (`server/src/telemetry.ts:15`).

**3. Organisation / funding: mostly UNVERIFIED.** LICENSE: "Copyright (c) 2025 Paperclip AI", MIT.
GitHub org `paperclipai`, name "Paperclip", location "United States of America", created
2026-02-27. The creator is the pseudonymous "@dotta". One search-aggregator snippet claims
"$500,000 raised". Its source (Dealroom) returned 403, so the claim could not be read at source.
No investor, round or legal entity was found. Funding: UNVERIFIED.

**4. Watchdog vs our reaper bug.** How PaperClip decides (`doc/TASK-WATCHDOG.md`,
`server/src/services/task-watchdogs.ts`): the watchdog is opt-in per issue. It fires only when the
whole watched subtree has stopped and no run is `queued`, `running` or `scheduled_retry`
(`task-watchdogs.ts:29`). It hashes the stopped state (leaf ids, statuses, blockers, config) with
SHA-256 (`:317`) and skips any state matching `lastReviewedFingerprint` (`:521`). Then it wakes a
verifier agent. The agent's mandate treats every "done" or "blocked" as a claim to check against
evidence: leave genuinely done work alone, reopen false stops, and name the unblock owner for real
blocks. An agent makes the call; the server only decides *when* to ask.

Our bug is different and simpler. `_mark_issue_reaped` (`~/Pi-Dev-Ops/app/server/routes/mesh.py:234-255`,
local checkout, unchanged since UNI-2753) moves the ticket to the team's first `unstarted` state
without reading its current state. So a human's Done is overwritten 90 min after the claim.
Adopting the watchdog would not fix this. It adds an agent run where a one-line state read is
enough. The idea worth borrowing is "read a stopped task's state before you act on it". Smallest
change: in `_mark_issue_reaped`, extend the GraphQL query to fetch `state{type}`, and return
without moving the ticket when the type is `completed` or `canceled` (log "reap: left <id> in
<state>"). The claim row is still freed. Not built.

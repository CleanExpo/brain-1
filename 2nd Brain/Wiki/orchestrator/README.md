# Senior orchestrator: design brief

Date: 23/10/2026. Written on the MacBook. Read-only research. Nothing was changed in Linear, git or any system.
What this is for: the plan for ONE senior agent that picks work for the whole fleet, so no job is done twice.

## The problem in one line

Agents on three machines pick work on their own. Nothing stops two of them taking the same Linear issue, and that
burns credits.

## What we found (the row that matters is first)

| Fact | How I know |
|---|---|
| **A claim lock already exists, but only the night runner uses it.** Interactive sessions never claim. | Pi-Dev-Ops `mesh_work_claims` table has a "one open claim per issue" rule. Only `/api/mesh/claim/self` and `/dispatch` write to it. |
| `openClaims 0` is true for the runner only. It says nothing about the 7 live agents. | `fleet.ts` counts claim rows. Agent count is a process scan, not linked to issues. |
| Today: MacBook 3 agents, Mini 4, Phill_Desktop 0 (idle), railway stale. | `fleet_status`, given by Phill's session today. |
| The Mini account hit its weekly limit on 23/10. It resets 25/10, 7 am. | Given today. The mesh already parses this message (`mesh/quota.py`). |
| 2 Max accounts across 3 machines. No table records which machine uses which account. | Schema read: `mesh_machines` and `mesh_lane_events` key on host only. |
| Claude Code gives live usage per account: 5-hour and 7-day percent used, plus reset time. | `rate_limits.five_hour.used_percentage`, `.seven_day.*`, `.resets_at` in the statusline JSON (see claude-code-multi-agent.md). `mc-lane` already receives both but keeps only the worst one. |
| The one-gate-per-machine queue (skills-library PR #119) is merged but not live on either Mac. | Merge `4f39cb1` (22/10) is not in `~/.claude` HEAD on MacBook (`285028ce`) or Mini (`e1a079d8`). |
| The MacBook uses a hand-kept file for branch owners. | `~/session-handoffs/LANE-CLAIMS.md`. |
| Linear: 45 projects. 9 are safe to archive. 4 sit in the wrong team. | linear-inventory-2026-10-23.md (scratchpad). |

## Recommended architecture (10 bullets)

1. **Where it runs.** The senior agent is a short scheduled job, not a chat. It runs on the Pi-CEO server (Railway)
   next to Mission Control, every 5 minutes. It ranks and hands out work. It does not build. A cheap model (Sonnet)
   ranks; it only calls Opus when two issues tie on security.
2. **One rule for picking.** Rank: security first, then clean data, then speed. Inside each, Linear priority, then
   oldest. It reads only issues in fresh projects (not on the clean-up list). One ranking replaces the three pickup
   paths today (`mesh:auto`, `pi-dev:autonomous`, ad hoc).
3. **A Linear issue is a claim.** Reuse `mesh_work_claims`. Its "one open claim per issue" index is the lock. Add three
   columns: `session_id`, `account`, `lease_expires_at`. Every worker, interactive or not, must hold a claim before it
   edits code for an issue.
4. **Lease plus heartbeat.** A claim lasts 15 minutes. The worker renews it every 5 minutes. A missed renewal frees the
   issue for someone else. Keep a fencing number (claim id) so a late worker cannot overwrite a newer one.
   (claiming-and-leases.md has the SQL.)
5. **Interactive sessions claim too.** A `SessionStart` / `UserPromptSubmit` hook asks "which issue?" when a session
   names one, and calls `claim/self`-style `POST /api/mesh/claim`. If someone else holds it, the hook blocks and names
   the holder. This retires `LANE-CLAIMS.md`.
6. **Usage limits are a scheduling input.** Each machine sends its account label plus both windows (5-hour and 7-day
   percent, reset time) on every turn, through `mc-lane`. The orchestrator gives work only to an account with room.
   Below 20 % weekly left: urgent security work only. At the limit: no new claims until the reset time. The Mini today
   would get nothing until 25/10, 7 am.
7. **Swarms are capped.** One issue gets one session. That session may spawn sub-agents, capped at 3 at once and depth
   2 (`CLAUDE_CODE_MAX_CONCURRENT_SUBAGENTS`, `..._SPAWN_DEPTH`), plus `--max-turns` and a wall-clock limit the
   orchestrator enforces (Claude Code has no timeout flag). Big research fans out only with Phill's yes.
8. **One gate per machine, seen fleet-wide.** Land PR #119's queue on all machines. The queue reports "busy / free"
   into the heartbeat, so the orchestrator does not send release work to a machine whose gate is busy.
9. **Cost is tracked per issue.** Each run records `total_cost_usd` (a list-price estimate; on Max it measures quota,
   not dollars) and the window percent before and after, against the claim id. Mission Control shows cost per issue
   and per account. A run that goes over its cap is stopped and released, not retried.
10. **Linear clean-up loop.** Weekly: flag stale projects and issues (no update 60 days, finished but not archived,
    wrong team, dead target dates) -> ONE list -> Phill says yes -> archive. Never delete. Block `issueDelete` and
    `projectDelete` in a hook. Note: Linear now marks `projectArchive` deprecated in favour of `projectDelete` (trash),
    so for projects the safe move is "set to Completed/Canceled" and let Linear archive (see linear-api.md).

## Reuse vs build

| Reuse as is | Extend | Build new |
|---|---|---|
| `mesh_work_claims` + unique index, reaper, `mesh/quota.py`, heartbeat, `fleet_status` | Claim table (+3 columns), `mc-lane` (send both windows + account), `fleet.ts` (show interactive claims, show "runner lane only" label) | The ranker job (small), the claim hook for interactive sessions, the clean-up list writer |
| `pr-release-gate` + PR #119 queue | Heartbeat (gate busy/free) | Nothing else |
| `spm`, `shipyard`, `crew` as executors | `fleet-compute` reads Mission Control first | |
| Linear MCP / GraphQL (read) | | |

## Stage 1 (smallest slice): claims and no double handling

**Scope.** Only this:
1. Add `session_id`, `account`, `lease_expires_at` to `mesh_work_claims`.
2. One endpoint pair: `POST /api/mesh/claim` (take or refuse) and `POST /api/mesh/claim/renew`.
3. One Claude Code hook (shipped through the existing `mc-lane` mod) that claims when a session starts work on a
   Linear id, renews every 5 minutes, and blocks a second session on the same id.
4. `fleet_status` shows interactive claims, with holder machine and session.

No ranking, no clean-up, no growth loop yet.

**Acceptance test (it can fail):**
- Open two Claude Code sessions, one on the MacBook and one on the Mini, both told to work on the same test issue
  (e.g. a throwaway `UNI-TEST-1`).
- Pass only if: the first gets the claim; the second is blocked by the hook and the message names the first
  machine and session; `fleet_status` shows `openClaims 1` with that holder.
- Then kill the first session without cleanup. Pass only if: within 15 minutes plus one reaper tick the claim is
  freed, and the second session can now take it.
- Negative control first: run the same two sessions with the hook turned off and confirm both start work. That proves
  the test can go red.

## Later stages

| Stage | What | Gate to start |
|---|---|---|
| 2 | Usage-aware routing: account label, both windows, no claims to an account at its limit | Stage 1 green |
| 3 | The ranker job (security, clean data, speed) and one pickup rule | Stage 2 green |
| 4 | Linear clean-up loop (flag -> one list -> Phill -> archive) | Phill approves the first list (Group 1: 9 projects) |
| 5 | Knowledge-growth loop over the 2nd Brain (knowledge-loop.md) | Stage 2 live, budget floor set |
| 6 | Scale to ~1,000 runs over time, with sandboxing, caps, model routing, kill switch (scale-and-sandboxing.md) | Stages 1-3 stable for 2 weeks |

## Cost-first note

- The Mini account hit its weekly limit today. Credits are the scarce thing, not machines.
- The growth loop and any big fan-out run only inside a fixed weekly budget per account, on the cheapest model that
  passes the check, with a round cap. Never unbounded.
- Multi-agent work uses about 15 times the tokens of one chat (Anthropic's own figure, in
  anthropic-orchestration-patterns.md). Default is one agent per issue.
- `--bare` mode cannot use a Max plan; it needs an API key (metered). Workers must not use it.

## Risks

- **A hook can be skipped.** A session started without the mod does not claim. Mitigation: Mission Control flags any
  agent process with no claim.
- **Clock skew across machines.** Leases are stamped by the server, never by the worker.
- **One server is a single point.** If the Pi-CEO server is down, the hook must fail closed for edits and say so,
  not let everyone through.
- **Account mapping can drift** if someone logs a machine into the other Max account. The account label must come from
  Claude Code itself (`accountInfo()` / statusline), not from a config file.
- **Linear project archive** has no clean "archive, never delete" call any more. Needs Phill's ruling.

## Open questions for Phill

1. Should the senior agent run on the server (recommended) or on the Mini?
2. Which Max account is on which machine today?
3. OK to put the orchestrator under the Mission Control project (P-UNI-45) and close Durable Agent Harness into it?
4. For projects, is "set to Completed/Canceled" acceptable as the archive step?

## What I could not verify

- The live `fleet_status` numbers above came from Phill's session. I did not call the endpoint or query Supabase
  (needs the secret).
- Whether the mesh runners are in a quota hold or the `mesh:auto` queue is empty right now.
- Exact Max plan quotas (Anthropic does not publish them).
- Model prices in the docs notes came from the pricing page fetch by the docs sub-agent; I did not re-check them.
- What the `StopFailure` hook receives, Linear AgentSession stale timing, how long a trashed Linear project stays
  restorable, Managed Agents session limits. Listed in each doc note as UNVERIFIED.

## Files in this folder

| File | What it holds |
|---|---|
| README.md | This brief |
| estate-mission-control-today.md | How claims, heartbeats and `fleet_status` work today, with file paths |
| estate-overlap-map.md | Existing skills and systems that overlap, and which are live |
| knowledge-loop.md | The 2nd Brain growth loop, built from existing skills |
| scale-and-sandboxing.md | Sandboxes, caps, model routing, cost tracking, kill switches |
| claude-agent-sdk.md | Agent SDK: subagents, sessions, hooks, cost fields |
| claude-code-multi-agent.md | Claude Code: subagents, teams, headless, hooks, usage signals |
| anthropic-orchestration-patterns.md | Orchestrator-worker, token cost, caching, batches |
| linear-api.md | Linear GraphQL: auth, rate limits, archive vs delete, webhooks |
| linear-agents.md | Linear agent sessions and delegation, Linear MCP |
| claiming-and-leases.md | Lease, heartbeat, fencing, SQL |

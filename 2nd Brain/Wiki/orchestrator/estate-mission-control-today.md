# Mission Control and the fleet claim system, as it stands today

Sources: CleanExpo/Pi-Dev-Ops `origin/main` at `285eeea089c6932246138234ce828d4f17bfe5b5` (read via `git show`, local
checkout is on an old branch from 08/09), installed plugin cache `~/.claude/plugins/cache/pi-dev-ops-mods/`, `launchctl`
on MacBook and Mini, `~/session-handoffs/LANE-CLAIMS.md`.
Date read: 23/10/2026.
What this is for: the facts about what already exists, so the orchestrator reuses it instead of rebuilding it.

## The short version

- A claim system already exists. It is a Supabase table, `mesh_work_claims`, with a database rule that allows only
  ONE open claim per Linear issue.
- Only the unattended **mesh runner** uses it. Interactive Claude Code sessions (the ones Phill and agents open on the
  MacBook and the Mini) never write a claim.
- So `openClaims 0` while MacBook shows 3 agents and Mini 4 is not a bug in the count. It means: no mesh runner is
  working a `mesh:auto` / `idea:plan` ticket right now, and the interactive sessions are invisible to the claim table.
- The agent count is a process scan (`claude`, `codex`, `cursor-agent`, `pi`, `hermes` processes), not a link to any
  Linear issue.

## Pieces and where they live

| Piece | File (Pi-Dev-Ops origin/main) | What it does |
|---|---|---|
| `fleet_status` MCP tool and `/mc` pane | `mods/mission-control/hooks/register.ts`, `fleet.ts` | Read-only. Calls `GET /api/mesh/fleet` with `MC_LANE_URL` + `MC_LANE_SECRET`. Shows `degraded`/`unknown` on a failed read, never an empty healthy fleet. Installed on MacBook (15 cached versions, newest `eec68f5c709c`, 23/10 02:12). |
| Fleet endpoint | `app/server/routes/mesh.py` `fleet()` + `app/server/mesh_fleet.py` `snapshot()` | Reads 4 PostgREST sources: `mesh_fleet` (view), `mesh_agents` (state != idle), `mesh_ships` (last 25), `mesh_work_claims` (state in claimed, working). |
| Heartbeat sender | `mesh/heartbeat.py`, LaunchAgent `com.unite-group.mesh-heartbeat` (running on MacBook and Mini) | POSTs `/api/mesh/heartbeat`: host, os, cpu, mem, load1, runtimes, and a proc scan of live agent processes. |
| Heartbeat receiver | `routes/mesh.py` `heartbeat()` | Upserts `mesh_machines` (server stamps `last_seen`), reconciles `mesh_agents`. |
| Stale flag | `mesh/schema/0001_nexus_mesh.sql` view `mesh_fleet` | `is_stale = now() - last_seen > 60 s`. `railway stale` = its heartbeat stopped. |
| Claim table | `0001_nexus_mesh.sql` `mesh_work_claims` | `id, linear_id, machine, branch, state (claimed/working/done/released/failed), claimed_at, released_at`. Partial unique index `mesh_work_claims_one_open (linear_id) where state in ('claimed','working')`. |
| Self-claim | `routes/mesh.py` `POST /api/mesh/claim/self` | Idle runner asks for work. Server ranks `mesh:auto` (build) or `idea:plan` (plan) tickets, POSTs a claim row; a 409 from the unique index means another node won, try next. Moves the issue to In Progress. |
| Dispatcher | `app/server/mesh_dispatch_service.py` `run_dispatch_tick`, `cron_fire_mesh.py` | Server pushes work to least-loaded online node. Off unless `MESH_DISPATCH_ENABLED=1`. |
| Claim update | `POST /api/mesh/claim/update` | Runner reports working -> done/failed/released. `released`/`failed` returns the issue to the pool (only if the row is still owned). |
| Reaper | `app/server/mesh_reaper.py`, `POST /api/mesh/claims/reap`, inline before every self-claim | Frees claims older than `MESH_CLAIM_TTL_MINUTES` (default 90, floor 65) when the machine is not demonstrably alive. |
| Runner | `mesh/runner.py`, `mesh/claim_lifecycle.py`, LaunchAgent `com.unite-group.mesh-runner` (running on MacBook and Mini, last exit status 3 on both) | Worktree per claim at `<tmp>/mesh-<linear_id>-<run_id>`, branch per claim, runs the agent, reports terminal state. A "held" state keeps the claim `working` if cleanup failed. |
| Quota hold | `mesh/quota.py` (RA-7930) | Parses "You've hit your weekly limit · resets ..." from `claude -p` output. Puts the node in a `quota` hold until reset; the claim is released, not counted as a failure. |
| Per-turn usage | `mods/mc-lane` -> `POST` lane events -> table `mesh_lane_events` (`0004_mesh_lane_events.sql`) | Session start/end, tool name/ok/ms, `ctx_pct`, `rate_pct`, `cost_usd`. The hook receives `rateLimits: [{kind:'five_hour', percentUsed}, {kind:'seven_day', percentUsed}]` but stores only the worst one (`worstRate`). No account column. |
| Session leases | `app/server/session_lease.py`, `supabase/migrations/20260830T000000_session_leases.sql` | `sessions.claimed_by` + `lease_expires_at`, won by a conditional PATCH. For resuming Pi-CEO server builds, not Claude Code sessions. |

## Why openClaims is 0 (answer)

1. Only `claim/self` and `dispatch` INSERT into `mesh_work_claims`. Both only pick Linear issues labelled `mesh:auto`
   or `idea:plan`.
2. Interactive sessions do not call either. `LANE-CLAIMS.md` exists because of this gap: it is a hand-kept list of
   branch owners on the MacBook.
3. Plugin side (`mods/mission-control/hooks/fleet.ts`, newest cache `eec68f5c709c`, lines 116-135):
   `openClaims = claims.length` from the server's `claims` list; it becomes `null` (unknown) if the claims source
   errored. So `0` (not `null`) means the claims read itself succeeded and returned zero open rows.
4. So the count is true for the mesh lane and blind to everything else. The fleet view does not say that, which makes
   "0" read like "nothing is double-handled". That is a fake-as-real risk worth fixing in Stage 1.

UNVERIFIED: whether the queue of `mesh:auto` tickets is empty right now, or whether the runners are in a quota hold.
I did not call the live endpoint (that needs `MC_LANE_SECRET`) or query Supabase.

## Gaps the orchestrator must close

- Interactive sessions do not claim. Biggest gap.
- No account identity anywhere. `mesh_machines` and `mesh_lane_events` key on host. With 2 Max accounts across 3
  machines, "which account has budget" cannot be answered from today's data.
- `rate_pct` keeps only the worst of 5-hour and 7-day. A scheduler needs both, and the reset time.
- Quota detection is reactive (after `claude -p` fails). It should be proactive from `mesh_lane_events`.
- Two pickup contracts: mesh uses labels `mesh:auto`/`idea:plan`; `pi-dev-linear-contract` uses status
  "Ready for Pi-Dev" + label `pi-dev:autonomous` (`app/server/autonomy_eligibility.py`). One ranking rule is needed.
- The one-gate-per-machine rule is a local flock (`ci_mirror` lock, PR #119 queue) plus a manual `mkdir` lock in
  `LANE-CLAIMS.md`. Neither is visible to Mission Control.
- PR #119 (skills-library, merged 22/10 23:25 UTC, merge `4f39cb1`) added a ticket-file FIFO queue in front of the
  `ci_mirror` flock (`STATE/queue/*.json`, `.queue.seq`). It is NOT in the HEAD of `~/.claude` on the MacBook
  (`285028ce`, 16/10) or the Mini (`e1a079d8`, 21/10), so it is not live on either machine yet.

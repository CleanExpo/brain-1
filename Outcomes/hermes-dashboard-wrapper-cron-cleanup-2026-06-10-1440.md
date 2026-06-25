# Hermes Dashboard Wrapper + Cron Cleanup — 2026-06-10 14:40

## Mission Control wrapper status

- Unite-Group Mission Control already had `HermesControlPanel`, but not a full Hermes Dashboard wrapper.
- Added a read-only local wrapper API at `Unite-Group/src/app/api/command-center/hermes-dashboard/route.ts`.
- Added UI card layer at `Unite-Group/src/components/command-center/hermes-dashboard/HermesDashboardWrapper.tsx`.
- Inserted wrapper under `HermesControlPanel` in `CommandCenterShell`.
- Wrapper follows Hermes docs: local Dashboard/Kanban/Cron probes and plugin path guidance; it does **not** iframe secret-bearing dashboard screens.

## Local probes observed

- Hermes Dashboard: 2 dashboard processes running.
- Hermes Cron: gateway not running, so active jobs will not fire.
- Hermes Kanban: current board `unite-group`; 33 tasks observed: blocked=13, todo=9, done=11.
- Obsidian context: canonical vault is `/Users/phillmcgurk/2nd-brain` with 1509 markdown files.
- Legacy Obsidian folder: `/Users/phillmcgurk/Documents/Obsidian Vault` has 0 markdown files.
- Tailscale: app bundle present, CLI available inside app bundle, tailnet connected with multiple online peers.

## Cron inventory

- Total jobs: 36.
- Active jobs: 28.
- Paused jobs: 8.
- Paused error jobs: `plaud-itr-monitor`, `duncan-discovery-monitor-v2`.
- Main blocker: gateway is stopped; starting it before cleanup may release too many overlapping cron loops at once.

## Cleanup recommendation

Do **not** delete jobs yet. First reduce to a controlled loop set:

### Keep active first

1. `Shipit Control Plane — stale in_progress guard` — safety guard.
2. `Shipit Control Plane — 2-hour discovery/progress cycle` — deterministic board progress loop.
3. `Shipit Control Plane — 06:00 daily shipit plan` — morning plan.
4. `Shipit Control Plane — 21:00 daily closeout` — closure report.
5. `Nexus Daily Operating Brief` — daily summary.
6. `hermes-budget-monitor` and `hermes-daily-cost-report` — spend visibility.

### Pause or consolidate before gateway restart

1. Duplicated Nexus continuous discovery daily/2h jobs — overlap with ShipIt control plane.
2. External-delivery script jobs (`origin`, `all`, `telegram`) until each has a clear silent/noisy contract.
3. Older local no-agent jobs without explicit `wakeAgent`/stdout contract until scripts are checked.
4. Already-paused daily-ops jobs should stay paused unless promoted into the new wrapper as a single daily-ops lane.
5. Paused error jobs should be removed or rebuilt as script-only watchdogs; do not resume as agent jobs with stale model routing.

## Full-loop contract for retained cron jobs

Each retained cron must have:

- `workdir` pinned when repo/vault context matters.
- `profile` pinned when profile context matters.
- `no_agent=true` only when stdout is the exact delivery contract.
- Empty stdout means silent success; non-empty stdout means actionable message.
- Explicit source inputs: Kanban board, 2nd-brain paths, GitHub/Linear/Supabase read-only sources.
- Clear escalation target: local only, Telegram, origin, or all.
- No recursive cron creation.

## Verification already run

- `npm test -- --runInBand tests/unit/components/command-center/HermesDashboardWrapper.test.tsx tests/unit/components/command-center/HermesControlPanel.test.tsx`
- `npm test -- --runInBand tests/unit/app/command-center-page-daily-digest.test.tsx tests/unit/app/command-center-layered.test.tsx tests/unit/components/command-center/HermesDashboardWrapper.test.tsx tests/unit/components/command-center/HermesControlPanel.test.tsx`
- `npm run type-check`
- `git diff --check` for the modified wrapper files

## Action completed — 2026-06-10 16:09 AEST

Phill approved: `pause noisy cron jobs and restart gateway`.

### Cron jobs paused

Paused 13 duplicated/noisy jobs:

1. `Nexus Continuous Work Discovery — 2h scan`
2. `Nexus Continuous Work Discovery — 06:00 execution plan`
3. `Nexus Continuous Work Discovery — 21:00 closure report`
4. `workflow-telegram-status`
5. `unite-ecosystem-health-v2`
6. `rd-scanner`
7. `security-alerts`
8. `prod-blockers`
9. `synthex-pipeline`
10. `media-ingest`
11. `onepct-enhancers`
12. `skills-audit`
13. `Nexus Build Sweep`

Backup created before changes:

- `/Users/phillmcgurk/.hermes/cron/jobs.before-noisy-pause-20260610-1440.json`

### Restart result

- Gateway restarted and is running as PID `90772`.
- Cron ticker started at `2026-06-10 16:02:45`.
- Hermes cron status: `Gateway is running — cron jobs will fire automatically`.
- Active jobs reduced from 28 to 15; paused jobs increased to 21.
- Verified cron fired after restart: `Shipit Control Plane — stale in_progress guard` last ran `2026-06-10T16:08:15.452879+10:00` with status `ok`.

### Wrapper verification

Local Mission Control wrapper API was verified through Next dev with `COMMAND_CENTER_LOCAL_PREVIEW=true`:

- HTTP 200 from `/api/command-center/hermes-dashboard`.
- Dashboard status: `live`.
- Cron status: `live`.
- Gateway running: `true`.
- Active cron jobs: `15`.
- Kanban board: `unite-group`, 33 tasks (`blocked=13`, `done=11`, `todo=9`).
- Context status: `live`; canonical 2nd-brain markdown files: `1512`; Tailscale online peers: `3`.

### Current next action

No destructive cleanup remains approved. Optional next step is to consolidate the 15 retained cron jobs into named lanes inside the Mission Control wrapper.

## Continued cleanup — 2026-06-10 16:30 AEST

Phill asked to continue cleanup and remove remaining issues.

### Additional fixes applied

- Found a false-positive dashboard health issue: `hermes dashboard --status` can report CLI/shell process matches even when the HTTP dashboard is not reachable on the wrapper URL.
- Updated `Unite-Group/src/app/api/command-center/hermes-dashboard/route.ts` so Mission Control now treats the dashboard as live only when `http://127.0.0.1:9119/api/status` returns HTTP 200.
- Started the local Hermes Dashboard on `127.0.0.1:9119` with `--no-open` so the Mission Control wrapper has a real live backend to check.
- Verified launchd state directly: `ai.hermes.gateway` is running under `launchctl print gui/501/ai.hermes.gateway`, PID `90772`, with cron ticker active.
- Verified post-restart cron execution advanced after the previous cleanup:
  - `Linear → Margot today queue watcher` last ran `2026-06-10T16:26:49.054492+10:00`, status `ok`.
  - `Pilot V1 scheduler` last ran `2026-06-10T16:27:53.083660+10:00`, status `ok`.
  - `Nexus Research Ingestion — 4h scan` last ran `2026-06-10T16:24:18.452581+10:00`, status `ok`.

### Verification after additional cleanup

- `npm run type-check` passed.
- Focused Jest wrapper/control-panel tests passed: 5 suites, 30 tests.
- `git diff --check` passed for modified wrapper files.
- Mission Control wrapper API returned HTTP 200 with:
  - Dashboard `live`, process count `1`, HTTP status endpoint reachable.
  - Cron `live`, gateway running `true`, active jobs `15`.
  - Kanban `unite-group`, 33 tasks (`blocked=13`, `done=11`, `todo=9`).
  - Context `live`, canonical 2nd-brain markdown files `1519`, Tailscale `live`, 3 online peers.

### Remaining non-firing stale items

Attempted to remove the two old paused error jobs (`plaud-itr-monitor`, `duncan-discovery-monitor-v2`), but the command was blocked by Hermes smart approval before execution. They remain paused and non-firing; no retry was performed.

Current live loop is clean enough to run: gateway live, dashboard live, cron firing, noisy duplicated jobs paused, wrapper truthful.

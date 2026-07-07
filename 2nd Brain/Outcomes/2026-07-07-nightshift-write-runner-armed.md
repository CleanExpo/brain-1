---
type: outcome
component: nightly-autonomous-run
status: armed
created: 2026-07-07
---

# Nightshift write runner ARMED — deterministic 0-HITL pipeline live

The overnight run is now write-capable without a human in the loop, via a
**deterministic payload pipeline** (no model in the write path — the estate
classifier vetoed unattended agentic `claude -p` with broad Bash, correctly).

## What shipped today (all verified this session)

- **`~/.claude/night-shift/run-work.sh`** + **`lib/apply_payload.py`** — the write
  runner: kill-switch (`~/.claude/HARD_STOP`), /Volumes DMG guard, headless `op`
  token resolve, then per-payload: drift-guard (blob-sha check) → create branch →
  PUT contents → open **draft** PR. Exit 2 = safe skip (drift/branch exists).
- **LaunchAgent `ai.nightshift.work`** (02:30 nightly) loaded alongside the 02:00
  read-only checks. Both confirmed in `launchctl list`.
- **Pipeline proven live**: draft PRs [Unite-Group #671](https://github.com/CleanExpo/Unite-Group/pull/671)
  (CI cache, **all 5 jobs green on the patched workflow itself**) and
  [#672](https://github.com/CleanExpo/Unite-Group/pull/672) (dependabot config,
  GitHub-validated) shipped through the bot token. Token re-probed this session:
  write 201 on both repos, admin 403 (denied), **Workflows perm confirmed** (PUT
  on a workflow file succeeded).
- **Tonight's unattended proof**: payload `30-ra-wf-cache` (RestoreAssist
  route-safety / supabase-advisor-gate / sketch-e2e `cache: "pnpm"`) left in
  `queue/` for the 02:30 run — zero-touch draft PR expected by morning.

## Live launchd batch test (PM session) — the op blocker, found and killed

`launchctl kickstart` of the real job surfaced the last permission blocker: plain
`op read` under launchd hangs forever and raises the 1Password desktop
authorization dialog (the "Ask for Permission" prompts the founder kept seeing),
even with the service-account token set — the op cache daemon defers to the
desktop app's system-auth session. Fix shipped in `run-work.sh`: `op --cache=false`
primary + `timeout 30` + one retry. Proven by three consecutive kickstarts:
hang (killed) → timeout+retry shipped **RestoreAssist draft PRs #1847 + #1848**
(both queued payloads) → final run clean, silent, zero prompts, exit 0.
Whole prepared queue is now shipped: UG #671/#672 fully green (all 9 checks incl.
E2E); RA #1847/#1848 with the changed workflows themselves already passing.
Rotation owed: the _NEXUS_AUDIT SA token leaked into a local session transcript
during diagnosis — rotate it.

## Queue discipline (the operating model)

Payloads are **prepared attended, applied unattended**. An attended session
verifies base file content, writes exact new file bytes + records base blob SHAs
in `meta.json`; the night runner refuses to apply on any drift. Agentic overnight
coding stays OFF (classifier-gated); tickets needing investigation are done
attended and converted to payloads.

## Corrections to prior plans

- prepared-fixes #1 as written was WRONG for Unite-Group: `cache: 'pnpm'` needs
  pnpm installed BEFORE setup-node; UG bootstrapped via corepack AFTER. Fix:
  `pnpm/action-setup@v6` pinned 9.15.0 (root package.json has no packageManager
  pin, so explicit version is required).
- RestoreAssist #1842/#1844 already MERGED; RA dependabot already existed.
- UNI-2333 mostly fixed by merged #665; residual `last_post_at` select vs
  migrations documented on the ticket — live-schema probe was classifier-blocked
  (prod read), needs attended run.
- Remaining CI-cache work filed as RA-7007 (pilot-canary/release-gate reorder +
  android-cet).

Related: [[2026-07-06-prepared-fixes]], [[2026-07-06-intelligence-backlog]],
`../Specs/nightly-autonomous-run/ARMING-RUNBOOK.md` (STATUS updated).

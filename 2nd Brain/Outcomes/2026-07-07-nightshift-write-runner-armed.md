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

## Live launchd batch test (PM session) — op is TCC-blocked, keychain is the design

`launchctl kickstart` of the real job surfaced the true blocker chain: under
launchd, the `op` binary freezes inside a kernel `open()` on a TCC-guarded path at
startup — regardless of `--cache=false`, isolated `--config`, or a valid service-
account token (diagnostics proved the token was present). macOS raises "access
data from other apps" dialogs (first pinned to Homebrew's unsigned gtimeout, then
to op) and re-prompts per run; founder Allow-clicks unblocked individual runs but
did not stick — early "--cache=false fixed it" conclusions were false positives
riding those clicks. Design outcome, wired into `run-work.sh`:
- **op and gtimeout are banned from the unattended path.**
- Token source is the **macOS login keychain** via Apple-signed
  `/usr/bin/security` (the mechanism claude's Max OAuth already uses headless);
  the store step is founder-run (the auto-mode classifier correctly blocked the
  agent from persisting credentials to .env or keychain itself).
- op remains only as an attended-context fallback.
Shipped through the pipeline during testing: **RestoreAssist draft PRs #1847 +
#1848** (via founder-click-unblocked runs) — the changed workflows themselves
passed CI. UG #671/#672 fully green (all 9 checks incl. E2E). Canary PR #673
opened+closed as a pipeline test. The 02:00 **checks runner passed its launchd
test clean** (2m20s, zero prompts, honest 2-repo report; the one red suite was a
stale local `node_modules` — synced, suite now 8/8). Final hands-off write proof
pending only the founder's keychain-store command. Rotation owed: the
_NEXUS_AUDIT SA token leaked into a local session transcript — rotate it.

## ZERO-TOUCH PROVEN (PM, final) — 100% hands-off

Founder stored the bot PAT in the macOS login keychain (one attended command);
the runner reads it via Apple-signed `/usr/bin/security`. Two consecutive real
`launchctl kickstart` runs then completed in **6 seconds each, zero dialogs,
zero founder actions**: canary draft PR UG #674 (opened + closed as proof) and
the live fix RA #1849. External corroboration for banning op from launchd:
[shell-plugins#606](https://github.com/1Password/shell-plugins/issues/606) (op
probes Apple Events unconditionally; TCC Allow can never stick for the Homebrew
binary) and [op-js#216](https://github.com/1Password/op-js/issues/216) (daemon
spawning hangs op on macOS 26 even with SA token). Also fixed in passing:
`.env` line-5 unquoted value; RestoreAssist emoji-guard break from #1846 (every
open PR's Quality Checks red) — token-swap fix shipped as draft #1849 through
the pipeline itself.

## RECURRENCE HARDENING (final pass, founder-directed "every time")

Deep-tested beyond kickstarts; every finding fixed and re-proven live:
- **Timer-fire proven**: StartCalendarInterval fired the full pipeline at its
  scheduled minute → draft PR UG #675 (opened + closed as proof). Kickstart ≠
  calendar trigger; both now tested.
- **zsh NULL_GLOB bug found+fixed**: empty-queue nights crashed exit-1 (unmatched
  `queue/*/` glob aborts zsh). `setopt NULL_GLOB`; idle heartbeat re-proven exit 0.
- **claude REMOVED from the night path**: the versioned claude binary raises a
  TCC dialog on every calendar-fired run (observed live twice; same
  unsigned-binary class as op). run-checks.sh now builds a deterministic report
  (ANSI-stripped grep of the captured test output) — final calendar-fired test
  17:08 completed exit 0, green counts, ZERO dialogs. op fallback also removed
  from run-work.sh. The night path now contains no binary that can prompt.
- **Environment audit**: pmset sleep=0, autorestart=1, keychain no-timeout, bot
  PAT non-expiring (header-verified). FileVault ON → no auto-login → power-cut
  reboot pauses nightshift until login; compensated with RunAtLoad=true on both
  agents (missed nights self-heal at login; drift-guards make re-runs safe).
- Emoji-guard fix #1849: all 8 checks green (Quality Checks gate unblocked).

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

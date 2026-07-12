# Hermes Wrapper Add-ons Complete — 2026-06-10 17:30 AEST

## Scope

Phill restarted/updated Hermes and asked to add the latest Hermes feature add-ons to the Unite-Group Mission Control wrapper, then finish the remaining wrapper completion tasks.

Docs loaded from local updated Hermes docs:

- Persistent Goals: `/goal`, `/subgoal`, `goals.max_turns`, `auxiliary.goal_judge`.
- Code Execution: `execute_code`, project/strict mode, timeout, max tool calls.
- Event Hooks: gateway hook manifests under `~/.hermes/hooks/<name>/HOOK.yaml`, plugin hooks, shell hooks.
- Batch Processing: `batch_runner.py`, JSONL datasets, checkpointed trajectory runs.

## Files changed

- `/Users/phillmcgurk/Unite-Group/src/app/api/command-center/hermes-dashboard/route.ts`
  - Added read-only add-on probes for Goals, Code Execution, Hooks, and Batch Processing.
  - Added local config/hook/source path probes without reading `.env` values.
  - Added gateway process fallback so the wrapper reports a live runner when `hermes cron status` text is stale but the gateway process exists.
- `/Users/phillmcgurk/Unite-Group/src/components/command-center/hermes-dashboard/HermesDashboardWrapper.tsx`
  - Added `Next add-ons` card row.
  - Added cards for Persistent Goals, Code Execution, Event Hooks, and Batch Processing.
- `/Users/phillmcgurk/Unite-Group/tests/unit/components/command-center/HermesDashboardWrapper.test.tsx`
  - Added fixture coverage and render assertions for the new add-on cards.

## Live wrapper API read-back

Local preview endpoint: `http://127.0.0.1:3020/api/command-center/hermes-dashboard`

Verified returned:

- Dashboard: `live`, HTTP status endpoint reachable at `127.0.0.1:9119`.
- Cron: `live`, `gatewayProcessCount=1`, `activeJobs=15`; note says Hermes cron status text is stale/degraded but an OS gateway process exists.
- Kanban: `live`, board `unite-group`, `33` tasks.
- Context: `live`, 2nd-brain markdown files `1520`, Tailscale `live`, `3` online peers.
- Add-ons: `live`
  - Goals: `20 turns`.
  - Code Execution: `project · 50 calls`.
  - Hooks: `2 hooks` (`telegram-aq-decision-bridge`, `telegram-status`).
  - Batch Processing: `batch_runner.py` present.

## Verification

- RED check was observed first: wrapper test failed on missing `Next add-ons` UI.
- Focused wrapper test passed.
- Focused command-center test set passed: 5 suites, 16 tests.
- `npm run type-check` passed.
- `git diff --check` passed for the modified wrapper files.
- Local preview API returned the live add-on payload above.
- Hermes config was migrated from version `28` to current `29` after the update; backup: `/Users/phillmcgurk/.hermes/config.yaml.bak-pre-v29-20260610-172523`.
- R1 delegation cost controls remained intact after migration: `openai-codex / gpt-5.4-mini`, low reasoning, 30 iterations, 3 children, flat depth, orchestrators disabled.

## Boundaries

- No deployment, merge, PR mutation, production DB write, or secret read was performed.
- The wrapper remains read-only and does not expose `.env` or credential values.
- Hermes gateway launchd still has macOS management weirdness after update, but Mission Control now reports the actual OS gateway process fallback instead of falsely showing the wrapper as blocked.

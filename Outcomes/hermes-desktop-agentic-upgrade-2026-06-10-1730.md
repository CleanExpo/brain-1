# Hermes Desktop Agentic Upgrade Outcome — 2026-06-10 17:30

## Result
Completed the safe first Hermes Desktop agentic upgrade batch locally.

## Docs captured
Fetched current docs from https://hermes-agent.nousresearch.com/docs/ for:
- Desktop
- Web Dashboard
- Dashboard Extensions
- Kanban
- Cron
- Delegation
- Persistent Goals
- Code Execution
- Hooks
- Batch Processing

## Desktop upgrade delivered
Added a new **Agentic** section to Desktop Command Center.

The panel now maps Hermes' docs-backed agentic surfaces:
- Kanban board
- Subagent delegation
- Persistent goals
- Cron loops
- Code execution
- Event hooks
- Batch processing
- Dashboard extensions

Each capability card includes:
- surface labels: desktop / dashboard / CLI / API / filesystem
- automation role
- next best action
- docs path
- safe Desktop route button when an existing surface is available

## Files changed
Hermes repo (`/Users/phillmcgurk/.hermes/hermes-agent`):
- `apps/desktop/src/app/command-center/agentic-capabilities.ts` — new docs-backed capability inventory
- `apps/desktop/src/app/command-center/agentic-capabilities.test.ts` — new unit coverage
- `apps/desktop/src/app/command-center/index.tsx` — new Agentic panel UI
- `apps/desktop/src/app/command-palette/index.tsx` — Agentic Command Center entry
- `apps/desktop/src/app/shell/hooks/use-overlay-routing.ts` — accepts `?section=agentic`
- `apps/desktop/src/i18n/types.ts`
- `apps/desktop/src/i18n/en.ts`
- `apps/desktop/src/i18n/zh.ts`
- `apps/desktop/src/i18n/zh-hant.ts`
- `apps/desktop/src/i18n/ja.ts`

Plan artifact:
- `2nd-brain/Plans/hermes-desktop-agentic-upgrade-plan-2026-06-10-1730.md`

## Verification
Passed:
- RED first: focused Vitest failed before helper existed.
- GREEN: `npm run test:ui -- src/app/command-center/agentic-capabilities.test.ts` — 2 tests passed.
- `npm run lint` — passed; full Desktop ESLint is now clean.
- `npm run type-check` — passed.
- `npm run test:ui` — passed; 78 files / 536 tests.
- Focused regression tests passed for Command Center agentic capabilities, gateway boot recovery, prompt actions, composer actions, streaming reasoning, pane shell, model settings, and toolset config.
- `git diff --check` — passed.
- `npm run build` — passed; Vite built production assets and `assert-dist-built` passed.
- Built bundle readback confirmed the new Agentic map / Kanban docs strings are present.

Cleanup notes:
- Added Vitest include/exclude config so `npm run test:ui` only runs renderer source tests and ignores packaged `build/`, `release/`, and Electron Node TAP tests.
- Fixed lint-only import/order/curly/hook dependency issues surfaced by the full Desktop lint run.
- Fixed two real regression paths: prolonged gateway reconnect failure now raises the recovery overlay, and fresh prompt submits clear stale interrupted state after attachment sync.

## Boundaries
No deploy, PR, merge, DB write, cron mutation, external account/vendor, or production environment change was performed.

## Next safe lanes
1. Add live Desktop read-only probes for Kanban / Goals / Hooks / Batch when endpoint coverage is available.
2. Add safe prompt-template launchers that prefill composer text instead of executing automatically.
3. Add portfolio Kanban rollup for Unite-Group / NRPG / CARSI / Synthex / ATO-APP / CCW / ITR Button / RestoreAssist.
4. Add dashboard-extension bridge cards for Mission Control without making Desktop a write-heavy admin panel.

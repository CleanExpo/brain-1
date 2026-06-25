# Hermes Desktop Live Kanban Adapter Outcome

Status: completed local Desktop batch
Date: 2026-06-10 18:21
Scope: `/Users/phillmcgurk/.hermes/hermes-agent/apps/desktop`

## What changed

Wired the Command Center -> Agentic Portfolio Kanban Rollup to a read-only live Kanban adapter.

The UI now:

- Calls the existing dashboard plugin route: `/api/plugins/kanban/board?board=unite-group`
- Parses live board columns/tasks safely
- Merges matching live tasks into the eight portfolio project cards
- Shows live source status, board slug, live task count, latest event id, and matched task id/status/assignee
- Keeps a refresh button named `Refresh live board`
- Falls back to the static rollup if the live route is unavailable or malformed

## Safety boundaries

The adapter is read-only by design.

Allowed verb list is fixed to `['list']`.

No dispatch, assign, complete, unblock, archive, deploy, DB write, PR mutation, merge, external sync, credential read, or production action was added or performed.

Blocked lanes remain blocked. Data-required lanes remain data-required even if a related task is done.

## Files changed

- `apps/desktop/src/app/command-center/portfolio-kanban-rollup.ts` — live adapter parser/merger plus static fallback
- `apps/desktop/src/app/command-center/portfolio-kanban-live-adapter.test.ts` — RED/GREEN adapter coverage
- `apps/desktop/src/app/command-center/index.tsx` — Agentic panel live refresh state and live task display
- `apps/desktop/src/hermes.ts` — read-only `getKanbanBoard()` API wrapper

## Source grounding

Read/used:

- `website/docs/user-guide/features/kanban.md`
- `plugins/kanban/dashboard/plugin_api.py` showing `GET /board`, mounted at `/api/plugins/kanban/`
- Existing Desktop `window.hermesDesktop.api` pattern in `src/hermes.ts`
- Existing rollup/outcome artifacts and live board state

Live board proof:

- `hermes kanban --board unite-group list --json` returned `33` tasks
- Confirmed live matches:
  - Unite-Group `t_171d371f` blocked
  - ATO-APP `t_e0ef4656` blocked
  - RestoreAssist `t_f9d5340a` blocked
  - ITR Button `t_3edbce82` done

## Verification

TDD:

- RED: `npm run test:ui -- src/app/command-center/portfolio-kanban-live-adapter.test.ts` failed first because `buildPortfolioKanbanLiveRollup` / `getLivePortfolioKanbanRollup` did not exist.
- GREEN: focused tests passed after implementation.

Passed validation:

- `npm run test:ui -- src/app/command-center/portfolio-kanban-live-adapter.test.ts src/app/command-center/portfolio-kanban-rollup.test.ts src/app/command-center/agentic-capabilities.test.ts` — passed: 3 files / 9 tests
- `npm run lint` — passed
- `npm run type-check` — passed
- `npm run test:ui` — passed: 80 files / 543 tests
- `git diff --check` — passed
- `npm run build` — passed; Vite production build and `assert-dist-built` passed
- Built bundle readback confirmed: `Refresh live board`, `Live board`, `/api/plugins/kanban/board`, `allowedVerbs`, and `Live board task` are present

## Note

A direct system-Python import of `plugins.kanban.dashboard.plugin_api` failed because that Python environment lacked `python-multipart`; this did not block the Desktop adapter because the actual running dashboard backend owns that dependency path, and live board proof was taken through the read-only Hermes Kanban CLI.

## Next safe batch

Add a compact drawer/detail view for a matched live task that only reads details from `/api/plugins/kanban/tasks/:id` and never exposes mutation controls.

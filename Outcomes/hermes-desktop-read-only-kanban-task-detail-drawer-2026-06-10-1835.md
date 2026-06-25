# Hermes Desktop Read-Only Kanban Task Detail Drawer Outcome

Status: completed local Desktop batch
Date: 2026-06-10 18:35
Scope: `/Users/phillmcgurk/.hermes/hermes-agent/apps/desktop`

## What changed

Added a read-only task detail drawer to the Command Center -> Agentic Portfolio Kanban Rollup.

The UI now:

- Shows `View read-only details` for matched live Kanban tasks
- Opens a right-side drawer labelled `Read-only live task detail`
- Reads task details from `/api/plugins/kanban/tasks/:id?board=unite-group`
- Displays task id, status, assignee, body, latest worker summary, comment/run/event/link counters, created timestamp, and priority where available
- Shows safe loading/error states
- Keeps the previous static rollup fallback intact

## Safety boundaries

The drawer is read-only by design.

Task detail allowed verb list is fixed to `['show']`.

No assign, block, unblock, complete, archive, dispatch, deploy, DB write, PR mutation, merge, external sync, credential read, or production action was added or performed.

The drawer copy explicitly says it has no assign/block/unblock/complete/archive/dispatch controls.

## Files changed

- `apps/desktop/src/app/command-center/portfolio-kanban-rollup.ts` — task-detail parser, read-only detail model, error fallback, `getLivePortfolioKanbanTaskDetail()`
- `apps/desktop/src/app/command-center/portfolio-kanban-task-detail.test.tsx` — RED/GREEN adapter and drawer tests
- `apps/desktop/src/app/command-center/index.tsx` — live task detail drawer state, trigger button, display component
- `apps/desktop/src/hermes.ts` — read-only `getKanbanTaskDetail()` API wrapper

## Source grounding

Read/used:

- `plugins/kanban/dashboard/plugin_api.py` `GET /tasks/{task_id}` response shape: `task`, `comments`, `events`, `attachments`, `links`, `runs`
- `hermes_cli/kanban_db.py` `Task` dataclass fields
- Existing Desktop `Sheet` component pattern
- Existing `window.hermesDesktop.api` pattern in `src/hermes.ts`

Live detail proof:

- `hermes kanban --board unite-group show t_171d371f --json` returned:
  - task `t_171d371f`
  - status `blocked`
  - comments `0`
  - events `3`
  - runs `0`

## Verification

TDD:

- RED: `npm run test:ui -- src/app/command-center/portfolio-kanban-task-detail.test.tsx` failed first because `buildPortfolioKanbanTaskDetail`, `getLivePortfolioKanbanTaskDetail`, and the drawer did not exist.
- GREEN: the same test passed after implementation.

Passed validation:

- `npm run test:ui -- src/app/command-center/portfolio-kanban-task-detail.test.tsx src/app/command-center/portfolio-kanban-live-adapter.test.ts src/app/command-center/portfolio-kanban-rollup.test.ts src/app/command-center/agentic-capabilities.test.ts` — passed: 4 files / 13 tests
- `npm run lint` — passed
- `npm run type-check` — passed
- `npm run test:ui` — passed: 81 files / 547 tests
- `git diff --check` — passed
- `npm run build` — passed; Vite production build and `assert-dist-built` passed
- Built bundle readback confirmed: `Read-only live task detail`, `View read-only details`, `/api/plugins/kanban/tasks/`, and `Close task detail` are present

## Next safe batch

Add a compact read-only filter/grouping control for the portfolio rollup: status filter, live-only toggle, and stale/blocked counters. No mutation controls.

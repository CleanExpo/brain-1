# Senior PM Continuous Conductor Loop

## Cadence

- Fast local status pulse: every supervisor tick.
- Queue refill: when queue drops below threshold or a coverage refresh changes priorities.
- Deep forward-planner expansion: daily or after a major project state change.
- Board packet generation: only at true hard gates.

## Inputs

- Project DoD registry and coverage reconciler output.
- forward-planner branches and validated plans.
- Mission Control queue and worker registry.
- Dashboard/evidence/audit feeds.
- Senior PM Autopilot rule.
- BLOCKED-OP lane status.
- GitHub PR/check state when operating in approved PR scope.

## forward-planner usage

The conductor uses forward-planner to keep a rolling 15–20 action board. Planner output is not itself completion. It becomes queue candidates only when each action has:

- business value;
- friction/gap;
- bounded scope;
- executable oracle;
- evidence requirement;
- stop gate classification.

## Coverage reconciler usage

Coverage gaps are the backlog source of truth. A missing DoD requirement becomes a job candidate before a nice-to-have implementation does. Projects below threshold outrank already-green projects.

## How gaps become jobs

1. Read missing/failed/blocked requirements.
2. Classify probe type and gate boundary.
3. If safe local and executable, emit a builder job candidate.
4. If human/OP/Supabase/psql/prod/deploy/secrets/browser gate appears, park as blocked with reason.
5. Record dry-run job emission before real enqueue.

## Maintaining next 15–20 actions

The conductor keeps the board full by mixing:

- top DoD gaps;
- stale claim cleanup;
- dashboard/evidence refresh;
- clean-context review tasks;
- test/oracle hardening;
- PR follow-up under green gates;
- Board packets for blocked gates.

## Board gates

Generated when the smallest next useful action requires authority for:

- merge;
- deploy;
- production DB/migration;
- sandbox DB/Supabase/psql;
- OP/1Password;
- secrets;
- browser/Computer Use;
- external communication/publishing/payment/claims/orders;
- new vendor.

## Blocked lanes

Blocked lanes stay visible but are not retried blindly. Current rule:

- Sandbox voice migration remains `BLOCKED-OP` until 1Password CLI auth is green.
- Token path is not retried.

## Keeping the board full

When one batch completes, the conductor ranks safe local next batches and starts the highest-value one unless a true authority gate is reached.

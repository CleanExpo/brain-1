# Atomic Work Claim Design

## Objective

Allow Mac mini and PC workers to run the backlog continuously without duplicate work, parallel writes to the same ticket/repo, or false completion.

## Claim states

- `queued`: available for claim.
- `claim_pending`: available for claim after refill/reaper.
- `claimed`: one worker owns an active lease.
- `blocked_diagnostic_required`: needs diagnostic gate.
- `blocked_human_approval_required`: needs Board/human approval.
- `blocked_no_oracle`: no executable oracle, cannot be claimed.
- `completed`: evidence-backed complete.
- `dead_letter`: failed too many times; cannot be claimed.

## Machine IDs

Each worker record should include:

- worker_id;
- machine_id;
- machine_role (`mac-mini-supervisor`, `pc-builder`, `research-bi-worker`, etc.);
- current_task_id;
- heartbeat timestamp;
- allowed agent types.

## Claim flow

1. Worker asks for a task.
2. Runtime preflight validates session/scopes/gates.
3. Claim state machine locks the queue.
4. It reads task state, rejects non-claimable statuses, writes lease fields, and releases lock.
5. Audit record captures lock strategy, worker, lease, and result.

## Stale lease handling

A claim has:

- claim_lease_id;
- claim_lease_worker_id;
- claim_lease_start_at;
- claim_lease_expires_at;
- claim_retry_count.

If current time exceeds `claim_lease_expires_at`, the stale-lease reaper can move the task back to `claim_pending` or `dead_letter` depending retry count.

## Collision prevention

The shared `claim_state_machine.py` is the only queue mutation path for claim. A cross-platform lock prevents two workers from winning the same task. The CAO dry-run proof writes a fixture task and demonstrates:

- Mac mini supervisor claim succeeds.
- PC worker second claim is refused.
- final queue owner remains the first worker.
- live task queue is untouched.

## Evidence required

Each claim/completion must preserve:

- claim result JSON;
- task ID and worker ID;
- lease fields;
- lock strategy;
- command/test output;
- evidence ledger entry;
- completion audit record;
- dashboard refresh.

## No parallel writes to same ticket/repo

A task touching a repo/ticket must declare its target. The queue refill layer must not enqueue two claimable jobs with the same mutable target unless both are explicitly read-only. If duplicate target appears, later jobs become `blocked_collision_risk` until first job completes or expires.

## Local dry-run prototype

Implemented in:

- `continuous_agentic_ops_atomic_claim_dry_run.py`
- proof output: `outputs/continuous_agentic_ops/atomic_claim_dry_run_proof.json`
- test: `test_continuous_agentic_ops_supervisor.py`

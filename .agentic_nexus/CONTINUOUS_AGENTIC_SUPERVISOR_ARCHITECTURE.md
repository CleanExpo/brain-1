# Continuous Agentic Supervisor Architecture

## Roles

### Mac mini supervisor role

The Mac mini is the always-on conductor node. It does not directly perform unsafe production actions. It:

- reads DoD registry and coverage results;
- reads dashboard/evidence/audit state;
- refills the local queue with safe, bounded work;
- monitors queue size, stale claims, blocked gates, worker health;
- runs local-only status refreshes;
- escalates to the Board when a hard gate appears.

### PC worker role

The PC is a disposable high-throughput worker body. It:

- claims exactly one job at a time;
- receives only its scoped task context;
- writes only approved local artifacts/evidence;
- cannot route work peer-to-peer;
- cannot mark a project done without DoD coverage evidence;
- cannot merge/deploy/touch production DB/secrets/OP/Supabase.

### Senior PM conductor role

The Senior PM is the business-priority layer. It:

- keeps the board full;
- ranks gaps by business value, friction removed, and hard-gate importance;
- uses forward-planner to maintain next 15–20 actions;
- parks blocked lanes rather than spinning;
- generates Board decision packets at true authority gates.

## Loops

### Queue refill loop

1. Read Project DoD registry and coverage dashboard.
2. Identify projects below threshold.
3. Rank missing/blocked/failed requirements globally.
4. Emit dry-run job proposals first.
5. Only enqueue real safe-local jobs when they have executable oracles and no prohibited boundary.

### Atomic claim loop

1. Worker requests a task.
2. Shared claim state machine obtains local file lock.
3. Task must be `queued` or `claim_pending`.
4. Lease fields are written atomically.
5. Any competing worker receives a structured refusal.
6. Stale leases are surfaced for reaper/retry handling.

### Builder loop

1. Builder receives one claimed job and scoped context.
2. Builder reads before writing.
3. Builder runs safe local implementation only.
4. Builder runs focused validation.
5. Builder writes evidence and completion packet.

### Reviewer loop

1. Reviewer starts from clean context.
2. Reviewer receives diff, artifacts, command outputs, and evidence ledger pointers.
3. Reviewer checks DoD coverage, test outputs, safety invariants, and false-completion language.
4. Reviewer can request changes, block PR, or mark ready for human gate.

### PR/evidence/human merge gate

- PR creation is allowed when batch scope and green-gate conditions are satisfied.
- Merge is a separate hard gate unless standing policy or explicit Board authority covers it.
- Deploy remains prohibited unless separately authorised.
- Production DB remains prohibited unless separately authorised.

### Coverage refresh loop

1. Run executable DoD probes.
2. Reconcile coverage without counting UNKNOWN as done.
3. Update next-lowest project.
4. Emit missing-work jobs.

### Dashboard loop

1. Generate `dashboard/latest_continuous_agentic_ops_status.json`.
2. Write dry-run job emission JSON.
3. Regenerate `DASHBOARD_STATUS_SUMMARY.md`.
4. Append evidence and audit records.

## Stop gates

Stop immediately at:

- OP/1Password auth requirement;
- Supabase or psql requirement;
- production DB/migration;
- deployment/promotion;
- secrets;
- browser automation or Computer Use;
- email, Stripe/payments, claims/orders;
- public publishing;
- new vendor;
- destructive action;
- no executable oracle;
- clean-context reviewer blocks completion;
- human/Rana merge gate.

# CAO Clean Branch Packaging Preflight

Reviewer: Phill McGurk
Reviewer role: Founder / Board / Unite-Group Nexus product owner
Board decision: approve_clean_branch_packaging_for_continuous_agentic_ops_supervisor
Branch: `feat/continuous-agentic-ops-supervisor`
Worktree: `/Users/phillmcgurk/2nd-brain-cao-clean`
Base: `origin/main` at `1303e64fd34cb261b3c89f4cb9a1afab42c8591b`

## Current dirty worktree reason

The primary `/Users/phillmcgurk/2nd-brain` worktree contains a large pre-existing Agentic Nexus backlog, including modified tracked queue/dashboard/audit files and many untracked phase/result artifacts. The previous CAO batch correctly stopped at `push_blocked_with_evidence` because committing from that worktree would risk sweeping unrelated local operations into the PR.

## Clean branch/worktree strategy

1. Fetch `origin/main`.
2. Create sibling clean worktree `/Users/phillmcgurk/2nd-brain-cao-clean` on branch `feat/continuous-agentic-ops-supervisor` from `origin/main`.
3. Treat the dirty main worktree as read-only source material.
4. Copy only approved CAO artifacts.
5. Apply only the minimal dashboard generator hunk required to read/render CAO status.
6. Validate in the clean worktree.
7. Stage only CAO-scoped files, commit, push, and create a PR.
8. Do not merge or deploy.

## Allowed files

Approved CAO artifacts:

- `.agentic_nexus/CONTINUOUS_AGENTIC_OPERATIONS_ASSIMILATION.md`
- `.agentic_nexus/CONTINUOUS_AGENTIC_SUPERVISOR_ARCHITECTURE.md`
- `.agentic_nexus/EXECUTABLE_DOD_PROBE_ROADMAP.md`
- `.agentic_nexus/ATOMIC_WORK_CLAIM_DESIGN.md`
- `.agentic_nexus/SENIOR_PM_CONTINUOUS_CONDUCTOR_LOOP.md`
- `.agentic_nexus/CLEAN_CONTEXT_REVIEWER_DESIGN.md`
- `.agentic_nexus/CONTINUOUS_AGENTIC_OPERATIONS_RESULTS.md`
- `.agentic_nexus/continuous_agentic_ops_supervisor.py`
- `.agentic_nexus/continuous_agentic_ops_atomic_claim_dry_run.py`
- `.agentic_nexus/test_continuous_agentic_ops_supervisor.py`
- `.agentic_nexus/dashboard/latest_continuous_agentic_ops_status.json`
- `.agentic_nexus/outputs/continuous_agentic_ops/dry_run_job_emissions.json`
- `.agentic_nexus/outputs/continuous_agentic_ops/atomic_claim_dry_run_proof.json`
- Minimal `.agentic_nexus/generate_dashboard_status_feed.py` CAO status/dashboard hunk only.

Packaging docs/results created by this batch:

- `.agentic_nexus/CAO_CLEAN_BRANCH_PACKAGING_PREFLIGHT.md`
- `.agentic_nexus/CAO_CLEAN_BRANCH_VALIDATION_RESULTS.md`
- `.agentic_nexus/CAO_CLEAN_BRANCH_SCOPE_AUDIT.md`
- `.agentic_nexus/CAO_CLEAN_BRANCH_PACKAGING_RESULTS.md`

## Explicitly excluded files/patterns

- Existing unrelated `.agentic_nexus/PHASE7_*` backlog files.
- Existing unrelated `.agentic_nexus/SANDBOX_VOICE_MIGRATION_*` files.
- Existing unrelated `.agentic_nexus/OP_TOKEN_*` files.
- Existing unrelated `.agentic_nexus/.live_state_*` snapshots/locks.
- Existing unrelated `.agentic_nexus/audit/*.jsonl` except this batch does not stage audit append files unless a scoped CAO packaging audit file is explicitly created.
- Existing unrelated `.agentic_nexus/evidence/*.jsonl` except this batch does not stage ledger append files unless a scoped CAO packaging evidence file is explicitly created.
- Existing unrelated `Outcomes/`, `Sources/`, `Decisions/`, and research-ingest files.
- Any OP/1Password, Supabase, psql, production DB, deployment, live runner, browser automation, Computer Use, email, Stripe/payment, claims/orders, or public publishing file/action.

## Stop conditions

Stop and report blocked if:

- The clean worktree is not clean at creation.
- The branch is not based on `origin/main`.
- Copying approved CAO files requires pulling unrelated backlog files.
- The dashboard generator hunk cannot be applied without unrelated changes.
- Focused CAO tests fail.
- Atomic claim dry-run proof fails.
- Dashboard generation fails.
- `git diff --check` fails on scoped changes.
- Git auth blocks push/PR creation.
- Any prohibited OP/Supabase/psql/prod/deploy/secrets/external/browser/Computer Use/payment/email/claim/publish action becomes necessary.

## Safety rendering

- deployment occurred: no
- production DB touched: no
- secrets exposed: no
- OP/1Password retried: no
- Supabase touched: no
- external execution enabled: no
- live runner enabled: no
- BLOCKED-OP touched: no

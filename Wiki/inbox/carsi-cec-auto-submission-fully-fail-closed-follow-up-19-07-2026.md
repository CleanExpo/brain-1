---
title: CARSI CEC auto-submission fully fail-closed follow-up — 19/07/2026
created: 2026-07-19
source: capture
---

Follow-up implementation closing the residual blockers found in the independent review of CARSI PR #641.

Local branch: fix/iicrc-cec-eligibility-fail-closed
Commit: 09eb0b4f642845099734de3b004f5e72ae90194e

Changes:
- Automated and manual IICRC CEC submission eligibility now requires a confirmed approved entry in data/seed/cec-approvals.json.
- Positive database cecHours and non-empty iicrcDiscipline are no longer treated as approval.
- forceSend continues to bypass the global auto-submit setting but cannot bypass course approval.
- LMS catch-all course-context endpoint no longer infers/defaults IICRC discipline or emits an invented IICRC training pathway from a slug; it returns empty context.
- .env.example now documents fail-closed opt-in and registry prerequisite.
- Added regression tests for registry-only eligibility and empty course context.

Exact-commit verification:
- Focused tests: 30/30 passed.
- Full unit: 852/852 passed across 122 files.
- Type-check passed.
- Lint passed with 0 errors; one unrelated existing warning in FloatingChat.tsx.
- check:cec, check:iicrc-terminology, check:iicrc-compliance passed.
- Full e2e: feature branch and untouched origin/main produced the identical environment-dependent result (27 passed, 11 failed, 7 not run) due missing local DB/auth/Stripe configuration. No changed-route failure.
- Worktree clean.
- Not pushed, merged or deployed.

---
title: CARSI PR 641 independent release-safety review — 19/07/2026
created: 2026-07-19
source: capture
---

Independent read-only review of CleanExpo/CARSI PR #641 against current main on 19/07/2026.

Immutable evidence:
- PR head: c7be5dfacc2186850660ee0f13ba71f16d8b46a1
- PR base: 1362feaee5f425a01ee78075b4bd09aa0429f93b
- Squash merge on main: b265f6de6eb29be41b90be0f8a86473ee6a39861
- Current reviewed origin/main: ccd01c810c8f (full SHA available in repo)
- The two PR files are unchanged between PR head, squash merge, and current main.

Risk verification:
- At base SHA, with IICRC_CEC_AUTO_SUBMIT unset, isIicrcCecAutoSubmitEnabled() returns true.
- Newly gated completion invokes processIicrcCecSubmissionForEnrollment without forceSend.
- The send path addresses the default recipient renewals@iicrcnet.org.
- Therefore the reported default-on risk was real.

Fix verification:
- Exact PR head: focused config suite 19/19 passed.
- Current main: config + enrollment completion gate 25/25 passed.
- check:iicrc-terminology, check:iicrc-compliance passed; check:cec passed and reports 0 approvals.

Verdict:
- PR #641 change itself is safe and correctly fail-closed; no blocker to releasing this fix.
- Do not enable IICRC_CEC_AUTO_SUBMIT in production yet. Existing unrelated blocker: course eligibility accepts any positive DB cecHours or any non-empty iicrcDiscipline without requiring data/seed/cec-approvals.json; current approval registry has 0 entries. Also app/api/lms/[[...path]]/route.ts infers/defaults an IICRC discipline to WRT.
- Operational verification remains required that deployed environment does not explicitly set a truthy auto-submit value (true/1/yes/on).
- .env.example is stale: says set false to disable and shows a commented true example; update to document fail-closed opt-in.
- No merge or deployment performed.

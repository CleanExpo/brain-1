---
title: RestoreAssist RA-7091 exact-candidate review — 25/07/2026
created: 2026-07-25
source: capture
---

# RestoreAssist RA-7091 exact-candidate review — 25/07/2026

## Decision
Preserve and advance the no-new-spend TypeScript contract slice for native Apple RoomPlan/ARKit LiDAR. Matterport remains prohibited. Do not claim survey-grade or millimetre accuracy. RA-7090 remains the prerequisite for exact-stored-byte, signing and custody claims.

## Verified candidate
- Branch: `overnight/ra-7091-roomplan-slice-20260724`
- Base: `49514c2c4458d5969f0e7df71c1e5c74336ba65c`
- Head: `77f8dfc260f6f1389155aac2cb6f05c692cf00b7`
- 4 commits / 7 files: plan delta, non-finite converter guard, fail-closed native-iOS capability resolver, reason-preserving manual fallback.
- Reconstructed RED against immediate parents: converter 1 expected failure; capability seam expected missing-module failure; fallback integration 4 expected contract failures.
- GREEN: 3 files / 37 tests. Relevant regression: 26 files / 275 tests. `pnpm type-check`, changed-file ESLint and committed-range diff hygiene passed.
- Exact-candidate aggregate SHA-256: `bf66e17b75c70b0b7417ab3d2353cf38be2538d8a0cd1174f81d0ca4bee1d2bd`.
- Standalone Codex read-only review: PASS, zero findings, session `019f957f-8213-7d61-8100-19c4393b1b4b`; manifest valid before and after review.
- Branch remote read-back matched exact HEAD.

## Visibility and blocker
Committed and pushed; no PR, merge or deployment. Repository rules prohibit autonomous PRs to `main`. `origin/sandbox` is materially divergent (104 sandbox-only / 1070 candidate-side commits; comparison roughly 3,252 files), so a branch→sandbox PR would be unsafe full-tree noise. Fresh Claude invocation was not made because `claude auth status --text` exposed only `ANTHROPIC_AUTH_TOKEN`; under the no-new-cost gate that route is ambiguous and fails closed.

## Remaining gates
Approved native Swift capacity; scanner/Capacitor bridge; supported and unsupported device validation; offline queue; technician correction; stable room links; report/portal rendering; complete manual fallback; RA-7090; compliant PR/CI; merge/deploy.

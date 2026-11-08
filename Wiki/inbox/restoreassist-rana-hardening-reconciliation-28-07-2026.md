---
title: RestoreAssist Rana hardening reconciliation — 28/07/2026
created: 2026-07-28
source: capture
---

# RestoreAssist — Rana hardening reconciliation (28/07/2026)

## Verified current code/CI evidence
- Rana's invoice, homeowner JWT/auth-route, and split-screen onboarding commits (27/07) are all ancestors of live CleanExpo/RestoreAssist main at 23b863f50e60c2b8ab20403b13f496c23f90a9d9.
- RA-7096 GST variation fix: 3b0909f0 + 29a73060; dedicated GST-free regression test added.
- RA-7097 atomic invoice variation creation fix: 58910142.
- Homeowner portal JWT/auth-route commits: 2be138f5, 14385987, 8ebf8831, 7a79e065.
- Onboarding visual redesign: c6906abe.
- Latest GitHub production-smoke checks are successful. This is not fresh authenticated E2E or a live financial workflow proof.

## Unresolved or owner-gated
- RA-7075: portal namespace/revocation decision and seeded acceptance environment remain the security boundary prerequisite.
- RA-6955 remains In Progress (email DNS/inbound support).
- RA-6678 remains In Progress (ABR production credential).
- RA-6722 remains Todo (leaked-password protection).
- RA-6934 comments record a historical RAG population completion; do not represent the old credential label as current evidence without a fresh provider check.

## Linear reconciliation
- Added contemporaneous merged-code/CI evidence comments to RA-7096 and RA-7097.
- Created RA-7100: Client Confidence Hub — foundation, document centre and recovery hardening. It is blocked by RA-7075, relates to the three external gates, and defines evidence required before production-ready claims.

## Claude coordination
- A live Claude CLI process was found in Unite-Group worktree feat/uni-mission-control-m1-source-resolver at 7e37cf5, not RestoreAssist. Its terminal transcript is not available through Codex; do not infer it is acting on the RestoreAssist plan.

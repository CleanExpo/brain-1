---
type: outcome
component: nexus-mission-control
status: remediation
created: 2026-07-17
linear_epic: UNI-2246
---

# Mission Control Phase 1 — Linear plan locked

## What was done

Reconciled the shipped Nexus Mesh, lane-orchestrator, provider-usage and founder command-centre capabilities against the live Unite-Group Linear board and repository specifications. Reframed UNI-2246 around one checkable milestone: a seven-day, three-computer control proof before any CCW/CRM revenue automation.

Created the missing review-gated backlog UNI-2403–UNI-2415 and rewrote UNI-2246 with a dependency-ordered 20-move execution map. Updated UNI-2247 to the verified three-machine enrolment state. Closed stale implementation ticket UNI-2339 as Done with merged-PR evidence.

## Evidence

- Linear epic: [UNI-2246](https://linear.app/unite-group/issue/UNI-2246/nexus-mission-control-3-machine-cli-fleet-and-seven-day-control-proof)
- New work: UNI-2403 through UNI-2415 in the Unite-Group project, all Backlog and review-gated.
- Existing prerequisites: UNI-2208, UNI-2247, UNI-2228, UNI-2299 and UNI-2344. UNI-2365 was resolved by the 16/07 credential cull and is not a blocker.
- Shipped substrate reused: UNI-2248/2249, UNI-2301/2302/2303, UNI-2146, UNI-2305, UNI-2338 and UNI-2339.
- Repository specifications: `docs/specs/2026-07-11-unite-group-nexus-finalisation.spec.md`, `docs/specs/2026-06-30-nexus-os-completion-spec.md`, `docs/specs/2026-06-25-lane-orchestrator-design.md`, and `apps/web/docs/superpowers/specs/2026-07-09-crm-mission-control-system-of-action-design.md`.
- Live `operator_agent_presence` check on 2026-07-17: MacBook last seen 2026-07-16; Mac mini last seen 2026-07-02; Windows had no presence row.
- No repository files were changed in `/Users/phill-mac/Unite-Group`; its pre-existing dirty branch was left untouched.

## Locked win condition

For seven continuous days, the one founder command centre safely operates Claude Code, Codex and Hermes across the MacBook, Mac mini and Windows desktop using subscription plans by default, with live tool/output visibility, acknowledged controls, durable recovery, complete evidence, deterministic plan routing and zero unauthorised L3 action.

Phase 2 revenue automation stays closed until UNI-2415 passes.

## Phase 1 implementation evidence — 17/07/2026

- Review-gated PR: [#878](https://github.com/CleanExpo/Unite-Group/pull/878), exact head `e691282f29a8e033c219edcbc85bb3102ab1ecfd`.
- Five exact-head review blockers were fixed regression-first: provider-picker availability, strict mission payload validation, Codex end-of-options isolation, settlement ownership ordering, and process-group descendant reaping.
- Exact local gate: 123/123 tests passed.
- Deterministic stress gate: 10/10 runs and 1,230/1,230 tests passed.
- Process supervision repeated 3/3 with 132/132 tests and zero residual processes.
- TypeScript, scoped ESLint, production build and diff integrity passed.
- Full workspace result: 704 passed with the same eight unrelated baseline failures.
- GitHub CI, Playwright, CodeRabbit and both Vercel checks pass on the exact head.
- Independent exact-current review failed on the reviewed head with eight high, one medium and one low finding across authentication, secret handling, gateway selection/response validation, stop validation/reconciliation, and cross-platform process containment.
- Merge remains blocked pending remediation, fresh verification and CI, fresh exact-current independent PASS reviews, and Phill's explicit `approve PR-878`.
- Scope remains Phase 1 / Slice A. UNI-2414 and UNI-2415 remain outside this merge.

## Still missing

- Validate/provision the Max-plan pool (UNI-2208).
- Restore fresh Mac mini presence and enrol Windows (UNI-2247).
- Implement and verify UNI-2403–UNI-2414.
- Run UNI-2415 for seven continuous days.

## Approval boundary

This session authorised backlog shaping and reversible Linear hygiene only. No build, merge, deployment, production database mutation, credential handling, spend, external publishing or destructive action was authorised.

## Next action

Run the dependency chain from UNI-2208 and UNI-2247 into UNI-2403. Keep UNI-2406 redaction and UNI-2409 tool-boundary security tests mandatory. Related operating doctrine: [[nexus-operating-model]], [[exit-thesis]], [[operational-priorities-q2-2026]], [[verified-data-plane-2026-07-16]].

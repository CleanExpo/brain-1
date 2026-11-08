---
title: RestoreAssist PR 1975 Unit Failure Triage 2026-07-17
created: 2026-07-17
updated: 2026-07-17
type: query
tags: [agent-engineering, nexus, ci, security]
sources:
  - ../../Outcomes/work-discovery/2026-07-17-1951.md
  - knowledge/agent-engineering/restoreassist-ci-red-gate-playbook-2026-07-17.md
  - knowledge/agent-engineering/shipit-work-discovery-reconciliation-2026-07-17.md
confidence: medium
---

# RestoreAssist PR #1975 Unit Failure Triage — 2026-07-17

## Evidence

The 19:51 Nexus work-discovery report identifies RestoreAssist PR #1975 as the highest-priority current packet: non-draft, `MERGEABLE`, but `UNSTABLE` after PR Quality Gates run `29568512805` failed at the Unit tests job. The failed-log evidence cited there says **7 failed / 5131 passed** tests, with failures across four families:

1. RLS audit classification: expected no unclassified models but found `EvidencePin`, `PortalContent`, and `SketchRoom`.
2. Help article load assertions.
3. Report provider routing expectations.
4. PDF branding watermark shape.

This is a merge-blocking quality gate, not an authorization to merge, rerun, deploy, or mutate production configuration from gardener mode.

## Triage posture

- Treat PR #1975 as a **focused unit-failure evidence packet**, not a broad RestoreAssist rewrite.
- Split the failures by invariant family before editing: RLS classification, content/help loading, provider routing, PDF output shape.
- Keep security-adjacent RLS classification separate from visual/PDF assertion drift so the repair plan does not blur data-access policy with snapshot/shape expectations.
- Preserve the [[knowledge/agent-engineering/shipit-work-discovery-reconciliation-2026-07-17]] rule: a quiet Shipit tick cannot close this packet unless it names PR #1975 and cites green/closed evidence.

## Safe next action

Prepare a non-mutating PR #1975 failed-unit packet with the failing test names, owning invariant, suspected class of fix, and local reproduction command. Only after that packet exists should a scoped code branch attempt remediation and re-run the affected tests.

## Missing knowledge elements surfaced

- RestoreAssist RLS model-classification map: every Prisma/model/entity that should be tenant-scoped, public, or explicitly exempt.
- RestoreAssist PDF branding assertion contract: which watermark/logo shape is canonical and where tests should source the expected shape.
- RestoreAssist provider-routing test matrix: expected routing decisions, feature flags, and fallback providers.
- Help article fixture/source-of-truth note: which help articles are required in test/dev fixtures versus optional seeded content.

## Cross-links

[[knowledge/agent-engineering/restoreassist-ci-red-gate-playbook-2026-07-17]] · [[knowledge/agent-engineering/shipit-work-discovery-reconciliation-2026-07-17]] · [[knowledge/agent-engineering/nexus-top-5-project-gap-research-2026-07-16]] · [[sources/youtube-intelligence-2026-07-17]]

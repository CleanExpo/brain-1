---
title: RestoreAssist CI Red-Gate Playbook 2026-07-17
created: 2026-07-17
updated: 2026-07-17
type: query
tags: [agent-engineering, nexus, ci, security, control-plane]
sources:
  - ../../Outcomes/work-discovery/2026-07-17-1538.md
  - ../../Outcomes/shipit-control/2026-07-17-1543.md
  - sources/youtube-intelligence-2026-07-17.md
  - knowledge/agent-engineering/github-actions-running-jobs-in-container.md
  - knowledge/agent-engineering/nist-sp-800-218-ssdf.md
  - knowledge/agent-engineering/owasp-secrets-management-cheat-sheet.md
confidence: medium
---

# RestoreAssist CI Red-Gate Playbook — 2026-07-17

## Why this page exists
The latest Nexus work-discovery pass identifies RestoreAssist draft PRs #1970, #1969, and #1968 as current red-gate packets, with #1970/#1969 specifically tied to P0 security-sensitive work. The same pass reports shared failures across DESIGN.md lint, PR Quality Gates, and Route Safety Guard, including a missing `.nvmrc` during setup-node and banned `best-in-class` vocabulary in DESIGN.md lint. Shipit Control at 15:43 reported all sections as `None`, so this playbook also acts as a reconciliation guard between quiet Shipit ticks and live work-discovery red packets.

## Non-mutating triage sequence
1. **Ground-truth the failing surface first.** Read the current work-discovery report and the relevant GitHub check logs before touching any branch. In this run, the evidence handle is `Outcomes/work-discovery/2026-07-17-1538.md`, which names the failing RestoreAssist PRs and checks.
2. **Separate systemic workflow drift from product breakage.** A missing `.nvmrc` in setup-node can fail multiple checks without proving the PR's product/security code is wrong. Treat it as a shared workflow packet until confirmed otherwise.
3. **Separate design-language lint from security correctness.** DESIGN.md banned-vocabulary findings are real quality gates, but they should not be conflated with TOTP secret storage, private evidence storage, or route-safety behaviour.
4. **Keep security PRs in evidence-packet mode until green.** For P0/P1 auth/evidence-storage work, collect check URLs, failing step names, and exact remediation candidates; do not approve, merge, deploy, or mutate production configuration from a gardener/discovery pass.
5. **Escalate silence mismatches.** If Shipit says `DONE/BLOCKED/NEED APPROVAL/Next 3 = None` while work-discovery has current red packets, the status system is stale or under-reporting; do not treat the quiet tick as all-clear.

## Evidence matrix from 15:38 discovery
| Topic | Current evidence | Interpretation | Next safe action |
|---|---|---|---|
| PR #1970 TOTP-secret work | Draft/UNSTABLE; DESIGN.md, PR Quality Gates, Route Safety Guard failing | P0 security packet is not merge-ready | Build a red-gate evidence packet; no merge/deploy |
| PR #1969 private evidence storage | Draft/UNSTABLE; same failure family | P0 private-data packet is not merge-ready | Same evidence-packet handling as #1970 |
| PR #1968 spec consolidation | Draft/UNSTABLE; current checks red | Spec docs may be blocked by lint/workflow gates | Prepare focused lint/workflow remediation notes |
| `.nvmrc` setup-node cluster | Quality/Route Safety fail at setup-node because `.nvmrc` absent | Likely workflow/config drift shared across PRs | Confirm repo's intended Node version from committed repo docs before changing anything |
| DESIGN.md banned vocabulary | Repeated `best-in-class` matches reported | Style/quality gate, not proof of code defect | Replace banned phrasing in a dedicated docs pass after scope approval |
| Shipit quiet tick | 15:43 Shipit reports all `None` | Status divergence | Reconcile Shipit with work-discovery before reporting all-clear |

## Nexus operating rule
For security-sensitive RestoreAssist PRs, the acceptable progression is: **read-only evidence → scoped remediation plan → approved code/docs branch work → local tests/checks → PR checks green → human disposition**. Gardener/discovery passes stop at evidence and local wiki/receipt updates.

## Missing knowledge elements surfaced
- A repo-specific RestoreAssist workflow environment page: Node version source of truth, package manager expectations, route-safety prerequisites, and DESIGN.md lint policy.
- A Shipit/work-discovery reconciliation page: when quiet status conflicts with red packets, define which report is authoritative and how to surface the mismatch.
- An approval-queue hygiene page: stale PENDING approval rows versus live red/green repo state.
- A Unite-Hub decommissioning/source-of-truth page: prevent absent/decommissioned repos from continuing to appear as active work targets.
- A transcript-helper repair note: YouTube transcript API drift blocks video-specific claims, so metadata-only history should not be over-summarised.

## Cross-links
[[knowledge/agent-engineering/nexus-top-5-project-gap-research-2026-07-16]] · [[knowledge/agent-engineering/github-actions-running-jobs-in-container]] · [[knowledge/agent-engineering/nist-sp-800-218-ssdf]] · [[knowledge/agent-engineering/owasp-secrets-management-cheat-sheet]] · [[sources/youtube-intelligence-2026-07-17]]

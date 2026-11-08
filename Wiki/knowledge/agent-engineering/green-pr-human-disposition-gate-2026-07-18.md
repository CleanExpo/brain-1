---
title: Green PR Human Disposition Gate 2026-07-18
created: 2026-07-18
updated: 2026-07-18
type: query
tags: [agent-engineering, nexus, ci, github]
sources: [Outcomes/work-discovery/2026-07-18-0212.md, Outcomes/shipit-control/2026-07-18-0217.md, Outcomes/work-discovery/2026-07-18-0626.md, Outcomes/work-discovery/2026-07-18-0840.md]
confidence: medium
---

# Green PR Human Disposition Gate — 2026-07-18

## Evidence
- Work-discovery `nexus-work-discovery-2026-07-18-0212` found multiple open PRs that are technically green/mergeable but still require human disposition: Synthex `#801` billing entitlement, Synthex `#802` RBAC membership, and Unite-Group `#895` CRM digest.
- The same report marks those PR disposition packets as `approval_required=True` and explicitly states discovery did not review, merge, edit, deploy, or mutate source/provider/tracker state.
- The paired Shipit control tick at `2026-07-18 02:17` reported no DONE/BLOCKED/NEED APPROVAL items, so the knowledge gap is the guardrail distinction between **green automation** and **authorised human acceptance**.

## Playbook
1. Treat green checks as readiness evidence, not permission. `MERGEABLE/CLEAN` plus green CI lowers technical risk but does not supply product, billing, RBAC, or client-impact approval.
2. Preserve exact PR IDs, repo names, check status, and `reviewDecision` state in any handoff.
3. When the PR touches billing, entitlement, RBAC, auth, CRM, or user-visible behaviour, keep it in a human-disposition lane even if CI is green.
4. If Shipit reports quiet while work-discovery sees green-but-awaiting PRs, record the mismatch as reconciliation evidence rather than auto-merging.
5. Supersede this note when the PRs merge/close or a later discovery report shows review decisions have landed.

## Current instances from the 06:26 scan
| Repo | PR | State | Reason human disposition remains required |
|---|---:|---|---|
| CleanExpo/Synthex | #801 | OPEN, non-draft, CLEAN, reviewDecision empty, sampled CI/security/Vercel succeeded | Billing entitlement behaviour has commercial/account impact. |
| CleanExpo/Synthex | #802 | OPEN, non-draft, CLEAN, reviewDecision empty, sampled CI/security/Vercel succeeded | RBAC membership behaviour has access-control impact. |
| CleanExpo/Synthex | #803 | OPEN, non-draft, CLEAN, reviewDecision empty, Build and sampled checks/Vercel succeeded after a prior pending state | Dependency/security-surface changes need explicit human disposition even after checks settle green. |
| CleanExpo/Unite-Group | #895 | OPEN, non-draft, CLEAN, reviewDecision empty, Monorepo CI/Vercel contexts succeeded | Governance/CRM digest read-surface behaviour needs product-owner acceptance. |

## Update from 06:26 work-discovery
`nexus-work-discovery-2026-07-18-0626` added Synthex `#803` to this pattern: a dependency bump that had previously been pending is now green/CLEAN, but still has an empty review decision. The durable rule remains: settled CI removes the technical watch item; it does not create merge authority.

## Update from 08:40 work-discovery
`nexus-work-discovery-2026-07-18-0840` keeps the same approval-required class alive: Synthex `#801/#802/#803` and Unite-Group `#895` are open, non-draft, and green/successful by sampled checks, but still require explicit review/merge disposition. The gardener must not convert these into merge actions; it may only preserve evidence packets and queue/local notes.

## Missing knowledge element captured
The wiki had red-gate playbooks, approval-queue hygiene, and Shipit/work-discovery reconciliation notes, but lacked a stable pattern for **green PRs that must still wait for explicit human disposition**. This page keeps the automated gardener from treating technical green as business approval.

## Links
[[knowledge/agent-engineering/_domain]] · [[shipit-work-discovery-reconciliation-2026-07-17]] · [[nexus-approval-queue-hygiene-2026-07-18]]

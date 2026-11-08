---
title: Pi-Dev-Ops Combined Red Status Disposition 2026-07-18
created: 2026-07-18
updated: 2026-07-18
type: query
tags: [agent-engineering, ci, github, nexus]
sources:
  - ../../Outcomes/work-discovery/2026-07-18-2100.md
  - ../../Outcomes/work-discovery/2026-07-18-2108.md
  - ../../Outcomes/shipit-control/2026-07-18-2128.md
  - knowledge/agent-engineering/pi-devops-pipeline-smoke-e2e-failure-2026-07-18.md
  - knowledge/agent-engineering/pi-devops-sandbox-framework-drift-failure-2026-07-18.md
  - knowledge/agent-engineering/pi-devops-and-unite-group-vercel-red-status-evidence-2026-07-18.md
confidence: medium
---

# Pi-Dev-Ops Combined Red Status Disposition — 2026-07-18

Safety marker: no new vendor/account/OAuth, no Nango, no secret/API-key inspection, no env/provider mutation, no deploy/public publishing from gardener mode; no deploys.

## Evidence

Work-discovery `nexus-work-discovery-2026-07-18-2100` ranked three adjacent Pi-Dev-Ops red lanes in the top carry-forward set: Pipeline Smoke E2E failure, Vercel deployment-blocked commit status, and Sandbox Framework Drift failure. It also recorded that latest Live Nexus Smoke and DR-NRPG Stripe Watch runs were green, so this is not an undifferentiated production-outage claim.

Work-discovery `nexus-work-discovery-2026-07-18-2108` refined the same cluster: latest scheduled Pi-Dev-Ops runs were green and no open PRs existed, but the local checkout remained behind/dirty and the YouTube transcript helper drift remained a separate repair spec. It treated the older failed Pipeline/Sandbox runs as historical unless a fresh failing run reappears, while the Shipit closeout kept focused failed-run evidence alive.

Shipit closeout `shipit-closeout-2026-07-18-2128` is the latest combined packet authority: Pipeline Smoke `(E2E)` run `29634338072` still failed; Sandbox Framework Drift run `29630378128` still failed with repeated daily failures; Pi-Dev-Ops commit status remained failure because Vercel says `Deployment was blocked`; Railway production status was success. All remain report-only until approval.

## Disposition map

| Lane | Evidence handle | Current classification | Safe next artifact |
|---|---|---|---|
| Pipeline Smoke E2E | GitHub run `29634338072` | failed scheduled smoke lane | report-only failure packet; no rerun without approval |
| Sandbox Framework Drift | GitHub run `29630378128` | audit/control-plane drift lane | authorised drift investigation or defer decision |
| Vercel deployment-blocked | Pi-Dev-Ops commit status `Vercel` | deploy/provider-sensitive status | provider-status evidence packet; no logs/env/provider mutation |
| Adjacent production/scheduled checks | Railway production, Live Nexus Smoke, DR-NRPG Stripe Watch | green adjacent evidence | keep separate from red lanes; do not claim broad outage |

## Operating rule

Combine the three Pi-Dev-Ops red lanes only for morning prioritisation; keep repair scopes separate. No workflow rerun, source edit, provider log inspection, secret/env read, deploy unblock, branch/stage/commit/push, or GitHub/Vercel/Railway mutation is allowed from gardener mode.

## Missing knowledge element captured

The wiki had separate pages for Pipeline Smoke, Sandbox Framework Drift, and Vercel red status, but not a **single disposition map** explaining how to carry them into tomorrow without merging their repair scopes. This page gives Nexus the morning handoff shape requested by the 21:28 Shipit closeout.

## Cross-links

[[knowledge/agent-engineering/_domain]] · [[pi-devops-pipeline-smoke-e2e-failure-2026-07-18]] · [[pi-devops-sandbox-framework-drift-failure-2026-07-18]] · [[pi-devops-and-unite-group-vercel-red-status-evidence-2026-07-18]] · [[daily-brief-freshness-correction-gate-2026-07-18]]

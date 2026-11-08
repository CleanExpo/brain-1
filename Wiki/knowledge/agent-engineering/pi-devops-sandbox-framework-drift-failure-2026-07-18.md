---
title: Pi-Dev-Ops Sandbox Framework Drift Failure 2026-07-18
created: 2026-07-18
updated: 2026-07-18
type: query
tags: [agent-engineering, ci, github, nexus]
sources:
  - ../../Outcomes/work-discovery/2026-07-18-1444.md
  - ../../Outcomes/work-discovery/2026-07-18-1748.md
  - ../../Outcomes/work-discovery/2026-07-18-1856.md
  - ../../Outcomes/work-discovery/2026-07-18-1955.md
  - knowledge/agent-engineering/pi-devops-pipeline-smoke-clone-auth-failure-2026-07-18.md
  - knowledge/agent-engineering/pi-devops-and-unite-group-vercel-red-status-evidence-2026-07-18.md
confidence: medium
---

# Pi-Dev-Ops Sandbox Framework Drift Failure — 2026-07-18

Safety marker: no new vendor/account/OAuth, no Nango, no secret/API-key inspection, no env/provider mutation, no deploy/public publishing from gardener mode.

## Evidence

Work-discovery `nexus-work-discovery-2026-07-18-1444` promoted `nwd-20260718-1444-001` as the current top-ranked candidate: GitHub run `29630378128` for CleanExpo/Pi-Dev-Ops **Sandbox Framework Drift** completed with `failure` on `main` at 2026-07-18T04:20Z. The focused failed-log probe named job `audit`, step `Fail job on drift`, and emitted `Sandbox framework audit found drift or failed to run (exit 2)`. The same report records that no credentials were printed and no workflow, repo, provider, Railway, GitHub, or credential mutation was performed.

Work-discovery `nexus-work-discovery-2026-07-18-1523` carries this forward as `nwd-20260718-1523-001` with priority `91` and level `L3`: current live refresh is degraded because `gh` is unavailable and REST for Pi-Dev-Ops returned HTTP 404, so the run `29630378128` failure remains the freshest named control-plane red signal until a newer authenticated/passing check supersedes it. Gardener mode did not install/authenticate GitHub tooling, inspect credentials, rerun workflows, edit CI, push, deploy, or mutate providers.

Work-discovery `nexus-work-discovery-2026-07-18-1650` carries this forward as `nwd-20260718-1650-002` with priority `91` and level `L3`, while also reporting that `gh` probes recovered for Pi-Dev-Ops. The focused handles remain run `29630378128`, job `88042679798`, job `audit`, failed step `Fail job on drift`, and failure text `Sandbox framework audit found drift or failed to run (exit 2)`. This recovery supersedes the 15:23 collector-degraded wording, but it does not close the sandbox drift packet.

Work-discovery `nexus-work-discovery-2026-07-18-1748` carries the same Sandbox Framework Drift failure forward as `nwd-20260718-1748-003` with priority `91` and level `L3`. The current handles remain run `29630378128`, job `88042679798`, job `audit`, failed step `Fail job on drift`; operator disposition is still required before any CI/workflow/tooling/credential mutation. This carry-forward should not be merged into the Pipeline Smoke E2E packet because it is an audit/control-plane drift lane.

Work-discovery `nexus-work-discovery-2026-07-18-1856` carries the same Sandbox Framework Drift failure forward as `nwd-20260718-1856-003` with priority `91`, level `L3`, and `approval_required=True`. The current handles remain run `29630378128`, job `88042679798`, job `audit`, failed step `Fail job on drift`; operator disposition is still required before CI/workflow/tooling/credential mutation, workflow reruns, source edits, deploys, or provider changes.

Work-discovery `nexus-work-discovery-2026-07-18-1955` carries the same Sandbox Framework Drift failure forward as `nwd-20260718-1955-004` with priority `91`, level `L3`, and `approval_required=True`. The current handles remain run `29630378128`, job `88042679798`, job `audit`, and failed step `Fail job on drift`; this remains an operator-disposition lane. The same run also adds separate Vercel red-status evidence for Pi-Dev-Ops and Unite-Group; keep that evidence in [[pi-devops-and-unite-group-vercel-red-status-evidence-2026-07-18]] rather than merging deployment status into this sandbox audit drift packet.

This remains distinct from [[pi-devops-pipeline-smoke-e2e-failure-2026-07-18]] and the earlier [[pi-devops-pipeline-smoke-clone-auth-failure-2026-07-18]]: the sandbox framework audit drift is a separate workflow/job class. Later/current Live Nexus Smoke and Stripe checks were green, so the red evidence should be classified as a **control-plane/audit lane failure**, not proof of a broad production outage.

## Interpretation

1. Treat this as evidence for an authorised **drift evidence packet** first, not an automatic CI fix.
2. Preserve exact handles: run `29630378128`, job `88042679798`, job name `audit`, step `Fail job on drift`, and failure text `Sandbox framework audit found drift or failed to run (exit 2)`.
3. Do not rerun workflows, edit CI, inspect credentials, rotate secrets, push commits, deploy, or mutate Railway/GitHub from gardener mode.
4. If a future authorised lane repairs the sandbox framework audit, supersede this note with a closure evidence page naming the passing run/check.
5. Keep [[shipit-work-discovery-reconciliation-2026-07-17]] active: Shipit quiet ticks cannot close this packet unless they name this run/check or cite a newer passing replacement.

## Missing knowledge element captured

The wiki previously had a Pi-Dev-Ops clone-auth failure page but not a distinct sandbox-framework drift/audit failure page. This note separates the two failure classes so future Nexus work can route clone-auth repair and sandbox framework drift repair independently.

## Cross-links

[[knowledge/agent-engineering/_domain]] · [[pi-devops-pipeline-smoke-clone-auth-failure-2026-07-18]] · [[shipit-work-discovery-reconciliation-2026-07-17]] · [[local-workspace-drift-containment-2026-07-18]]

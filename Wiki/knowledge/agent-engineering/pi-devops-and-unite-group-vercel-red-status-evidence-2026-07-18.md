---
title: Pi-Dev-Ops and Unite-Group Vercel Red Status Evidence 2026-07-18
created: 2026-07-18
updated: 2026-07-19
type: query
tags: [agent-engineering, ci, github, nexus]
sources:
  - ../../Outcomes/work-discovery/2026-07-18-1955.md
  - ../../Outcomes/work-discovery/2026-07-18-2317.md
  - ../../Outcomes/work-discovery/2026-07-19-0034.md
  - ../../Outcomes/work-discovery/2026-07-19-0246.md
  - knowledge/agent-engineering/daily-brief-freshness-correction-gate-2026-07-18.md
  - knowledge/agent-engineering/pi-devops-pipeline-smoke-e2e-failure-2026-07-18.md
  - knowledge/agent-engineering/pi-devops-sandbox-framework-drift-failure-2026-07-18.md
confidence: medium
---

# Pi-Dev-Ops and Unite-Group Vercel Red Status Evidence — 2026-07-18

Safety marker: no new vendor/account/OAuth, no Nango, no secret/API-key inspection, no env/provider mutation, no deploy/public publishing from gardener mode; no deploys.

## Evidence

Work-discovery `nexus-work-discovery-2026-07-18-1955` adds a deployment-status class of evidence that is adjacent to, but distinct from, the Pi-Dev-Ops Pipeline Smoke E2E and Sandbox Framework Drift failures:

- **CleanExpo/Pi-Dev-Ops**: fresh GitHub commit status read-back returned `state=failure`; the `Vercel` context description was `Deployment was blocked`. The same report says Railway production status was green and separate Pi-Dev-Ops scheduled checks such as DR-NRPG Stripe Watch and Live Nexus Smoke production were green.
- **CleanExpo/Unite-Group**: fresh GitHub commit status read-back returned `state=failure` because `Vercel - unite-group-sandbox` said `Deployment has failed`. The same report says Monorepo CI, autopilot-runner, and production Unite-Group Vercel status were green.
- **Daily brief mismatch**: the same work-discovery run cites the daily brief as stale because it still says no deployment failure signals were detected.

## 23:17 refresh

Work-discovery `nexus-work-discovery-2026-07-18-2317` carries the deployment-status packet forward with fresher separation:

- **CleanExpo/Pi-Dev-Ops**: main combined state is still `failure` because Vercel says `Deployment was blocked`; Railway production status is `success`.
- **CleanExpo/Unite-Group**: main combined state is still `failure` because `Vercel – unite-group-sandbox` failed; production Unite-Group Vercel and Railway `autopilot-runner` statuses succeeded.
- The same run lists both as L2 evidence packets, not repair authority. Do not inspect Vercel logs/secrets/env, unblock deployments, rerun workflows, edit ignored-build rules, branch, commit, push, merge, deploy, or mutate providers from gardener mode.

## 00:34 refresh

Work-discovery `nexus-work-discovery-2026-07-19-0034` preserves the status split with one important read-back correction:

- **CleanExpo/Pi-Dev-Ops**: main combined status remains `failure` because Vercel says `Deployment was blocked`; Railway production status remains `success`.
- **CleanExpo/Unite-Group**: Monorepo CI run `29648232862` settled `completed/success`, so the active packet is no longer a CI-in-progress blocker. The main combined status still fails because `Vercel - unite-group-sandbox` failed.
- **Routing**: both remain deploy/provider-sensitive evidence packets only. Gardener mode may record context names and green/red separation, but must not inspect Vercel logs/secrets/env, unblock deployments, rerun workflows, edit provider config, branch, commit, push, merge, deploy, or mutate production systems.

## 01:24 refresh

Work-discovery `nexus-work-discovery-2026-07-19-0124` carries the same provider-status split forward after a quiet Shipit tick:

- **CleanExpo/Pi-Dev-Ops**: latest repository status is still `failure` because Vercel says `Deployment was blocked`; Railway production status is `success`. Pipeline Smoke E2E run `29644060829` and Sandbox Framework Drift run `29630378128` remain separate failed-run evidence packets, not proof of a broad production outage.
- **CleanExpo/Unite-Group**: open PR list is empty and latest Monorepo CI runs are `success`, but main combined status remains `failure` because `Vercel – unite-group-sandbox` failed; production Vercel and Railway `autopilot-runner` statuses are `success`.
- **Routing**: quiet Shipit sections (`DONE/BLOCKED/NEED APPROVAL/Next 3` all none) do not close these red provider-status packets. Gardener mode may update local wiki evidence only; no Vercel logs/secrets/env inspection, deploy unblock, workflow rerun, branch/commit/push, production/provider mutation, or client comms.

## 02:46 refresh

Work-discovery `nexus-work-discovery-2026-07-19-0246` carries both provider-status packets forward after a quiet Shipit tick: CleanExpo/Pi-Dev-Ops main combined status is still `failure` because Vercel says `Deployment was blocked` while Railway production remains `success`; CleanExpo/Unite-Group main combined status is still `failure` because `Vercel - unite-group-sandbox` failed while production Vercel, Railway `autopilot-runner`, and latest Monorepo CI are `success`. The same run separately records the official-docs material-change gate, so provider status, CI, and evidence-drift lanes must stay distinct.

## 06:05 refresh

Work-discovery `nexus-work-discovery-2026-07-19-0605` keeps both provider/deploy-sensitive packets in the daily plan: **Pi-Dev-Ops main Vercel blocked** remains priority `89`/L3 with blocker `Provider/deploy gate`, and **Unite-Group sandbox Vercel failed** remains L3 with the same provider/deploy gate. The paired Shipit plan records deploy/public/provider mutation as not performed and approval-gated. This refresh does not authorise Vercel/Railway/GitHub provider mutation.

## Routing rule

Treat commit-status red signals as **provider/deploy-sensitive evidence packets**, not automatic repair authority. Gardener mode may record the exact status context, repo, branch/head, and green/ red separation, but must not inspect Vercel logs or secrets, change env/provider config, rerun deployments, alter ignored-build rules, branch, commit, push, merge, or deploy.

## Separation from other packets

- [[pi-devops-pipeline-smoke-e2e-failure-2026-07-18]] remains the packet for Pipeline Smoke `(E2E)` run `29634338072`, job `88053851923`, failed step `Fail the job if smoke failed`.
- [[pi-devops-sandbox-framework-drift-failure-2026-07-18]] remains the packet for Sandbox Framework Drift run `29630378128`, job `88042679798`, failed step `Fail job on drift`.
- [[daily-brief-freshness-correction-gate-2026-07-18]] remains the broader rule for stale daily brief wording; this page is the specific Vercel red-status evidence bucket.

## Missing knowledge element captured

The wiki had CI red-lane and freshness-correction notes, but not a dedicated local evidence page for **GitHub commit-status deployment failures where production/scheduled checks are partially green**. This note gives Nexus a safe bucket for Vercel status evidence without converting it into provider mutation.

## Next acceptance evidence for a repair lane

1. A newer commit status or deployment-status read-back that names the same repo/context and shows success, or a focused authorised repair packet that explains why the status is intentionally red.
2. Confirmation that no provider secrets/env were inspected or mutated unless the operator explicitly approved that lane.
3. A follow-up work-discovery/Shipit packet that names the current status context; quiet `None` sections are not closure evidence.

## Cross-links

[[knowledge/agent-engineering/_domain]] · [[daily-brief-freshness-correction-gate-2026-07-18]] · [[pi-devops-pipeline-smoke-e2e-failure-2026-07-18]] · [[pi-devops-sandbox-framework-drift-failure-2026-07-18]]

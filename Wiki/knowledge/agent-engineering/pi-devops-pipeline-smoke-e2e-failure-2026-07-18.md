---
title: Pi-Dev-Ops Pipeline Smoke E2E Failure 2026-07-18
created: 2026-07-18
updated: 2026-07-18
type: query
tags: [agent-engineering, ci, github, nexus]
sources:
  - ../../Outcomes/work-discovery/2026-07-18-1650.md
  - ../../Outcomes/work-discovery/2026-07-18-1748.md
  - ../../Outcomes/work-discovery/2026-07-18-1856.md
  - ../../Outcomes/work-discovery/2026-07-18-1955.md
  - knowledge/agent-engineering/pi-devops-pipeline-smoke-clone-auth-failure-2026-07-18.md
  - knowledge/agent-engineering/pi-devops-sandbox-framework-drift-failure-2026-07-18.md
  - knowledge/agent-engineering/pi-devops-and-unite-group-vercel-red-status-evidence-2026-07-18.md
confidence: medium
---

# Pi-Dev-Ops Pipeline Smoke E2E Failure — 2026-07-18

Safety marker: no new vendor/account/OAuth, no Nango, no secret/API-key inspection, no env/provider mutation, no deploy/public publishing from gardener mode.

## Evidence

Work-discovery `nexus-work-discovery-2026-07-18-1650` ranks `nwd-20260718-1650-001` as the current highest-priority safe next packet: CleanExpo/Pi-Dev-Ops **Pipeline Smoke (E2E)** run `29634338072` on `main` completed `failure`. The focused GitHub probe found job `88053851923`, job name `pipeline-smoke`, with failed step `Fail the job if smoke failed` and exit `1`.

Work-discovery `nexus-work-discovery-2026-07-18-1748` carries the same Pipeline Smoke E2E failure forward as `nwd-20260718-1748-001` with priority `119` and level `L2`. The exact evidence handles remain run `29634338072`, job `88053851923`, workflow `Pipeline Smoke (E2E)`, job `pipeline-smoke`, failed step `Fail the job if smoke failed`. The 17:48 sweep also found adjacent Pi-Dev-Ops scheduled checks green (Live Nexus Smoke, DR-NRPG Stripe Watch, DNS Takeover Scan), so the note should stay scoped to this E2E smoke lane rather than broad production failure.

Work-discovery `nexus-work-discovery-2026-07-18-1856` carries the same Pipeline Smoke E2E failure forward as `nwd-20260718-1856-002` with priority `119` and level `L2`. The focused handles remain run `29634338072`, job `88053851923`, workflow `Pipeline Smoke (E2E)`, job `pipeline-smoke`, failed step `Fail the job if smoke failed`, while Pi-Dev-Ops latest Live Nexus Smoke (production) run `29638284917`, DR-NRPG Stripe Watch run `29638246368`, and DNS Takeover Scan run `29634868749` completed success. Keep this as a failed scheduled E2E smoke lane, not proof of broad production outage.

Work-discovery `nexus-work-discovery-2026-07-18-1955` carries the same Pipeline Smoke E2E failure forward as `nwd-20260718-1955-002` with priority `119` and level `L2`. It also separates a new adjacent deployment-status packet: Pi-Dev-Ops commit status `Vercel` = `Deployment was blocked`, while DR-NRPG Stripe Watch and Live Nexus Smoke production remained green. Route the commit-status red evidence to [[pi-devops-and-unite-group-vercel-red-status-evidence-2026-07-18]] and keep this page focused on the Pipeline Smoke E2E workflow/job.

The same 16:50 work-discovery run reports that GitHub CLI probes worked for Pi-Dev-Ops during this tick, superseding the prior `gh unavailable` degraded wording. It also names green adjacent checks — latest Live Nexus Smoke and DR-NRPG Stripe Watch were `success` — so the red packet should be classified as a **scheduled Pipeline Smoke E2E lane failure**, not a broad production outage.

This page supersedes the earlier clone-auth-specific page for the current hour when the latest evidence does not repeat the exact `could not read Username for 'https://github.com'` failure text. Preserve [[pi-devops-pipeline-smoke-clone-auth-failure-2026-07-18]] as history, and keep [[pi-devops-sandbox-framework-drift-failure-2026-07-18]] separate because the sandbox audit failure is a different workflow/job class.

## Playbook

1. Start with a report-only evidence packet naming run `29634338072`, job `88053851923`, workflow `Pipeline Smoke (E2E)`, job `pipeline-smoke`, and failed step `Fail the job if smoke failed`.
2. Do not rerun workflows, inspect/rotate secrets, edit CI, push commits, deploy, mutate Railway/GitHub/provider config, or change cron from gardener mode.
3. Compare the failed scheduled smoke with green Live Nexus Smoke and Stripe Watch checks before claiming product outage.
4. If an authorised repair lane runs later, require a newer passing Pipeline Smoke E2E run or a focused failure log with the actual smoke assertion before marking this closed.
5. Shipit quiet ticks remain non-authoritative unless they name this run/check or cite a newer passing replacement; see [[shipit-work-discovery-reconciliation-2026-07-17]].

## Missing knowledge element captured

The wiki had a Pi-Dev-Ops clone-auth smoke note and a sandbox-framework drift note, but not a current generic **Pipeline Smoke E2E failure packet** for failed scheduled smoke evidence when the exact failure text is not yet classified. This note gives Nexus a neutral handoff bucket until an authorised repair lane extracts the specific smoke assertion.

## Cross-links

[[knowledge/agent-engineering/_domain]] · [[pi-devops-pipeline-smoke-clone-auth-failure-2026-07-18]] · [[pi-devops-sandbox-framework-drift-failure-2026-07-18]] · [[shipit-work-discovery-reconciliation-2026-07-17]]

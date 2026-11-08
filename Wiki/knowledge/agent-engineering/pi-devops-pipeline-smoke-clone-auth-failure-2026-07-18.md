---
title: Pi-Dev-Ops Pipeline Smoke Clone-Auth Failure 2026-07-18
created: 2026-07-18
updated: 2026-07-19
type: query
tags: [agent-engineering, ci, github, nexus]
sources: [Outcomes/work-discovery/2026-07-18-0006.md, Outcomes/work-discovery/2026-07-18-1310.md, Outcomes/work-discovery/2026-07-18-2317.md, Outcomes/work-discovery/2026-07-19-0034.md, Wiki/sources/youtube-intelligence-2026-07-18.md, Wiki/sources/youtube-intelligence-2026-07-19.md]
confidence: medium
---

# Pi-Dev-Ops Pipeline Smoke Clone-Auth Failure — 2026-07-18

## Evidence
- Current work-discovery run `nexus-work-discovery-2026-07-18-0006` ranks `nwd-20260718-0006-001` as the highest-priority active item: Pi-Dev-Ops Pipeline Smoke / E2E failed in GitHub run `29580203434`, job `87883814120`.
- The captured failure mode is a noninteractive clone-auth error: `fatal: could not read Username for 'https://github.com': No such device or address`.
- The report explicitly states no credentials were printed and no source/provider/tracker mutation was performed.

## 13:10 refresh
- Work-discovery `nexus-work-discovery-2026-07-18-1310` keeps this as the highest-priority active item: Pipeline Smoke (E2E) run `29623081459` completed with conclusion `failure`; `gh run view` reported job `pipeline-smoke` failed at step `Fail the job if smoke failed`.
- The latest 13:10 report says prior focused evidence captured a non-secret clone-auth failure detail, while later Live Nexus Smoke, DR-NRPG Stripe Watch, DNS Takeover Scan, Dependency Graph, and other repo CI sweeps were green. Treat this as a narrow pipeline/evidence-lane failure, not proof of broad product outage.
- The repair lane remains operator-gated: no token inspection, credential rotation, Railway/GitHub mutation, workflow rerun, deploy, or source-provider mutation from gardener/discovery mode.

## 14:44 supersession note
Work-discovery `nexus-work-discovery-2026-07-18-1444` shifts the freshest Pi-Dev-Ops red signal from Pipeline Smoke clone-auth to [[pi-devops-sandbox-framework-drift-failure-2026-07-18]]: Sandbox Framework Drift run `29630378128`, job `audit`, failed at step `Fail job on drift` with `Sandbox framework audit found drift or failed to run (exit 2)`. Preserve this clone-auth note as history, but route the current top packet to the sandbox drift note unless a newer Pipeline Smoke failure reappears. Safety marker: no new vendor/account/OAuth, no Nango, no secret/API-key inspection, no env/provider mutation, no deploy/public publishing from gardener mode.

## 23:17 reactivation evidence
Work-discovery `nexus-work-discovery-2026-07-18-2317` reactivates the clone-auth failure as a current top-5 packet: Pipeline Smoke `(E2E)` run `29644060829`, job `88079180465`, failed after clone attempts `1/3` through `3/3` returned `fatal: could not read Username for 'https://github.com': No such device or address`, followed by assertion failures `A2-A6` and `RESULT: FAIL`. The same report says the latest five Pipeline Smoke `(E2E)` runs all failed, while Live Nexus Smoke, DR-NRPG Stripe Watch, and DNS Takeover Scan succeeded. Keep this scoped as an automation checkout/evidence-lane problem, not proof of broad product outage. No token inspection, credential repair, workflow rerun, branch mutation, deploy, or provider mutation is allowed from gardener mode.

## 00:34 carry-forward evidence
Work-discovery `nexus-work-discovery-2026-07-19-0034` keeps the same Pi-Dev-Ops failure in the top five: latest Pipeline Smoke E2E run `29644060829` failed, the latest five Pipeline Smoke E2E runs failed, and focused failed-log evidence from job `88079180465` again attributes the first failure class to three HTTPS clone attempts where GitHub username could not be read, followed by failed `A2-A6` smoke assertions and `RESULT: FAIL`. This strengthens the classification as an automation checkout/auth lane requiring an authorised repair spec, not a product outage claim. Gardener mode remains report-only: no secret/API-key inspection, no credential rotation, no GitHub/Railway/Vercel mutation, no workflow rerun, no branch/stage/commit/push, no deploys.

## Playbook shape
1. Treat the symptom as **CI harness / checkout credential drift** until proven otherwise; do not start by changing product code.
2. Preserve the exact run/job IDs in any handoff packet so a repair lane can inspect the failing checkout step.
3. A narrow authorised fix should make the runner clone path use an approved noninteractive GitHub credential or fail earlier with a clear missing-credential configuration error.
4. Do not inspect, rotate, or expose secrets from this gardener lane. Credential changes remain operator-gated.
5. Supersede this note if a later Pipeline Smoke passes or an authorised Pi-Dev-Ops lane repairs the checkout path.

## Why it matters to Nexus
This is currently the strongest report-only work candidate because it blocks confidence in Pi-Dev-Ops E2E smoke while still being plausibly isolated to automation credentials. It connects to [[nexus-top-5-project-gap-research-2026-07-16]] and the wider [[shipit-work-discovery-reconciliation-2026-07-17]] guard: quiet Shipit ticks should not erase active red evidence from work-discovery.

## Links
[[knowledge/agent-engineering/_domain]] · [[nexus-top-5-project-gap-research-2026-07-16]] · [[shipit-work-discovery-reconciliation-2026-07-17]]

---
title: GitHub Collector Degraded Evidence Mode 2026-07-18
created: 2026-07-18
updated: 2026-07-18
type: query
tags: [agent-engineering, nexus, github, control-plane]
sources: [Outcomes/work-discovery/2026-07-18-1050.md, Outcomes/shipit-control/2026-07-18-1109.md]
confidence: medium
---

# GitHub Collector Degraded Evidence Mode — 2026-07-18

## Evidence
- Work-discovery `nexus-work-discovery-2026-07-18-1050` reports that `gh` was not installed in the cron shell and no `GITHUB_TOKEN`/`GH_TOKEN` was present.
- The same run used unauthenticated GitHub REST where public access allowed it, but CleanExpo/Pi-Dev-Ops and CleanExpo/Unite-Hub returned `Not Found`, and the unauthenticated REST core quota reached `remaining=0` before another RestoreAssist PR re-query.
- The report labels Pi/current GitHub evidence as degraded and keeps last-valid public REST evidence explicitly labelled instead of overclaiming current CI state.
- Shipit `2026-07-18 11:09` reports `DONE/BLOCKED/NEED APPROVAL/Next 3` as `None`; that quiet tick does not repair the degraded collector or close evidence gaps.
- The discovery run performed no GitHub auth setup, token creation, credential inspection, tool installation, workflow rerun, PR mutation, merge, deploy, DB/env mutation, client comms, new vendor, or Nango use.

## 15:23 refresh
- Work-discovery `nexus-work-discovery-2026-07-18-1523` confirms the degraded collector remains current: `gh` is still not on PATH in the cron shell (`gh: command not found`).
- REST fallback still worked for Unite-Group, Synthex, and RestoreAssist, where open PR lists were empty and latest workflow runs were `success`; Pi-Dev-Ops and Unite-Hub still returned HTTP 404, so private/source-of-truth authority remains degraded rather than closed.
- The same report ranks `nwd-20260718-1523-006` as a report-only GitHub CLI unavailable / REST fallback collector-degradation packet and explicitly forbids installing `gh`, mutating PATH/auth credentials, creating tokens, writing shell profile/config, rerunning workflows, PR mutation, merge, deploy, DB/env mutation, client comms, new vendor, or Nango from discovery/gardener mode.
- Safety marker: no new vendor/account/OAuth, no Nango, no secret/API-key inspection, no env/provider mutation, no deploy/public publishing from gardener mode.

## 16:50 recovery overlay
- Work-discovery `nexus-work-discovery-2026-07-18-1650` reports that `gh` worked for Pi-Dev-Ops, Unite-Group, Synthex, and RestoreAssist. This supersedes the earlier 15:23 `gh unavailable` wording for those surfaces.
- CleanExpo/Unite-Hub still returned 404, so only the collector availability changed; source-of-truth authority for Unite-Hub remains blocked/report-only.
- The recovery produced stronger current evidence for [[pi-devops-pipeline-smoke-e2e-failure-2026-07-18]] and [[pi-devops-sandbox-framework-drift-failure-2026-07-18]] without authorising tool installation, auth setup, token inspection, workflow rerun, PR mutation, merge, deploy, DB/env mutation, new vendor, or Nango.

## Gardener rule
When GitHub collection is degraded by missing CLI/auth or REST quota exhaustion, the operating brain should:
1. Preserve the freshest labelled evidence and exact blocker (`gh` missing, token absent, REST quota exhausted, private repo inaccessible).
2. Downgrade confidence for private-repo CI/PR claims instead of fabricating current state.
3. Use public REST evidence only where accessible and explicitly mark last-valid evidence when quota expires mid-scan.
4. Treat auth/tool installation and token repair as an operator-approved infrastructure lane, not a knowledge-gardener action.
5. Pair degraded collector notes with work-discovery/Shipit reconciliation so quiet control ticks do not become false all-clear authority.

## Missing knowledge element captured
The current Wiki had PR-specific red/green gates and workspace-drift notes, but lacked a reusable **degraded GitHub evidence mode** for cron collectors. This page keeps evidence-quality downgrades explicit and prevents stale/private CI claims from hardening into action authority.

## Links
[[knowledge/agent-engineering/_domain]] · [[shipit-work-discovery-reconciliation-2026-07-17]] · [[daily-brief-freshness-correction-gate-2026-07-18]]

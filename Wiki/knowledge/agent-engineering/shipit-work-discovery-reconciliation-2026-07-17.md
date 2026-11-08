---
title: Shipit / Work-Discovery Reconciliation Guard 2026-07-17
created: 2026-07-17
updated: 2026-07-19
type: query
tags: [agent-engineering, nexus, control-plane, operations]
sources:
  - ../../Outcomes/work-discovery/2026-07-17-2159.md
  - ../../Outcomes/shipit-control/2026-07-17-2205.md
  - ../../Outcomes/work-discovery/2026-07-18-0212.md
  - ../../Outcomes/shipit-control/2026-07-18-0217.md
  - ../../Outcomes/2026-07-17-nexus-daily-brief.md
  - ../../Outcomes/work-discovery/2026-07-18-0840.md
  - ../../Outcomes/shipit-control/2026-07-18-0848.md
  - ../../Outcomes/work-discovery/2026-07-18-1310.md
  - ../../Outcomes/shipit-control/2026-07-18-1319.md
  - knowledge/agent-engineering/restoreassist-security-red-gate-triage-2026-07-17.md
  - knowledge/agent-engineering/nexus-top-5-project-gap-research-2026-07-16.md
  - ../../Outcomes/work-discovery/2026-07-19-0333.md
  - ../../Outcomes/shipit-control/2026-07-19-0335.md
confidence: medium
---

# Shipit / Work-Discovery Reconciliation Guard — 2026-07-17

## Trigger condition
Use this guard when a Shipit Control tick reports `DONE`, `BLOCKED`, `NEED APPROVAL`, `Next 3 planned tasks`, and `Escalations` as `None`, but the latest work-discovery report still contains current red packets, blocked items, or source-of-truth mismatches.

## Current evidence
The latest 2026-07-17 21:59 work-discovery report lists five RestoreAssist open PR gates: #1970 P0 TOTP-secret red gate, #1969 P0 private-evidence-storage red gate, #1976 emoji purge slice-2 red/draft gate, #1974 emoji purge docs-slice conflict/red gate, and #1968 master-spec red gate. It also records a stale Nexus daily brief, Unite-Group dirty command-centre branch containment, stale approvals-queue bottleneck, Unite-Hub missing/404 source-of-truth block, local-behind containment, and current green closure evidence for Unite-Group main CI and RestoreAssist production smoke.

Six minutes later, the 22:05 Shipit Control tick reports all sections as `None`. The daily operating brief also still states active repos have 0 open PRs/no PR CI. These are not closure proofs; they are status-surface divergences. The named red/blocked evidence remains authoritative until a newer work-discovery report, direct PR/check evidence, or operator decision shows the same named packet is closed.

The pattern repeated on 2026-07-18: work-discovery `02:12` found 15 candidates including Pi-Dev-Ops Pipeline Smoke clone-auth failure, RestoreAssist PR `#1974` dirty/failing gates, Shipit divergence itself, RestoreAssist local drift, Synthex green-but-approval-required PRs `#801/#802`, Unite-Group PR `#895`, and operator-gated 1Password/approval-queue items. Five minutes later, Shipit `02:17` again reported `DONE`, `BLOCKED`, `NEED APPROVAL`, `Next 3 planned tasks`, and `Escalations` as `None`. This reinforces the rule: quiet Shipit output is an observability gap unless it names and closes the same live work-discovery blockers.

The 08:40/08:48 pair repeats the mismatch with fresher evidence: work-discovery `0840` lists 18 candidates including RestoreAssist PR `#1974` failing gates, RestoreAssist dirty main, Pi-Dev-Ops Linear Evidence Audit 401, Synthex `#801/#802/#803`, Unite-Group `#895`, approval-queue hygiene, and Unite-Hub authority mismatch. Shipit `0848` again reports all sections as `None`. Because Shipit does not name the same packets or provide closure evidence, the 08:40 work-discovery report remains authoritative for the operating brain.

The 13:10/13:19 pair shows the same control-plane pattern after several earlier PR/check closures: work-discovery `1310` reports 16 candidates, including Pi-Dev-Ops Pipeline Smoke clone-auth failure, RestoreAssist 1225-file dirty-tree containment, Unite-Group feature-branch drift, Pi-CEO behind/dirty checkout, Unite-Hub authority mismatch, YouTube transcript API drift, approval-queue hygiene, research-ingest quiet source-health, and stale daily-brief correction. Shipit `1319` again reports `DONE`, `BLOCKED`, `NEED APPROVAL`, and `Next 3` as `None`. The interpretation changes from "merge these PRs" to "preserve blocked evidence and local authority packets"; the reconciliation rule stays the same.

The 14:44/14:49 pair preserves the rule with fresher evidence and a shifted blocker mix: work-discovery `1444` lists 16 candidates, led by Pi-Dev-Ops Sandbox Framework Drift run `29630378128` failed, RestoreAssist dirty-tree containment, Unite-Group feature-branch drift, Pi-CEO behind/dirty checkout, Unite-Hub authority mismatch/404, approval queue hygiene, and YouTube transcript API drift. Shipit `1449` again reports `DONE`, `BLOCKED`, `NEED APPROVAL`, and `Next 3` as `None`. Because Shipit does not name the same packets or closure evidence, the 14:44 work-discovery report remains authoritative. Safety marker: no new vendor/account/OAuth, no Nango, no secret/API-key inspection, no env/provider mutation, no deploy/public publishing from gardener mode.

The 15:23/15:37 pair repeats the same guardrail after public REST probes showed no open PRs and latest public runs were green for Unite-Group, Synthex, and RestoreAssist: work-discovery `1523` still listed 16 candidates, led by Pi-Dev-Ops Sandbox Framework Drift failure carry-forward, RestoreAssist dirty-tree containment, Unite-Group feature-branch drift, Pi-CEO behind/dirty checkout, Unite-Hub authority mismatch, GitHub collector degradation, approval-queue hygiene, and YouTube transcript API drift. Shipit `1537` again reported all operational sections as `None`. Treat the green/no-open-PR evidence as closure for those specific PR surfaces only; it does not close local workspace, private-repo authority, collector-degradation, approval-queue, or transcript-helper packets unless a newer report names those same packets and supplies closure evidence.

The 16:50/16:55 pair keeps the mismatch but updates evidence quality: work-discovery `1650` reports working `gh` probes for Pi-Dev-Ops, Unite-Group, Synthex, and RestoreAssist, then ranks Pi-Dev-Ops Pipeline Smoke E2E failure run `29634338072`, Pi-Dev-Ops Sandbox Framework Drift run `29630378128`, RestoreAssist dirty-tree containment, YouTube transcript API drift, Unite-Group feature-branch drift, Pi-CEO behind/dirty checkout, Unite-Hub authority mismatch, Shipit quiet alignment, approvals hygiene, and research-ingest quiet source-health. Shipit `1655` again reports all operational sections as `None`. Safety marker: no new vendor/account/OAuth, no Nango, no secret/API-key inspection, no env/provider mutation, no deploy/public publishing from gardener mode.

The 03:33/03:35 pair on 2026-07-19 repeats the mismatch with a new top-two failed-workflow set: work-discovery `0333` names CleanExpo/Unite-Group **Nexus official-docs weekly evidence** run `29652248825` failed, CleanExpo/RestoreAssist **Pilot tester canary** run `29651836006` failed, and local drift packets for Unite-Group, RestoreAssist, and Pi-Dev-Ops. Shipit `0335` reports `DONE`, `BLOCKED`, `NEED APPROVAL`, `Next 3 planned tasks`, and `Escalations raised` as `None`, so it is a no-action status tick, not closure proof for the named failed workflow runs or dirty-worktree packets. Safety marker: no new vendor/account/OAuth, no Nango, no secret/API-key inspection, no env/provider mutation, no deploy/public publishing from gardener mode; no deploys.

## Reconciliation rule
1. **Prefer explicit evidence over quiet status.** A `None` Shipit tick cannot close named red packets from work-discovery.
2. **Use recency plus specificity.** If two reports conflict, trust the newer report only when it names the same surfaces and provides closure evidence; otherwise preserve the specific red-packet report.
3. **Classify silence as an observability gap.** Treat quiet Shipit output as `needs_reconciliation`, not `all_clear`, when current work-discovery has P0/P1, production-smoke, approval-gated, or authority-mismatch items.
4. **Do not mutate operational surfaces from gardener mode.** The safe action here is a local wiki/receipt note plus a future task candidate; no cron edits, PR actions, deployments, DB/env changes, or approvals changes.
5. **Carry the mismatch forward.** The next discovery/Shipit packet should explicitly say whether the red items were verified closed, still open, or outside Shipit's scope.

## Safe status language
- Say **"Shipit quiet-state mismatch"** when Shipit says `None` but work-discovery has red/blocked packets.
- Say **"closed"** only after direct evidence: green checks, merged/closed PR, updated queue disposition, or an authoritative decommission/source-of-truth decision.
- Say **"blocked on operator disposition"** for approvals, production-provider/env/security review, decommissioning, or repo authority issues that cannot be resolved by local read-only jobs.

## Nexus relevance
This guard prevents the local operating brain from learning a false all-clear. It links the status/control-plane layer to [[knowledge/agent-engineering/restoreassist-ci-red-gate-playbook-2026-07-17]] and [[knowledge/agent-engineering/nexus-top-5-project-gap-research-2026-07-16]], so future Nexus ticks preserve red security gates and approval blocks until grounded closure evidence exists.

## Cross-links
[[knowledge/agent-engineering/restoreassist-ci-red-gate-playbook-2026-07-17]] · [[knowledge/agent-engineering/nexus-top-5-project-gap-research-2026-07-16]] · [[knowledge/agent-engineering/youtube-transcript-helper-api-drift-2026-07-17]] · [[sources/youtube-intelligence-2026-07-17]]

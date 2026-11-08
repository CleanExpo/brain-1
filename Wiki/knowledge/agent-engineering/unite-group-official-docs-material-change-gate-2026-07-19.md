---
title: Unite-Group Official Docs Material Change Gate 2026-07-19
created: 2026-07-19
updated: 2026-07-19
type: query
tags: [agent-engineering, nexus, evidence, documentation]
sources:
  - ../../Outcomes/work-discovery/2026-07-19-0246.md
  - ../../Outcomes/work-discovery/2026-07-19-0333.md
  - ../../Outcomes/research-ingest/2026-07-19-0314-scan.md
confidence: medium
---

# Unite-Group Official Docs Material Change Gate — 2026-07-19

Safety marker: no new vendor/account/OAuth, no Nango, no secret/API-key inspection, no env/provider mutation, no deploy/public publishing from gardener mode; no deploys.

## Evidence

Work-discovery `nexus-work-discovery-2026-07-19-0246` adds a fresh evidence-quality lane for CleanExpo/Unite-Group: **Nexus official-docs weekly evidence** run `29652248825` failed because the collector found `36` successful source fetches, `0` failed fetches, `materialChanges=23`, and gate `exitCode=3`.

This is not a network outage or broken source-availability event. The failed gate means official/reference documents changed materially enough that a human-approved baseline or synthesis update is needed before treating the evidence corpus as settled.

The paired 03:14 research-ingest scan found `115` candidates but wrote `0` new source notes and appended `0` queue records. That quiet research scan does not close the official-docs material-change gate, because the gate is grounded in the specific GitHub workflow evidence carried by work-discovery.

Work-discovery `nexus-work-discovery-2026-07-19-0333` keeps the same CleanExpo/Unite-Group workflow as the top current packet: **Nexus official-docs weekly evidence** run `29652248825` completed with conclusion `failure`, failed job `Fetch and fingerprint official documentation#88100450005`, and report/queue-only rollback semantics. The 03:33 report names this as L1/local evidence work only; it does not authorise rerun, source mutation, baseline update, branch, commit, push, deploy, provider/env change, or publication.

## 06:05 refresh

Work-discovery `nexus-work-discovery-2026-07-19-0605` keeps **Unite-Group official-docs weekly material change** in the top five (`nwd-20260719-0605-unite-docs-weekly`, priority `74`, L1), while also adding a separate **official-docs PR permission failure** lane captured in [[unite-group-official-docs-pr-permission-failure-2026-07-19]]. Keep these lanes distinct: material-change evidence requires baseline/review disposition, while permission failure requires an approved automation-permission repair lane. Neither authorises source/provider/repo mutation from gardener mode.

## Routing rule

1. Treat the lane as **official-doc evidence drift**, not product failure and not automatic repair authority.
2. Safe gardener output is local: preserve the run ID, successful/failure counts, `materialChanges`, gate exit code, and current non-mutation boundary in wiki/receipt form.
3. Do not auto-update baselines, mutate docs/config/source, approve vendor-policy changes, rerun workflows, branch, commit, push, publish, deploy, inspect secrets/env, or change provider settings from gardener mode.
4. Closure requires either a newer work-discovery/Shipit artifact that names run `29652248825` or its successor as accepted/resolved, or an approved local evidence review note that lists the material changes and recommended baseline action.

## Missing knowledge element captured

The wiki had general freshness-correction and provider-red-status guardrails, but not a stable bucket for **official-docs material-change gates where fetches succeeded but the evidence baseline intentionally fails**. This page keeps future agents from misclassifying the gate as a flaky collector, a deploy blocker, or permission to mutate baselines.

## Cross-links

[[knowledge/agent-engineering/_domain]] · [[daily-brief-freshness-correction-gate-2026-07-18]] · [[shipit-work-discovery-reconciliation-2026-07-17]] · [[github-collector-degraded-evidence-mode-2026-07-18]]

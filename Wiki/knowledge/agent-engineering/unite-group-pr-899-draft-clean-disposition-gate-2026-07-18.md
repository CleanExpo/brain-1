---
title: Unite-Group PR 899 Draft Clean Disposition Gate 2026-07-18
created: 2026-07-18
updated: 2026-07-18
type: query
tags: [agent-engineering, github, nexus, control-plane]
sources:
  - ../../Outcomes/work-discovery/2026-07-18-2207.md
  - ../../Outcomes/shipit-control/2026-07-18-2225.md
confidence: medium
---

# Unite-Group PR #899 Draft CLEAN Disposition Gate — 2026-07-18

Safety marker: no new vendor/account/OAuth, no Nango, no secret/API-key inspection, no env/provider mutation, no deploy/public publishing from gardener mode; no deploys.

## Evidence

Work-discovery `nexus-work-discovery-2026-07-18-2207` initially saw no open Unite-Group PRs during collection, then a final sweep found new Unite-Group PR `#899` open after the initial append. The final re-read narrowed it to `isDraft=true`, `mergeStateStatus=CLEAN`, and sampled checks including CodeRabbit passing.

The same discovery report classifies the PR as `nwd-20260718-2207-021`, an L3 human-disposition gate. It explicitly forbids marking ready, review, approval, merge, close, PR edits, workflow reruns, branch/source mutation, deploys, env/provider mutation, or client messaging from discovery/gardener mode.

Shipit `2026-07-18 22:25` reports all sections as `None`, so it does not close or authorize the new PR lane. Treat quiet Shipit output as absence of a Shipit action, not as PR disposition authority.

## Operating rule

1. Treat PR `#899` as **green-but-draft and human-gated**: clean merge state and passing checks are readiness signals only, not approval to mark ready or merge.
2. Use the freshest work-discovery artifact as the source of truth until a newer PR-specific review/approval/closeout artifact exists.
3. Keep local gardener output to evidence notes and receipts. Do not touch GitHub PR state, branches, workflow runs, deploy providers, environment variables, or client-facing channels.
4. Closure requires a newer artifact naming PR `#899` and recording either a human disposition decision or a completed authorized workflow.

## Missing knowledge element captured

The wiki already has the broader [[green-pr-human-disposition-gate-2026-07-18]], but the 22:07 discovery introduced a new concrete PR after earlier zero-open-PR evidence. This page preserves the exact slug/PR handle so future agents do not miss the final-sweep correction.

## Cross-links

[[knowledge/agent-engineering/_domain]] · [[green-pr-human-disposition-gate-2026-07-18]] · [[shipit-work-discovery-reconciliation-2026-07-17]] · [[daily-brief-freshness-correction-gate-2026-07-18]]

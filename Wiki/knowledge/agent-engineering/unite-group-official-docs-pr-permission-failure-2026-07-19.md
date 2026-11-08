---
title: Unite-Group Official Docs PR Permission Failure 2026-07-19
created: 2026-07-19
updated: 2026-07-19
type: query
tags: [agent-engineering, nexus, evidence, documentation]
sources:
  - ../../Outcomes/work-discovery/2026-07-19-0605.md
  - ../../Outcomes/shipit-control/2026-07-19-0605.md
  - knowledge/agent-engineering/unite-group-official-docs-material-change-gate-2026-07-19.md
confidence: medium
---

# Unite-Group Official Docs PR Permission Failure — 2026-07-19

Safety marker: no new vendor/account/OAuth, no Nango, no secret/API-key inspection, no env/provider mutation, no deploy/public publishing from gardener mode; no deploys.

## Evidence

Work-discovery `2026-07-19-0605` carries a distinct CleanExpo/Unite-Group lane: **Unite-Group official-docs PR permission failure** from run `29654232159`, classified L2 with priority `74`. It is separate from the weekly material-change lane (`29652248825`) because this packet is about automation attempting to create/update a PR and hitting GitHub Actions permission boundaries.

The paired Shipit control-plane plan `2026-07-19-0605` keeps all mutating release actions approval-gated and lists the fallback as read-only reporting. Its policy compliance block records no deploy, public publishing, production DB/env mutation, PR review/approval/merge, Nango use, or secret value printing.

## Routing rule

1. Treat this as an **automation-permission evidence packet**, not authority to change repository settings, GitHub token scopes, workflow permissions, branch protection, or provider configuration.
2. Safe gardener output is local-only: preserve run IDs, affected workflow class, and the distinction between PR-permission failure and official-docs material-change evidence.
3. Closure requires a later authorised engineering lane or a newer work-discovery/Shipit artifact that names the same run/successor as resolved.
4. Do not rerun workflows, edit source, create branches, commit, push, approve/merge PRs, inspect secrets/env, change GitHub/Vercel/Railway settings, deploy, publish, use Nango, or create OAuth/vendor accounts from gardener mode.

## Missing knowledge element captured

The wiki already had [[unite-group-official-docs-material-change-gate-2026-07-19]] for baseline/material-change failures. This page captures the separate **official-docs PR permission failure** lane so future agents do not merge permission remediation, baseline review, and provider/deploy repair into one unsafe action.

## Cross-links

[[knowledge/agent-engineering/_domain]] · [[unite-group-official-docs-material-change-gate-2026-07-19]] · [[shipit-work-discovery-reconciliation-2026-07-17]] · [[daily-brief-freshness-correction-gate-2026-07-18]]

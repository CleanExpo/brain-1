---
title: Pi-Dev-Ops PR 597 Python Pytest Failure 2026-07-19
created: 2026-07-19
updated: 2026-07-19
type: query
tags: [agent-engineering, ci, github, nexus]
sources:
  - ../../Outcomes/work-discovery/2026-07-19-0949.md
  - ../../Outcomes/shipit-control/2026-07-19-0953.md
  - ../../Outcomes/youtube-wiki-ingest/20260719-095554-manifest.json
confidence: medium
---

# Pi-Dev-Ops PR #597 Python Pytest Failure — 2026-07-19

Safety marker: no new vendor/account/OAuth, no Nango, no secret/API-key inspection, no env/provider mutation, no deploy/public publishing from gardener mode; no deploys.

## Evidence bundle

- Work-discovery `nexus-work-discovery-2026-07-19-0949` introduced Pi-Dev-Ops draft PR `#597` as the highest-priority current work item: `nwd-20260719-0949-001`, priority `119`, level `L2`, approval_required `False`.
- The PR is reported as draft / `MERGEABLE` / `UNSTABLE`. The failing lane is the GitHub **Python** gate on run `29665737007`, failed job `Python`, failed step `Pytest unit tests`. Adjacent checks named by work-discovery were success/skipped: frontend, secrets scan, DESIGN.md lint, Prove-It evals, API smoke, and Vercel Preview Comments.
- The paired Shipit tick at `2026-07-19 09:53` reported `DONE`, `BLOCKED`, `NEED APPROVAL`, and `Next 3` as `None`; treat that as a quiet status signal only. It does not supersede the fresher work-discovery PR/CI evidence.
- The YouTube/wiki ingest `20260719-095554` promoted `12` metadata records into the wiki and removed staging, but transcripts are still blocked by `youtube_transcript_api` API drift. This PR failure note is grounded in local work-discovery evidence, not YouTube transcript claims.

## Missing knowledge element captured

The wiki already had Pi-Dev-Ops smoke, sandbox drift, Vercel red-status, and Linear Evidence Audit buckets. It did not yet have a current **open draft PR Python pytest failure** bucket for PR `#597`, where the actionable evidence is a unit-test lane rather than provider/deploy status or scheduled smoke drift.

## Report-only handling rule

1. Keep PR `#597` separate from Pi-Dev-Ops Vercel deployment-blocked status, Pipeline Smoke E2E, Sandbox Framework Drift, and Linear Evidence Audit lanes.
2. A safe next artifact is a non-mutating evidence/spec packet naming PR `#597`, run `29665737007`, job `Python`, and step `Pytest unit tests`.
3. Do not checkout, edit source, rerun workflows, comment/edit/merge/close the PR, create branches, stage, commit, push, deploy, inspect credentials, or mutate providers from gardener mode.
4. If an authorised implementation lane opens later, closure requires either a newer passing Python gate on PR `#597` or a concrete failing test assertion copied from allowed CI logs and linked to a patch.
5. Shipit quiet ticks must cite the PR/run or newer replacement evidence before they can downgrade this lane.

## Cross-links

[[knowledge/agent-engineering/_domain]] · [[pi-devops-pipeline-smoke-e2e-failure-2026-07-18]] · [[pi-devops-combined-red-status-disposition-2026-07-18]] · [[github-collector-degraded-evidence-mode-2026-07-18]] · [[shipit-work-discovery-reconciliation-2026-07-17]]

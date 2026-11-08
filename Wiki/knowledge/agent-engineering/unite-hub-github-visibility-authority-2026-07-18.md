---
title: Unite-Hub GitHub Visibility Authority 2026-07-18
created: 2026-07-18
updated: 2026-07-19
type: query
tags: [agent-engineering, nexus, github, control-plane]
sources:
  - ../../Outcomes/work-discovery/2026-07-18-0419.md
  - ../../Outcomes/work-discovery/2026-07-18-1310.md
  - ../../Outcomes/work-discovery/2026-07-19-0333.md
  - ../../Outcomes/shipit-control/2026-07-18-0422.md
confidence: medium
---

# Unite-Hub GitHub Visibility / Authority Repair Packet — 2026-07-18

## Evidence
The 04:19 Nexus continuous work-discovery report promoted `nwd-2026-07-18-0419-09-unite-hub-visibility` as the highest-priority current item: a read-only GitHub probe for `CleanExpo/Unite-Hub` failed with `GraphQL: Could not resolve to a Repository with the name 'CleanExpo/Unite-Hub'`. The same scan records `/Users/phillmcgurk/Unite-Hub` as missing locally, while Unite-Group, Synthex, RestoreAssist, Pi-Dev-Ops, and the 2nd Brain all had local evidence handles. The 04:22 Shipit control tick is quiet (`DONE/BLOCKED/NEED APPROVAL/Next 3/Escalations` all `None`), so this remains a work-discovery evidence packet rather than a Shipit action.

The 13:10 work-discovery refresh keeps `Unite-Hub source-of-truth authority mismatch remains blocked` in the top 5: `/Users/phillmcgurk/Unite-Hub` is not a local git repo, `gh pr list` and `gh run list` for `CleanExpo/Unite-Hub` returned repository Not Found / HTTP 404, and Unite-Group `AGENTS.md` evidence says Unite-Hub was wound down on 2026-06-20. This strengthens the interpretation that the target may be intentionally decommissioned or renamed; it still does not authorise repo creation, clone, remote mutation, cron edit, or authority recreation.

The 03:33 work-discovery scan on 2026-07-19 reports `/Users/phillmcgurk/Unite-Hub` as missing locally and queues `nwd-2026-07-19-0333-unite-hub-missing` as a report-only visibility packet. Keep the status as `visibility blocked` until an authorised lane confirms the canonical repo/path; do not create, clone, rename, reconnect, or mutate scheduler configuration from gardener mode.

## Interpretation
Do not infer that Unite-Hub has no PRs, CI, backlog, or active work from the failed probe. The current fact is narrower: the existing GitHub query target and/or local path is not visible to the current authenticated environment. Until authority is restored, all Unite-Hub status claims should be labelled `visibility blocked` rather than `healthy`, `empty`, or `complete`.

## Safe next packet
1. Confirm the canonical source of truth: `Unite-Group` may be the active surface while `Unite-Hub` is legacy, renamed, private, transferred, or absent.
2. Re-run only read-only repository visibility checks using existing GitHub credentials and existing local paths; no new accounts, OAuth apps, connector vendors, or Nango.
3. If a renamed repo is found, update future discovery config/path references with explicit approval trail; do not mutate cron jobs from gardener mode.
4. If the repo is intentionally absent, record an authority note so future scanners stop treating it as a missing health signal.
5. Keep all remediation local/report-only until a human approves any credential, repo-setting, or scheduler change.

## Missing knowledge element
The wiki still lacks an evergreen **repo visibility triage checklist** that covers: GitHub GraphQL `Could not resolve`, repository rename/transfer, org membership scope, local path mismatch, and the difference between `not visible` vs `not active`. This page is the current evidence seed; a future source-grounded page should add official GitHub docs for repository visibility/API error semantics before becoming a reusable playbook.

## Cross-links
[[knowledge/agent-engineering/nexus-top-5-project-gap-research-2026-07-16]] · [[knowledge/agent-engineering/shipit-work-discovery-reconciliation-2026-07-17]] · [[knowledge/agent-engineering/local-workspace-drift-containment-2026-07-18]]

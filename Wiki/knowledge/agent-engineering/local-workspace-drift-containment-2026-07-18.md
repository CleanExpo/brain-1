---
title: Local Workspace Drift Containment 2026-07-18
created: 2026-07-18
updated: 2026-07-19
type: query
tags: [agent-engineering, nexus, control-plane, ci]
sources: [Outcomes/work-discovery/2026-07-18-0006.md, Outcomes/work-discovery/2026-07-18-0840.md, Outcomes/work-discovery/2026-07-18-1310.md, Outcomes/work-discovery/2026-07-18-1856.md, Outcomes/work-discovery/2026-07-19-0333.md]
confidence: medium
---

# Local Workspace Drift Containment — 2026-07-18

## Evidence
Current work-discovery run `nexus-work-discovery-2026-07-18-0006` reports multiple local-state drifts without authorising cleanup:

| Repo/workspace | Evidence | Candidate |
|---|---|---|
| RestoreAssist | `/Users/phillmcgurk/RestoreAssist` on `main` at `9608e2cc`, behind origin/main by 234 with broad dirty state | `nwd-20260718-0006-003` |
| Unite-Group | `/Users/phillmcgurk/Unite-Group` on `feat/crm-digest-read-surface-signals`, ahead/behind `1/1`, with modified Margot docs | `nwd-20260718-0006-004` |
| Pi-Dev-Ops/Pi-CEO | `/Users/phillmcgurk/Pi-CEO` on `main` at `f572ce51`, behind 43, with one modified Plaud brain note and untracked `.harness/swarm/drafts/` | `nwd-20260718-0006-007` |
| Synthex | `/Users/phillmcgurk/Synthex` on `main`, behind 4 and clean | `nwd-20260718-0006-010` |

## 08:40 refresh
Work-discovery `nexus-work-discovery-2026-07-18-0840` keeps the same containment class alive with fresher counts: RestoreAssist `main` is behind 241 with `changed_lines=1225`; Synthex `main` is behind 9 and clean; Pi-CEO `main` is behind 43 with `changed_lines=2`; Unite-Group is on `feat/crm-digest-read-surface-signals`, ahead 1/behind 1 with `changed_lines=2`; 2nd-brain is ahead 1 with large generated-output drift. These are inventory facts only, not cleanup authority.

## 13:10 refresh
Work-discovery `nexus-work-discovery-2026-07-18-1310` confirms the containment class is still current but shifts the disposition map: RestoreAssist remains on `main` at `9608e2cc`, ahead 0/behind 242, `dirty_count=1225`; Unite-Group remains on `feat/crm-digest-read-surface-signals` at `5f0bb285a`, ahead 1/behind 5, `dirty_count=2`; Pi-CEO remains on `main` at `f572ce51`, ahead 0/behind 43, `dirty_count=2`; Synthex is clean but behind 9; 2nd-brain is ahead 1 with large inherited generated-output drift before allowed report writes. The same scan says fresh GitHub open PR lists are empty for Pi-Dev-Ops, Unite-Group, Synthex, and RestoreAssist, so the primary local risk is workspace preservation/sync authority, not active PR merge-gating.

## 14:44 refresh
Work-discovery `nexus-work-discovery-2026-07-18-1444` keeps local drift in the top 5: RestoreAssist `main` remains at `9608e2cc`, ahead 0/behind 242 with at least 40 sampled dirty files and prior `dirty_count=1225`; Unite-Group remains on `feat/crm-digest-read-surface-signals` at `5f0bb285a`, ahead 1/behind 5 with two Margot doc dirty files; Pi-CEO remains on `main` at `f572ce51`, behind 43 with Plaud-brain plus `.harness/swarm/` dirty/untracked paths; Synthex is clean but behind 9. Fresh GitHub PR lists are empty for Pi-Dev-Ops, Unite-Group, Synthex, and RestoreAssist; RestoreAssist production smoke completed success during final read-back. Safety marker: no new vendor/account/OAuth, no Nango, no secret/API-key inspection, no env/provider mutation, no deploy/public publishing from gardener mode.

## 15:23 refresh
Work-discovery `nexus-work-discovery-2026-07-18-1523` keeps the same local containment posture but clarifies remote evidence boundaries: public REST showed no open PRs and latest 10 workflow runs were `success` for Unite-Group, Synthex, and RestoreAssist, while Pi-Dev-Ops and Unite-Hub REST probes remained HTTP 404 because the collector could not use `gh`. Local state still needs operator disposition before mutation: Pi-CEO `main` at `f572ce51`, behind 43, `dirty_count=2`; Unite-Group `feat/crm-digest-read-surface-signals` at `5f0bb285a`, ahead 1/behind 5, `dirty_count=2`; Synthex `main` at `42a6279f`, behind 9, clean; RestoreAssist `main` at `9608e2cc`, behind 242, `dirty_count=1225`; 2nd-brain `main` at `362c5a5`, ahead 1 with inherited generated-output drift. Safety marker: no new vendor/account/OAuth, no Nango, no secret/API-key inspection, no env/provider mutation, no deploy/public publishing from gardener mode.

## 18:56 refresh
Work-discovery `nexus-work-discovery-2026-07-18-1856` keeps local drift in the current top backlog while fresh GitHub PR probes return no open PRs for Pi-Dev-Ops, Unite-Group, Synthex, and RestoreAssist. Local state still needs operator disposition before mutation: RestoreAssist `main` at `9608e2cc`, behind 242 with broad dirty surface; Unite-Group on `feat/crm-digest-read-surface-signals` at `5f0bb285a`, ahead 1/behind 5 with 2 modified Margot docs; Pi-CEO `main` at `f572ce51`, behind 43 with 2 changed entries; Synthex `main` at `42a6279f`, behind 9 and clean; Unite-Hub path exists but is not a git worktree; 2nd-brain `main` at `362c5a5` was ahead 1 with inherited generated-output drift before allowed report/queue writes. Safety marker: no new vendor/account/OAuth, no Nango, no secret/API-key inspection, no env/provider mutation, no deploy/public publishing from gardener mode; no deploys.

## 03:33 refresh
Work-discovery `nexus-work-discovery-2026-07-19-0333` keeps workspace drift as three of the top five packets after two failed-workflow packets: Unite-Group is on `feat/crm-digest-read-surface-signals@2b1c881f4`, ahead `5`/behind `7`, with two modified Margot docs; RestoreAssist is on `main@9608e2cc`, behind `242`, with `1225` dirty entries; Pi-Dev-Ops is on `main@f572ce51`, behind `43`, with a modified Plaud brain note plus untracked `.harness/swarm/drafts/`; Synthex is on `main@42a6279f`, behind `9`, clean; 2nd-brain has large inherited/concurrent generated-output drift. Treat all of this as inventory for an authorised repo lane, not cleanup authority from gardener mode.

## 06:05 refresh
Work-discovery `nexus-work-discovery-2026-07-19-0605` keeps local drift in the daily top backlog: RestoreAssist `main` has `1225` dirty entries and remains the highest local blocker; Pi-Dev-Ops/Pi-CEO `main` is behind `43` with `2` dirty entries; Unite-Group is on `feat/crm-digest-read-surface-signals` ahead `5`/behind `7` with `2` dirty Margot docs; Synthex is clean but behind `9`. The same plan classifies provider/deploy gates and checkout cleanup as blocked by operator decision. Treat these as disposition facts only: no pull/reset/stash/checkout/rebase/commit/push/delete from gardener mode. Safety marker: no new vendor/account/OAuth, no Nango, no secret/API-key inspection, no env/provider mutation, no deploy/public publishing from gardener mode; no deploys.

## Containment rule
1. Treat local drift as a **workspace containment inventory** before any cleanup. Do not pull, reset, stash, delete, checkout, or rebase from a reporting/gardener lane.
2. Separate clean-behind states from dirty-behind states; clean-behind repos can often be fast-forwarded by an authorised repo lane, while dirty-behind repos need owner-aware preservation.
3. Preserve exact branch, commit, ahead/behind, and dirty/untracked evidence in handoff packets.
4. For canonical-brain writes, avoid mixing Obsidian outcome mutations with product repo cleanup.
5. Supersede with a later report when authorised lanes reconcile local worktrees.

## Missing knowledge element captured
The wiki needed a reusable local workspace drift containment note that spans multiple Nexus repos. This page converts the current discovery evidence into a non-mutating handoff pattern.

## Links
[[knowledge/agent-engineering/_domain]] · [[nexus-top-5-project-gap-research-2026-07-16]] · [[pi-devops-pipeline-smoke-clone-auth-failure-2026-07-18]]

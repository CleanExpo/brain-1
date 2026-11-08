---
title: RestoreAssist PR 1974 Dirty Gate Disposition 2026-07-18
created: 2026-07-18
updated: 2026-07-18
type: query
tags: [agent-engineering, ci, security, nexus]
sources: [Outcomes/work-discovery/2026-07-18-0006.md, Outcomes/work-discovery/2026-07-18-0840.md, Outcomes/work-discovery/2026-07-18-1050.md, Outcomes/shipit-control/2026-07-18-1109.md, Wiki/sources/youtube-intelligence-2026-07-18.md]
confidence: medium
---

# RestoreAssist PR #1974 Dirty Gate Disposition — 2026-07-18

## Evidence
- Current work-discovery run `nexus-work-discovery-2026-07-18-0006` ranks `nwd-20260718-0006-002` as the second-highest active item.
- The evidence packet says CleanExpo/RestoreAssist PR `#1974` is open, non-draft, `CONFLICTING/DIRTY`.
- Failed checks listed by the discovery run: `Validate .claude/DESIGN.md`, `Quality Checks`, `Route Safety Scan`, and `Sketch E2E`.
- Production Vercel status was failed while sandbox succeeded.
- Discovery did not mutate branches, PRs, deployments, DBs, provider env, trackers, or client-facing surfaces.

## Update from 08:40 work-discovery
- Work-discovery `nexus-work-discovery-2026-07-18-0840` keeps PR `#1974` as the top active packet (`nwd-20260718-0840-001`, priority 116, L3, blocked).
- The refreshed evidence says the PR is still open/non-draft and failing `Route Safety Scan`, `Sketch E2E`, `Quality Checks`, `DESIGN.md lint`, plus the `restoreassist` Vercel context.
- The same scan separately flags `/Users/phillmcgurk/RestoreAssist` `main` as behind 241 with `changed_lines=1225`, so PR red-gate triage and local dirty-tree containment remain two linked but distinct operator-disposition lanes.
- Shipit `2026-07-18 08:48` reports all sections as `None`; treat that as quiet-state mismatch, not closure, because it does not name PR `#1974` or provide green/closed evidence.

## 10:50 refresh
- Work-discovery `nexus-work-discovery-2026-07-18-1050` supersedes earlier all-red wording: final REST poll showed PR `#1974` still open/non-draft at head `5281ca73993a`, `mergeable=true`, `mergeable_state=unstable`.
- At final read-back, Route Safety Scan, Sketch E2E, Validate `.claude/DESIGN.md`, and Vercel Preview Comments had succeeded; `Quality Checks` remained `in_progress`.
- RestoreAssist `main` remains a separate local workspace containment risk: branch `main` at `9608e2cc`, `origin/main` behind 241, `dirty_count=1225`.
- Because the last observed state was unsettled rather than final pass/fail, the safe action remains observation/disposition only: do not treat the PR as closed, green, mergeable-for-action, or failed beyond the explicit in-progress Quality Checks evidence.

## Disposition playbook
1. Treat this as an **evidence/disposition packet**, not an implementation lane, until a RestoreAssist-authorised agent is assigned.
2. Preserve the exact PR number, head SHA, check state, and dirty-workspace evidence in the handoff so the repair lane can separate PR quality settlement from local main cleanup.
3. Do not merge, rebase, force-push, rerun production deployment, inspect/change env, or clean local files from this gardener lane.
4. If a later work-discovery report shows PR `#1974` closed, rebased, green, or failed again, supersede this page rather than continuing to escalate stale evidence.
5. Pair with [[shipit-work-discovery-reconciliation-2026-07-17]] so quiet Shipit ticks do not hide a current RestoreAssist unsettled gate.

## Missing knowledge element captured
The wiki needed a current, PR-specific RestoreAssist red-gate disposition note. Older RestoreAssist pages covered PRs `#1969`, `#1970`, and `#1975`; this page grounds the new `#1974` failure in the latest discovery evidence without touching production systems.

## Links
[[knowledge/agent-engineering/_domain]] · [[nexus-top-5-project-gap-research-2026-07-16]] · [[shipit-work-discovery-reconciliation-2026-07-17]]

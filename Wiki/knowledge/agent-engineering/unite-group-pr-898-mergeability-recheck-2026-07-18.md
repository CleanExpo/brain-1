---
title: Unite-Group PR 898 Mergeability Recheck 2026-07-18
created: 2026-07-18
updated: 2026-07-18
type: query
tags: [agent-engineering, nexus, github, control-plane]
sources: [Outcomes/work-discovery/2026-07-18-1050.md, Outcomes/2026-07-18-nexus-daily-brief.md, Outcomes/shipit-control/2026-07-18-1109.md]
confidence: medium
---

# Unite-Group PR #898 Mergeability Recheck — 2026-07-18

## Evidence
- Work-discovery `nexus-work-discovery-2026-07-18-1050` says Unite-Group PR `#897` merged during the scan, while PR `#898` remained open, non-draft, at head `b18029b52534` with all checks successful.
- The same report says final `mergeable_state` for `#898` remained `unknown` after the `#897` merge, so the safe status is not “auto-merge”; it is “human re-check mergeability and decide”.
- The daily brief still ranks Unite-Group `#895` as a direct merge action, but newer work-discovery evidence says `#895` and `#897` are merged and `#898` is the active Unite-Group PR.
- Shipit `2026-07-18 11:09` reports all sections as `None`; this is a quiet signal only, not a PR-disposition record.
- The gardener lane performed no PR review, merge, close, rerun, push, rebase, branch mutation, provider/env change, tracker mutation, deploy, client comms, new vendor, or Nango use.

## Recheck rule
For a green PR whose mergeability is `unknown` immediately after another related PR merges:
1. Preserve exact PR number, head SHA, check status, and the fact that mergeability is unknown.
2. Do not infer merge safety from passing checks alone; require a fresh authorised PR read-back or human GitHub review.
3. Treat stale daily-brief merge instructions as superseded by newer work-discovery evidence.
4. If a later authorised lane confirms mergeability or merges/closes the PR, supersede this note instead of continuing stale escalation.

## Missing knowledge element captured
The Wiki had green-PR disposition and daily-brief freshness rules, but lacked a Unite-Group-specific `#898` handoff after `#897` merged. This page preserves the mergeability uncertainty without mutating GitHub.

## Links
[[knowledge/agent-engineering/_domain]] · [[daily-brief-freshness-correction-gate-2026-07-18]] · [[green-pr-human-disposition-gate-2026-07-18]]

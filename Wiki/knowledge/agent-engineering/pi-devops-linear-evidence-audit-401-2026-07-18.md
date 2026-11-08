---
title: Pi-Dev-Ops Linear Evidence Audit 401 Repair Packet 2026-07-18
created: 2026-07-18
updated: 2026-07-18
type: query
tags: [agent-engineering, ci, github, nexus]
sources: [Outcomes/work-discovery/2026-07-18-0840.md, Outcomes/shipit-control/2026-07-18-0848.md]
confidence: medium
---

# Pi-Dev-Ops Linear Evidence Audit 401 Repair Packet — 2026-07-18

## Evidence
- Work-discovery `nexus-work-discovery-2026-07-18-0840` ranks `nwd-20260718-0840-003` as a top-3 active blocked packet: Pi-Dev-Ops Linear Evidence Audit run `29612609250` failed with `HTTP Error 401 Unauthorized`.
- The current cron shell did not have `gh` available, so the 08:40 report used unauthenticated REST plus local evidence and explicitly avoided overstating private Pi-Dev-Ops state.
- Local `/Users/phillmcgurk/Pi-CEO` was on `main` at `f572ce51`, behind 43, with `changed_lines=2`.
- Shipit `2026-07-18 08:48` reported no DONE/BLOCKED/NEED APPROVAL/Next 3 items, so it does not close or supersede the authenticated failure evidence.
- No token reveal, 1Password access, credential rotation, workflow rerun, issue mutation, external auth change, branch mutation, deploy, DB/env mutation, new vendor, or Nango action was performed by the discovery/gardener lane.

## Interpretation
Treat this as an **auth-bound CI evidence lane**, not a product-code failure until an authorised Pi-Dev-Ops operator validates the workflow with existing credentials. The 401 means the evidence audit could not authenticate to its target; it does not prove there are no Linear issues, no GitHub failures, or no Pi-Dev-Ops work.

## Safe repair packet shape
1. Preserve exact evidence handles: repo `CleanExpo/Pi-Dev-Ops`, run `29612609250`, local path `/Users/phillmcgurk/Pi-CEO`, branch/commit `main` / `f572ce51`, behind count 43, and the error `HTTP Error 401 Unauthorized`.
2. In a separately authorised lane, verify which existing credential the audit expects and whether the workflow has access to it. Do not reveal or rotate secrets in a gardener report.
3. Re-run or repair only after approval; this note is report-only and cannot mutate GitHub, Linear, 1Password, environment variables, or workflows.
4. If later work-discovery shows the audit green or replaced by a newer failing run, supersede this page with that evidence rather than carrying stale run IDs indefinitely.
5. Pair with [[pi-devops-pipeline-smoke-clone-auth-failure-2026-07-18]] because both are Pi-Dev-Ops automation-auth failures, but keep them separate: clone auth and Linear API auth have different blast radii and repair paths.

## Missing knowledge element captured
The wiki had a Pi-Dev-Ops clone-auth failure note, but lacked the newer Linear Evidence Audit 401 pattern. This page captures the current credential/auth blocker while preserving the safety boundary: no secret inspection, no credential mutation, no workflow rerun, and no external issue mutation from gardener mode.

## Links
[[knowledge/agent-engineering/_domain]] · [[nexus-top-5-project-gap-research-2026-07-16]] · [[shipit-work-discovery-reconciliation-2026-07-17]]

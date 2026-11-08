---
title: Nexus Approval Queue Hygiene 2026-07-18
created: 2026-07-18
updated: 2026-07-18
type: query
tags: [agent-engineering, nexus, control-plane, safety]
sources: [Outcomes/work-discovery/2026-07-18-0006.md, Outcomes/shipit-control/2026-07-18-0011.md]
confidence: medium
---

# Nexus Approval Queue Hygiene — 2026-07-18

## Evidence
- Current work-discovery run `nexus-work-discovery-2026-07-18-0006` lists `nwd-20260718-0006-008`: stale production-command guardrail rows remain pending in `/Users/phillmcgurk/2nd-brain/Decisions/approvals_queue.md`.
- The same run reports the queue had 6015 lines before the scan and stale pending guardrail rows such as `AQ-0950a3` / `AQ-7f0113` for heredoc/report-generation commands classified as production deploy/publish.
- The run did not edit, approve, deny, or execute anything in the approvals queue.
- The paired Shipit control tick at `2026-07-18 00:11` reported no DONE/BLOCKED/NEED APPROVAL items, which makes queue hygiene a reconciliation issue rather than a direct execution instruction.

## Hygiene playbook
1. Keep approval-queue cleanup separate from execution: stale queue rows should be closed, superseded, or annotated only by an authorised approval-hygiene lane.
2. Do not infer operator approval from the existence of pending rows, and do not execute commands merely because they were queued earlier.
3. When Shipit reports quiet but work-discovery sees stale approval rows, write a reconciliation packet rather than mutating approvals directly.
4. Prefer exact row IDs and source report timestamps in any cleanup handoff.
5. Supersede this note if a later discovery run proves the stale rows were closed or that the classifier was retuned.

## Missing knowledge element captured
The wiki had CI/security gate notes, but lacked a current approval-queue hygiene pattern for stale guardrail rows. This page records the evidence and the safe boundary: report-only, no approval mutation from the gardener.

## Links
[[knowledge/agent-engineering/_domain]] · [[shipit-work-discovery-reconciliation-2026-07-17]] · [[nexus-top-5-project-gap-research-2026-07-16]]

# Linear project inventory and clean-up candidates — 23/10/2026

Source: Linear MCP `list_projects` (all 45 non-archived projects, one page, hasNextPage=false), read 23/10/2026 ~11:50 AEST.
What this is for: the first clean-up list for the senior orchestrator goal. Nothing has been archived. Archive needs
Phill's yes on this list. Archive, never delete (archived projects can be restored).

## Group 1 — already finished or cancelled (9). Safe to ARCHIVE.

| Project | Status | Closed |
|---|---|---|
| RestoreAssist Revenue (P-RA-41) | Completed | 15/09/2026 |
| RestoreAssist V2 (P-RA-19) | Completed | 15/09/2026 |
| RA Billing v2 (P-RA-22) | Completed | 19/05/2026 |
| Synthex Video Engine (P-RA-20) | Completed | 19/05/2026 |
| DR-NRPG Contractor Onboarding (P-DR-12) | Completed | 19/05/2026 |
| Node Starter (P-UNI-10) | Completed | 19/05/2026 |
| Margot for CCW (P-UNI-35) | Canceled | 06/07/2026 |
| Dimitri ITR Platform (P-UNI-29) | Canceled | 30/08/2026 |
| Duncan ITR Platform (P-UNI-26) | Canceled | 15/06/2026 |

## Group 2 — not started and untouched since July (8). Phill decides: keep, merge or archive.

| Project | Status | Last updated |
|---|---|---|
| Second Brain (brain-1) (P-UNI-38) | Backlog | 13/07 |
| Nexus Concierge OS (P-UNI-33) | Backlog | 13/07 |
| Nexus Mesh — Fleet Activation (P-RA-31) | Backlog | 13/07 (sits under the RA team) |
| Duncan — Future Ideas (P-UNI-30) | Backlog | 13/07 |
| Brand OS Production Board (P-RA-28) | Backlog | 13/07 |
| Hermes Empire ↔ Laptop Agent Bridge (P-UNI-27) | Backlog | 13/07 |
| Bulcs (P-UNI-24) | Backlog | 13/07, target 30/06 passed |
| Disaster Recovery Website (P-DR-14) | Backlog | 13/07 |

## Group 3 — marked "In Progress" but untouched since July (5). Status is stale either way.

| Project | Last updated | Note |
|---|---|---|
| AI Websites (P-SYN-37) | 13/07 | |
| Nexus Skill Pack — Rollout (P-UNI-36) | 13/07 | overlaps Skills Library (P-RA-40) |
| ATIA (P-UNI-25) | 13/07 | |
| Margot (P-RA-23) | 13/07 | target 31/05 passed |
| Bron Portable Agent (P-UNI-18) | 13/07 | |

## Group 4 — filed in the wrong team (data-cleanliness, fix by moving not archiving)

- Skills Library (P-RA-40), Pi-Dev-Ops (P-RA-21), Nexus Mesh (P-RA-31), Brand OS (P-RA-28) sit under the
  RestoreAssist team but are not RestoreAssist work.
- Mission Control (P-UNI-45) and Durable Agent Harness (P-UNI-50) both cover orchestration; the senior orchestrator
  should live under ONE of them (recommend Mission Control).

## Overdue target dates on live projects
RestoreAssist (30/06), Synthex (30/06), CCW CRM (30/06), ATO (30/03), Unite-Group (30/06): targets passed while
"In Progress". Reset or clear them so the orchestrator does not rank on dead dates.

## Not yet measured
Issue-level staleness (open issues untouched 60+ days, duplicates, issues pointing at merged PRs) — next pass,
per team, read-only.

## Outcome 23/10/2026 (Phill: "archive group 1")
- Archived (5): RA Billing v2, Synthex Video Engine, Margot for CCW, Dimitri ITR Platform, Duncan ITR Platform.
- Refused by Linear (4), because they still hold open tickets: RestoreAssist Revenue (13 open, incl. security RA-7470 plaintext prod secrets, RA-7511/7512 sandbox creds), RestoreAssist V2 (6), DR-NRPG Contractor Onboarding (1, marked Duplicate), Node Starter (2, incl. UNI-2698 eval() security).
- Finding: "Completed" projects are hiding live work, including security tickets. Plan: move live tickets to the live project, close duplicates, then archive.

## Research pack added 23/10/2026
This folder now holds the orchestrator design (README.md) plus distilled notes: claude-agent-sdk, claude-code-multi-agent, anthropic-orchestration-patterns, linear-api, linear-agents, claiming-and-leases, scale-and-sandboxing, knowledge-loop, estate-mission-control-today, estate-overlap-map. Written from MacBook session; Pi-Dev-Ops read at origin/main 285eeea0.

---
type: session-digest
name: session-agent-a9
description: "I need to understand exactly how the Pi-CEO swarm already creates/syncs Linear (linear.app) issues, so I can reuse that mechanism to link t…"
project: ITR-Button
branch: HEAD
session_id: agent-a92289cf48792c0dd
date: 2026-06-21
turns: 10u/15a
---

# Session digest — ITR-Button (2026-06-21)

## Intent
I need to understand exactly how the Pi-CEO swarm already creates/syncs Linear (linear.app) issues, so I can reuse that mechanism to link the ITR-Button project (Duncan Perkins / "Dimitri ITR Platform", issues under the `UNI-` prefix) to L…

## Tools used
Read×4, Bash×3, Grep×2

## Conclusions (last assistant output)

I have everything. Let me quickly check the two ready-to-run hermes scripts to confirm they hit the UNI team and how auth is loaded.

I have all four answers with citations. ## Pi-CEO Linear Mechanism — Findings **1. Issue-creation code path + API method** - `save_issue()` at `/Users/phill-mac/Pi-CEO/Pi-Dev-Ops/swarm/linear_tools.py:170-241`. It builds an `IssueCreateInput` and runs the `issueCreate` GraphQL mutation (lines 217-227). - API: **Linear GraphQL** (`https://api.linear.app/graphql`, `linear_tools.py:37`) called direc…

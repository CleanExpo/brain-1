---
type: session-digest
name: session-agent-a8
description: "Determine whether a Linear (linear.app) MCP connector / claude.ai connector is configured on this machine and under what identity/account, …"
project: ITR-Button
branch: HEAD
session_id: agent-a89ff219a4c0c708c
date: 2026-06-21
turns: 7u/11a
---

# Session digest — ITR-Button (2026-06-21)

## Intent
Determine whether a Linear (linear.app) MCP connector / claude.ai connector is configured on this machine and under what identity/account, so we can use it. The user says "the system already has the connection — check other accounts (check…

## Tools used
Bash×4, Grep×1, Read×1

## Conclusions (last assistant output)

Let me check the per-project enabled/disabled MCP json lists (68 occurrences each) to see if Linear is explicitly enabled/disabled, and check the desktop config + which project this CWD maps to.

I have enough to report. The Linear connector is a claude.ai-managed connector (not a local `mcpServers` entry), tied to the single logged-in account which is unite-group. Let me confirm there's only one account profile and verify the connection's current health via the connections.md note (already showed NEEDS AUTH as of 2026-06-15). ## Findings: Linear connector status **1. Does a Linear connec…

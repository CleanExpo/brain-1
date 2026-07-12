---
type: session-digest
name: session-agent-aa
description: "Hunt for any existing Linear (linear.app) API credentials/tokens on this Mac so we can link a project to Linear programmatically. The user …"
project: ITR-Button
branch: HEAD
session_id: agent-aa548505293760f7c
date: 2026-06-21
turns: 13u/18a
---

# Session digest — ITR-Button (2026-06-21)

## Intent
Hunt for any existing Linear (linear.app) API credentials/tokens on this Mac so we can link a project to Linear programmatically. The user confirms a Linear connection already exists somewhere (possibly under the "unite-group" account/work…

## Tools used
Grep×13, Bash×1

## Follow-up user turns (corrections / decisions)

- 17:LINEAR_API_KEY=[REDACTED:LINEAR_API]
- 571: LINEAR_API_KEY: [REDACTED:LINEAR_API] 604: LINEAR_ACCESS_TOKEN: [REDACTED:LINEAR_API]
- No matches found
- 8:LINEAR_API_KEY=[REDACTED:LINEAR_API] 16:LINEAR_TEAM_ID=a8a52f07-63cf-4ece-9ad2-3e3bd3c15673 17:LINEAR_PROJECT_ID=f45212be-3259-4bfb-89b1-54c122c939a7
- 20:LINEAR_API_KEY=""

## Conclusions (last assistant output)

Good hits. Let me check the remaining locations and grab the team/workspace identifiers, plus connections.md and other env backups.

I have everything needed. Two distinct live Linear keys were found, plus team/project IDs. ## Linear credentials found | File | Var name | Present? | Key-prefix | |---|---|---|---| | `~/.hermes/.env` (line 17) | `LINEAR_API_KEY` | yes | `lin_api_Cedk…` | | `~/.hermes/config.yaml` (571) | `LINEAR_API_KEY` | yes | `lin_api_wItH…` | | `~/.hermes/config.yaml` (604) | `LINEAR_ACCESS_TOKEN` | yes | `li…

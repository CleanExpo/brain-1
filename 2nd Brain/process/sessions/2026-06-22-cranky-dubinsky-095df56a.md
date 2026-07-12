---
type: session-digest
name: session-095df56a
description: "Lets fix the issue with this issue: Service is busy Try again in a moment, or switch to a different model."
project: cranky-dubinsky
branch: claude/cranky-dubinsky
session_id: 095df56a-a404-4730-b8ed-dcadc532c4da
date: 2026-06-22
turns: 12u/24a
---

# Session digest — cranky-dubinsky (2026-06-22)

## Intent
Lets fix the issue with this issue: Service is busy Try again in a moment, or switch to a different model.

## Tools used
Grep×3, Bash×2, Edit×2, Skill×1, Read×1

## Follow-up user turns (corrections / decisions)

- No matches found
- Found 15 files scripts/linear-export.mjs public/dimitri-embed-sdk.mjs lib/xpm-lodgement.ts lib/telegram/intake.ts lib/telegram-server.ts lib/prefill.ts lib/post-lodgement.ts lib/partner-config.ts lib…
- Ok, then do it, I though you have the ability to use each and all models to perform the tasks the best way to limit the issues
- Launching skill: update-config
- total 24 drwxr-xr-x 6 phill-mac staff 192 Jun 22 11:10 . drwxr-xr-x 34 phill-mac staff 1088 Jun 22 11:10 .. -rw-r--r-- 1 phill-mac staff 182 Jun 22 11:10 launch.json -rw-r--r-- 1 phill-mac staff 51 J…

## Conclusions (last assistant output)

Done. Valid JSON, gitignored. **What I changed** — `.claude/settings.local.json` for this project now sets: - `model: claude-sonnet-4-6` — Sonnet 4.6 as the session default. It carries near-Opus quality for this build work but sits on higher-availability capacity, so the overload/"Service is busy" errors hit far less often. - `availableModels` allowlist — Sonnet 4.6, Opus 4.6, Haiku 4.5. When one…

API Error: 529 {"type":"error","error":{"type":"overloaded_error","message":"Overloaded"},"request_id":"req_011CcHRpnfFRP15Rrz9mbaXp"}

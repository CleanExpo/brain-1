---
type: session-digest
name: session-f3ab667f
description: "Pull all Duncan Perkins based scope and work into this Project Folder. Search the Mac Mini Drive, Github, Vercel, and Linear to ensure you …"
project: ITR-Button
branch: HEAD
session_id: f3ab667f-b21b-443f-942d-d8d3f69984c4
date: 2026-06-21
turns: 105u/211a
---

# Session digest — ITR-Button (2026-06-21)

## Intent
Pull all Duncan Perkins based scope and work into this Project Folder. Search the Mac Mini Drive, Github, Vercel, and Linear to ensure you are capturing it all. I need is all cleaned up, removed from folders it does not need to be in, and …

## Tools used
Bash×46, Edit×13, Read×11, Write×7, ToolSearch×7, TodoWrite×5, Agent×4, Glob×3, mcp__mcp-registry__search_mcp_registry×2, Skill×2, AskUserQuestion×1, ExitPlanMode×1

## Follow-up user turns (corrections / decisions)

- total 0 drwxr-xr-x 2 phill-mac staff 64 Jun 22 06:15 . drwxr-x---+ 131 phill-mac staff 4192 Jun 22 06:18 .. ---ITR-BUTTON ABOVE---
- /opt/homebrew/bin/gh /Users/phill-mac/Library/pnpm/vercel linear not found --- github.com ✓ Logged in to github.com account CleanExpo (keyring) - Active account: true - Git operations protocol: https…
- ===VERCEL PROJECTS=== Fetching projects in unite-group > No projects found under unite-group  [1s] Shell cwd was reset to /Users/phill-mac/ITR-Button
- ===VERCEL TEAMS=== Fetching teams Fetching user information id Team name unite-group Unite-Group ===PROJECTS (current scope all)=== Fetching projects in unite-group > No projects found under unite-gr…
- ===/Volumes/Claude duncan/itr search=== (done)

## Conclusions (last assistant output)

Confirmed: `lib/tax/calc.ts` hard-codes all rates as inline literals — deterministic (no LLM, no I/O) but **not** sourced from a cited rate file. Fixing CA-5 and the standing rule.

Veto addressed. I re-read every guard's implementation and corrected the spec — the contrarian was right that "already exists in code" hid real gaps. Here's what changed, each now backed by file:line: **Claims I corrected (were wrong):** 1. **"Weighted-checksum TFN detection, redacts to `[REDACTED_TFN]`"** → reality: a plain 9-digit regex + key-name check, no checksum ([tfn-guard.ts:1-7](lib/api/…

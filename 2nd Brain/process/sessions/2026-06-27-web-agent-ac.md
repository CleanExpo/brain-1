---
type: session-digest
name: session-agent-ac
description: "Read-only audit of /Users/phill-mac/pi-seo-workspace/unite-group/apps/web (clean main). Lens: route + page health. Conventions: every API r…"
project: web
branch: HEAD
session_id: agent-ac29ad5d7aedfad13
date: 2026-06-27
turns: 26u/55a
---

# Session digest — web (2026-06-27)

## Intent
Read-only audit of /Users/phill-mac/pi-seo-workspace/unite-group/apps/web (clean main). Lens: route + page health. Conventions: every API route needs `export const dynamic = 'force-dynamic'`; errors return `NextResponse.json({error}, {stat…

## Tools used
Bash×17, Read×8

## Follow-up user turns (corrections / decisions)

- -rw-r--r--@ 1 phill-mac staff 324 27 Jun 16:10 page.tsx
- -rw-r--r--@ 1 phill-mac staff 413 27 Jun 19:27 page.tsx
- (Bash completed with no output)
- File does not exist. Note: your current working directory is /Users/phill-mac/pi-seo-workspace/unite-group/apps/web.
- File does not exist. Note: your current working directory is /Users/phill-mac/pi-seo-workspace/unite-group/apps/web.

## Conclusions (last assistant output)

Now let me search for error handling issues in API routes systematically.

## Audit Results: Route & Page Health I've completed a systematic scan of the Unite-Group app's API routes and founder page segments. Here are the concrete issues found: ### [VERIFIED] Issue Category 1: Raw Error Message Leaks (P1 — Data Leak / Info Disclosure) **Pattern**: `return NextResponse.json({ error: error.message }, ...)` returns raw database/provider errors directly to client. These can…

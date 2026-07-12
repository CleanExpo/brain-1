---
type: session-digest
name: session-agent-a7
description: "Extract concrete launch values from the RestoreAssist codebase at /Users/phill-mac/RestoreAssist (Next.js, Prisma, Supabase). I need REAL v…"
project: marketing-kit
branch: HEAD
session_id: agent-a7adb369f5bfd0a9b
date: 2026-06-27
turns: 37u/54a
---

# Session digest — marketing-kit (2026-06-27)

## Intent
Extract concrete launch values from the RestoreAssist codebase at /Users/phill-mac/RestoreAssist (Next.js, Prisma, Supabase). I need REAL values to wire a marketing offer + email capture — cite file paths, do not guess. Report exact string…

## Tools used
Bash×24, Read×13

## Follow-up user turns (corrections / decisions)

- /Users/phill-mac/RestoreAssist/lib/ios-billing-guard.ts /Users/phill-mac/RestoreAssist/lib/pricing.ts /Users/phill-mac/RestoreAssist/lib/billing-completeness-check.ts /Users/phill-mac/RestoreAssist/l…
- /Users/phill-mac/RestoreAssist/app/api/push/subscribe
- (Bash completed with no output)
- (Bash completed with no output)
- EISDIR: illegal operation on a directory, read '/Users/phill-mac/RestoreAssist/app/api/push/subscribe'

## Conclusions (last assistant output)

I'll systematically extract these launch values from the RestoreAssist codebase. Let me start with a broad structure scan, then drill into each area.

Based on my systematic search of the RestoreAssist codebase, here are the concrete launch values: --- ## 1. PRICING / PLANS **File:** `/Users/phill-mac/RestoreAssist/lib/pricing.ts` | Plan | Price | Period | Trial Length | Report Credits | Per-Report Add-on | Notes | |------|-------|--------|--------------|-----------------|-------------------|-------| | **Free Trial** | $0 AUD | — | 15 days | 30…

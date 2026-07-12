---
type: session-digest
name: session-agent-af
description: "Read-only audit of /Users/phill-mac/pi-seo-workspace/unite-group/apps/web (clean main). Lens: schema ↔ types ↔ code integrity. Context: mig…"
project: web
branch: HEAD
session_id: agent-af305e1d505fdb9c8
date: 2026-06-27
turns: 40u/84a
---

# Session digest — web (2026-06-27)

## Intent
Read-only audit of /Users/phill-mac/pi-seo-workspace/unite-group/apps/web (clean main). Lens: schema ↔ types ↔ code integrity. Context: migration replayability was just fixed (60 migrations replay clean). database.ts is the prod-generated …

## Tools used
Bash×33, Read×7

## Follow-up user turns (corrections / decisions)

- 210
- campaign_assets: { foreignKeyName: "campaign_assets_campaign_id_fkey" foreignKeyName: "campaign_assets_social_post_id_fkey"
- /Users/phill-mac/pi-seo-workspace/unite-group/apps/web/src/lib/studio/studio-brand.ts:61: let query: any = (db.from('brand_profiles') as any)
- (Bash completed with no output)
- activities

## Conclusions (last assistant output)

Now let me extract all defined tables and search for query patterns:

## Audit Report: Schema ↔ Types ↔ Code Integrity **Status**: [VERIFIED] 22 high-signal issues found (P1 type drift on untyped tables queried in production). --- ### Summary The database type file (`src/types/database.ts`) is **stale**: 22 tables exist in production migrations and are actively queried in code but are not defined in the TypeScript schema. This blocks type-safe queries and creates s…

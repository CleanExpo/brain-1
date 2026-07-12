---
type: session-digest
name: session-agent-ad
description: "READ-ONLY investigation (do NOT change any code, do NOT deploy, do NOT touch Vercel project settings). I need a crisp factual assessment of…"
project: dreamy-gates
branch: claude/dreamy-gates
session_id: agent-ad4c91b635590c33e
date: 2026-06-20
turns: 22u/37a
---

# Session digest — dreamy-gates (2026-06-20)

## Intent
READ-ONLY investigation (do NOT change any code, do NOT deploy, do NOT touch Vercel project settings). I need a crisp factual assessment of two infrastructure-flavoured Linear tickets so I can decide whether they're actionable by an agent …

## Tools used
Bash×20, ToolSearch×1, mcp__9d9ff51d-2b8f-4dc6-b420-01836cda0c98__list_projects×1, mcp__9d9ff51d-2b8f-4dc6-b420-01836cda0c98__get_advisors×1

## Follow-up user turns (corrections / decisions)

- Fetching teams Fetching user information id Team name unite-group Unite-Group
- LINEAR_API_KEY=[REDACTED:LINEAR_API] --- ls: /Users/phill-mac/pi-seo-workspace/Disaster-Recovery/.env.local: No such file or directory
- {"errors":[{"message":"deprecated","path":["a"],"locations":[{"line":1,"column":7}],"extensions":{"type":"invalid input","code":"INPUT_ERROR","statusCode":400,"userError":true,"userPresentableMessage…
- 2026-06-17T22:34:37.996Z [@sentry/nextjs] It seems like you don't have a global error handler set up. It is recommended that you add a 'global-error.js' file with Sentry instrumentation so that React…
- {"errors":[{"message":"deprecated","path":["issueSearch"],"locations":[{"line":1,"column":2}],"extensions":{"type":"invalid input","code":"INPUT_ERROR","statusCode":400,"userError":true,"userPresenta…

## Conclusions (last assistant output)

Now I have the real root causes. Both sandbox failures are **missing env vars** (NEXT_PUBLIC_SUPABASE_URL / CRITICAL env vars), not rootDirectory — confirming DR-852's "Missing env vars (JWT_SECRET etc)" half but disproving its "rootDirectory not set" half. Let me confirm the dr-nrpg current production state one more time precisely (DR-848 core).

Confirmed. The two latest production deploys (today, 05:51 and 05:45 UTC) are READY. The Error deploys DR-848 cites are from 2026-06-17 and earlier — already superseded. I have everything needed. Writing the report. --- ## DR-848 — DR-NRPG Vercel deploy ERROR + 74 Supabase advisories **Vercel state [VERIFIED]:** Latest 2 production deploys of `dr-nrpg-platform` (nrpg.business) are `READY` (today …

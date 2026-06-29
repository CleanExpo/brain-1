---
type: session-digest
name: session-agent-aa
description: "Explore the repo ~/pi-seo-workspace/unite-group/apps/web (Next.js 16 App Router, "Unite-Group Nexus" founder CRM). I'm producing a producti…"
project: unite-group
branch: HEAD
session_id: agent-aa0239b8f20ebff79
date: 2026-06-28
turns: 47u/66a
---

# Session digest — unite-group (2026-06-28)

## Intent
Explore the repo ~/pi-seo-workspace/unite-group/apps/web (Next.js 16 App Router, "Unite-Group Nexus" founder CRM). I'm producing a production-readiness assessment and need the TESTING surface mapped — what's actually tested vs not. Investi…

## Tools used
Bash×37, Read×10

## Follow-up user turns (corrections / decisions)

- 24
- 294
- 237
- 245
- 148

## Conclusions (last assistant output)

I'll conduct a comprehensive testing surface audit of the Next.js app. Let me start by mapping the project structure and finding test configs, test files, and CI workflows.

## TESTING SURFACE AUDIT — Unite-Group Nexus (apps/web) ### 1. UNIT & INTEGRATION TESTS [VERIFIED] **Test File Inventory**: - **Total test files**: 448 files (src/ root) - **API route tests**: ~245 test files (src/app/api/*/route.test.ts) - **Library tests**: 155 (src/lib/**/*.test.ts) - **Component tests**: 29 (src/components/**/*.test.tsx) **Coverage Config** (vitest.config.mts:36–58): - **Thre…

---
type: session-digest
name: session-agent-a1
description: "You are the Supabase Hygiene specialist on a data-cleanup initiative for RestoreAssist. GOAL: a precise, evidence-backed health + cleanup r…"
project: competent-perlman-8fe7e3
branch: verifier-ledger
session_id: agent-a122284f9886e5611
date: 2026-06-15
turns: 18u/31a
---

# Session digest — competent-perlman-8fe7e3 (2026-06-15)

## Intent
You are the Supabase Hygiene specialist on a data-cleanup initiative for RestoreAssist. GOAL: a precise, evidence-backed health + cleanup report for the RestoreAssist Supabase project. READ-ONLY AUDIT — do NOT run apply_migration, execute_…

## Tools used
Bash×5, mcp__8777c965-460d-4500-92f4-872faed47b19__get_advisors×4, mcp__8777c965-460d-4500-92f4-872faed47b19__execute_sql×4, mcp__8777c965-460d-4500-92f4-872faed47b19__list_tables×2, ToolSearch×1, mcp__8777c965-460d-4500-92f4-872faed47b19__list_projects×1, mcp__8777c965-460d-4500-92f4-872faed47b19__list_migrations×1

## Follow-up user turns (corrections / decisions)

- === SECURITY: count by level+name === 99 INFO rls_enabled_no_policy 44 ERROR rls_disabled_in_public 13 WARN function_search_path_mutable 2 WARN authenticated_security_definer_function_executable 2 WA…

## Conclusions (last assistant output)

I have everything. Let me confirm the FK index column names and whether the 8 RLS-disabled tables have any policies (to phrase the fix correctly), plus check if the 106 no-policy tables are the service-only / intended ones. Quick targeted SELECTs against prod (read-only).

All confirmed. The 8 RLS-disabled tables have RLS off AND zero policies (genuinely exposed, not service-only with a policy waiting). The 4 FK columns are confirmed. I have all evidence needed. Here is the audit report. --- # RestoreAssist Supabase — Health & Cleanup Audit (READ-ONLY) **Project audited:** `udooysjajglluvuxkijp` ("restoreassist-prod-2026"), ap-southeast-2, PG 17.6. **This is produc…

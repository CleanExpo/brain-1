---
type: session-digest
name: session-agent-a8
description: "You are the DATA-MODEL & MIGRATION specialist auditing RestoreAssist (Prisma + Supabase Postgres). Working dir: /Users/phill-mac/RestoreAss…"
project: competent-perlman-8fe7e3
branch: rls-coverage-guard-1326
session_id: agent-a835ca4ff7f4f844e
date: 2026-06-15
turns: 20u/34a
---

# Session digest — competent-perlman-8fe7e3 (2026-06-15)

## Intent
You are the DATA-MODEL & MIGRATION specialist auditing RestoreAssist (Prisma + Supabase Postgres). Working dir: /Users/phill-mac/RestoreAssist/.claude/worktrees/competent-perlman-8fe7e3 (repo CleanExpo/RestoreAssist). READ-ONLY. EVIDENCE S…

## Tools used
Bash×18, Read×1

## Follow-up user turns (corrections / decisions)

- ./scripts/__tests__/audit-rls-coverage.test.ts === relations without onDelete (potential orphan risk) === 4 5970: material Material? @relation(fields: [materialId], references: [id]) 6075: material M…
- Permission to use Bash with command head -20 echo "=== models with NO @id and no @@id (no PK) ===" awk '/^model /{name=$2; body=""; pk=0} /@id|@@id/{pk=1} /^}/{if(name && !pk) print "NO PK: " name; n…
- Permission to use Bash with command echo "=== destructive DDL ===" grep -rlnE 'DROP TABLE|DROP COLUMN|TRUNCATE|SET DATA TYPE' prisma/migrations echo "=== no-PK models ===" awk '/^model /{name=$2; pk=…
- Permission to use Bash with command grep -rlnE 'DROP TABLE|DROP COLUMN|TRUNCATE' prisma/migrations 2>/dev/null has been denied.
- prisma/migrations/20260512000000_setup_wizard_phase_a/migration.sql prisma/migrations/20260403000003_add_insurer_profile/migration.sql prisma/migrations/20260525030000_voice_copilot_sessions/migratio…

## Conclusions (last assistant output)

Indexing hygiene is strong on these models. The dominant finding is RLS coverage. I have enough evidence for a solid report. Let me do one final confirmation: that these ungoverned tables are workspace/tenant-scoped (so they genuinely need RLS) and verify the InsurerProfile idempotent migration isn't a drift symptom.

I have all the evidence I need. The ungoverned tables carry tenant FKs (userId/inspectionId/workspaceId) confirming they need RLS. Here is the audit. --- # DATA-MODEL & MIGRATION AUDIT — RestoreAssist Scope: `prisma/schema.prisma` (193 models, 92 enums), `prisma/migrations/`, `supabase/migrations/`, `scripts/audit-rls-coverage.ts`. READ-ONLY. Review dimensions #7 / #16. ## Finding 1 — RLS coverag…

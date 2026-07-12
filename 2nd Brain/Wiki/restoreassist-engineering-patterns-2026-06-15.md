---
type: wiki
updated: 2026-06-15
---

# RestoreAssist Engineering Patterns (2026-06-15)

Reusable patterns from the 2026-06-15 RestoreAssist verifier + data-hygiene session. Cross-ref [[restore-assist]], [[portfolio-health-snapshot-2026-05-14]] (the "Supabase WARN lints / anon-readable" thread these close).

## Multi-domain Stop-verifier (PRs #1322/#1323/#1324)

RA's `.claude/hooks/stop-verifier.sh` Stop hook went from one hardcoded iOS-App-Review domain to a registry-driven router. `lib/domains.sh` declares each domain TAB-separated: `name <TAB> path-match-regex <TAB> static-check.sh <TAB> prompt-file`. The hook runs every domain whose path-match hits an edited file; two-stage per domain (deterministic `$0` static grep → LLM). A domain with prompt `-` is static-only (skips the LLM, stays $0). Domains shipped: `ios-app-review`, `migration-safety`, `claim-truthfulness`. `npm run verifier:ledger` rolls up `.claude/verifier-reports/*.json` into per-domain block/unverified counts. Adding a domain = one `printf` line + two files, no hook change.

## The tool_result-boundary bug (transcript parsing)

Claude Code transcripts store **tool_results as `type:"user"`** lines (array content of tool_result blocks). Anchoring "the current turn" on the *last* `type:"user"` line therefore lands on a tool_result, not the human prompt, and hides the turn's Bash/tool calls. Fix: anchor on a *genuine* prompt — string content, OR array content with a text block and NO tool_result blocks. This bit `gather-context.sh` and the claim-truthfulness check (which false-fired on its own author). Applies to any code that parses Claude Code JSONL.

## Supabase RLS policy patterns (PR #1326)

Four shapes for tenant-scoping a table, all via `pg_temp` emitter functions + `authenticated` role:
- **owner**: `"userId" = auth.uid()::text`
- **1-hop child→parent**: `EXISTS(SELECT 1 FROM parent p WHERE p.id = child.fk AND (p."userId"=auth.uid()::text OR workspace check))`
- **2-hop child→mid→grandparent** (NEW): when the mid table has no owner column (e.g. `ClaimSketch`, owned only via `inspectionId`). Inline a JOIN to the grandparent — **RLS does NOT recurse into subqueries**, so the grandparent predicate must be written into the child's policy, not relied on via the mid's own RLS.
- **reference read-all**: global non-tenant tables (no owner col) → `FOR SELECT TO authenticated USING (true)`; writes default-deny (service-role). Correct, NOT a USING(true) tenant leak.
Root ownership: `Inspection` = `userId`(req) + `workspaceId`(nullable), the workspace-backed root; `ClaimSketch` → `inspectionId` only.

## CRITICAL gotcha: pg_temp function collisions across migrations

Prisma applies **ALL migrations in ONE database session**, so `pg_temp` (session-temp) functions from earlier migrations persist. A new migration that re-declares `pg_temp.policy_child_via_parent(text,text,text)` collides with RA-4956's `pg_temp.policy_child_via_parent(text,text,text,bool DEFAULT true)` → `function … is not unique` (the 3-arg call matches both, since the 4th arg defaults). **Local-only tests miss this** (they apply only the new migration). Fix: give each migration's pg_temp emitters a unique prefix (used `rask_*`). Always test a new migration with the prior conflicting migration loaded in the same psql session.

## Validate RLS migrations against ephemeral Postgres

`docker run -d --rm postgres:16` + `test/rls/00_supabase_shim.sql` (manufactures `auth.uid()` from `current_setting('request.jwt.claims')::json->>'sub'`, plus `anon`/`authenticated`/`service_role` roles). Apply the real migration, then prove isolation: `SET ROLE authenticated; SELECT set_config('request.jwt.claims','{"sub":"<uuid>"}',false);` and confirm tenant A sees only A's rows. `open -a Docker` brings the daemon up in ~5s. This proved the 2-hop policy actually isolates, not just that policies exist.

## Shared-Supabase discovery (data-hygiene scoping)

The RestoreAssist Supabase **prod project is shared across multiple apps**. Many advisor findings are on tables/functions **absent from this repo's Prisma schema/migrations** — `products`/`customers`/`orders`/`quotes` ERP tables on `USING(true)`, `handle_new_user`, `verify_client_invite`, `ClientInvite`, `MobileInspection`. These are FOREIGN: unfixable via a RestoreAssist migration PR; need the owning app or a direct-Supabase migration. Lesson: before scoping a Supabase cleanup, grep `prisma/schema.prisma` to separate owned vs foreign objects.

## Security boundary: agents can't self-grant write

The Claude Code auto-mode classifier correctly **blocks an agent from editing its own `.claude/settings.json` permissions** to grant itself prod-write (Linear writes, Supabase mutations). That self-escalation must come from the founder's `/permissions` UI — by design, so no prompt-injection (a poisoned ticket/doc) can make an agent widen its own access to production. Read-only allowlist additions are blocked the same way; route them through `/permissions` too. The durable path is the "Allow / don't ask again" prompt, which resolves the correct (rotating) hashed MCP server id automatically.

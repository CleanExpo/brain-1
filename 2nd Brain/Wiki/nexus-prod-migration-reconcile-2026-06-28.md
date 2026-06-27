---
type: wiki
updated: 2026-06-28
---

# Nexus Prod Migration Reconciliation — 2026-06-28

Closes the [[unite-group-nexus-architecture]] re-audit program and reconciles the `apps/web` Supabase migration history against the shared prod DB `lksfwktwtmyznckodsau`. Prod is now **1747 tables** (was 1665 per [[sandbox-wizard-2026-05-12]]) — a shared DB co-tenanted with RestoreAssist and other portfolio surfaces.

## What was reconciled

Migration history had diverged **both ways** vs prod:
- **56 local-only** migration rows (files present, not recorded applied in prod) → **reconciled to 0**. 51 were repair/history-record rows; 5 were genuinely-unapplied additive migrations (`user_settings`, `campaign_assets`, `email_triage_results`, `experiments`, `advisory_cases`) → applied + verified in prod.
- **94 prod-only** rows (recorded applied in prod, no file locally) → **left untouched as a permanent architectural artifact** — shared-DB pre-convergence history. Resolving them needs either a mass-revert (mutates shared bookkeeping for other tenants) or `db pull` (would dump ~1747 tables); both judged worse than living with the mismatch.

Result: `supabase migration list --linked` = 0 local-only / 94 prod-only / 60 aligned. `db push --dry-run` reports nothing to push but still **errors on the 94 prod-only by design** — that is expected, not a regression.

## Reusable gotchas

- **`supabase migration repair` HANGS** when driven from a `while read … done < file` loop — stdin contention with the CLI. Run it standalone, or skip the CLI entirely and record history with a direct `INSERT` into `supabase_migrations.schema_migrations` via `supabase db query`.
- **Future prod migrations on this shared DB:** apply the SQL directly via `supabase db query`, then record the history row with a direct `INSERT`. Do not rely on the normal `db push` workflow — it errors on the 94 prod-only mismatch.
- Prod DB changes are **DB state, not git** — anyone reading only the repo won't see the reconciliation. The repo migration files already existed; only prod history + schema moved.

## Re-audit program close

- Code shipped to main (HEAD `e80bd39`): PRs **#516–#527** — re-audit backlog #519–#523, prod-migration docs #524–#526, digest-redaction #517/#518/#527.
- **B4** branch protection hardened: all 4 CI suites required, reviews=0, admins unenforced.
- **B7** decided: Dashboard stays as the landing surface.
- Deferred (owner = Phill): the 94 prod-only migrations; blocks only a clean `db push` workflow.

## Verification

```bash
cd ~/pi-seo-workspace/unite-group/apps/web
supabase migration list --linked     # 0 local-only / 94 prod-only / 60 aligned
supabase db push --linked --dry-run  # nothing to push; errors only on the 94 prod-only
```

## Cross-refs

[[sandbox-wizard-2026-05-12]] · [[unite-group-nexus-architecture]] · [[unite-group-rls-audit-2026-05-12]] · [[restoreassist-engineering-patterns-2026-06-15]]

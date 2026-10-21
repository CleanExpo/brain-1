---
title: RestoreAssist data and auth stack — latest versions, advisories and tenant isolation (21/10/2026)
type: source
status: working-interpretation
project: restoreassist
retrieved: 2026-10-21
created: 2026-10-21
repo_checked: /Volumes/Mini Mini 2T Storage/worktrees/RestoreAssist/ra-8043b (read-only; installed = package-lock.json entries)
sources:
  - https://registry.npmjs.org/<pkg> (dist-tags + publish times, fetched 21/10/2026)
  - https://api.github.com/advisories?ecosystem=npm&affects=<pkg> (gh api, GitHub Advisory Database)
  - https://github.com/advisories/GHSA-xmf8-cvqr-rfgj
  - https://github.com/advisories/GHSA-7rqj-j65f-68wh
  - https://github.com/advisories/GHSA-x445-f3h2-j279
  - https://github.com/nextauthjs/next-auth/releases/tag/next-auth%404.24.15
  - https://github.com/nextauthjs/next-auth (README)
  - https://github.com/nextauthjs/next-auth/security/policy
  - https://authjs.dev/getting-started/migrating-to-v5
  - https://github.com/prisma/prisma/releases
  - https://www.prisma.io/docs/orm/prisma-client/client-extensions
  - https://www.prisma.io/docs/orm/prisma-client/client-extensions/extension-examples
  - https://github.com/prisma/prisma-client-extensions/tree/main/row-level-security
  - https://www.prisma.io/blog/client-extensions-preview-8t3w27xkrxxn
  - https://supabase.com/docs/guides/database/postgres/row-level-security
  - https://supabase.com/docs/guides/database/prisma
  - https://www.postgresql.org/docs/current/ddl-rowsecurity.html (PostgreSQL 18.6)
  - https://zod.dev/v4/versioning
---

Evidence classes: READ_PRIMARY = registry JSON, gh api output, or page fetched and read (via WebFetch summary);
SNIPPET_ONLY = search result text only; UNVERIFIED = model memory or inference not checked; REPO = file:line in ra-8043b.
Web pages were read through a summarising fetcher, so quotes are close but not byte-exact.

## Versions

| package | installed (lockfile) | latest stable (source URL) | gap |
|---|---|---|---|
| prisma (CLI) | 7.9.1 (range ^7.9.1) | 7.10.1 — https://github.com/prisma/prisma/releases marks 7.10.1 "Latest" (npm tag `prev`) | 1 patch. **npm `latest` tag = 8.0.0-rc.24** (published 2026-10-21) |
| @prisma/client | 7.9.1 | 7.10.1 — registry.npmjs.org/@prisma/client `latest`, 2026-10-15 | 1 patch |
| @prisma/adapter-pg | 7.10.1 | 7.10.1 (lockfile) | none, but skewed vs client 7.9.1 |
| next-auth | **4.24.15** (range ^4.24.14) | 4.24.15 — registry `latest`, 2026-07-20; v5 still `beta` = 5.0.0-beta.32 | none in lockfile; range floor allows 4.24.14 |
| @next-auth/prisma-adapter | 1.0.7 | 1.0.7 — last published 2023-06-01 | legacy scope; v5 uses @auth/prisma-adapter 2.11.3 |
| @supabase/supabase-js | 2.118.0 | 2.118.0 — registry `latest`, 2026-10-15 (3.0.0-next.29 on `next`) | none |
| pg | 8.23.1 | 8.23.1 — registry `latest`, 2026-09-30 | none |
| zod | 3.25.76 (pinned) | 4.6.7 — registry `latest`, 2026-10-12; 3.25.76 is last 3.x (2025-07-08) | major |

All rows READ_PRIMARY (registry JSON + lockfile read 21/10/2026).

## Prisma

- Changes that matter (READ_PRIMARY, github.com/prisma/prisma/releases): 7.10.1 fixes "nested interactive
  transactions could leak into later, unrelated transactions" ("Prisma Client no longer modifies the options
  object"); Migrate refuses a shadow DB pointing at the main DB (P3025); deps "with security advisories were
  updated" (mysql2, fast-uri, deepmerge-ts, mariadb, source-map-js). No breaking changes listed. The
  transaction-leak fix matters directly to any `set_config`-inside-transaction tenant pattern (see below).
- 8.0.0 is in RC (rc.10–rc.24) with large breaking changes (contracts, `definePrismaConfig`, `// use prisma-8`
  header, middleware renamed to activity hooks). Hazard: `npm i prisma@latest` installs an RC today (READ_PRIMARY, registry).
- Advisories: GitHub Advisory Database returns none for prisma, @prisma/client, @prisma/adapter-pg,
  @next-auth/prisma-adapter (READ_PRIMARY; positive control: same query returned 14 for next-auth).
  `npm audit --package-lock-only --omit=dev`: 21 low/moderate, all transitive, none in these packages (READ_PRIMARY, local).
- Not affected. Action: **plan** — align prisma + @prisma/client to 7.10.1 (exact version, not `@latest`).
  Whether adapter-pg 7.10.1 strictly needs client 7.10.1: UNVERIFIED. Do not adopt 8.x until GA.

## next-auth (Auth.js v4)

Advisories (READ_PRIMARY, gh api + advisory pages, published 2026-07-23):

| ID | severity | v4 range (package table) | fixed | what | applies to RA? |
|---|---|---|---|---|---|
| GHSA-xmf8-cvqr-rfgj / CVE-2026-73418 | high | >=4.0.6, <=4.24.14 | 4.24.15 | `getToken()` throws on malformed `Authorization: Bearer` header → DoS (no data exposure) | Code path present: proxy.ts:299, :349, :387; lib/auth/get-api-session.ts:32. Fixed by locked 4.24.15 |
| GHSA-7rqj-j65f-68wh / CVE-2026-73420 | critical | >=4.10.3, <4.24.15 | 4.24.15 | email/magic-link normaliser homoglyph `@` bypass → account takeover | No `next-auth/providers/email` import found in lib/, app/, src/, proxy.ts (grep). Likely N/A; fixed anyway |
| GHSA-x445-f3h2-j279 / CVE-2026-73419 | medium | <=4.24.14 | 4.24.15 | OAuth state/nonce/PKCE cookies not bound to provider → attacker account linked to victim | Precondition met in part: Google + Apple, both `allowDangerousEmailAccountLinking: true` (lib/auth.ts:125, :147). Fixed by 4.24.15 |
| GHSA-8fpg-xm3f-6cx3 / CVE-2026-73421 | critical | v5 beta only | 5.0.0-beta.32 | config errors make existence-based auth checks fail open | Not affected (v4) |

Older advisories (CVE-2023-48309, CVE-2023-27490, GHSA-5jpx-9hw9-2fx4 etc.) all fixed at or below 4.24.12. Note: two
advisory pages give "Am I affected?" prose ranges that disagree with their package tables; the table ranges are used above.

- 4.24.15 release notes (READ_PRIMARY): getToken returns null on malformed Bearer; OAuth check cookies bound to
  provider (in-flight sign-ins fail once on upgrade); NFKC email normalisation; explicit `NEXTAUTH_URL` beats
  forwarded host in trusted-host mode; uuid pinned ^11.1.1 for CJS.
- Maintenance status (READ_PRIMARY): README says Auth.js "is now part of Better Auth" and "We recommend new projects
  to start with Better Auth unless there are some very specific feature gaps". Security policy: "We only support the
  latest version. Older versions are not supported." npm `latest` is still 4.24.15; v5 remains on the `beta` dist-tag (5.0.0-beta.32); no 5.x is tagged `latest`.
  So v4 latest is the patched line today; there is no published v4 end-of-life date (not found on pages read).
- v5 migration (READ_PRIMARY, authjs.dev/getting-started/migrating-to-v5): install via `beta` tag; root `auth.ts`
  exporting `auth/handlers/signIn/signOut`; `auth()` replaces `getServerSession` and `getToken`; env prefix `AUTH_`
  ("NEXTAUTH_ is no longer in use"); adapters move to `@auth/*-adapter`; cookie prefix `next-auth` → `authjs`
  (forces re-login, inference); minimum Next.js 14; stricter OAuth/OIDC compliance.
- Action: **upgrade now (small)** — raise package.json floor to `^4.24.15` so no resolver can land on 4.24.14.
  Consider `checks: ["pkce", "state"]` on providers and reviewing dangerous email linking. **Plan, not now**:
  v5 is beta and the project steers new work to Better Auth; decide v4-stay vs Better Auth as a separate ADR.

## @supabase/supabase-js and pg

- supabase-js: installed = latest 2.118.0; no GHSA for the package. Related @supabase/auth-js
  CVE-2025-48370 (low, fixed 2.70.0) — bundled version not checked. pg: installed = latest 8.23.1; only GHSA is
  CVE-2017-16082 (fixed 7.1.2) — not affected. Action: **none**. (READ_PRIMARY)

## zod

- 3.25.76 is the final 3.x; 4.6.7 is `latest`. zod.dev/v4/versioning: Zod 3 "will continue to receive bug fixes &
  stability improvements"; root `"zod"` now exports v4, v3 lives at `"zod/v3"` "forever"; apps can
  `npm install zod@^4.0.0` and keep `zod/v4` imports. (READ_PRIMARY)
- Only advisory CVE-2023-4316 (DoS, <=3.22.2) — not affected. Note: 3.25.76 already ships the `zod/v4` subpath
  (per the versioning page), so incremental migration is possible. Action: **plan**.

## Tenant isolation: what the official docs recommend

Current state in the repo (REPO, class L for anything that is a comment):
- RLS is enabled on 22 migration files' tables, with tenant policies keyed on `auth.uid()`
  (prisma/migrations/20260614000000_ra_4956_tenant_scoped_rls_policies, 20261016120000_...). The only two
  `FORCE ROW LEVEL SECURITY` hits are comments, not DDL.
- Migration comments state: "The application connects as the table owner, and owners bypass RLS (no table uses
  FORCE ROW LEVEL SECURITY), so application behaviour is unchanged" (20261016120000_.../migration.sql:14-15;
  20260401000000_ra_7716_auth_uid_shim/migration.sql:19-23, which defers the decision to RA-7703).
- Runtime client: lib/prisma.ts:29-38 builds `PrismaPg(pool)` from `DATABASE_URL`; the role behind it was not
  inspected (secret). Service-role key used in lib/supabase-server.ts, lib/margot-image-gen.ts.
- Conclusion (I, from the above + Postgres docs): today's DB RLS protects only PostgREST/anon/authenticated paths.
  It is **not** a second line of defence for Prisma queries, which is where the ADMIN cross-firm leaks live.

What the primary sources say (all READ_PRIMARY):
1. Postgres 18 docs: "Superusers and roles with the BYPASSRLS attribute always bypass the row security system";
   "Table owners normally bypass row security as well, though a table owner can choose to be subject to row security
   with ALTER TABLE ... FORCE ROW LEVEL SECURITY"; no policy = default-deny. Warns sub-SELECT policies "can create
   race conditions that could allow information leakage".
2. Prisma row-level-security example (prisma-client-extensions + Prisma blog): per-request scoped client
   `prisma.$extends(forCompany(companyId))`; `query.$allModels.$allOperations` runs
   `SELECT set_config('app.current_company_id', $id, TRUE)` and the query together in `prisma.$transaction([...])`
   (TRUE = transaction-local); tables `ENABLE` + `FORCE ROW LEVEL SECURITY`; policy
   `USING ("companyId" = current_setting('app.current_company_id', TRUE)::uuid)`; app connects as a limited
   non-superuser role without BYPASSRLS; optional `app.bypass_rls` policy for system jobs.
   Caveats stated: "provided as an example only. It is not intended to be used in production environments";
   explicit `companyPrisma.$transaction()` "may not work as intended". Prisma docs: examples are "without
   warranty"; "The query extension type does not support nested read and write operations".
3. Supabase RLS guide: enable RLS on every exposed table; `service_role`/secret keys have `bypassrls` — never in the
   browser; authorise on `app_metadata`, never `user_metadata` (user-editable); JWT claims are stale until refresh;
   index policy columns; wrap helpers as `(select auth.uid())` for initPlan caching; `security definer` functions
   need `search_path = ''` and must not sit in an exposed schema; views bypass RLS unless
   `with (security_invoker = true)` (PG15+).
4. Supabase Prisma guide creates `"prisma"` user `with ... bypassrls createdb` — the opposite of what defence in
   depth needs; if RA's DATABASE_URL role came from this guide, RLS can never apply to it (inference; role UNVERIFIED).

Patterns RA could adopt as a second line of defence (ordered by evidence strength):
- A. **Dedicated non-owner app role, no BYPASSRLS, plus FORCE RLS on tenant tables** (Postgres docs + Prisma
  example). Without this, no policy reaches Prisma traffic. Keep migrations on a separate owner/`DIRECT_URL` role.
- B. **Firm-scoped Prisma client** via `$extends` + `$allOperations` + transaction-local `set_config('app.current_firm_id', …, TRUE)`,
  and policies on `current_setting('app.current_firm_id', TRUE)`. 7.10.1's nested-interactive-transaction leak fix is relevant; whether it reaches batch `$transaction([...])` is UNVERIFIED. Must cover
  nested writes and interactive transactions explicitly — the docs say the extension does not.
- C. **No ambient bypass**: the platform-support/ADMIN path (`isPlatformSupportOperator`, lib/auth/assert-tenancy.ts:90)
  should use a distinct, audited client (the example's `bypassRLS()`), never the default one; the existing
  `restoreassist.skip_auth_rls` switch in migrations is the same shape and needs the same control.
- D. Supabase-side hygiene: `security_invoker` views, `(select …)` wrapping, indexed `firm_id`, `app_metadata` claims only.
Owner decision needed: RA-7703 (DB as enforcement point) — this note supplies evidence, not the decision.

## Not checked

- Prisma 7.10.0 release notes (not on fetched page); whether adapter-pg 7.10.1 requires client 7.10.1.
- Deployed (Vercel/production) package versions — only the lockfile was read.
- Which Postgres role DATABASE_URL uses in production, and whether it is owner/BYPASSRLS (secret; not probed).
- Bundled @supabase/auth-js version; supabase-js 2.x changelog between releases; Supabase advisories outside GHSA.
- Better Auth docs, v4 docs-site banners, any announced v4 end-of-life date.
- Whether `prisma-extension-supabase-rls` (community, listed on Prisma examples page) is maintained.
- OSV / NVD / Snyk databases (only GitHub Advisory Database and npm audit used).
- Whether RA allows logged-in account linking (GHSA-x445 full precondition).

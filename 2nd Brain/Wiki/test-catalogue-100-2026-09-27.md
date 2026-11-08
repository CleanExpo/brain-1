---
type: wiki
source: "Derived from [[nine-claude-skills-dubibubi-2026-09-27-ingest]] (vibe-security checklist, autoresearch loop) and [[opus55-jev-routing-2026-09-27-ingest]], mapped against RestoreAssist origin/main 43b846cc"
integrated: 2026-09-27
tags: [testing, security, tenancy, restoreassist, cross-project, catalogue]
updated: 2026-09-27
---

# The 100-test catalogue — RestoreAssist first, portable to every project

**How to read this.** One line per test. `Status` is RestoreAssist's state on 2026-09-27:
**BUILT** = written and proven this session (red observed, then green) · **EXISTS** = already in the RA suite (don't duplicate) · **TODO** = not yet written · **DEFECT** = the test would fail today because the bug is live. `Port` = copies to other Next.js/Prisma/Stripe projects (CARSI, Unite-Group, Synthex) with only path edits.

**The rule that makes a test count (autoresearch rule):** a test is kept only if it has been seen to fail — on the live defect, or on a one-line planted mutant. A test that has never gone red proves nothing. Grow this list one experiment at a time: add a test, plant the mutant, keep it only if it catches something nothing else caught.

**Where the built tests live (RA branch `tests/security-catalogue-20260927`, commit `3f8e836d`):**
- `app/api/admin/live-teacher/gate-metrics/__tests__/null-organisation.test.ts`
- `tests/unit/security-invariants.test.ts` ← **the portable file**: copy it, edit the paths and baselines at the top.

## A. Tenancy and admin scope (RA's biggest risk — the app layer is the only wall)

| ID | Test | Status | Port |
|---|---|---|---|
| TEN-01 | Org-less ADMIN gate-metrics sees only own records, never `organizationId: null` | **BUILT** (was DEFECT; fixed) | yes |
| TEN-02 | Empty-string organisation treated as no organisation | **BUILT** | yes |
| TEN-03 | Org ADMIN stays scoped to own org on gate-metrics | **BUILT** | yes |
| TEN-04 | Org-less ADMIN on admin/usage sees own usage only | EXISTS | yes |
| TEN-05 | admin/users/[id]: scope spread never replaces the target id | EXISTS (guarded at L57-68) | yes |
| TEN-06 | Static rule: no `{ id, ...scope }` spread in a Prisma `where` | TODO | yes |
| TEN-07 | Inspection reopen/sign/scope-variations refuse another tenant's row that EXISTS | EXISTS | yes |
| TEN-08 | Report progress routes refuse cross-tenant ids | EXISTS | yes |
| TEN-09 | Draft-snapshot tenancy | EXISTS | — |
| TEN-10 | Invoice numbering isolated per tenant | EXISTS (DB) | — |
| TEN-11 | Team invites: cannot invite into another org | EXISTS | yes |
| TEN-12 | analytics/monthly-volume re-checks role from DB, not the login token | TODO | yes |
| TEN-13 | reports/bulk-status: ADMIN bypass limited to own org | TODO | — |
| TEN-14 | Every route using inline `role === "ADMIN"` also applies an org scope (static) | TODO | yes |
| TEN-15 | Tenancy mocks are scope-sensitive (target row exists; only an unscoped query finds it) — lint for null-returning mocks | TODO | yes |
| TEN-16 | Portal accounts revoke/rotate scoped to owner | EXISTS | — |
| TEN-17 | Claims dashboard page refuses another tenant's report | EXISTS | — |
| TEN-18 | AI-runtime schema tenancy | EXISTS | — |
| TEN-19 | Raw-admin-gate baseline shrinks only (CI) | EXISTS | yes |
| TEN-20 | Platform-staff routes fail closed when the staff allowlist is unset | EXISTS (per route) | yes |

## B. Platform-only data (staff allowlist, not "any ADMIN")

| ID | Test | Status | Port |
|---|---|---|---|
| PLAT-01 | stripe-diagnostics refuses a tenant ADMIN | EXISTS (checked 27/09 — already fixed) | yes |
| PLAT-02 | insurer-profiles write = platform operator only | EXISTS | — |
| PLAT-03 | insurer-profiles `?includeInactive=true` limited to staff | TODO (low) | — |
| PLAT-04 | support tickets, notification email, margot = staff gate | EXISTS | — |
| PLAT-05 | cron-jobs / portal-content = platform operator | EXISTS | — |
| PLAT-06 | Each of the 29 baselined raw-admin routes gets a scope test before leaving the baseline | TODO (29) | — |

## C. Secrets and configuration

| ID | Test | Status | Port |
|---|---|---|---|
| SEC-01 | No secret-shaped name behind `NEXT_PUBLIC_` (SECRET/PRIVATE/SERVICE_ROLE/PASSWORD/TOKEN/WEBHOOK) | **BUILT** | yes |
| SEC-02 | No hard-coded `sk_live_`/`sk_test_`/`AKIA`/`ghp_`/`xoxb-`/JWT literals in source | EXISTS (gitleaks) | yes |
| SEC-03 | `.env*` never tracked; `.env.example` has placeholders only | TODO | yes |
| SEC-04 | App refuses to boot when a required secret is missing (no invented default) | TODO | yes |
| SEC-05 | Preview environments never carry production keys | TODO (config check) | yes |
| SEC-06 | Production source maps off; `/.git/HEAD` not served | TODO (smoke) | yes |
| SEC-07 | Error responses never include stack traces | EXISTS (`generic-500-body` rule) | yes |

## D. Sessions and tokens

| ID | Test | Status | Port |
|---|---|---|---|
| SEC-TOKEN-01 | Homeowner portal token NOT in localStorage (HttpOnly cookie) | **DEFECT** — `lib/portal/client-session.ts:22`; baselined in the invariant file | yes |
| SEC-TOKEN-02 | No NEW auth token written to localStorage (shrink-only baseline) | **BUILT** | yes |
| SEC-TOKEN-03 | Session cookies are HttpOnly + Secure + SameSite=Lax | TODO | yes |
| SEC-TOKEN-04 | JWTs verified, never just decoded; `alg: none` rejected | TODO | yes |
| SEC-TOKEN-05 | Middleware is not the only auth layer (`x-middleware-subrequest` bypass) | TODO | yes |
| SEC-TOKEN-06 | Revoke-sessions kills every session of the target only | EXISTS | — |
| SEC-TOKEN-07 | 2FA, password reset, register, native token, Google flows | EXISTS | — |
| SEC-TOKEN-08 | Stale admin role in token doesn't grant admin after demotion | EXISTS | yes |

## E. Payments (Stripe)

| ID | Test | Status | Port |
|---|---|---|---|
| PAY-01 | No checkout takes its amount from the request (static) | **BUILT** | yes |
| PAY-02 | Subscription checkout accepts only the configured price id | EXISTS | yes |
| PAY-03 | Add-on price comes from the server catalogue by key | EXISTS | — |
| PAY-04 | Invoice checkout amount from the DB, scoped to owner | EXISTS | — |
| PAY-05 | Lifetime deal amount is a server constant | EXISTS | — |
| PAY-06 | Checkout metadata (user, plan) set server-side | TODO | yes |
| PAY-07 | GST applied on every checkout | EXISTS | — |
| PAY-08 | Stripe test/live mode guard | EXISTS | yes |
| PAY-09 | Access decided from webhook-synced DB status, never a client flag | TODO | yes |
| PAY-10 | Public displayed price equals Stripe unit_amount | EXISTS (checkout-presentation) | — |
| PAY-11 | Job-file-audit checkout (public by design) rate-limited | TODO | — |

## F. Webhooks and crons

| ID | Test | Status | Port |
|---|---|---|---|
| HOOK-01 | Every webhook receiver verifies a signature (static) | **BUILT** | yes |
| HOOK-02 | Stripe webhook verifies on the raw body | EXISTS | yes |
| HOOK-03 | GitHub, Xero, MYOB, QuickBooks, ServiceM8, Ascora, DR-NRPG signature paths | EXISTS (GitHub unit; others per provider) | — |
| HOOK-04 | Replayed/old webhook rejected (freshness) | EXISTS | yes |
| HOOK-05 | Duplicate event processed once (idempotency) | TODO | yes |
| CRON-01 | Every cron route verifies the cron secret (static) | **BUILT** | yes |
| CRON-02 | Cron auth fails closed when the secret is unset; constant-time compare | EXISTS | yes |
| CRON-03 | Every scheduled cron is monitored or explicitly unmonitored | EXISTS | yes |
| CRON-04 | Production schedule lives in GitHub Actions and matches expected jobs | EXISTS | — |

## G. Input and data handling

| ID | Test | Status | Port |
|---|---|---|---|
| DATA-01 | No `$queryRawUnsafe`/`$executeRawUnsafe` with user input | EXISTS (`raw-sql-unsafe`) | yes |
| DATA-02 | Every route body parsed with Zod before Prisma | TODO (static) | yes |
| DATA-03 | No mass assignment of `req.body` into create/update | TODO (static) | yes |
| DATA-04 | Prisma `findMany` always has `take` | EXISTS (warning) | yes |
| DATA-05 | Operator injection (`{contains: ""}`) blocked by schema | TODO | yes |
| DATA-06 | Uploads: type, size, path checked | TODO | yes |
| DATA-07 | Server components never pass whole DB rows to the client (`select`) | TODO (static) | yes |

## H. Rate limits and spend caps

| ID | Test | Status | Port |
|---|---|---|---|
| RATE-01 | Login/register/reset/OTP rate-limited per IP and per user | TODO | yes |
| RATE-02 | Paid AI routes require auth | EXISTS (`paid-ai-no-auth`) | yes |
| RATE-03 | Per-user AI token/spend cap enforced | TODO | yes |
| RATE-04 | Email/SMS send endpoints rate-limited | TODO | yes |
| RATE-05 | Rate-limit counters never stored in a client-writable table | TODO | yes |

## I. AI behaviour (LLM output is untrusted)

| ID | Test | Status | Port |
|---|---|---|---|
| AI-01 | No AI provider key reachable from the client | covered by SEC-01 | yes |
| AI-02 | LLM output HTML is sanitised before render | TODO | yes |
| AI-03 | Tool calls restricted to an allowlist with schema-validated params | TODO | yes |
| AI-04 | No SQL or shell built from LLM output | TODO (static) | yes |
| AI-05 | Report writer never sends IICRC/Standards Australia text to a model (licence) | TODO — see RA-7684 | — |
| AI-06 | Citation validator flags fabricated clause refs | EXISTS (live-teacher) | — |
| AI-ROUTE-01 | Current classifier vs Jev on ≥200 labelled de-identified items: agreement, cost, p95 latency | TODO — research only, **no customer data to Jev** until residency confirmed | yes |
| AI-ROUTE-02 | Router falls back to the LLM when classifier confidence < threshold | TODO | yes |
| AI-ROUTE-03 | Router never sends a "needs reply" item to the no-reply lane | TODO | yes |

## J. Content and copy guards

| ID | Test | Status | Port |
|---|---|---|---|
| COPY-01 | Australian English on tracked content | EXISTS (content guards — run after `git add`) | yes |
| COPY-02 | No emoji in UI/content | EXISTS (misses `data/`) | yes |
| COPY-03 | Emoji guard also scans `data/` | TODO | — |
| COPY-04 | AI-slop phrase list ("it's not X, it's Y", "the future is already here", em-dash density) on public copy | TODO — borrow no-ai-slop's list | yes |
| COPY-05 | Content guard fails if its scanned-file count didn't rise after adding files | TODO | yes |

## K. Delivery and deployment

| ID | Test | Status | Port |
|---|---|---|---|
| DEP-01 | Security headers: CSP, HSTS, X-Frame-Options, nosniff, Referrer-Policy | TODO (smoke) | yes |
| DEP-02 | No `*` CORS on authenticated routes | TODO | yes |
| DEP-03 | Schema PR cannot merge before its migration is applied | TODO (process) | — |
| DEP-04 | `/api/health` reports migration fingerprint matching the repo | EXISTS | — |
| DEP-05 | Tests run under `.nvmrc` Node in CI and the pre-push hook | TODO | yes |

## Tally

| Status | Count |
|---|---|
| BUILT this session (red → green, or canary + mutant) | 8 |
| EXISTS in RA already | 41 |
| TODO | 41 |
| DEFECT still live | 1 (SEC-TOKEN-01) |
| Covered by another test | 1 (AI-01) |
| **Total** | **92** |

Counted from this file's rows, not estimated. The target is ~100; the remaining slots are meant to be filled one kept experiment at a time (a new test earns its place only by catching a mutant nothing else catches), not padded.

## Next experiments, in order (highest money-at-risk first)

1. SEC-TOKEN-01 — move the portal token to an HttpOnly cookie, then drop it from the baseline (the test forces that).
2. TEN-14 / TEN-06 — static rules over the 19 inline-role files and scope spreads.
3. PLAT-06 — one scope test per baselined raw-admin route; each one that passes shrinks the baseline.
4. RATE-01, RATE-03 — rate limits and AI spend caps.
5. COPY-04 — AI-slop phrase guard on public copy.

## Related

- [[nine-claude-skills-dubibubi-2026-09-27-ingest]]
- [[opus55-jev-routing-2026-09-27-ingest]]

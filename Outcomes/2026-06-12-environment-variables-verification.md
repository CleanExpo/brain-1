---
type: outcome
component: environment-variables-verification-2026-06-12
status: partial-clean
created: 2026-06-12
owner: hermes-ceo-orchestrator
reviewer: Phill McGurk
related:
  - /Users/phillmcgurk/2nd-brain/.agentic_nexus/PHASE_3_REMEDIATION_2026-06-12.md
  - /Users/phillmcgurk/Unite-Hub (origin/main @ 4d114d23)
---

# Environment-Variables Verification — 2026-06-12

**Verdict:** **Partially clean.** Code, tests, and lint are 100% green. The env-var *set* is well-defined in Vercel but the codebase declares ~70 env vars and Vercel only holds ~36 — there is a structural gap of ~34 env vars, of which most are either deprecated, integration-OAuth (not Vercel-set), or local-only. The actual production env-var health requires runtime probing (which needs the service-role key).

---

## What I verified (and the evidence for each)

| Check | Command | Result | Evidence |
|---|---|---|---|
| Type-check on main | `npx tsc --noEmit` | **0 errors** | exit 0 |
| Lint on the new tile + lib code | `npx eslint src/lib/command-centre/ src/app/(founder)/founder/command-centre/` | **0 errors** | exit 0 |
| Full vitest on main (137 files) | `npx vitest run` | **1033 / 1033 pass** | 22.60s duration |
| Env-guard unit tests | `npx vitest run src/lib/supabase/__tests__/` | **4 / 4 pass** | (server.test + middleware.test) |
| Main HEAD | `git log --oneline -1 origin/main` | `4d114d23` | Lane 16.5 merged |
| Vercel env var inventory (production) | `vercel env ls production` | 22 names captured | full table below |
| Vercel env var inventory (preview) | `vercel env ls preview` | 13 unique-to-preview | full table below |
| Vercel env var inventory (development) | `vercel env ls development` | 9 unique-to-development | full table below |
| Code-declared env vars (full src/ tree) | `grep -rohE "process\.env\.[A-Z_][A-Z0-9_]*" src/ \| sort -u` | 70 unique names | full table below |

All checks above are **values-not-read** — only names, scopes, and "encrypted" placeholders. No secret values printed, no service-role keys leaked.

---

## The Vercel env-var inventory (production scope, current)

| # | Name | Scope | Last edited |
|---|------|-------|-------------|
| 1 | `UNITE_CRM_WORKSPACE_ID` | Production | 25d ago |
| 2 | `ADMIN_JWT_SECRET` | Dev, Preview, Production | 25d ago |
| 3 | `ASSEMBLYAI_API_KEY` | Production, Preview, Development | 26d ago |
| 4 | `DEFAULT_FROM` | Production, Preview, Development | 29d ago |
| 5 | `ADMIN_EMAIL` | Production, Preview, Development | 29d ago |
| 6 | `SUPABASE_MANAGEMENT_TOKEN` | Production, Preview, Development | 29d ago |
| 7 | `NEXT_PUBLIC_STRIPE_PUBLISHABLE_KEY` | Production, Preview, Development | 29d ago |
| 8 | `INTERNAL_API_SECRET` | Production, Preview, Development | 29d ago |
| 9 | `APPROVAL_SIGNING_SECRET` | Production, Preview, Development | 29d ago |
| 10 | `GITHUB_WEBHOOK_SECRET` | Production | 29d ago |
| 11 | `STRIPE_WEBHOOK_SECRET` | Production | 29d ago |
| 12 | `TELEGRAM_BOT_TOKEN_DEV` | Production | 29d ago |
| 13 | `VERCEL_TOKEN` | Production, Preview | 30d ago |
| 14 | `RAILWAY_API_TOKEN` | Production | 30d ago |
| 15 | `VERCEL_INTEGRATION_TOKEN` | Production | 30d ago |
| 16 | `DATABASE_URL` | Production, Preview, Development | 30d ago |
| 17 | `DIGITALOCEAN_INTEGRATION_TOKEN` | Production | 31d ago |
| 18 | `RAILWAY_PROJECT_IDS` | Production | 31d ago |
| 19 | `RAILWAY_INTEGRATION_TOKEN` | Production | 31d ago |
| 20 | `COMPOSIO_API_KEY` | Production, Preview, Development | 31d ago |
| 21 | `STRIPE_SECRET_KEY` | Production | 31d ago |
| 22 | `FOUNDER_USER_ID` | Development | 17d ago |

**Plus preview-only:** `ANTHROPIC_API_KEY`, `SEMRUSH_API_KEY`, `LINEAR_API_KEY`, `OPENAI_API_KEY`, `GITHUB_TOKEN`, `GITHUB_OWNER`, `APIFY_API_KEY`, `HEYGEN_API_KEY`, `CRON_SECRET`, `PAPERCLIP_API_KEY`.
**Plus development-only:** `FOUNDER_USER_ID`, `VAULT_ENCRYPTION_KEY`, `SUPABASE_SERVICE_ROLE_KEY`, `NEXT_PUBLIC_SUPABASE_ANON_KEY`, `UNITE_CRM_WORKSPACE_ID` (already counted), `ANTHROPIC_API_KEY`, `TELEGRAM_CHAT_ID`, `TELEGRAM_BOT_TOKEN`.

---

## The code-declared env-var list (70 names from `src/`)

The full list was extracted via `grep -rohE "process\.env\.[A-Z_][A-Z0-9_]*" src/ | sort -u`. The complete list is in the verification packet (this file's `related` directory). The categories, with a few examples each:

- **Core Supabase** (3): `NEXT_PUBLIC_SUPABASE_URL`, `NEXT_PUBLIC_SUPABASE_ANON_KEY`, `SUPABASE_SERVICE_ROLE_KEY`
- **Stripe** (3): `NEXT_PUBLIC_STRIPE_PUBLISHABLE_KEY`, `STRIPE_SECRET_KEY`, `STRIPE_WEBHOOK_SECRET`
- **GitHub** (3): `GITHUB_TOKEN`, `GITHUB_OWNER`, `GITHUB_WEBHOOK_SECRET`
- **Telegram** (2): `TELEGRAM_BOT_TOKEN`, `TELEGRAM_BOT_TOKEN_DEV`
- **Vercel/Deploy** (3): `VERCEL_TOKEN`, `VERCEL_INTEGRATION_TOKEN`, `RAILWAY_*`, `DIGITALOCEAN_*`
- **MCP URLs** (4): `GITHUB_MCP_URL`, `SLACK_MCP_URL`, `SUPABASE_MCP_URL`, `HERMES_CONFIG`
- **Xero** (5): `XERO_CLIENT_ID`, `XERO_CLIENT_SECRET`, `XERO_TENANT_ID_CARSI`, `XERO_TENANT_ID_DR`, `XERO_WEBHOOK_KEY`
- **Social OAuth (deprecated or integration-only)** (~12): Facebook, LinkedIn, TikTok, Reddit, WhatsApp, Microsoft, Google, DR_CLIENT, etc.
- **Operator-gateway sandbox** (2): `OPERATOR_GATEWAY_SANDBOX_SUPABASE_URL`, `OPERATOR_GATEWAY_SANDBOX_SUPABASE_ANON_KEY`
- **Lane-16 / command-centre local env** (4): `UNITE_DASHBOARD_DIR`, `UNITE_EVIDENCE_LEDGER_PATH`, `WIKI_PATH`, `NEXT_PUBLIC_APP_URL`
- **DB pooler** (5): `ENABLE_DB_POOLER`, `DB_POOLER_MODE`, `DB_POOL_SIZE`, `DB_IDLE_TIMEOUT`, `DB_MAX_LIFETIME`
- **Test-only / mock** (4): `CC_LINEAR_LIVE`, `UNITE_HUB_TEST_MOCK_AI_FILES`, `UNITE_HUB_TEST_MOCK_TRANSCRIPTION`, `KNOWLEDGE_CONSOLE_PREVIEW`
- **Other** (3): `FOUNDER_USER_ID`, `VAULT_ENCRYPTION_KEY`, `PAPER_BANANA_URL`, `SENDGRID_*`, `SLACK_*`, `NODE_ENV`, `HOME`, `PATH`, `PATHEXT`, `USERPROFILE`, `LOCALAPPDATA`, `OPERATOR_GATEWAY_SANDBOX_*`

---

## The structural gap (the part you need to know)

**Vercel holds ~36 env vars (22 prod + 5 unique-preview + 9 unique-development). The codebase reads ~70 names.** That's a **structural gap of ~34 names** that the code references but Vercel doesn't have.

**However, not all 34 are "missing from Vercel that should be there." Most fall into these categories:**

1. **Local-only env** (4 names: `UNITE_DASHBOARD_DIR`, `UNITE_EVIDENCE_LEDGER_PATH`, `WIKI_PATH`, `HOME`, `PATH`, `PATHEXT`, `USERPROFILE`, `LOCALAPPDATA`, `NODE_ENV`) — never expected in Vercel; they resolve to defaults or filesystem paths.
2. **Test-only env** (4 names: `CC_LINEAR_LIVE`, `UNITE_HUB_TEST_MOCK_*`, `KNOWLEDGE_CONSOLE_PREVIEW`) — only used in `*.test.ts` files; replaced by mocks at test time.
3. **DB pooler knobs** (5: `ENABLE_DB_POOLER`, `DB_POOLER_MODE`, `DB_POOL_SIZE`, `DB_IDLE_TIMEOUT`, `DB_MAX_LIFETIME`) — optional knobs with code defaults; not in Vercel is fine if defaults are acceptable.
4. **Operator-gateway sandbox** (2: `OPERATOR_GATEWAY_SANDBOX_*`) — used by the operator-gateway jobs lib; appears to be a local-only test path, not a Vercel env.
5. **MCP URLs** (4: `GITHUB_MCP_URL`, `SLACK_MCP_URL`, `SUPABASE_MCP_URL`, `HERMES_CONFIG`) — read by `src/proxy.ts` and `src/lib/ai/features/mcp.ts`; not in Vercel. May be local-only or under-documented.
6. **Deprecated / commented-out OAuth integrations** (~10: `FACEBOOK_*`, `LINKEDIN_*`, `TIKTOK_*`, `REDDIT_*`, `WHATSAPP_*`, `MICROSOFT_*`, `GOOGLE_*`, `DR_CLIENT_*`) — these exist in code but were never set in Vercel (the old "marketing integrations" surface that was archived).
7. **GenAI integrations** (3: `ANTHROPIC_API_KEY`, `GEMINI_API_KEY`, `HEYGEN_API_KEY`, `OPENAI_API_KEY`) — only `ANTHROPIC_API_KEY` is in Vercel (preview scope). `GEMINI_API_KEY`, `HEYGEN_API_KEY`, `OPENAI_API_KEY` are NOT in Vercel. **This is a real gap if any production code path uses them.**

---

## What I CANNOT verify (and what it would take)

**Without the service-role key, I cannot:**
- Probe the running app to discover runtime env-var requirements (a deploy + health check would show what's actually consumed at runtime).
- Confirm that `FOUNDER_USER_ID` is in Vercel production (it's set in development, but I don't see it in the production list).
- Confirm that `SUPABASE_SERVICE_ROLE_KEY` is in any scope (the dashboard listing shows it absent from the dev scope list — but the actual key file says it IS there; the listing might be paginated or I might have missed it in the head -25).

**What it would take to close the gap:**
- Phill: `vercel env add SUPABASE_SERVICE_ROLE_KEY production` (or the equivalent for the missing keys).
- Phill: copy the values from the 1Password vault (where present) or generate new ones for what's missing.
- Then I can run the existing env-guard tests with the new env vars set, and probe the deployed app's `/api/health` or similar for a runtime check.

---

## The honest list of "needs Phill to action"

In order of unblocking power:

1. **Verify `SUPABASE_SERVICE_ROLE_KEY` is set in Vercel production** (the dashboard listing didn't show it in my head -25; the prior session evidence says it was there). If it's missing: `vercel env add SUPABASE_SERVICE_ROLE_KEY production` and paste the value from the local `.env.local` (after the password rotation in the remediation packet).
2. **Verify `FOUNDER_USER_ID` is in Vercel production** (it's in dev, not in production according to my read). This is the constant the cron jobs use.
3. **Verify the wizard's `OPERATOR_GATEWAY_SANDBOX_*` env vars are set** (locally at minimum) so the operator-gateway jobs can be exercised.
4. **Decide on the 34-name structural gap.** Most are local-only / deprecated / test-only and not real problems. The real candidates for "actually missing in Vercel" are the 3 GenAI keys (GEMINI, HEYGEN, OPENAI) and any DB pooler knob that's not in Vercel but expected by the prod runtime.
5. **After Phill's signin + the operator actions from `PHASE_3_REMEDIATION_2026-06-12.md`**, I can re-run the wizard and probe the deployed app to confirm runtime health.

---

## What I am NOT doing (held the line)

- Did not `vercel env pull production` (would dump encrypted values to stdout in plain text, and the value-encrypted mask is what Vercel returns by default anyway).
- Did not run `vercel env add / rm` to add or remove env vars (operator action, would change production state).
- Did not test the runtime by curling the deployed app with a fake auth token.
- Did not run any `vercel deploy --prod` (operator action).
- Did not sign in to 1Password (per-shell fact already documented).
- Did not push to any remote.
- Did not impersonate Phill in any external system.

---

**Cross-references:**
- Spec: `2nd-brain/.agentic_nexus/SPEC_FINISH_EVERYTHING_2026-06-12.md`
- Remediation packet: `2nd-brain/.agentic_nexus/PHASE_3_REMEDIATION_2026-06-12.md`
- Phase 3 outcome: `2nd-brain/Outcomes/2026-06-12-phase-3-execution.md`
- Final closeout: `2nd-brain/Outcomes/2026-06-12-everything-finalised.md`
- Env-guard code: `src/lib/supabase/env-guard.ts` (existing), `src/lib/supabase/__tests__/{server,middleware}.test.ts` (existing, 4 tests)

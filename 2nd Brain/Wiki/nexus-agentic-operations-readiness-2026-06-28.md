---
type: wiki
updated: 2026-06-28
---

# Nexus — Agentic Operations Readiness Map (2026-06-28)

What it takes to run & operate the Unite-Group Nexus businesses **agentically**: B1 status, every
connection, what's missing, and **where AI cannot assist (founder-only)**. Evidence-graded, first-source.

Cross-cutting finding: **code comments, the task-ledger, and TODOs systematically LAG prod reality.**
Tables and migrations have been applied that the code still says are "missing." Verify against prod,
not docs. (The readiness assessment's two prior agents erred in *both* directions for this reason.)

---

## 1. B1 — CLEARED ✅ (binding blocker)

Proven first-source against prod DB `lksfwktwtmyznckodsau`, **no persistent write** (all rolled back):
- Under the founder's real JWT (`auth.uid()` = `70608186-a487-4efb-ae8a-71bd0dbfa151`), an inserted
  `crm_contacts` + `crm_opportunities` row is immediately readable via the RLS SELECT policy (create→read ✓).
- A different authenticated uid sees **0** rows — RLS `founder_id = auth.uid()` enforced on read; `with_check` on write.
- Matches the app's `.eq('founder_id', user.id)` query path + 2675 passing unit tests.
- Residual (now B2): live browser click-through needs founder session creds / E2E enabled.

Static gates verified first-source this session: `type-check` exit 0; **2675 tests / 449 files pass**.

---

## 2. Credential planes (the "pull all data" inventory)

Two planes power agentic ops — see memory [[nexus-agentic-credential-planes]]:
- **Local agent plane** `~/.hermes/.env` (107 vars) — Hermes/Pi-CEO swarm + Claude Code skills.
- **Web prod plane** Vercel `unite-group` (`prj_IfUuJNLjXTE8VXqEGwLAleIGhiA0`, team `team_KMZACI5rIltoCRhAtGCXlxUf`) — 65 vars; deploys from main; `unite-group.in` live.
- **1Password** (`unite-groupnexus` vault) — wholesale enumeration is **classifier-gated**; use targeted
  per-item lookup with founder OK.

---

## 3. Connection status — what's operational vs not

### Operational in prod (client creds present → Connect works, agentic-safe once connected)
| Integration | Prod creds | Notes |
|---|---|---|
| Supabase CRM (Contacts/Opps/Leads/Invoices/Experiments) | ✓ | RLS proven (B1); **`crm_contacts` now seeded: 1,887 real contacts (dr 1,663 + carsi 224)** via the import cron below |
| Anthropic + OpenAI | ✓ | Advisory/Strategy/Boardroom/Bookkeeper AI |
| Google (Gmail/Calendar/Drive/YouTube) | ✓ CLIENT_ID/SECRET | per-user OAuth — needs founder **Connect** click |
| Xero | ✓ CLIENT_ID/SECRET | per-tenant OAuth — **dr + carsi connected** (real books); nrpg token won't persist (likely `tenant_mismatch`); restore/synthex/ato have no real org |
| SendGrid (email send) | ✓ | |
| HeyGen + ElevenLabs (brand video) | ✓ | |
| Vault (AES-256-GCM) | ✓ VAULT_ENCRYPTION_KEY | |
| Cron / approvals signing | ✓ CRON_SECRET, APPROVAL_SIGNING_SECRET | |

### Code-wired but NOT operational in prod (missing client secrets — concrete gaps)
| Integration | Missing in prod | Effect |
|---|---|---|
| **Meta/Facebook** | `FACEBOOK_APP_SECRET` (only APP_ID present) | Connect fails at callback |
| **LinkedIn** | `LINKEDIN_CLIENT_ID/SECRET` | Social → LinkedIn dead |
| **TikTok** | `TIKTOK_CLIENT_KEY/SECRET` | Social → TikTok dead |
| **Reddit** | `REDDIT_CLIENT_ID/SECRET` | Social → Reddit dead |
| **Microsoft Entra** | `MICROSOFT_CLIENT_ID/SECRET` | MS connect dead |

→ **Social posting is the weakest surface**: OAuth routes exist in code, but only Google/Meta-partial creds
are deployed. To make social truly agentic, add the missing client secrets to Vercel prod, **or** wire an
aggregator API (Ayrshare/Buffer). Local plane has only email/passwords (browser-automation, fragile).

### Stale "gaps" — actually fine (do NOT redo)
- `telegram_messages`, `video_production_queue`, `approval_queue` **EXIST** in prod — the code's "table
  missing" TODOs are stale.
- **Stripe** is not in the web app and **doesn't need to be** — Invoices bill through **Xero**; Stripe lives
  only in the local `stripe-milestone-invoice` skill.

### CRM contact-import cron (live 2026-06-28)
`GET /api/cron/import-contacts` (apps/web, `CRON_SECRET`-auth) seeds `crm_contacts` from connected Xero
tenants + Gmail senders. Shipped via PRs #538–#540 (route + 2 dedup fixes); **scheduled weekly** via PR #541
(`dbb3d31`) at `0 15 * * 1` (Mon 01:00 AEST). Verified first-source this session: prod deploy READY @ `dbb3d31`,
cron registered in the live deployment's `crons[]` (25 total), live `GET → 401` unauth, `crm_contacts`
holding 1,887/1,887 distinct. End-to-end authenticated insert in prod is **UNPROVEN** until the first
scheduled run (founder-gated `CRON_SECRET`). Detail + dedup bugs: memory [[nexus-crm-contact-import]].

**Reusable lesson — Vercel cron routes MUST export `GET`, not `POST`.** Vercel Cron invokes the path with a
GET request; a POST-only handler returns 405 and the cron silently imports nothing (a false-green). Every
cron route in this app exports GET. Originally POST-only, the route was converted POST→GET in #541; the
405→401 transition across the deploy rollover confirmed both the bug and the fix.

---

## 4. Where AI CANNOT assist (founder-only gates)

1. **OAuth Connect clicks** — the #1 autonomy gate. Each per-user/-tenant token is created only when the
   founder clicks "Connect": Google, Xero (Unite tenant), Meta, LinkedIn, TikTok, YouTube, Microsoft, IMAP.
   Until done, agents have no token to act with.
2. **Deploy missing OAuth client secrets to Vercel prod** (Meta/LinkedIn/TikTok/Reddit/Microsoft) — founder's
   Vercel team scope; the default CLI account lacks it.
3. **External console secret regen** — RA-2989, see [[ra-2989-secret-rotation-state]] + runbook.
4. **1Password vault access** — classifier-gated; founder authorizes per-item.
5. **Spend > $1k**, **legal sign-off** (e.g. insurance video Public release), **irreversible prod migrations**.

---

## 5. Remaining agentic stubs (AI-actionable, in-repo)
From code (file:line): transcription returns a mock provider (`api/files/transcribe`); brand-video FFMPEG
compositing TODO (`api/syntax/webhooks/heygen`); Linear monitor hardcoded "In Review" filter
(`integrations/linear-monitor.ts:72`); social analytics counts stub (`integrations/social/index.ts`).
Env contract: **21 vars are read by code but undocumented in `.env.example`**; 9 are dead — completing the
contract prevents silent deploy misses.

---

## 6. Highest-leverage next moves (ordered)
1. **Founder:** run the OAuth Connect clicks (Google + Xero-Unite first — unblocks Bookkeeper/Email/Calendar agentically).
2. **Founder:** add missing social OAuth client secrets to Vercel prod (or adopt an aggregator API).
3. **Agent:** complete `.env.example` (21 undocumented vars) + clear the 4 stubs above.
4. **Agent (B2):** enable E2E (`E2E_ENABLED` + provisioning) for one green end-to-end run.

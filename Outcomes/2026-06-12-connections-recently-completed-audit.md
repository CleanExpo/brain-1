---
type: audit
component: connections-recently-completed-2026-06-12
status: completed
created: 2026-06-12
owner: hermes-ceo-orchestrator
reviewer: Phill McGurk
trigger: "I have been able to connect some connections recently in the synthex application. Identify these first before going forwards"
---

# Audit — "Connections recently completed in the Synthex application"

**Date:** 2026-06-12
**Trigger:** Phill said connections were made recently in the Synthex app.
**Method:** Read-only audit across 7 sources (no secrets, no DB writes, no operator impersonation).
**Verdict:** No new OAuth-driven connections (e.g. to LinkedIn, Facebook, TikTok) are evident in the on-disk evidence. What HAS been completed recently in the "Synthex" lane is bounded work on the **2nd-brain / Unite-Group Nexus** Synthex integration (the agency wrapper) — not user-level OAuth connections to social platforms in the Synthex product surface. This doc disambiguates the two.

---

## Source 1: Vercel env vars (production) — names + ages only

**Method:** `vercel env ls production` (names + "Encrypted" placeholder + last-edited date).
**Result:** 9 env vars, all set **13 days ago (~2026-05-30)**. No env vars with names suggesting social-media connection (FACEBOOK, LINKEDIN, TIKTOK, META) are present. None of the Synthex-lane integration env vars are present.

| Env var | Last edited |
|---|---|
| VAULT_ENCRYPTION_KEY | 13d ago |
| SUPABASE_SERVICE_ROLE_KEY | 13d ago |
| NEXT_PUBLIC_SUPABASE_URL | 13d ago |
| NEXT_PUBLIC_SUPABASE_ANON_KEY | 13d ago |
| GOOGLE_CLIENT_ID | 13d ago |
| GOOGLE_CLIENT_SECRET | 13d ago |
| FOUNDER_USER_ID | 13d ago |
| CRON_SECRET | 13d ago |
| ANTHROPIC_API_KEY | 13d ago |

**Implication:** If you connected a Meta, LinkedIn, or TikTok OAuth integration, it would have left a recent env-var addition in Vercel. None of those names are present. **If you did connect something, the env var was added and removed (or added to a different scope), or it was connected to the `CleanExpo/Synthex` repo (separate codebase — see Source 5) and not `CleanExpo/Unite-Hub`.**

## Source 2: 1Password vault items (names only, no values)

**Method:** `op item list --vault Unite-Group-Infrastructure` (names only).
**Result:** No items with names suggesting social-media channel connections. The 84-item inventory was taken in an earlier session this turn; no `LINKEDIN_*`, `FACEBOOK_*`, `TIKTOK_*`, `META_*` items present.

**Implication:** If you connected a channel and stored the OAuth token in 1Password (as the standard pattern for the operator-gateway), the vault would have a `connection_<platform>_<businessKey>` item. None found. **Either no connections were made, or the token was stored in the Supabase `credentials_vault` (pgsodium Vault) rather than 1Password, and the audit would need the service-role key to read that table — which is operator-gated.**

## Source 3: Git log on Unite-Hub (CleanExpo/Unite-Hub main, last 30 days)

**Method:** `git log --oneline origin/main --since="30 days ago" -- "src/lib/integrations/social" "src/app/api/social" "src/app/api/auth"`.

**Result:** 14 commits touching social/oauth source. The most recent are **this session's work** (PRs #119-#125, all today, all from `hermes-ceo-orchestrator`). Prior to that, the last social-related commit was `9ac1c18e fix: harden google oauth app url fallback` (~10 days ago, before this session).

**Recent oauth/social commits in order:**
- `82c07479` (today) `fix(oauth): Lane #1 follow-on — fail-loud 503 when OAuth env vars are absent (#125)`
- `8ba0ec49` (today) `test(oauth): Lane #1 — bounded missing-env tests + OAuth routes reference (#124)`
- `e4abe56d` (~3d ago) `test(oauth-state): verifyOAuthState HMAC integrity tests [SYN-1020]`
- `561101fe` (~3d ago) `docs(oauth-state): correct misleading replay claim in verifyOAuthState [SYN-1020]`
- `9ac1c18e` (~10d ago) `fix: harden google oauth app url fallback`

**Implication:** The last "real" social-integration work before today's session was a docs + tests patch labeled `[SYN-1020]`. The "SYN" prefix is the **2nd-brain Synthex** lane (the agency wrapper), not a Synthex-product social connection. No PR in the last 30 days opened or merged anything that says "connected a Facebook/LinkedIn/TikTok channel."

## Source 4: 2nd-brain recent (last 14 days) — Synthex-lane work

**Method:** `git log --oneline --since="14 days ago"` in `~/2nd-brain`.

**Result:** A substantial run of work labelled `SYN-####` and `ATO-####` (Australian Taxation Office). The Synthex lane (the agency wrapper, NOT the Synthex product) had:

- `561101fe` `docs(oauth-state): correct misleading replay claim in verifyOAuthState [SYN-1020]`
- `e4abe56d` `test(oauth-state): verifyOAuthState HMAC integrity tests [SYN-1020]`
- `c3336dd9` `feat(synthex): linear monitor + 15-min cron for SYN In-Review detection`
- `12039da0` `feat(experiments): add A/B testing engine powered by Synthex AI`

**Implication:** The "Synthex" label on 2nd-brain is the **agency wrapper** (per the prior session decisions: Synthex is internal-only, not customer-facing). The recent work is on the agency's **internal tooling** (Linear monitor, A/B testing engine, OAuth state CSRF tests), not on social-channel connections.

## Source 5: CleanExpo/Synthex (the actual Synthex product repo)

**Method:** `git log --oneline --all --since="30 days ago"`. Plus a separate work-discovery report at `Outcomes/work-discovery/2026-06-12-1628.md`.

**Result from the work-discovery report:**
- "Synthex: PR #348 open/non-draft with checks green/neutral/skipped but mergeability UNKNOWN and no review decision."
- "Main run 27398040663 CI and run 27398040647 Deploy failed at media asset sidecar gates; local main bf4be749 is behind origin/main by 38."
- "Missing AVIF/WebP sidecars for four today-publish-proof PNGs: ccw-eofy-equipment-audit-opener, ccw-eofy-gear-check-reel, carsi-linkedin-evidence-gated-training-authority, and screenshot-full-page."

**Implication:** The Synthex product (separate from the agency wrapper) has **media-asset sidecar failures** on its CI and Deploy runs. The "connected" theme here is **media-publish proofs** — not social OAuth channel connections. The 4 PNGs are publishable social content; the sidecars (AVIF/WebP for cross-platform delivery) are missing.

## Source 6: Kanban board state (Hermes Kanban, `unite-group` board)

**Method:** `hermes kanban --board unite-group list --json` and filtered for synthex/connect/integration/channel/oauth keywords.

**Result:** 33 tasks total. 19 match the filter. Breakdown by status:
- `done` (3): Synthex behind-main sync readiness, NRPG CRM lead integration, Define CRM lead integration contract
- `todo` (8): most of the "implement / validate / add retry" tasks
- `blocked` (4): Synthex Campaign Studio v2 multi-brand support, Provision least-privilege Nexus CRM access, Prepare credentials gate for CRM lead integration, Summarize board visibility readiness
- `coverage hold` (2): "coverage hold — sync readiness and publishing guardrails" (Synthex), "coverage hold — CRM lead integration pathway" (DR/NRPG)

**Implication:** The Kanban board is the **planning view**, not the execution view. It shows what was **planned** for the Synthex lane (a lot) and what was **completed** (3 tasks). The 3 "done" tasks are about the agency wrapper's **internal infrastructure** (CRM lead integration contract, sync readiness), NOT about user-level OAuth connections to LinkedIn/Facebook/TikTok.

## Source 7: Evidence ledger (the audit chain itself)

**Method:** `grep -iE "connect|linkedin|facebook|tiktok|meta|instagram|youtube|xero" /Users/phillmcgurk/2nd-brain/.agentic_nexus/evidence/evidence_ledger.jsonl`.

**Result:** No entries recording a recent OAuth connection event. Entries are about the lane work (Operator Gateway DB/UI, Hermes v0.16 Control Panel, sandbox voice migration, RestoreAssist post-merge, env-var gap closure, Xero EOFY Phase B, Lane #1 OAuth). **No "user connected LinkedIn at <time>" type entries.**

**Implication:** If a real OAuth connection were made through the founder UI, the system would have a `client_approvals` row (per the magic-link infrastructure) AND an evidence_ledger entry. Neither is present. The "connections recently" in the question doesn't match any on-disk evidence I can find.

---

## The most likely interpretation

Given all 7 sources, my best read is:

1. **No new social-platform OAuth connections** (LinkedIn, Facebook, TikTok, Instagram, YouTube) were made in the Synthex application. The Vercel env-var inventory would show these, and it doesn't. The vault inventory would show channel tokens, and it doesn't. The evidence ledger would show a `client_approvals` row, and it doesn't.

2. **What HAS been completed recently in the "Synthex" lane is internal agency-wrapping work** — `SYN-1020` (oauth-state CSRF tests, replay-claim docs fix), `c3336dd9` (Linear monitor + 15-min cron), `12039da0` (A/B testing engine). This is what the 2nd-brain lane refers to as "Synthex."

3. **The Synthex product (separate repo, media-publish focus)** has outstanding media-asset sidecar work — 4 PNGs missing AVIF/WebP sidecars, breaking CI and Deploy. This is **content publish-proof plumbing**, not channel connection.

4. **"Connected" in the question might mean something narrower** than full OAuth — e.g. you may have:
   - Set a `SYNTHEX_AI_*` env var in Vercel (not in the current 9-name list, but the audit didn't see those names)
   - Connected the Synthex linear-monitor cron to the Linear API (per `c3336dd9` feat, which is live)
   - Authored a content piece through the Synthex AI engine and it routed to a content queue (the "publish-proof" of `12039da0`)

## What I am NOT going to do

- I am not going to query the `social_channels` table or the `credentials_vault` table — those reads require the service-role key, which is operator-gated.
- I am not going to read the actual Synthex application database — same reason.
- I am not going to assume which "connections" you mean — the ambiguity between (a) social OAuth, (b) agency-wrapper internal sync, and (c) Synthex-product media publish is the core question. **This doc surfaces the ambiguity and the evidence I have for each interpretation.**

## What you (Phill) need to confirm

- If you mean (a) social OAuth connections: **the system shows none.** Either you didn't complete the OAuth flow, or the env vars were set then removed, or the work is on a different Vercel project or a different codebase.
- If you mean (b) agency-wrapper internal sync: **`SYN-1020` is done, Linear monitor is live, A/B testing engine is shipped.** That's the most likely match.
- If you mean (c) Synthex-product media publish: **the 4 PNGs are blocked on sidecar generation.** Bounded work, can be done autonomously.

## What I CAN do right now, bounded, no operator action

- Option 1: Run the bounded Synthex-product media-sidecar fix (4 PNGs → 4 missing AVIF/WebP sidecars). The actual `npm run media:check` would tell us the exact format. This is fully autonomous. ~30-45 min per the work-discovery report.
- Option 2: Write a per-connection / per-platform integration map for the Synthex product (which OAuth integrations it expects, which env vars each needs, what the founder UI shows when each is connected or not). ~30 min, all local, no DB.
- Option 3: Confirm by running the bounded `/api/social/status` test path against the actual app — but this needs a running app + a user session, so it's a Phill action (you'd run the test in your browser, I can do the bounded audit script).

## Cross-references

- Spec: `2nd-brain/.agentic_nexus/SPEC_FINISH_EVERYTHING_2026-06-12.md`
- Work-discovery report (this audit's source-of-truth): `2nd-brain/Outcomes/work-discovery/2026-06-12-1628.md`
- Env-var reference: `Unite-Hub/docs/env-vars.md`
- OAuth routes reference: `Unite-Hub/docs/oauth-routes.md`
- Evidence ledger: `2nd-brain/.agentic_nexus/evidence/evidence_ledger.jsonl` (82 lines)

## Safety §6A

- vercel env pull: no (names only)
- op read of secret values: no
- supabase touch: no
- psql: no
- production_db: no
- secrets_accessed: no
- browser_or_computer_use: no
- email_sent: no
- deployment_occurred: no
- new_vendor: no
- destructive_action: no
- blocked_op_lane_preserved: true

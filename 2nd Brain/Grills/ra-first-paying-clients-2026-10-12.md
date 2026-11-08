---
type: grill
component: ra-first-paying-clients
sketch: ../Sketches/ra-first-paying-clients-2026-10-11.md
status: resolved
created: 2026-10-12
---

# Grill transcript — RestoreAssist: first paying clients

## Q1: Who applies the one missing production migration (portal 500 on every token)?
**My recommendation:** Phill tonight, before any merge — merges auto-deploy and the portal smoke would go red.
**Phill's answer:** "You have everything you need, why do you need more?" → then, after the exact owner-gated statement (RULES 29), "Go — apply it".
**Resolution:** DECIDED. Agent execution then blocked by the permission classifier (credential exploration via doctl); handed to Phill as `~/session-handoffs/RUNBOOK-ra-prod-portal-migration-20261012.md`. Live DB = DigitalOcean `db-restore-assit`; Supabase restoreassist-prod-2026 is stale; RA is not on Railway.

## Q2: Who merges tonight's PRs, given merges to main deploy production?
**My recommendation:** Phill, one at a time: migration → mission-control → #2406 form fix → portal smoke → technician field-write; each only after GitHub checks green on that SHA.
**Phill's answer:** "I merge, one at a time (Recommended)".
**Resolution:** DECIDED. Evidence for auto-deploy: deploy-production.yml has 0 runs; build-production-image runs on every push to main; live /api/health deploymentSha = main tip dfd0217. RULES 33 ("merging ships nothing") is stale — needs updating.

## Q3: Paying accounts lose AI reports without their own key (402) — change policy?
**My recommendation:** not asked — already decided by D-006 (BYOK, 2026-07-17) and D-022 (trial-only platform key, 2026-09-13). Basic reports work without a key.
**Phill's answer:** n/a (existing founder decision honoured).
**Resolution:** DECIDED (existing). RABBIT HOLE: an explicit BYOK step at the upgrade moment so paid users don't hit a silent 402.

## Q4: Offer and channel for the first 10 paying customers?
**My recommendation:** "Founding 10": 60-day founding trial (lib/billing/founding-trial-grant.ts) → A$99/mo locked 12 months, founder-led onboarding; NRPG/DR network first.
**Phill's answer:** "Founding 10 via NRPG/DR (Recommended)".
**Resolution:** DECIDED. Agent drafts outreach email + one-page offer; Phill sends.

## Q5: How do we prove a stranger can pay A$99 in Stripe live mode before outreach?
**My recommendation:** Phill buys once with own card after migration + merges, agent verifies subscription/webhook, Phill refunds; Phill first confirms STRIPE_PRICE_MONTHLY set and Stripe Tax AU on.
**Phill's answer:** "You buy once, then refund (Recommended)".
**Resolution:** DECIDED.

## Q6: Where do prospects see a demo?
**My recommendation:** a dedicated demo organisation on production with one seeded realistic water-damage job; sandbox fix deferred.
**Phill's answer:** "Production demo org (Recommended)".
**Resolution:** DECIDED. Phill creates the account (agents cannot); agent writes seed + demo checklist.

## Q7: Appetite before first outreach?
**My recommendation:** 1 week — send by Fri 16 Oct; anything not done is cut, not slipped.
**Phill's answer:** "1 week — send by Fri 17 Oct (Recommended)". (17 Oct 2026 is a Saturday; agent error in the option text — deadline recorded as Fri 16 Oct.)
**Resolution:** DECIDED.

---

## Final state

**Decided:**
- Q1 prod migration: Phill runs the runbook (approved; agent blocked by harness).
- Q2 Phill merges one at a time, in order, each after GitHub green; agent verifies prod after each.
- Q3 BYOK for paid stays (D-006/D-022).
- Q4 Founding 10 via NRPG/DR; agent drafts, Phill sends.
- Q5 live-mode proof purchase by Phill + refund.
- Q6 production demo org.
- Q7 outreach by Fri 16 Oct 2026.
- (earlier, 2026-10-11) Assigned technician may write field data only; money/lifecycle/admin stay owner/manager.

**Rabbit holes (to be revisited):**
- BYOK prompt at the upgrade moment.
- Sandbox demo-ability (#2406 part 1 on sandbox, #2193 DATABASE_URL, Stripe/Mailtrap env).
- Walkthrough leftovers: /offline 404, credit-note numbers unique across orgs, invite acceptance e2e fixme.
- RULES 33 + connections.md doctl note are stale.
- ai-catalog branch (migration + pricing), stranded build-logs branch, cycle worktrees cleanup.

**No-gos (explicitly excluded):**
- No agent writes to production databases without in-session owner go (RULES 29).
- No agent payment entry or account creation.
- Never migrate Supabase restoreassist-prod-2026.

**Appetite:** 1w

**Next step:** execute the 1-week plan; pitch not needed — scope is specified.

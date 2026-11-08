---
type: grill
component: founder-batch
status: open
created: 2026-11-06
sources: Linear (assigned to Phill, updated last 3 days), Mini board jobs.json, Grills/23-founder-batch-2026-11-05.md, live checks 06/11 ~19:10 AEST
---

# Grill transcript: founder batch 06/11/2026

Eight founder-only items. Each was checked against live state on 06/11 before it was kept. No answers to 23 were recorded, so its open items carry here.

Dropped as already done (live check 06/11): DR PR #398 merged 04/11 01:45Z (the Mini card MAC-DR-DEPLOY-BLOCKED-DR970 is stale; its lane should close it); RestoreAssist PR #2502 (P0 cron 500 fix) merged 06/11 07:57Z; CARSI P0 build break GP-696 fixed and deployed (#1058, #1059); Pi-Dev-Ops #980 merged. Dropped as agent work: watching the next sync-xero-payments and sync-invoices runs return 200 (RA-8215 lane owns it); CARSI silent-trailers run 41692758926 ended in failure 04/11, so the next step is the lane's, not an approval. Moved to the footer: the secrets-gate fix (23 Q8), because the diff folder `side-session-notes/1pct-20261101` was not found on the Mini today; the lane must bring the exact path first.

## Q1: May I switch on the lead chat bot and add the gates tables in Unite-Group production (UNI-3217, UNI-3269)?
**Context:** Carried from 23 Q1. Both are merged. The only write grant on this machine is the 03/11 staff-card one, and it has expired, so neither production write has happened. The site chat answers 503 until one `public_agent_controls` row is on. The gates migration (PR #1374, merge 43d3934d) adds 12 tables, additive only.
**My recommendation:** Yes. One 2-hour grant covers both. I apply gates to a Supabase branch first, then production, check 27 RLS tables, then switch on the bot row and test the chat. The grant expires by itself.
```bash
python3 -c 'import json,time;print(json.dumps({"project_id":"lksfwktwtmyznckodsau","expires_at":int(time.time())+7200,"reason":"UNI-3217 bot row + UNI-3269 gates migration, approved by Phill 06/11"}))' > /tmp/sb-grant.json
```
```bash
sudo install -o root -m 644 /tmp/sb-grant.json ~/.claude/.supabase-write-approved.json
```
**Phill's answer:** pending

## Q2: Now that the cron fix has merged, may I add the Zoho migration to RestoreAssist production (RA-8199)?
**Context:** New. Your ruling on RA-8215 (06/11) was: apply `20261105050000_ra8199_zoho_crm` only after the cron fix lands. PR #2502 merged 06/11 07:57Z. The migration adds the ZOHO provider value. It does not copy client CRM data into shared storage (RA-8202 still binds).
**My recommendation:** Yes, after Q1's grant has expired (the grant file holds one project at a time). Same 2-hour grant, for project `restoreassist-prod-2026`. I first confirm the crons return 200 on the merged code.
```bash
python3 -c 'import json,time;print(json.dumps({"project_id":"udooysjajglluvuxkijp","expires_at":int(time.time())+7200,"reason":"RA-8199 Zoho enum migration after RA-8215 merge, approved by Phill 06/11"}))' > /tmp/sb-grant-ra.json
```
```bash
sudo install -o root -m 644 /tmp/sb-grant-ra.json ~/.claude/.supabase-write-approved.json
```
**Phill's answer:** pending

## Q3: Add the two missing settings to the RestoreAssist sandbox (RA-7938)?
**Context:** Carried from 23 Q4. Live check 06/11 19:11: sandbox health is "degraded", missing `STRIPE_SECRET_KEY` and `MAILTRAP_API_KEY` + `SENDER_EMAIL`. Daily mock-customer sign-up tests cannot run until this is fixed. Secrets are yours.
**My recommendation:** Yes. You add the Stripe test key and the Mailtrap values in Vercel project `restoreassist-sandbox`; I then run the sandbox migrations, redeploy from main and re-run the sign-up test.
**Phill's answer:** pending

## Q4: Require "Build Check" to pass before anything reaches CARSI main?
**Context:** New, from GP-696. CARSI main has no required status checks (live check 06/11 returned none), which is how a direct push broke the production build on 06/11. Branch protection is an owner setting.
**My recommendation:** Yes. GitHub, CleanExpo/CARSI, Settings, Branches, main rule, tick "Require status checks to pass" and add "Build Check". About 1 minute.
**Phill's answer:** pending

## Q5: Turn off PR creation for the Cursor GitHub App?
**Context:** Carried from 23 Q3. Mini card MAC-AUTO-PR-ON-PUSH-RA still blocked. It opens a PR on every branch push, and automation can then merge it.
**My recommendation:** Yes. Cursor settings, Bugbot / background agents, turn off "create PRs".
**Phill's answer:** pending

## Q6: Sign the four business Gmail inboxes into the MacBook Chrome and reconnect Gmail (UNI-3197)?
**Context:** Carried from 23 Q5. Order: spprtcarsi@gmail.com, airestoreassist@gmail.com, support@synthex.social, contact@unite-group.in, then Connect Gmail at claude.ai/settings/connectors. About 5 minutes.
**My recommendation:** Yes, tonight. It unblocks the mail digest.
**Phill's answer:** pending

## Q7: Accept the Pi-Dev-Ops ready-guard as a warning, with no new GitHub token (RA-8212)?
**Context:** New. #980 merged: when GitHub refuses to put another PR back to draft, the guard now warns instead of going red. The ticket's original finish line (the guard can actually draft PRs) needs a new token or GitHub App with more permission, which is your call.
**My recommendation:** Accept the warning and close RA-8212. A new token is one more secret to look after, for a step people rarely need.
**Phill's answer:** pending

## Q8: Cancel the concierge Opportunity Maps for now (SYN-1258, SYN-1313)?
**Context:** Carried from 23 Q2. Today, 06/11, was the deadline; no map is logged. The rule cancels both cards at the first Innovation session on or after today unless a map exists.
**My recommendation:** Cancel. Both cards close cleanly and can be reopened; business cards, CARSI and RestoreAssist stay the money work this month.
**Phill's answer:** pending

---

Also founder-only but lower value, carried: arm the channel bots (23 Q6, Google sign-in first, ARMED stays off); sign agent Chrome into the "Unite-Group Nexus" Stripe account (23 Q7, UNI-2992); RestoreAssist Stage 01 trio (PC lane to bring PR numbers and token scope); secrets-gate fix (23 Q8, lane to bring the diff path); Lusha removal CAPTCHA; UNI-3173 GO for the website checkout PR; GP-637 partner-demo decisions.

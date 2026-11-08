---
type: grill
component: founder-batch
status: open
created: 2026-11-05
sources: Linear (assigned to Phill, updated last 3 days), Mini board jobs.json, Grills/22-founder-batch-2026-11-04.md
---

# Grill transcript: founder batch 05/11/2026

Nine founder-only items. Each was checked against live state on 05/11 before it was kept.

Dropped as already done (live check 05/11): Pi-Dev-Ops PR #965 merged 04/11 23:51Z (22 Q3); CARSI PR #1024 merged 04/11 11:05Z (22 Q8); Unite-Group Nexus Heartbeat succeeded 05/11 01:02Z after failing 04/11 19:02Z (22 Q2, watch one more run); DR-970 marked Done 04/11 (Mini card MAC-DR-DEPLOY-BLOCKED-DR970 is stale and should be closed by its lane). Dropped as agent work: J11 Artlist "disabled for this project" is a Claude Code connector setting an agent can switch on. No answers to 22 were recorded, so its open items carry here.

## Q1: May I switch on the lead chat bot and add the new gates tables in Unite-Group production (UNI-3217, UNI-3269)?
**Context:** Both are merged and waiting only on a production write. The live chat answers 503 until one `public_agent_controls` row is on. The gates migration (PR #1374, merge 43d3934d, 4 review rounds, PASS) adds 12 tables, additive only. Your last grant (03/11, staff cards) has expired.
**My recommendation:** Yes. One 2-hour grant covers both. I apply the gates migration to a Supabase branch first, then production, check 27 RLS tables, then switch on the one bot row and check the chat answers. The grant expires by itself.
```bash
python3 -c 'import json,time;print(json.dumps({"project_id":"lksfwktwtmyznckodsau","expires_at":int(time.time())+7200,"reason":"UNI-3217 bot row + UNI-3269 gates migration, approved by Phill 05/11"}))' > /tmp/sb-grant.json
```
```bash
sudo install -o root -m 644 /tmp/sb-grant.json ~/.claude/.supabase-write-approved.json
```
**Phill's answer:** pending

## Q2: Send the first concierge Opportunity Map by 06/11, or cancel (SYN-1258, SYN-1313)?
**Context:** Deadline is tomorrow. If no map is logged by the first Innovation session on or after 06/11, SYN-1258 and SYN-1259 are cancelled (reopenable). No map logged yet.
**My recommendation:** Cancel for now. Business cards and CARSI/RestoreAssist are the money priorities this month; I close both cards cleanly and they can be reopened.
**Phill's answer:** pending

## Q3: Turn off PR creation for the Cursor GitHub App?
**Context:** Carried from 22 Q4. It opens a PR on every branch push (RestoreAssist #2489 to #2491, backup branches) and automation can then merge them. Mini card MAC-AUTO-PR-ON-PUSH-RA still blocked.
**My recommendation:** Yes. Cursor settings, Bugbot / background agents, turn off "create PRs".
**Phill's answer:** pending

## Q4: Redeploy the RestoreAssist sandbox from main with its two missing settings (RA-7938)?
**Context:** Sandbox is 576 commits behind main and reports degraded: `STRIPE_SECRET_KEY` (test key) and `MAILTRAP_API_KEY` + `SENDER_EMAIL` are missing, and its database is behind on migrations. The daily mock-customer runs cannot sign up until this is fixed. Secrets and a database write are yours.
**My recommendation:** Yes. You add the Stripe test key and Mailtrap values in Vercel project `restoreassist-sandbox`; I then run the sandbox migrations under a grant and redeploy from main, and re-run the sign-up test.
**Phill's answer:** pending

## Q5: Sign the four business Gmail inboxes into the MacBook Chrome and reconnect Gmail (UNI-3197)?
**Context:** Carried from 22 Q5. Order: spprtcarsi@gmail.com, airestoreassist@gmail.com, support@synthex.social, contact@unite-group.in, then Connect Gmail at claude.ai/settings/connectors. About 5 minutes.
**My recommendation:** Yes, tonight. It unblocks the mail digest.
**Phill's answer:** pending

## Q6: Arm the channel bots (UNI-3223/3224/3229/3231)?
**Context:** Carried from 22 Q6. Needs Google sign-in for contact@unite-group.in and `CHANNEL_BOTS_ARMED=true` in Vercel production. Every public post still needs your approval in the CRM panel.
**My recommendation:** Connect Google only now; leave ARMED off until Q5 is done and you approve one post.
**Phill's answer:** pending

## Q7: Sign agent Chrome into the "Unite-Group Nexus" Stripe account (1Password)?
**Context:** Carried from 22 Q7. Needed for the staff-card add-on quantity check and the order-page price evidence (UNI-2992).
**My recommendation:** Yes. I make only the two approved checks, with before and after screenshots.
**Phill's answer:** pending

## Q8: Apply the secrets-gate fix that stops `vercel.json` header names being read as secrets (1% #3)?
**Context:** Carried from 22 Q9. Mini card 1PCT-SECRETS-GATE-HEADERS still blocked; agents may not edit their own hooks. Today the same gate also blocked a plain `gh secret list` name check.
**My recommendation:** Yes. Apply gate-hooks.diff and gate-tests.diff from side-session-notes/1pct-20261101, then run `python3 ~/.claude/tests/test_cloud_secrets_gate.py` (expect 570/570).
**Phill's answer:** pending

## Q9: Clear the RestoreAssist Stage 01 founder trio (PC-RA-STAGE01)?
**Context:** Publishing waits on three founder items: required checks on main, a read-only Supabase token, and approving two pull requests.
**My recommendation:** Yes, but let the PC lane bring the exact PR numbers and token scope to tomorrow's batch; nothing to click tonight.
**Phill's answer:** pending

---

Also founder-only but lower value, carried: Lusha removal CAPTCHA (lusha.com/privacy-center/request-removal, contact@unite-group.in); UNI-3173 GO to open the website checkout PR; GP-637 partner-demo decisions.

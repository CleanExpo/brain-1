---
type: grill
component: founder-batch
status: open
created: 2026-11-04
sources: Linear (assigned to Phill, updated last 3 days), Mini board jobs.json, Grills/21-founder-waiting-items.md
---

# Grill transcript: founder batch 04/11/2026

Ten founder-only items. Each was checked against live state on 04/11 before it was kept.

Dropped as already done (live check 04/11): UNI-3146 staff-card migrations (PR #1332 merged 03/11, migrations 20261102120000 and 20261102130000 recorded in production); DR-970 deploy PR #398 merged 04/11; DR #395 revert merged 03/11; Living Card review PR #1330 merged 02/11; the ChatGPT app pipe leak (pipe capacity back to 65,536, no codex app-server running). CARSI run 41692758926 (GP-638 voice trailers) is no longer waiting for approval: it finished as failure, so that is agent work now. RestoreAssist #2484 (Restoration Pulse) is not ready for you yet: agents still owe two P1 fixes and a fresh review.

## Q1: May I turn on the lead follow-up chat bot in Unite-Group production (UNI-3217)?
**Context:** PR #1362 merged 03/11. The live chat answers 503 until one row in `public_agent_controls` is switched on. Agents cannot write to production without your 2-hour grant.
**My recommendation:** Yes. You run the grant command below. I switch on that one row only, check the live chat answers, and stop. The grant expires by itself after 2 hours.
```bash
python3 -c 'import json,time;print(json.dumps({"project_id":"lksfwktwtmyznckodsau","expires_at":int(time.time())+7200,"reason":"UNI-3217 lead bot control row, approved by Phill 04/11"}))' > /tmp/sb-grant.json
```
```bash
sudo install -o root -m 644 /tmp/sb-grant.json ~/.claude/.supabase-write-approved.json
```
**Phill's answer:** pending

## Q2: Should the Unite-Group heartbeat read ALERT_HEALTH_TOKEN from Vercel production (one home), like Disaster Recovery?
**Context:** The Nexus Heartbeat has failed every day since 26/10 (last 03/11 19:02Z run 41699454942) because this GitHub secret was never added. It must match the Vercel production value.
**My recommendation:** Yes, one home. Same decision as DR on 03/11: no second copy to drift, and you never touch the secret.
**Phill's answer:** pending

## Q3: Merge Pi-Dev-Ops PR #965 (Senior Harness lock-out fix, RA-8135)?
**Context:** Head 8683d752, 7 of 7 required checks green and release receipt published (RA-8135 comment 04/11). The bug locks every agent tool after one `cd` outside a repo.
**My recommendation:** Yes. I re-check the head and checks just before you click, so you merge the exact reviewed commit.
**Phill's answer:** pending

## Q4: Turn off PR creation for the Cursor GitHub App?
**Context:** It opens a PR for every branch push (RestoreAssist #2489 to #2491 on 03/11, backup branches), and automation can then merge them. Only you can change that GitHub App setting.
**My recommendation:** Yes. Cursor settings, Bugbot / background agents, turn off "create PRs". Agents still open PRs through the release gate.
**Phill's answer:** pending

## Q5: Sign the four business Gmail inboxes into the MacBook Chrome and reconnect Gmail (UNI-3197)?
**Context:** The mail overseer can't read them. Order: spprtcarsi@gmail.com, airestoreassist@gmail.com, support@synthex.social, contact@unite-group.in, then Connect Gmail at claude.ai/settings/connectors. About 5 minutes.
**My recommendation:** Yes, tonight. It unblocks the twice-daily mail digest and the inbox searches agents kept failing on.
**Phill's answer:** pending

## Q6: Arm the channel bots (UNI-3223/3224/3229/3231)?
**Context:** PR #1360 merged and dormant. Needs: you connect contact@unite-group.in once through Google sign-in, and `CHANNEL_BOTS_ARMED=true` in Vercel production. Every public post still needs your approval in the CRM panel.
**My recommendation:** Yes, but connect Google only now and leave ARMED off until Q5 is done and one post is approved by you in the panel.
**Phill's answer:** pending

## Q7: Sign agent Chrome into the "Unite-Group Nexus" Stripe account (1Password)?
**Context:** Carried from 21 Q3. Needed for the staff-card add-on max quantity (UNI-3146, now merged) and the order-page price evidence (UNI-2992). The current Chrome login reaches only the Agency account.
**My recommendation:** Yes. I then make only the two approved checks/changes, with before and after screenshots.
**Phill's answer:** pending

## Q8: Reopen and merge CARSI PR #1024 (coach knowledge base, GP-631)?
**Context:** Head 625a094a, CI green, review PASS. It adds table `carsi_coaching_coach_corpus`, applied on deploy.
**My recommendation:** Yes, after I re-run checks on the reopened head. CARSI main is red right now (GP-687), so I hold the merge until main is green.
**Phill's answer:** pending

## Q9: Apply the secrets-gate fix that stops `vercel.json` header names being read as secrets (1% #3)?
**Context:** The live gate still shows 567/567 (not patched). Agents are not allowed to edit their own hooks. Patch: side-session-notes/local_37969ce3.../1pct-20261101/gate-hooks.diff and gate-tests.diff; expect 570/570.
**My recommendation:** Yes. Apply both diffs, then run `python3 ~/.claude/tests/test_cloud_secrets_gate.py`.
**Phill's answer:** pending

## Q10: Send the first concierge Opportunity Map yourself (SYN-1258)?
**Context:** The ten maps go to real local businesses from you. No map logged yet; if none is logged by the first Innovation session on or after 06/11, SYN-1258 and SYN-1259 are cancelled (reopenable).
**My recommendation:** Send one map with one hand-written sentence by 06/11, or say cancel and I close both cards cleanly.
**Phill's answer:** pending

---

Also founder-only but lower value, carried: Lusha removal CAPTCHA (lusha.com/privacy-center/request-removal, contact@unite-group.in); UNI-3252 board invite emails once the portal deploy is confirmed (portal migrations already recorded in production 04/11); UNI-3173 GO to open the website checkout PR (placeholder prices, draft terms); GP-637 partner-demo decisions.

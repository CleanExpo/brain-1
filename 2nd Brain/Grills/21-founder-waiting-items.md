---
type: grill
component: founder-waiting-items
sketch: ../Sketches/21-founder-waiting-items.md
status: resolved
created: 2026-11-03
---

# Grill transcript: founder-waiting-items

## Q1: Should the Disaster Recovery deploy read its database address from Vercel production (one home) instead of a separate GitHub copy?
**My recommendation:** Yes. The GitHub copy is a duplicate that drifted twice, so it caused the five-week freeze. If CI reads the value Vercel production already uses, there is no second copy to re-save, and the stuck deploy clears without you touching a secret.
**Phill's answer:** "Yes, one home"
**Resolution:** DECIDED. CI reads DATABASE_URL and DIRECT_URL from Vercel prod; the GitHub copies are retired once a deploy goes green.

## Q2: May I apply the two staff-card migrations (UNI-3146) to the Unite-Group production database myself, through the Supabase connection?
**My recommendation:** Yes, with these guards. I run Guardian's tested script on a Supabase branch first. If all 23 read-back checks are true there, I run it on production and repeat the read-back. If any check is false, I stop and touch nothing more. Both migrations run in one transaction, so they apply together or not at all.
**Phill's answer:** "Yes, with guards"
**Resolution:** DECIDED. The lead applies the 20261102120000 and 20261102130000 script via the Supabase connection: branch first, then production, with the 23-check read-back after each and a stop on any false.

**Found after Q2 (03/11):**
1. supabase-write-gate blocks every agent write to the database unless ~/.claude/.supabase-write-approved.json names the project and has not expired. Only Phill may create that file. An agent writing it is a violation.
2. All three existing Unite-Group Supabase branches are MIGRATIONS_FAILED, so a Supabase branch cannot replay the repo's migrations.

The branch-first step is therefore the local Postgres 17 rehearsal Guardian already ran (pg15.19 and pg17.11; 23/23 checks true; 34 planted faults caught). Production is 17.6. The script's hash was re-checked: 2194118f...e354, matching Guardian's comment.

To execute: Phill runs one command that writes a 2-hour grant for lksfwktwtmyznckodsau. Then the lead applies the script and runs the read-back.

## Q3: May I raise the staff-card add-on payment link's maximum quantity in Stripe myself, through your signed-in Chrome?
**My recommendation:** Yes. Set it to the highest quantity Stripe allows on a payment link, so "unlimited staff cards" is true at checkout. I change only that one field on that one link: no price, product or other link changes. I screenshot the before and after.
**Phill's answer:** "Yes, that link only"
**Resolution:** DECIDED. The lead edits only the adjustable-quantity maximum on the staff-card add-on payment link, through Phill's Chrome, with before and after screenshots.
**Execution finding (03/11):**
- This Chrome's Stripe login reaches only the Unite-Group Agency account (org DRQ-NRPG). The three card links there, Extra business $199 among them, are Deactivated.
- The live order page uses three buy.stripe.com links whose checkout names the merchant "Unite-Group Nexus", a Stripe account this login cannot open.
- The staff add-on link is not on the live order page yet, because #1332 is unmerged.
- So the change waits until the lead can reach the Nexus account (1Password sign-in in Chrome) or Phill makes it himself. It only matters once #1332 merges, so it is not blocking today.
- Nothing in Stripe was changed. The checkout page was only read, then closed.

## Q4: Business Pack copy: which selling line goes on the $449 tier?
**My recommendation:** Keep both. "One business per card; extras are priced separately" (#1339, and a test requires it) is accurate. "Your main account: add staff cards" is the line that sells staff cards. The two don't contradict, so the test is updated to allow both.
**Phill's answer:** "Keep both"
**Resolution:** DECIDED. The $449 Business Pack shows both lines, and the #1339 test is widened to accept both. The decision is passed to the #1332 owning lane on UNI-3146.

## Q5: Standing rule. How should founder-only items reach you from now on?
**My recommendation:** Once a day (18:00 AEST), the lead batches every founder-only item into one grill session. Each item comes with a recommendation and is either a yes/no or one copy-paste command. Nothing else is asked of you during the day, and agents keep working around anything waiting. The safety limits don't move: merge, secrets, spend, production and client messages stay yours.
**Phill's answer:** "Yes, daily 6pm"
**Resolution:** DECIDED. Daily founder batch at 18:00 AEST, delivered as a grill. Items are queued until then and never asked one by one.

---

## Final state

**Decided:**
- DR-970: the deploy reads DATABASE_URL and DIRECT_URL from Vercel production (one home). The GitHub copies are retired after the first green deploy.
- UNI-3146 migrations: the lead applies them with the 23-check read-back once Phill installs the root-owned grant. The local PG17 rehearsal replaces the branch step, because all branches are MIGRATIONS_FAILED.
- UNI-3146 Stripe add-on max quantity: the lead does it. It is blocked on reaching the "Unite-Group Nexus" Stripe account and is not needed until #1332 merges.
- The $449 tier keeps both selling lines.
- A daily 18:00 AEST founder batch, as a grill.

**Rabbit holes (to be revisited):**
- Access to the "Unite-Group Nexus" Stripe account from agent Chrome (1Password sign-in).
- Three Unite-Group Supabase branches have been MIGRATIONS_FAILED since June/July. Branch-first validation is not available.

**No-gos (explicitly excluded):**
- Agents never create the supabase-write-gate grant, and never change secrets, merge, spend or send client messages.

**Appetite (Shape Up time budget):** 1d
**Next step:** execute the decided items. The first 18:00 batch carries the grant command.

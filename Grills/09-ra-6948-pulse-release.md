---
type: grill
component: ra-6948-pulse-release
sketch: ../Grills/08-ra-6948-pulse-v1.md (decided plan) + open items from B1/part A reviews 07/11/2026
status: resolved
created: 2026-11-07
---

# Grill transcript — RA-6948 Pulse: release and open items

## Q1: Should the client comms add-on ($11/month) stay on sale while it does nothing?
**My recommendation:** take it off sale until B3 ships; existing holders keep it. Buying it today lets any business switch on main's flawed live sender until B1 merges, and after B1 it sells a feature that does nothing.
**Options given:** A off sale until B3, holders keep it; B keep selling with coming-soon wording; C sell at $0.
**Phill's answer:** "We need to build it..This is the entire idea. We are identying the missing elements, figuring them out so the build engineers (claude Code) can build them. So yes, and also build it."
**Resolution:** DECIDED and BUILT — registry flag notForSale on CLIENT_COMMS; catalog hides it from non-owners; checkout refuses new purchases (409); renewals/webhook unchanged. Commit 40cd13b5 on B1. Standing instruction: each grill decision goes straight to build.

## Q2: When a homeowner unsubscribes, what are they unsubscribing from?
**My recommendation:** that business only (all its jobs for that address). The homeowner's relationship is with the restorer, and the Spam Act ties an unsubscribe to the sender; one click should stop every email from that business, not just one job.
**Options given:** A everything from that business; B that job only; C everything via RestoreAssist.
**Phill's answer:** "A"
**Resolution:** DECIDED — opt-out is per business + email address, all jobs. Engineering decision (lead): key opt-outs to the business (Organization), not the owner's User id, and never cascade-delete them; the reviewed branch's PulseOptOut keyed businessOwnerId with ON DELETE CASCADE, which loses opt-outs on ownership transfer or owner deletion. Goes into the B2 build brief.

## Q3: Who can change a homeowner's opt-out?
**My recommendation:** staff (owner, admin, manager) can opt a homeowner OUT on request (phone or email), logged with who and when; only the homeowner can opt back IN, by confirming from a link sent to that address. Re-subscribing someone is consent, which staff cannot give for them.
**Options given:** A staff opt out, only homeowner opts back in via confirm link; B staff both ways; C homeowner only.
**Phill's answer:** "A"
**Resolution:** DECIDED — owner/ADMIN/MANAGER may record an opt-out on request (audit-logged: who, when, source MANUAL); re-subscribe only by the homeowner confirming from a link sent to that address. Staff have no opt-in control. Goes into the B2 build brief.

## Q4: Where do staff see drafts waiting for approval?
**My recommendation:** on the job page (a card with the email preview and Approve button), plus a "client updates waiting" count on the dashboard that lists jobs with a pending draft. Staff approve where they already work, and nothing waits unseen.
**Options given:** A job-page card with preview + Approve, plus dashboard count/list; B separate drafts inbox only; C email staff per draft.
**Phill's answer:** "A"
**Resolution:** DECIDED — job page card (preview + Approve, re-confirm if changed per grill 08 Q2) and a dashboard "Client updates waiting: N" list of jobs with a pending draft. Goes into the B3 build brief.

## Q5: What happens to a draft nobody approves?
**My recommendation:** it waits and is never sent by itself; after 2 business days the dashboard marks it overdue; a newer draft for the same job replaces it. Auto-sending would undo the approval rule.
**Options given:** A waits forever, overdue flag after 2 business days, newer draft replaces; B auto-send after a few days; C delete after 7 days.
**Phill's answer:** "A"
**Resolution:** DECIDED — drafts never send by themselves; dashboard marks a draft overdue after 2 business days (business days in the job's labelled zone); one pending draft per job, newest replaces. Goes into the B3 build brief.

## Q6: Who receives the email?
**My recommendation:** one recipient: the email on the job's linked client record, shown on the preview card. No CC to tenants, insurers or other contacts in v1. If there is no address, or it is opted out or a blocked demo address, the card says why and Approve is disabled.
**Options given:** A one recipient, the job's linked client email, Approve disabled with reason if missing/opted-out/blocked; B client plus staff-chosen contacts; C everyone incl. insurer.
**Phill's answer:** "A"
**Resolution:** DECIDED — single recipient from the job's linked Client record; no CC; card shows the address; Approve disabled with the reason when there is no address, it is opted out (business-scoped), or the #2506 guard blocks it. Goes into the B3 build brief.

## Q7: Which job changes create a new draft?
**My recommendation:** only changes a homeowner cares about: the job moves to a new step, an insurer date is stamped or removed, or drying reaches goal. Not every moisture reading or note, or staff drown in drafts.
**Options given:** A milestones only (step change, insurer date stamped/removed, drying goal reached); B any change; C staff-requested only.
**Phill's answer:** "A"
**Resolution:** DECIDED — a draft is created/refreshed only on: job step change, insurer milestone stamped or removed, drying reaching goal. Readings, notes, photos and other edits do not create drafts. Goes into the B3 build brief.

## Q8: Can staff change the email before approving?
**My recommendation:** the email body is the fixed template (built from recorded facts only); staff may add one optional personal note (plain text, up to 500 characters) shown in its own box. Free editing of the facts would let a wrong date or progress claim reach the homeowner.
**Options given:** A fixed facts plus optional 500-char personal note; B full editing; C no changes.
**Phill's answer:** "A"
**Resolution:** DECIDED — body built only from recorded facts (claim report); staff may add one optional plain-text note, max 500 characters, rendered in its own clearly separate block and escaped. The note is part of the preview staff approve. Goes into the B3 build brief.

## Q9: Who does the email come from, and where do replies go?
**First options given:** A "Business via RestoreAssist" + replies to business; B from RestoreAssist; C business own domain.
**Phill's answer (1):** "It comes only from the Business Owner of the RestoreAssist Application. Everything only comes from them.. It is their client, not RA"
**Revised options given:** A send through the owner's own connected Gmail/Outlook; B business name only from our sending domain; C business verifies its own domain with our mail service.
**Phill's answer (2):** "RestoreAssist is the Tool, the Business owner is white labelling the product to use as their business CRM, and Add-on features. A"
**Resolution:** DECIDED — approved emails send through the business owner's own connected mailbox (From = owner's address, in their Sent folder, replies to them). PRINCIPLE (founder): RestoreAssist is the tool; the business owner white-labels it as their CRM, so nothing homeowner-facing (email, footer, unsubscribe page) carries RestoreAssist branding. Code facts: EmailConnection model (google|microsoft, encrypted tokens) exists with no connect flow or sender; a Google OAuth start/callback pattern exists for Drive (app/api/oauth/google-drive, GOOGLE_CLIENT_ID). New PR needed: mailbox connect + send-as (call it B2b). Founder-gated: adding the gmail.send scope to the Google OAuth app needs Google's app verification submitted from Phill's Google Cloud account.

## Q10: Gmail and Outlook both in v1, or Gmail first?
**My recommendation:** Gmail first (the Google sign-in pattern already exists), Outlook as the next PR; owners on Outlook see "Outlook coming soon" and cannot approve yet.
**Options given:** A Gmail first, Outlook next PR; B both together; C Outlook first.
**Phill's answer:** "A"
**Resolution:** DECIDED — B2b ships Gmail / Google Workspace send-as first, reusing the Google OAuth pattern; Outlook is the next PR; Outlook owners see "Outlook coming soon" and Approve is disabled for them.

---

## Final state

**Decided:**
- CLIENT_COMMS add-on off sale until B3; holders keep it (BUILT, B1 commit 40cd13b5).
- Opt-out = per business + email address, all that business's jobs; stored against the business (Organization), never cascade-deleted.
- Staff (owner/ADMIN/MANAGER) may record an opt-out on request (logged); only the homeowner can opt back in, via a confirm link.
- Drafts: card on the job page (preview + Approve) and a dashboard "Client updates waiting" list.
- Unapproved drafts never send; overdue flag after 2 business days; newest draft replaces older.
- One recipient: the job's linked client email; Approve disabled with the reason if missing, opted out or blocked.
- New drafts only on step change, insurer date stamped/removed, drying goal reached.
- Body from recorded facts only, plus an optional 500-character staff note in its own box.
- Emails send through the business owner's own connected mailbox; replies go to the owner. White-label principle: nothing homeowner-facing carries RestoreAssist branding.
- Gmail first (B2b), Outlook next PR.
- Derived (lead): managers and admins approve, but the email always goes out through the OWNER's connected mailbox; if it is missing or its token is revoked/expired, Approve is disabled with "Business owner must connect (or reconnect) their email".

**Updated PR plan:** part A (release gate running) and B1 (in review) now; B2 opt-out store + unsubscribe + legacy move (business-keyed, white-label unsubscribe page); B2b connect owner's Gmail + send-as; B3 drafts, approve-and-send, progress email; then Outlook; then later email types.

**Rabbit holes (to be revisited):**
- Google app verification for the gmail.send scope: founder action in Google Cloud Console; timing outside our control. B3 can merge switched off before it lands; switch-on waits for it. If verification is slow, the 14/11 appetite check measures review-passing, not Google's queue.
- Homeowner-facing link domain (unsubscribe/portal URLs still on restoreassist.app); custom domains per business are out of scope for v1.

**No-gos:** RestoreAssist branding in homeowner-facing email or pages; staff opting a homeowner back in; auto-sending unapproved drafts; CC recipients in v1.

**Appetite:** unchanged, 1 week (grill 08).

**Next step:** B2 and B2b build briefs from this transcript; B1 re-review; part A receipt then push.

## Correction (Phill, after the grill): Composio for connections
**Phill:** "RestoreAssist is setup as their own System, just like Zoho, Ascora, and ServiceM8..What about that is difficult to understand. Thats why I said Composio would be a great feature to add-on as this would give that connection setup"
**Resolution:** SUPERSEDES the Q9 build route and Q10. RestoreAssist is the business's own system; the owner connects their mailbox (and later other apps) into it. B2b = Composio connections add-on: owner connects Gmail or Outlook via Composio; approved emails send through that connected mailbox. Gmail and Outlook ship together (Q10 split dropped). No own OAuth flows and no own Google app verification. Code fact: no Composio integration in the app yet; an old Composio key leaked into the public repo (RA-4985, commit 1577f7ce) is listed as not rotated in handoffs since 25/08/2026 — founder must confirm rotation before the build uses Composio.

## Owner's choice of sending method (Phill: "Its an addon they can opt into to as a business owner. Provide the options and create the reasons for each and then the owner can decide")
**Phill:** "OK" (wording approved). "They might already have a composio account, we dont know.. Their composio connection should not cost us anything, so we dont need to charge for that"
**Resolution:** DECIDED — Settings page "How your client emails are sent"; the business owner must pick one before the first client email can be approved (no silent default). Options and owner-facing reasons:
1. Send from your own email (Gmail or Outlook) — Connections add-on (Composio). Your own address; copy in your Sent folder; replies to your inbox; one-time sign-in.
2. Send from your business domain — no add-on; your domain; three DNS records once; no Sent-folder copy. Build must first confirm the email provider supports per-business domains.
3. Quick start: your business name — no setup; replies to your business email; sending address on RestoreAssist's mail domain; switch any time.
Connections add-on is FREE: the owner uses their own Composio account and key (paste key, encrypted BYOK; link to sign up if none). Composio's cost is between the owner and Composio. B2b builder started 07/11/2026.

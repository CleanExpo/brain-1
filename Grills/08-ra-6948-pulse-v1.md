---
type: grill
component: ra-6948-pulse-v1
sketch: (none in vault; input = split plan in RA-6948 Linear comment 07/11/2026 and PAIR-STATUS)
status: resolved
created: 2026-11-07
---

# Grill transcript — RA-6948 Pulse (client status emails) v1

## Q1: Must v1 send automatically, or can staff press "Send update"?
**My recommendation:** staff-triggered "Send update" for v1; automatic sending later as its own PR. Removes the background-sender race class (locks on every writer, last-second consent re-check, staff edits waiting up to ~25 s).
**Options given:** A staff "Send update"; B automatic as built; C automatic draft + staff one-click approval.
**Phill's answer:** "C"
**Resolution:** DECIDED — v1 drafts automatically on job change; nothing is emailed until staff approve. Background code drafts only, never sends.

## Q2: When staff approve, what if the job changed after the draft was made?
**My recommendation:** approval sends a fresh render of the job as it is at the click, and if that differs from the preview staff saw, show the new version and ask again. Staff only ever send what they saw; no stale emails.
**Options given:** A re-check at the click and re-confirm if changed; B send the draft as written; C discard and redraft on any change.
**Phill's answer:** "A"
**Resolution:** DECIDED — approval re-renders from current data; if it differs from the preview, staff see the new version and confirm again.

## Q3: Who can approve and send?
**Options given:** A owners and managers (same as insurer date stamps, ADMIN/MANAGER); B owners only; C anyone on the job.
**Phill's answer:** "A"
**Resolution:** DECIDED — ADMIN and MANAGER of the job's business, checked under the same creation-date tenancy as part A.

## Q4: Which emails are in v1?
**My recommendation:** one "progress update" email built from the claim report (step, drying, insurer dates, who holds the next step); at most one pending draft per job, newest replaces older. Review request, daily digest, Code of Practice: later PRs.
**Options given:** A one progress-update email, one pending draft per job; B status + milestone emails; C all six types.
**Phill's answer:** "A"
**Resolution:** DECIDED — v1 = one progress-update email from the claim report; one pending draft per job, newest replaces older. Review request, digest, Code of Practice, drying news: later PRs.

## Q5: What happens to the code already written?
**My recommendation:** remove the live real-time sender from main first (small PR, nothing sends today), then build v1 in small PRs reusing the reviewed pieces of the 98-file branch (opt-out, unsubscribe, outbox); retire the rest of that branch.
**Options given:** A remove live sender from main, then reuse reviewed pieces in small PRs; B rework the 98-file branch; C start from scratch.
**Phill's answer:** "A"
**Resolution:** DECIDED — PR B1 removes main's real-time sender; v1 built in small PRs reusing opt-out, unsubscribe and outbox from branch ra-6948-pulse-scheduled-send-v4; the rest of that branch is retired.

## Q6: At the approve click, how do we stop a send to someone who just opted out?
**My recommendation:** check-then-send: one short transaction locks the job and client, re-checks consent, opt-out, recipient and tenancy, and records "sending" with a unique key; it commits, then the provider is called. Locks are never held during the network call. An opt-out landing in the ~1 s gap is honoured from the next email (the Spam Act allows up to 5 business days).
**Options given:** A check-then-send, no locks over the network call; B hold locks during provider call; C block opt-outs during a send.
**Phill's answer:** "A"
**Resolution:** DECIDED — short locked transaction re-checks consent/opt-out/recipient/tenancy and records "sending" with a unique key, then the provider is called; a gap opt-out applies from the next email.

## Q7: What about opt-outs stored by the old design (PulseOrgAddressOptOut)?
**My recommendation:** move any rows into the new opt-out store, then drop the old table, in one migration that refuses to run if it cannot carry a row across; last production read (06/11) found 0 rows, and a read-only recount happens before release.
**Options given:** A move rows then drop, fail if any row cannot be carried; B keep both tables; C drop only.
**Phill's answer:** "A"
**Resolution:** DECIDED — one migration copies PulseOrgAddressOptOut rows into the new opt-out store and drops the table, refusing if any row cannot be carried; read-only production recount before release.

## Q8: In what order do the PRs ship?
**My recommendation:** part A (insurer dates, passed review) and B1 (remove live sender) in parallel now, as they do not touch each other; then B2 (opt-out store, unsubscribe, legacy move); then B3 (drafts, approve-and-send, progress email). Each merges switched off; later emails afterwards.
**Options given:** A part A and B1 in parallel, then B2, then B3; B strictly serial; C B1 first.
**Phill's answer:** "A"
**Resolution:** DECIDED — part A and B1 now in parallel; then B2; then B3. Each merges switched off. Later email types after B3.

## Q9: Who switches it on, and when?
**My recommendation:** only Phill, only for his own business first, after B3 is merged, its migrations are applied, and one approved test email reaches his own inbox; other businesses later, one at a time.
**Options given:** A Phill only, own business first; B any business owner; C everyone at release.
**Phill's answer:** "Business Owner, Manager, Admin (Logged for reference)"
**Resolution:** DECIDED — the business's owner (Organization.ownerId), ADMIN and MANAGER may switch Pulse on/off for that business; every on/off is audit-logged (who, when, business). First-email risk is covered by Q1's staff approval of every preview.

## Q10: Appetite — how much time is this worth?
**My recommendation:** 1 week for part A + B1-B3 (each PR reviewed in one or two short rounds); if B3 is not passing review by then, stop and re-shape rather than run more rounds.
**Options given (re-asked in plain words):** A stop and rethink after 1 week; B after 2 weeks; C never stop.
**Phill's answer:** "A"
**Resolution:** DECIDED — 1 week from 07/11/2026 (to 14/11/2026). If B3 is not passing review by then, stop, tell Phill, re-shape.

---

## Final state

**Decided:**
- v1 drafts a client email automatically when a job changes; nothing is emailed until staff approve (Q1).
- Approval re-renders from current data; if it changed, staff see the new version and confirm again (Q2).
- Approvers: ADMIN and MANAGER of the job's business, creation-date tenancy (Q3).
- v1 has one "progress update" email from the claim report; one pending draft per job (Q4).
- Main's live real-time sender is removed first (B1); v1 reuses reviewed opt-out, unsubscribe and outbox code; the rest of the 98-file branch is retired (Q5).
- Send = short locked re-check (consent, opt-out, recipient, tenancy) + "sending" record with unique key, then provider call with no locks held (Q6).
- Legacy PulseOrgAddressOptOut rows are moved into the new store, then the table is dropped; migration refuses if a row cannot be carried; read-only prod recount before release (Q7).
- Order: part A and B1 in parallel; then B2 (opt-out store, unsubscribe, legacy move); then B3 (drafts, approve-and-send, progress email). Each merges switched off (Q8).
- Switch-on: business owner, ADMIN or MANAGER of that business; every on/off audit-logged (Q9).
- Review severity bar: P1 only for consent/opt-out, tenancy/auth, duplicate or wrong-recipient email, data loss, migration failure, broken build/tests, likely outage; edge-case display inaccuracies are P2 (founder 07/11/2026).

**Rabbit holes (to be revisited):**
- Constraint VALIDATE follow-up migration for part A's NOT VALID constraints (no owner yet).
- Later email types: review request, daily digest, Code of Practice, drying news (after B3).

**No-gos (explicitly excluded):**
- Fully automatic sending without staff approval in v1.
- Holding database locks during the provider call.
- More than one pending draft per job.

**Appetite (Shape Up time budget):** 1w (stop and re-shape on 14/11/2026 if B3 is not passing review).

**Next step:** ship part A (release gate in progress) and build B1; then B2 and B3 briefs from this transcript.

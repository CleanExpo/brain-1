---
type: grill
component: founder-batch
status: closed
created: 2026-11-09
sources: Linear and GitHub live checks ~06:07–06:09 AEST, Grills/24-founder-batch-2026-11-06.md, Projects Manager session 09/11
---

# Grill transcript: founder batch 09/11/2026

Eight founder-only items, asked one at a time. Live-checked before asking, about 06:07–06:09 Australia/Brisbane.

Dropped as already done (live check 09/11): CARSI “require Build Check” (batch 24 Q4). GitHub main branch protection already requires Build Check plus Secret Scan, Dependency Verification, Unit Tests, Frontend Tests and E2E Tests, enforced for everyone. GP-696 is Done. Also not re-asked: permission to build or merge UNI-3217 or UNI-3269 (both Done; Unite-Group #1374 merged at 43d3934d) — the remaining question was production application only; RestoreAssist cron-fix merge (#2502 merged 06/11 17:57:25 AEST at 27ec677e). UNI-3229 implementation is Done; channel activation stays separate.

## Q1: May the lane apply the Unite-Group gates migration and switch on the production lead-chat bot under a fresh two-hour production grant, but only after a read-only check shows they aren’t already applied?
**Context:** UNI-3217 and UNI-3269 are both Done. Unite-Group #1374 is merged at 43d3934d and contains the additive 12-table gates schema. Merged code is not proof that production has the tables or the bot-control row. The last recorded production write grant had expired, and the public chat was answering 503. Production schema, bot-control row, and chat response were not re-verified at ask time.
**My recommendation:** Yes. Do the read-only preflight first, apply only what’s missing, then confirm the chat answers. The grant should expire on its own.
**Phill's answer:** default — yes

## Q2: May the lane apply only the Zoho provider migration to RestoreAssist production, after proving the repaired crons return 200, with Zoho activation and any customer-data import still blocked?
**Context:** RA-8199 remains In Progress. Prerequisite RestoreAssist #2502 is merged. RA-8202 remains Ready for Pi-Dev and forbids mirroring customer CRM PII onto Unite-Group infrastructure. No live migration-ledger or cron-result proof was obtained at ask time.
**My recommendation:** Yes to that narrow migration only, not turning Zoho on and not importing customer data.
**Phill's answer:** default — yes, with this lock: Phill does not have access to a client’s database or their subscriptions. RestoreAssist is the all-in-one BYOK system. The bridge exists so clients can leave Zoho and other external CRMs behind, then add only the add-ons they need to run their business. Do not import or operate on client CRM data or subscriptions.

## Q3: Will you add the missing Stripe test key and Mailtrap sender settings to the RestoreAssist sandbox through the secure settings flow?
**Context:** RA-7938 remains In Progress and now ties to migration-ledger work in RestoreAssist #2503. Last recorded as missing: `STRIPE_SECRET_KEY`, `MAILTRAP_API_KEY`, and `SENDER_EMAIL`. Presence was not re-checked at ask time.
**My recommendation:** Yes, after a presence-only check. That unblocks sandbox customer-path QA without touching production.
**Phill's answer:** If something is missing, the lane has access and should fix and resolve it without asking Phill to do the settings by hand. No production touch.

## Q4: Shall we turn off automatic PR creation on branch push for the Cursor GitHub App?
**Context:** Batch 24 carried this as blocked (MAC-AUTO-PR-ON-PUSH-RA). The current Cursor app preference was not verified from connected GitHub tools.
**My recommendation:** Yes, if that control is still on. A PR should be a deliberate review step, not something created just because a branch was pushed.
**Phill's answer:** default — yes (accepted)

## Q5: Will you complete the four business-inbox sign-ins on the MacBook and reconnect the mail-overseer Gmail connection?
**Context:** UNI-3197 remains Backlog. Order: `spprtcarsi@gmail.com`, `airestoreassist@gmail.com`, `support@synthex.social`, then `contact@unite-group.in`, then reconnect Gmail. Chrome sessions were not inspected at ask time.
**My recommendation:** Yes — this is one of the remaining attended steps, and it unblocks the mail digest.
**Phill's answer:** Yes — one inbox at a time, and start as soon as this grill is done.

## Q6: Shall we accept the Pi-Dev-Ops draft-conversion permission limit as warning-only, without issuing a new GitHub token?
**Context:** RA-8212 is In Review. Pi-Dev-Ops #980 is merged, but a refusal on the triggering PR can still fail. Newer Pi-Dev-Ops #996 proposes the broader warning behaviour and is not merged. Batch 24 overstated what #980 alone achieved.
**My recommendation:** Yes to the warning-only policy and no new token. Don’t close RA-8212 until the lane reconciles #996 and shows that behaviour.
**Phill's answer:** Yes to the warning-only policy and no new token.

## Q7: Shall we cancel the concierge Opportunity Maps commitments now, unless you have an actual sent-map receipt to record?
**Context:** SYN-1258 and SYN-1313 both remain Backlog, last updated 05/11. SYN-1258’s ten-map deadline was 06/11. Neither live issue supplied completion evidence. A separate tracking file was not checked, so “no maps exist” was not claimed.
**My recommendation:** Yes, cancel them unless a receipt exists. An expired commitment should close cleanly rather than roll forward in silence; both cards can be reopened.
**Phill's answer:** Yes, cancel them.

## Q8: Shall skills-library PR #189 be taken out of draft for final review, then merged through the normal human-controlled release gate?
**Context:** #189 is open, draft, mergeable and clean at head `059e3577`; base main remains `1690fb62`. Checks at that head completed successfully. This is the Seek-latest SOP in four documentation files only — it does not sweep in the 17 unclassified MacBook-only commits. UNI-3309 is In Review. brain-1 main independently confirmed at `0c9d5c78`. UNI-3310 and UNI-3311 remain Backlog and were not part of this question.
**My recommendation:** Yes, through the normal gate, not an immediate merge from this chat.
**Phill's answer:** default — yes

---

Also founder-only but not asked in this batch: UNI-2655 (rotation of previously exposed production credentials — high risk; ask later whether rotation has happened, with value-free rejection evidence only); UNI-2653 (Pi-Dev-Ops visibility); UNI-2654 (Phill/Rana release-permission matrix); UNI-3223/3224/3231 (channel-bot activation); UNI-2992 (card checkout Stripe holds); UNI-3173 (website checkout GO — lane must bring exact PR); GP-637 (partner-demo walkthrough); RA-7437 (paid production customer-path proof); RA-7551 (client-portal recovery/help). Not ready: RestoreAssist Stage 01 trio; secrets-gate fix (need exact diff path); Lusha removal CAPTCHA; UNI-3310/3311 leftovers.

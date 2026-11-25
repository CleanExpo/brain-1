---
type: wiki
updated: 2026-11-25
---

# Ranked income plan: three fastest paths to money without Phill selling (25/11/2026)

**Summary.** Phill asked on 25/11/2026 for systems that sell, negotiate and earn without him selling. The shops are built; the gap is people. On 25/11/2026 the card shop had 0 live sales, 0 enquiries, 2 search-engine visits in 30 days and 0 contacts with marketing consent. The fastest path is the video business card, sold face to face at Trade Night (27/11/2026), through Phill's own posts and a small capped ad test, with an agent answering questions from a fixed rule sheet. Second is CARSI training, once the $795 All-Access checkout works (GP-625). Third is RestoreAssist subscriptions to restoration contractors through LinkedIn lead forms and the DR/NRPG network. Channel facts: [[selling-channels-au-nz-2026-11]]. Law and methods: [[selling-methods-and-law-au-nz-2026-11]]. Offer detail: [[living-business-cards-offer-2026-10-23]], [[business-plan-2026-2029]].

## Starting point (observed 25/11/2026)

- The card shop is complete: /cards, /cards/order and /cards/terms are live with Starter pack $249, Business Pack $449 and staff cards $199, all GST included, ABN 95 691 477 844 in the footer. Grounded 2026-11-25: https://unite-group.in/cards/order and https://unite-group.in/cards/terms (fetched 2026-11-25).
- All three Stripe checkouts open in live mode; the $199 checkout still describes "Extra business ... up to 5" instead of a staff card (UNI-3569). Grounded 2026-11-25: buy.stripe.com links on /cards/order opened in a browser, no payment made.
- 0 live card orders (2 test-mode orders), 0 card enquiries, 0 of 1,923 CRM contacts with marketing consent, 0 tagged visits and 2 search-engine sessions in 30 days. Grounded 2026-11-25: Unite-Group production database, tables card_orders, card_enquiries, crm_contacts, site_events (counts only, queried 2026-11-25).
- Card follow-up emails are built but switched off (`CARD_FOLLOWUP_EMAILS_ENABLED`, Mailtrap key). Grounded 2026-11-25: apps/web/src/app/api/cron/card-follow-up/route.ts at Unite-Group origin/main ba334627e.
- The site tracker keeps utm tags but silently drops any tag with 6 or more digits in a row (UNI-3570), so campaign tags must not contain dates. Proven 25/11/2026 with two tagged test visits.

## The three paths, ranked

| Rank | Path | Why this rank | Money | What sells it without Phill | Blockers |
|---|---|---|---|---|---|
| 1 | Video business card | Built, priced, checkout live; a face-to-face event is two days away; one-off price needs no negotiation | $249, $449, $199 per staff card, one-off | QR table card at Trade Night, Phill's own posts, capped Google Search and Meta ads to /cards/order, agent replies from a fixed rule sheet | Stripe $199 wording (UNI-3569); follow-up emails off; ad accounts and spend need Phill |
| 2 | CARSI training (courses from $20, All-Access $795 a year) | Existing learners and a live catalogue; inbound search demand for training | Course sales and annual pass | Email to CARSI learners who opted in on CARSI, course pages in search, Google Business Profile if CARSI qualifies (UNI-3556) | All-Access checkout not available (GP-625); CARSI consent counts UNVERIFIED; IICRC wording rules (GP-548) |
| 3 | RestoreAssist ($99 a month, 15-day trial) | Recurring revenue from restoration contractors; slower to close | Monthly subscription | LinkedIn Lead Gen Forms and posts to contractors, DR/NRPG network members, Trade Night demo (RA-8220) | Paid subscriber count UNVERIFIED; LinkedIn posting API needs Community Management approval |

Prices for paths 2 and 3 are from [[business-plan-2026-2029]] lines 112 and 114 (2 Nov 2026), not re-read from the live sites today: UNVERIFIED as current.

Not ranked: Synthex (internal marketing agency, not for sale), CCW work (on hold), NRPG paid membership (needs real lead volume and a signed contractor agreement first, per [[business-plan-2026-2029]]).

## Path 1: what was built on 25/11/2026

Folder: `~/Command Desk/income/cards-launch-2026-11/` (not a repository; nothing published).

- `trade-night-table-card.pdf`: A5 table card with the live prices, the private-preview promise, the seller line and a QR code to `/cards/order?utm_source=tradenight&utm_medium=qr&utm_campaign=cards-launch-nov`. QR code decoded by two independent readers (OpenCV, zxing-cpp) at print-realistic sizes.
- `posts-and-ads.md`: LinkedIn and Facebook posts, a Google Search ad (headline and description lengths checked by `check_ad_lengths.py`, which fails on a planted over-length line) and a Meta website-traffic ad, all quoting only the live pages.
- `reply-playbook.md`: what an agent may say (answers taken from the order terms), what it must never say, and when it hands to Phill.
- `tracking.md`: five tracked links (all HTTP 200 on 25/11/2026), the starting numbers and read-only queries for results.

## Waiting on Phill (one batch)

1. Print the table card and take it to Trade Night on 27/11/2026.
2. Yes or no to posting the two drafts from his own profiles.
3. Yes or no to a 2-week ad test at $20 a week in total, Australia only (and creating any ad account that does not exist).
4. Switch on the card follow-up emails in production.
5. Fix the $199 product description in Stripe (UNI-3569).
6. Ask the accountant why all three checkouts show "Tax A$0.00" on GST-included prices.

## Method rules this plan follows

- Only advertise what is live: no NFC, wallet pass, "saves to contacts" or result claims. The card page claims one-tap save to contacts; it was not tested here, so the kit leaves it out.
- No bulk email to the CRM list: express consent is the only basis an automation may rely on ([[selling-methods-and-law-au-nz-2026-11]] section 1A).
- One GST-inclusive price, no invented scarcity, no "was" prices, no discounts unless Phill approves one in writing.
- Measure by paid orders only; stop the ad test after two weeks with no paid order.

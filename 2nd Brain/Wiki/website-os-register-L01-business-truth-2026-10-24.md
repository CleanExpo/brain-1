---
type: wiki
updated: 2026-10-24
---

# Website OS Piece Register, layer 01: Business truth (2026-10-24)

Part of [[website-os-piece-register-2026-10-24]] under the [[website-operating-system-charter-2026-10-24]] (the website module of [[nexus-os]]). Written by the register workflow on 2026-10-24 from the research pages and a read-only probe of the Unite-Group home (repo HEAD seen: 2bfd888ef). Each piece carries the charter's seven fields. A blank field on a known or partial piece is a DEFECT line. An unknown piece on a customer path blocks any claim that the site is ready.

Counts: 43 pieces; known 7, partial 24, unknown 12; unknown on a customer path 10.

## Pieces

### L01-tax-invoice-content-rule: What a receipt must show to be a tax invoice (seller name, ABN, GST amount) (HIGH, unknown, customer path)

- Lives at: Stripe receipt settings in each merchant account (Phill-held); apps/web/src/lib/legal/company.ts for the ABN the site prints
- Purpose: A GST-registered seller's receipt for a business buyer is the document the buyer's accountant uses; the site says 'GST included' while printing 'ABN pending'.
- State: Unknown on 24/10/2026. No rule for receipt content exists in the register; the live page prints 'ABN pending' beside 'GST included'. where_looked: register L01 (no entry names a tax invoice), L04-stripe-checkout-and-receipt-copy (all leads), L06-payment-receipt-and-founder-notice (unknown); not looked: Stripe receipt templates, the bookkeeper's rule.
- Evidence:
  - Grounded 2026-10-24: live /cards/order prints 'ABN pending' and 'GST included. No subscription. Pay securely' on the same page — curl -s https://unite-group.in/cards/order | /usr/bin/grep -o -E 'GST[^<]{0,40}|ABN[^<]{0,40}' (live, 24/10/2026)
  - Grounded 2026-10-24: register L04-stripe-checkout-and-receipt-copy has 0 Grounded lines and 3 leads, and its check is NONE — /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/website-os/register/L04-content.json entry L04-stripe-checkout-and-receipt-copy (written 2026-10-24)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: Receipt lacks the ABN or GST amount; Receipt names CARSI Pty Ltd while the footer names Unite-Group Nexus Pty Ltd with no note; Buyer cannot claim the GST credit
- Customer sees on failure: A receipt their accountant sends back, and a request for a proper invoice that nobody is set up to issue.
- Fix or owner: Phill: with the bookkeeper, set the receipt rule per merchant account and turn on the receipt fields in Stripe (money, accounts). Agent: a one-line note on the order page naming the merchant on the receipt (already proposed in L01-card-checkout-merchant-carsi).
- Depends on: L01-card-checkout-merchant-carsi, L01-gst-status-card-merchant, L01-company-abn-display; depended by: L06-payment-receipt-and-founder-notice, L04-stripe-checkout-and-receipt-copy
- Note: added by the completeness critic

### L01-update-rate-card: Website update rate card (small, medium, large, ex and inc GST) (HIGH, unknown, customer path)

- Lives at: Nowhere yet; proposed home: apps/web/src/app/grow/packages.ts beside the three packages, and FOUNDER-QUEUE.md Resolved
- Purpose: Lets a quote for an update leave without a one-off price decision each time (charter purchase 2).
- State: Unknown on 24/10/2026. No price for any update exists in code, on the live page or in the wiki pages the register opened. where_looked: register L01 (L01-offer-website-update is unknown and names no price), L06-website-update-offer, J2 steps 1 and 10; live /grow HTML.
- Evidence:
  - Grounded 2026-10-24: J2 gap at step 10 says 'A recorded price decision before any quote leaves' and proposes L01-update-rate-card; no register entry carries that id — /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/website-os/journeys/J2-customer-buys-website-update.json gaps[step 10] and python3 -I cross-check of the 474 entry ids in /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/website-os/register/L01 to L11 (written 2026-10-24)
  - Grounded 2026-10-24: live /grow prints $397, $495, $497, $2,495, $995 and $3,995 and no update price — curl -s https://unite-group.in/grow | /usr/bin/grep -o -E '\$[0-9,]+' | sort | uniq -c (live, 24/10/2026)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: A quote is sent at a price Phill did not approve; Two customers quoted different prices for the same work; GST wording differs from /grow
- Customer sees on failure: A quote with a price that later changes, or no quote at all.
- Fix or owner: Phill: set the three prices and the GST wording once (money). Agent: write them into packages.ts and the quote template.
- Depends on: L01-offer-website-update, L01-price-display-gst-rule, L01-gst-registration-unite-group-nexus; depended by: L08-update-sow-template, L06-website-update-offer, L02-subpillar-managed-updates
- Note: added by the completeness critic

### L01-website-deposit-merchant-entity: Legal entity and Stripe account that receives website deposits and monthly fees (HIGH, unknown, customer path)

- Lives at: Unknown: the three /grow link variables are unset; the card links charge under CARSI Pty Ltd (settled by Phill); no account is named for website money
- Purpose: A website buyer's receipt must name the seller on the SOW (Unite-Group Nexus Pty Ltd, GST registered) so the invoice is a valid tax invoice and the money lands where the bookkeeper expects.
- State: Unknown on 24/10/2026. The card merchant is settled (CARSI Pty Ltd). The website merchant is not decided anywhere the register opened. where_looked: register L01-legal-entity-site-seller, L01-card-checkout-merchant-carsi, L07-stripe-grow-payment-links (F7 open since 16/08/2026), L08-deposit-payment-link, J1 step 12; not looked: any Stripe dashboard (Phill).
- Evidence:
  - Grounded 2026-10-24: J1 step 12 gap says 'A named Stripe account for website deposits whose receipts match the SOW's legal name; F7 Stripe connection open since 16/08/2026' and proposes no register id — /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/website-os/journeys/J1-customer-buys-new-website.json gaps[step 12] (written 2026-10-24)
  - Grounded 2026-10-24: register L07-stripe-grow-payment-links reads 'live /grow HTML holds 0 buy.stripe.com matches' and F7 'Blocks paying customers directly' — /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/website-os/register/L07-back-end-connections.json entry L07-stripe-grow-payment-links (written 2026-10-24)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: Deposit receipt names a different entity from the SOW; GST on the receipt does not match the entity's GST status; Money lands in an account the bookkeeper does not reconcile
- Customer sees on failure: A receipt that does not match the contract they signed, and a tax invoice their accountant rejects.
- Fix or owner: Phill: name the Stripe account for website deposits and monthly fees and resolve F7 (money, accounts).
- Depends on: L01-legal-entity-site-seller, L01-gst-registration-unite-group-nexus, L07-stripe-grow-payment-links; depended by: L08-deposit-payment-link, L08-renewals, L01-grow-website-found
- Note: added by the completeness critic

### L01-card-made-for-you-449: Living card, Made for you tier (A$449 one-off, GST included) (P0, partial, customer path)

- Lives at: order-view.tsx CARD_TIERS id custom; Vercel prod env STRIPE_PAYMENT_LINK_CARD_CUSTOM; https://buy.stripe.com/00wdR99mkeAY2vd2vR1wY05
- Purpose: Upper card tier: a film made for the buyer's business, with a private proof approved before it goes live.
- State: Live 24/10/2026: $449 tier and Stripe link shown. No Made-for-you film has been finished: the working folder holds one animatic and an empty renders folder (checked twice on 24/10/2026). No private-proof step was seen in the order page code; the repo was not searched for one.
- Evidence:
  - Grounded 2026-10-24: CARD_TIERS custom has priceAud 449, paymentLinkEnv STRIPE_PAYMENT_LINK_CARD_CUSTOM and line 'We make a film for your business. You approve a private proof before it goes live.' — order-view.tsx lines 18-24 (HEAD 2bfd888ef, 23/10/2026)
  - Grounded 2026-10-24: live page shows $449 and href https://buy.stripe.com/00wdR99mkeAY2vd2vR1wY05 — curl https://unite-group.in/cards/order (date not shown)
  - Grounded 2026-10-24: the only video is the-seam/animatic-the-seam-540x960.webm and renders/ is empty — find and ls in /Users/phillmcgurk/session-handoffs/unite-cards/signature-449-phill (folder changed 24/10/2026 00:04)
- Check: Unit test: cards.test.tsx (custom tier price and link). Live probe: count 00wdR99mkeAY2vd2vR1wY05 on /cards/order (pass >= 1). NONE for the film itself. (watched failing: no, so not yet a control)
- Failure modes: A buyer pays A$449 before any film has been made to the reference-board bar; No private-proof step seen in the order page code (repo not searched), so the promise may have no mechanism; No sample exists, so the buyer cannot judge quality before paying
- Customer sees on failure: Pays A$449 and waits with no proof link, no timeline and no sample to compare against.
- Fix or owner: Phill: whether this tier stays on sale before one film is finished. Agent fix: finish one film to the reference-board bar and build or locate the private-proof step.
- Depends on: L01-card-order-terms, L01-claim-film-quality-bar, L01-card-price-parity, L01-gst-status-card-merchant, L03 film pipeline, L08 delivery runbook; depended by: L06 card order funnel, landing page offer section, L01-card-sales-record

### L01-card-order-terms: Card order terms (turnaround, revisions, refunds, hosting length, film licence) (P0, unknown, customer path)

- Lives at: Nowhere today. /cards/order says only 'One-off price, GST included. No subscription. Pay securely with Stripe.'
- Purpose: Tells a card buyer what happens after paying, how long the card stays online and what they own.
- State: 24/10/2026: none written. 'No subscription' with no hosting length; no delivery time, revision count, refund rule or licence on the order page or in the Terms.
- Evidence:
  - Grounded 2026-10-24: the only terms line is 'One-off price, GST included. No subscription. Pay securely with Stripe.' — order-view.tsx line 53 (HEAD 2bfd888ef, 23/10/2026)
  - Grounded 2026-10-24: 'refund' count 0 on live /cards/order and on the Terms page — curl and /usr/bin/grep -oi (Terms 20/06/2026)
  - Grounded 2026-10-24: wiki lists delivery time, revisions, refund rule, film ownership and hosting length as open founder answers — Wiki/unite-group-nexus-ground-truth-2026-10-23.md section 9 question 2 (24/10/2026)
- Check: Live probe (watched failing 24/10/2026): count 'refund' on /cards/order and /terms-of-service, pass >= 1. (watched failing: yes)
- Failure modes: Buyer disputes a charge with no written rule; A 'no refunds' line is added that overrides consumer guarantees; Hosting ends with no stated term
- Customer sees on failure: No answer to how long it takes, what if they do not like it, and how long the card stays online.
- Fix or owner: Phill: the five rules in plain words, then a legal read. Agent fix: an order-terms page linked from both buttons and the footer.
- Depends on: none recorded; depended by: L01-card-ready-made-249, L01-card-made-for-you-449, L01-legal-pages, L06 thank-you page

### L01-card-ready-made-249: Living card, Ready-made tier (A$249 one-off, GST included) (P0, known, customer path)

- Lives at: apps/web/src/app/cards/order/order-view.tsx CARD_TIERS id ready; Vercel prod env STRIPE_PAYMENT_LINK_CARD_READY; https://buy.stripe.com/3cIfZhbus8cA8TB3zV1wY04
- Purpose: The cheapest paid offer and the first-money product: the buyer picks a stock film that ends on their logo and pays online.
- State: Live 24/10/2026 00:46 AEST: /cards/order shows Ready-made $249 with its Stripe link. The tier renders only while the env link is a valid buy.stripe.com URL, so it is set in production. No completed order is recorded.
- Evidence:
  - Grounded 2026-10-24: CARD_TIERS ready has priceAud 249, paymentLinkEnv STRIPE_PAYMENT_LINK_CARD_READY and line 'Pick one of the ten card films below. It ends on your logo and details.' — order-view.tsx lines 10-17 (HEAD 2bfd888ef, 23/10/2026)
  - Grounded 2026-10-24: live page has $249, data-state orders-online and href https://buy.stripe.com/3cIfZhbus8cA8TB3zV1wY04 on the ready tier — curl https://unite-group.in/cards/order (date not shown)
  - Grounded 2026-10-24: Phill's final decision, superseding $490: 'Please use $249 and $449 as the 2 tiers pricing.' — memory/money-plan-v2-2026-10-23.md line 28 (23/10/2026)
  - Grounded 2026-10-24: the link answers HTTP 200 with page title 'Stripe Checkout'; the amount is drawn by script and was not read — curl https://buy.stripe.com/3cIfZhbus8cA8TB3zV1wY04 (date not shown)
- Check: Live probe: curl -s https://unite-group.in/cards/order and count 3cIfZhbus8cA8TB3zV1wY04 (pass >= 1). Unit test: apps/web/src/app/cards/__tests__/cards.test.tsx (tier price and link). (watched failing: no, so not yet a control)
- Failure modes: Env link unset or not https buy.stripe.com: the tier disappears and the page shows NOT ONLINE YET; Price changed in code but not in the Stripe link, or the reverse; Line says 'ten card films' while the picker shows 11 openers, and the chosen opener is not carried into Stripe
- Customer sees on failure: No Ready-made option, a checkout total that differs from the page, or a paid order with no record of which film they chose.
- Fix or owner: Phill: the link and its price live in the CARSI Stripe account and the Vercel prod env. Agent fix: carry the chosen opener into the order and fix the ten-or-11 wording (PR, Phill merges).
- Depends on: L01-card-price-parity, L01-card-checkout-merchant-carsi, L01-card-order-terms, L01-claim-card-ends-on-your-logo, L01-gst-status-card-merchant; depended by: L06 card order funnel, landing page offer section, L01-card-sales-record, L01-jsonld-price-facts

### L01-card-sales-record: Record of a completed sale (first money proof) (P0, unknown, customer path)

- Lives at: CARSI Stripe account (charges); apps/web /api/webhooks/stripe into the stripe_events table; FOUNDER-QUEUE F7
- Purpose: Proves money arrived for a named order, so revenue and 'done' rest on evidence.
- State: 24/10/2026: no completed card order is recorded (wiki). The apps/web Stripe webhook only stores raw events with no order handling; whether it is registered on the CARSI account is unknown; F7 'Stripe connection' is open.
- Evidence:
  - Grounded 2026-10-24: webhook header 'persists the event to the stripe_events ledger' and 'NO domain dispatch yet' — apps/web/src/app/api/webhooks/stripe/route.ts lines 1-7 (HEAD 2bfd888ef, 23/10/2026)
  - Grounded 2026-10-24: F7 'Stripe connection', 'Blocks paying customers directly', open — FOUNDER-QUEUE.md line 53 (row 16/08/2026)
  - Grounded 2026-10-24: 'no order has been placed, so completion is still unproven' — Wiki/customer-capability-inventory-2026-10-23.md line 15 (24/10/2026)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: A sale happens and nobody sees it; A paid order arrives with no film choice or delivery details attached
- Customer sees on failure: Pays and hears nothing.
- Fix or owner: Phill: one real test purchase and a check of the receipt (money). Agent fix: a payment-to-order handler once the account is wired.
- Depends on: L01-card-checkout-merchant-carsi, L07 Stripe connection (F7); depended by: L01-revenue-panel-attribution, L06 thank-you and follow-up, L11 growth loop

### L01-claim-card-ends-on-your-logo: Claim: the film 'ends on your logo and details' (P0, partial, customer path)

- Lives at: /cards H1 and step 1 (cards/page.tsx); Ready-made line (order-view.tsx)
- Purpose: The core card promise: the buyer's own logo closes the film.
- State: 24/10/2026: every example ends on the Unite Group logo, as the page says; no film ending on a customer logo has been made or shown.
- Evidence:
  - Grounded 2026-10-24: 'A business card that opens like a film and ends on your logo.' and 'Every example ends on the Unite Group logo. Yours ends on your own.' — apps/web/src/app/cards/page.tsx lines 43, 70 (HEAD 2bfd888ef, 23/10/2026)
  - Grounded 2026-10-24: all 11 clips end on the cracked-U logo made current on 22/10/2026 — apps/web/src/app/cards/editions.ts lines 1-8 (HEAD 2bfd888ef, 23/10/2026)
- Check: NONE (needs one film rendered with a non-Unite logo) (watched failing: no, so not yet a control)
- Failure modes: No tested process puts a customer logo on a stock film; Customer logo looks pasted on, below the reference bar
- Customer sees on failure: A film that does not end cleanly on their logo.
- Fix or owner: Agent fix: render one sample ending on a non-Unite logo used with consent, labelled sample.
- Depends on: L01-claim-film-quality-bar, L03 film pipeline; depended by: L01-card-ready-made-249, L04 content

### L01-claim-card-features: Claim: one link or QR, saves to contacts in one tap, links to your businesses (P0, unknown, customer path)

- Lives at: /cards hero paragraph (cards/page.tsx lines 46-47); the card itself is built in the internal card kit on the Mini
- Purpose: Describes what the buyer's card does after the film plays.
- State: 24/10/2026: claimed on the live page; I did not open the card kit, and the wiki records save-to-contacts, link list and QR as untested.
- Evidence:
  - Grounded 2026-10-24: 'One link or QR code. It plays a short opener, then shows your details, saves to contacts in one tap, and links to your businesses.' — cards/page.tsx lines 46-47 (HEAD 2bfd888ef, 23/10/2026)
  - Grounded 2026-10-24: wiki says the card sits in the card kit and save-to-contacts, link list and QR were not tested — Wiki/living-business-cards-offer-2026-10-23.md lines 53, 326 (24/10/2026)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: Save-to-contacts fails on one phone platform; QR or link breaks; Where the card is hosted, and for how long, is unknown
- Customer sees on failure: A card that plays but will not save the contact.
- Fix or owner: Agent fix: test one real card on an iPhone and an Android phone and record the result.
- Depends on: L07 card kit hosting; depended by: L01-card-ready-made-249, L01-card-made-for-you-449

### L01-company-abn-display: ABN shown on public pages (COMPANY_ABN setting) (P0, partial, customer path)

- Lives at: lib/legal/company.ts companyAbnLabel(); Vercel prod env COMPANY_ABN for apps/web (read at build time)
- Purpose: Prints the company ABN in every footer and on the Privacy page: a trust and invoicing fact.
- State: 24/10/2026: every footer and the Privacy page say 'ABN pending', so COMPANY_ABN is unset or invalid in production. The public register holds ABN 95 691 477 844 for the company, and it passes the same checksum.
- Evidence:
  - Grounded 2026-10-24: 'ABN pending' prints when COMPANY_ABN is unset, blank or fails the checksum; static pages read it at build time — company.ts lines 4-7, 29-33 (HEAD 2bfd888ef, 23/10/2026)
  - Grounded 2026-10-24: 'ABN pending' is on all five pages: /cards, /cards/order, /grow, Terms, Privacy (raw HTML matches 2, 2, 2, 2, 4) — curl of the five live pages (date not shown)
  - Grounded 2026-10-24: ABN 95 691 477 844 belongs to UNITE-GROUP NEXUS PTY LTD, Active; its weighted sum mod 89 = 0 — https://abr.business.gov.au/ABN/View?abn=95691477844 and a python check (date not shown)
- Check: Live probe (watched failing 24/10/2026): curl the five public pages and count 'ABN pending', pass = 0. Unit test: apps/web/src/lib/legal/__tests__/company.test.ts. (watched failing: yes)
- Failure modes: Setting unset or mistyped: footer says ABN pending beside GST-included prices; Setting changed without a redeploy: static pages keep the old text
- Customer sees on failure: 'ABN pending' next to a price that says GST included.
- Fix or owner: Phill: confirm 95 691 477 844 is the company's ABN, set COMPANY_ABN in Vercel production for apps/web, then redeploy (production setting).
- Depends on: L01-legal-entity-site-seller; depended by: L01-legal-pages, trust line on every offer page
- CONTESTED by the refuters on 2026-10-24: Grounded 2026-10-24: ABN Lookup shows Entity name "UNITE-GROUP NEXUS PTY LTD", ABN status "Active from 01 Oct 2025", Entity type "Australian Private Company", Goods & Services Tax (GST) "Registered from 01 Oct 2025", Main business location "QLD 4305", ACN 691 477 844, "ABN last updated: 03 Oct 2025". The identity, ABN, active status and GST date in the claim are confirmed. — https://abr.business.gov.au/ABN/View?abn=95691477844 (Record extracted: 24 Oct 2026)
Grounded 2026-10-24: the exact check command curl -s https://unite-group.in/cards/order | /usr/bin/grep -c 'ABN pending' printed 1, not the recorded 2. The page returned HTTP 200 at 27595 bytes on a single line (wc -l printed 0), so grep -c counts one line. grep -o 'ABN pending' | wc -l printed 2: the visible footer "Unite-Group Nexus Pty Ltd · ABN pending" plus the same text in the page's embedded data. — curl https://unite-group.in

### L01-free-ai-visibility-audit: Free AI-visibility audit offer (P0, partial, customer path)

- Lives at: apps/web/src/app/grow/page.tsx (STEPS and #audit section); grow/lead-form.tsx; POST /api/leads with business_key unite-smb
- Purpose: The only call to action on /grow: a free check that leads into a paid package.
- State: Live 24/10/2026: the thank-you text promises the audit by email. No code found that produces it (wiki 23/10/2026), and no owner or delivery time is written down.
- Evidence:
  - Grounded 2026-10-24: success text 'We will email you your free AI-visibility audit and the next steps.' — apps/web/src/app/grow/lead-form.tsx line 58 (HEAD 2bfd888ef, 23/10/2026)
  - Grounded 2026-10-24: step 1 'We measure your site speed, Google profile and whether AI assistants mention you. You get the numbers.' — grow/page.tsx line 19 (HEAD 2bfd888ef, 23/10/2026)
  - Grounded 2026-10-24: wiki found no audit generator in the app code — Wiki/unite-group-nexus-ground-truth-2026-10-23.md section 2.2 table (24/10/2026)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: Lead captured and no audit sent; No named owner or delivery time; The DataForSEO audit skills could not run on the MacBook on 23/10/2026 (capability inventory line 310)
- Customer sees on failure: Submits the form and never receives the promised audit.
- Fix or owner: Phill: who runs the audit and how fast. Agent fix: define the audit from tools that need no paid credential and produce one for unite-group.in.
- Depends on: L06 lead capture /api/leads, L08 intake and alerts; depended by: L01-grow-local-growth, L01-grow-website-found, L01-grow-lead-machine

### L01-grow-website-found: Website + Found package (A$497 a month plus A$2,495 setup, ex GST) (P0, partial, customer path)

- Lives at: packages.ts id website-found; Vercel prod env STRIPE_PAYMENT_LINK_WEBSITE_FOUND (not set); https://unite-group.in/grow
- Purpose: Today's only website product: Local Growth plus a 5-page site with chat and lead capture, hosting and care, structured data and llms.txt, before and after scores.
- State: Live 24/10/2026: price shown, no pay button. No client site exists; the site factory has one live stage (generate) with embed, capture, follow-up and deploy pending (wiki). Page scope, care and revisions are undefined.
- Evidence:
  - Grounded 2026-10-24: setupAud 2495, monthlyAud 497, includes '5-page website with chat and lead capture, hosting and care', paymentLinkEnv STRIPE_PAYMENT_LINK_WEBSITE_FOUND — packages.ts lines 30-43 (HEAD 2bfd888ef, 23/10/2026)
  - Grounded 2026-10-24: live /grow shows $497 and $2,495 and no buy.stripe.com link — curl https://unite-group.in/grow (date not shown)
  - Grounded 2026-10-24: wiki reads the AI-Websites pipeline as generate live and stages 3 to 6 pending — Wiki/customer-capability-inventory-2026-10-23.md section 3.15 (24/10/2026)
- Check: Unit test: grow.test.tsx (website-found row $497 and $2,495). NONE for building or hosting a site. (watched failing: no, so not yet a control)
- Failure modes: Sold before the factory can build, host and care for a site; Scope of '5-page website' and 'care' undefined; Before and after scores promised with no scoring tool
- Customer sees on failure: Pays A$2,495 setup and gets no site, or a site with no chat, capture or scores.
- Fix or owner: Phill: price, scope and when to sell. Agent fix: write the deliverable spec and prove the pipeline on unite-group.in first.
- Depends on: L01-grow-local-growth, L01-grow-contract-terms, L05 front-end, L07 back-end connections; depended by: L01-grow-lead-machine, Website OS purchase 1 runbook
- CONTESTED by the refuters on 2026-10-24: Grounded 2026-10-24: live /grow returned HTTP 200 (40582 bytes); the re-run count shows $397, $495, $497, $2,495, $995 and $3,995 twice each, "days, not months" twice and buy.stripe.com zero times; the visible text reads "Prices in AUD, excluding GST.", "Local Growth ... $397 /month plus $495 setup", "Website + Found ... $497 /month plus $2,495 setup", "Lead Machine ... $995 /month plus $3,995 setup" and "Your package goes live in days, not months." — curl -s https://unite-group.in/grow | /usr/bin/grep -o -E '\$[0-9,]+|buy\.stripe\.com|days, not months' | sort | uniq -c (fetched 24/10/2026)
Grounded 2026-10-24: the live page has 0 occurrences each of "Start Local Growth", "Start Website" and "Start Lead Machine" (the pay-button labels); every call to action links to #audit or #packages, and the only form is the free-audit lead form — saved copy of https://unite-group.in/grow, phrase coun

### L01-gst-status-card-merchant: GST status of the business that receives card payments (P0, unknown, customer path)

- Lives at: The CARSI Stripe account's business details (Phill-held); Australian Business Register
- Purpose: Both card prices say GST included, so the receiving business must be GST-registered for that wording and its receipts to be right.
- State: Not established, 24/10/2026. The active-ABN search shows no company named CARSI Pty Ltd; the registered business name Carsi sits on an individual sole-trader ABN that is not registered for GST. Inactive ABNs were not searched.
- Evidence:
  - Grounded 2026-10-24: business name 'Carsi' (from 15 Jun 2022) on ABN 62 580 077 456, 'Individual/Sole Trader', 'Not currently registered for GST', QLD 4305 — https://abr.business.gov.au/ABN/View?abn=62580077456 (record extracted 24/10/2026)
  - Grounded 2026-10-24: active-ABN name searches for 'CARSI' and 'CARSI PTY LTD' list the Carsi business name first and no CARSI Pty Ltd entity in 40 rows; a 'Unite Group Nexus' search lists the company first — https://abr.business.gov.au/Search/ResultsActive (date not shown)
  - Grounded 2026-10-24: wiki keeps the GST question open on its own after the entity was settled — Wiki/living-business-cards-offer-2026-10-23.md line 339 (24/10/2026)
- Check: NONE automated. Manual: Phill reads the ABN on the CARSI Stripe account's business details and checks it on ABN Lookup (pass = GST registered). (watched failing: no, so not yet a control)
- Failure modes: Card receipts carry no ABN, or an ABN not registered for GST, while the page says GST included
- Customer sees on failure: A receipt that cannot serve as a tax invoice for a GST-included price.
- Fix or owner: Phill: with the bookkeeper, confirm which ABN the CARSI Stripe account trades under and its GST status. The CARSI entity choice itself stays settled.
- Depends on: L01-card-checkout-merchant-carsi; depended by: L01-price-display-gst-rule, L01-card-ready-made-249, L01-card-made-for-you-449
- CONTESTED by the refuters on 2026-10-24: Grounded 2026-10-24: ABN 62 580 077 456 reads "Entity name: MCGURK, PHILIP ANDREW", "Entity type: Individual/Sole Trader", "Goods & Services Tax (GST): Not currently registered for GST", business name "Carsi" from 15 Jun 2022. This matches the control word for word — https://abr.business.gov.au/ABN/View?abn=62580077456 (Record extracted 24 Oct 2026, ABN last updated 04 Mar 2024)
Grounded 2026-10-24: the GST history for that ABN reads "Cancelled 30 Jun 2004 (current)" and "Registered 05 Aug 2003 29 Jun 2004" — https://abr.business.gov.au/AbnHistory/View?abn=62580077456 (Record extracted 24 Oct 2026)
Grounded 2026-10-24: an ABR name search for "CARSI PTY LTD" across all ABNs says "found more than 200 matches". Page 1 (40 rows sorted by relevance; I did not open later pages) has no entity named CARSI PTY LTD. Its top two rows are "42 633 062 307 Active CARSI Business Name (Historic) 4076 QL

### L01-legal-pages: Terms of Service and Privacy Policy pages (P0, known, customer path)

- Lives at: apps/web/src/app/terms-of-service/page.tsx and privacy-policy/page.tsx; linked from every offer footer
- Purpose: The terms that bind a sale and the notice for enquiry and audit data.
- State: 24/10/2026: Terms (last updated 20 June 2026) describe a private single-operator platform with no order, payment, GST or refund terms. Privacy (19 October 2026) covers enquiries, free audits and marketing consent, but also says private platform and ABN pending.
- Evidence:
  - Grounded 2026-10-24: Terms 'Last updated: 20 June 2026', 'private, single-operator business management platform', Queensland law, 0 matches for refund, GST, payment and Stripe — curl https://unite-group.in/terms-of-service (20/06/2026)
  - Grounded 2026-10-24: Privacy 'Last updated: 19 October 2026', section 'Enquiries and Free Audits', marketing emails 'only if you tick the marketing box', 'ABN pending' — curl https://unite-group.in/privacy-policy (19/10/2026)
- Check: Live probe (watched failing 24/10/2026): count 'refund' on /terms-of-service, pass >= 1. Unit test: apps/web/src/lib/legal/__tests__/company.test.ts (COMPANY_ABN set and unset cases). (watched failing: yes)
- Failure modes: A paying buyer is bound by terms written for a private internal tool; Terms never mention the card or /grow products, Stripe or refunds
- Customer sees on failure: Terms that do not describe what they bought.
- Fix or owner: Phill: legal read of the new terms. Agent fix: draft public sale terms and update both pages (PR, Phill merges).
- Depends on: L01-card-order-terms, L01-grow-contract-terms, L01-company-abn-display; depended by: every offer footer, L06 checkout step, L01-contact-channel

### L01-offer-new-website-standalone: New website offer on its own (charter purchase 1) (P0, unknown, customer path)

- Lives at: Nowhere today. A site is sold only inside Website + Found in packages.ts.
- Purpose: A done-for-you site for a small service business with its own price, scope, turnaround and terms.
- State: Not defined, 24/10/2026: no standalone price, scope, page or Stripe link. The wiki notes the first website step costs about 5.5 times the $449 card in setup alone.
- Evidence:
  - Grounded 2026-10-24: purchase 1 is 'A new website (done-for-you site for a small service business).' — Wiki/website-operating-system-charter-2026-10-24.md line 22 (24/10/2026)
  - Grounded 2026-10-24: 'no website-only offer exists' — Wiki/living-business-cards-offer-2026-10-23.md line 171 (24/10/2026)
  - Grounded 2026-10-24: GROW_PACKAGES holds only local-growth, website-found and lead-machine — packages.ts lines 15-59 (HEAD 2bfd888ef, 23/10/2026)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: A buyer who wants only a site has nothing to buy; Scope and price are set after the sale
- Customer sees on failure: No way to buy just a website; must take a monthly bundle or enquire.
- Fix or owner: Phill: price, scope, terms and whether to offer it. Agent fix: draft the offer spec from dated competitor anchors for his decision.
- Depends on: L01-first-buyer-profile, L01-competitor-price-anchors; depended by: Website OS purchase 1 runbook, L06 funnel

### L01-offer-website-update: Website update offer for an existing site (charter purchase 2) (P0, unknown, customer path)

- Lives at: Nowhere today.
- Purpose: Sells a new page, new offer, fix or redesign on an existing site at a fixed scope and price.
- State: Not defined, 24/10/2026: no product, price, scope or terms in the repo or the wiki.
- Evidence:
  - Grounded 2026-10-24: purchase 2 is 'An update to an existing website (new page, new offer, fix, redesign).' — Wiki/website-operating-system-charter-2026-10-24.md line 23 (24/10/2026)
  - Grounded 2026-10-24: a wiki search for website-update offers found only the charter line — /usr/bin/grep -rniE over Wiki/ (24/10/2026)
  - Grounded 2026-10-24: no update product in GROW_PACKAGES or CARD_TIERS — packages.ts and order-view.tsx (HEAD 2bfd888ef, 23/10/2026)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: Sold ad hoc with no scope, price or turnaround; Quote changes after the work starts
- Customer sees on failure: No way to buy an update, or a price that moves once work begins.
- Fix or owner: Phill: price and scope. Agent fix: draft fixed-scope update tiers for his decision.
- Depends on: L01-competitor-price-anchors, L01-first-buyer-profile; depended by: Website OS purchase 2 runbook

### L01-card-checkout-merchant-carsi: Card checkout merchant: CARSI Pty Ltd (settled by Phill) (P1, partial, customer path)

- Lives at: The CARSI Stripe account behind both card Payment Links
- Purpose: Records which business takes card payments, so receipts, bank statements and books line up.
- State: Settled by Phill on 24/10/2026: both card links charge under CARSI Pty Ltd, the Stripe account linked to his bank account, already set up with its message. Not a blocker and not a build item.
- Evidence:
  - Grounded 2026-10-24: wiki records Phill's answer 'already authorised', the CARSI Stripe account is the one linked to his bank account, 'Settled, not a blocker and not a build item.' — Wiki/living-business-cards-offer-2026-10-23.md line 339 (24/10/2026)
  - Grounded 2026-10-24: wiki records both live-mode checkouts naming merchant CARSI Pty Ltd, the Ready-made one headed 'Pay CARSI Pty Ltd' — Wiki/living-business-cards-offer-2026-10-23.md lines 333, 339, 344 (24/10/2026)
  - Grounded 2026-10-24: both card links answer HTTP 200 — curl of the two buy.stripe.com links named in L01-card-ready-made-249 and L01-card-made-for-you-449 (date not shown)
- Check: Weak: curl status of both links (pass = 200) cannot see a deactivated link, because the page is drawn by script. Real check: read the rendered merchant and amount in a browser, no form submitted. (watched failing: no, so not yet a control)
- Failure modes: A Payment Link is switched off in the Stripe account; The order page does not tell the buyer the receipt will read CARSI Pty Ltd (copy note)
- Customer sees on failure: A dead checkout link, or a receipt name they did not expect.
- Fix or owner: Phill: the Stripe account and links. Agent fix: a one-line copy note on the order page that the receipt shows CARSI Pty Ltd.
- Depends on: none recorded; depended by: L01-card-ready-made-249, L01-gst-status-card-merchant, L01-card-sales-record, L01-revenue-panel-attribution
- Note: critic: Either name the dependency (for example L01-card-checkout-merchant-carsi depends on L07-stripe-card-payment-links; L02-robots-txt-file on L05-proxy-public-paths; L06-spam-and-abuse-protection on L05-proxy-rate-limiter) or write the explicit value 'none' with a reason; until then status partial.

### L01-card-price-parity: Card price parity: page versus Stripe (P1, partial, customer path)

- Lives at: Page: CARD_TIERS priceAud in order-view.tsx. Charge: the two Payment Links in the CARSI Stripe account.
- Purpose: The price the buyer reads must equal the amount Stripe charges, and the two are held in separate places.
- State: 24/10/2026: the page shows $249 and $449; the wiki records the checkouts at A$249.00 and A$449.00 in live mode (snapshot 24/10/2026 00:05). Not re-rendered by me.
- Evidence:
  - Grounded 2026-10-24: page prices come from priceAud 249 and 449 through formatAud — order-view.tsx lines 14, 21, 58 (HEAD 2bfd888ef, 23/10/2026)
  - Grounded 2026-10-24: the wiki records live-mode checkouts 'Living Business Card - Ready-made' A$249.00 and 'Living Business Card - Made for you' A$449.00 — Wiki/living-business-cards-offer-2026-10-23.md lines 333, 344 (24/10/2026)
  - lead: the checkout amounts were not re-read this session; the checkout is drawn by script and loading it creates a Checkout Session in the merchant account
- Check: NONE automated. Manual: after any price change Phill compares both Payment Link prices in Stripe with CARD_TIERS. (watched failing: no, so not yet a control)
- Failure modes: Price changed in one place only; Stripe product text says 'ten Unite Group card films' while the picker shows 11 openers
- Customer sees on failure: A checkout total that differs from the advertised price.
- Fix or owner: Phill: Payment Link prices live in his CARSI Stripe account. Agent fix: a code comment beside CARD_TIERS naming the two Stripe products to change together.
- Depends on: none recorded; depended by: L01-card-ready-made-249, L01-card-made-for-you-449, L01-price-display-gst-rule, L06 checkout step

### L01-claim-enquiry-follow-up: Claim: what happens after an enquiry (call or email) (P1, partial, customer path)

- Lives at: order-view.tsx line 83; cards/order/enquiry-form.tsx line 58; grow/lead-form.tsx line 58
- Purpose: Sets the buyer's next step; needs a named person and a response time.
- State: 24/10/2026: the order page says we will call; the card form's thank-you says we will email. No named person or response time; no alert on new enquiries found (wiki 23/10/2026).
- Evidence:
  - Grounded 2026-10-24: 'Prefer to talk first? Send your details and we'll call you.' — order-view.tsx line 83 (HEAD 2bfd888ef, 23/10/2026)
  - Grounded 2026-10-24: 'We will email you to talk through your card. Nothing has been charged.' — cards/order/enquiry-form.tsx line 58 (HEAD 2bfd888ef, 23/10/2026)
  - Grounded 2026-10-24: wiki found no code that alerts anyone when an enquiry arrives — Wiki/living-business-cards-offer-2026-10-23.md lines 50, 59 (24/10/2026)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: Nobody is told a lead arrived; Buyer expects a call and gets an email, or nothing
- Customer sees on failure: Silence after asking to talk.
- Fix or owner: Phill: who answers and how fast. Agent fix: one consistent line and an alert to that person.
- Depends on: L06 /api/leads, L08 intake; depended by: L01-card-ready-made-249, L01-free-ai-visibility-audit

### L01-claim-film-quality-bar: Quality bar for the films on sale (P1, partial, customer path)

- Lives at: Wiki/unite-cards/reference-board-2026-10-23.md; Wiki/nexus-doctrine.md section 3 rule 10
- Purpose: Decides whether the stock films may be sold as finished work or only as a preview.
- State: 24/10/2026: the reference board records Phill rating the current films 2 out of 10 while the ten films are on sale at $249. Which films he scored is uncertain (ground truth section 2.1).
- Evidence:
  - Grounded 2026-10-24: board says Phill rates the current films 2 out of 10, 'absolute boredom' — Wiki/unite-cards/reference-board-2026-10-23.md line 3 (23/10/2026)
  - Grounded 2026-10-24: doctrine rule 10: below the bar it is a 'preview', never 'done' — Wiki/nexus-doctrine.md line 41 (23/10/2026)
- Check: NONE (no blind side-by-side against a named reference has been run) (watched failing: no, so not yet a control)
- Failure modes: Buyers pay for films the founder rates 2 out of 10
- Customer sees on failure: A dull film that does not justify A$249.
- Fix or owner: Phill: keep selling the stock set as is, or relabel it. Agent fix: a blind side-by-side against the reference board.
- Depends on: L03 design: film reference board; depended by: L01-card-made-for-you-449, L01-claim-card-ends-on-your-logo

### L01-claim-grow-outcome-headline: Claim: 'More calls, more reviews, and found on Google and in AI answers.' (P1, partial, customer path)

- Lives at: grow/page.tsx H1 (line 64)
- Purpose: The /grow promise: an outcome claim that needs proof under the doctrine.
- State: Live 24/10/2026. No measured result for any business, our own included, exists (wiki).
- Evidence:
  - Grounded 2026-10-24: H1 'More calls, more reviews, and found on Google and in AI answers.' — grow/page.tsx line 64 (HEAD 2bfd888ef, 23/10/2026)
  - Grounded 2026-10-24: no named client, testimonial or measured result to cite — Wiki/unite-group-nexus-ground-truth-2026-10-23.md 'Read this first' item 3 (24/10/2026)
  - Grounded 2026-10-24: rule 4.7 'One unverifiable specific claim in client copy fails it.' — Wiki/nexus-doctrine.md line 65 (23/10/2026)
- Check: NONE (the claim-verifier skill has not been run on /grow) (watched failing: no, so not yet a control)
- Failure modes: Outcome promised with no evidence behind it
- Customer sees on failure: A promise of calls and AI mentions that no result backs.
- Fix or owner: Agent fix: run claim-verifier on /grow and rewrite to what is delivered (PR, Phill merges).
- Depends on: L01-claims-ledger, L01-proof-inventory; depended by: L04 content

### L01-claim-grow-process-promises: Claims: 'goes live in days, not months', 'Monthly proof', 'You get the numbers', 'Fixed monthly prices' (P1, partial, customer path)

- Lives at: grow/page.tsx STEPS (lines 18-22), hero (line 67) and metadata description (line 13)
- Purpose: Sets delivery speed, reporting and price-certainty expectations.
- State: Live 24/10/2026. No delivery has been timed, no monthly report exists, and each plan also carries a setup fee.
- Evidence:
  - Grounded 2026-10-24: STEPS text and 'Fixed monthly prices' — grow/page.tsx lines 19-21, 67 (HEAD 2bfd888ef, 23/10/2026)
  - Grounded 2026-10-24: live /grow carries 'in days, not months' and 'Fixed monthly prices' (2 raw HTML matches each) — curl https://unite-group.in/grow (date not shown)
  - Grounded 2026-10-24: wiki rule: remove 'in days, not months' until delivery has been timed — Wiki/living-business-cards-offer-2026-10-23.md line 185 (24/10/2026)
- Check: Live probe (watched failing 24/10/2026): count 'in days, not months' on /grow, pass = 0 until delivery is timed. (watched failing: yes)
- Failure modes: Promised speed missed; Monthly proof promised with no report; 'Fixed monthly' read as no setup fee
- Customer sees on failure: Waits weeks, receives no monthly scores, or is surprised by the setup fee.
- Fix or owner: Phill: the turnaround he can keep. Agent fix: cut or qualify each line until delivered (PR, Phill merges).
- Depends on: L01-claims-ledger; depended by: L01-grow-local-growth, L04 content

### L01-claims-ledger: Substantiation ledger for unite-group.in claims (P1, unknown, not on customer path)

- Lives at: Not found in the repo (apps/web, docs, .claude) or the wiki
- Purpose: One list of every public claim with its source, frozen before publish (the claim-verifier skill's output).
- State: Absent, 24/10/2026.
- Evidence:
  - Grounded 2026-10-24: git grep for 'substantiation ledger', 'claims ledger' or 'claim ledger' in apps/web, docs and .claude found nothing — ssh read of the Mini home clone (HEAD 2bfd888ef, 23/10/2026)
  - Grounded 2026-10-24: the same search over the wiki found nothing — /usr/bin/grep -rli over /Users/phillmcgurk/2nd Brain/2nd Brain/Wiki (24/10/2026)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: Claims ship with no source; A changed fact leaves stale copy behind
- Customer sees on failure: Claims nobody can back up.
- Fix or owner: Agent fix: run claim-verifier over /cards, /cards/order, /grow, Terms, Privacy and llms.txt and keep the ledger in the repo.
- Depends on: L01-claims-standard; depended by: L01-claim-grow-outcome-headline, L01-claim-grow-process-promises, L01-proof-inventory, landing page spec

### L01-contact-channel: Published contact channel (contact@unite-group.in) (P1, partial, customer path)

- Lives at: Terms and Privacy pages; Google mail for unite-group.in
- Purpose: The one written way a buyer or a regulator can reach the seller.
- State: 24/10/2026: contact@unite-group.in is printed on Terms and Privacy; the domain's mail goes to Google. Delivery to a read mailbox is not tested. No phone number on any offer page.
- Evidence:
  - Grounded 2026-10-24: contact@unite-group.in appears on both the live Terms and Privacy pages — curl of both pages (Terms 20/06/2026, Privacy 19/10/2026)
  - Grounded 2026-10-24: MX record '1 smtp.google.com.' — dig +short MX unite-group.in (24/10/2026)
- Check: Live probe: dig +short MX unite-group.in (pass = a Google MX). NONE for mailbox delivery. (watched failing: no, so not yet a control)
- Failure modes: The mailbox does not exist, or nobody reads it
- Customer sees on failure: A bounce, or no reply.
- Fix or owner: Phill: confirm the mailbox exists and who reads it (Google Workspace account).
- Depends on: L01-legal-pages; depended by: L08 support

### L01-first-buyer-profile: First buyer profile (P1, partial, customer path)

- Lives at: Not decided. Candidate sketches in Wiki/unite-group-nexus-ground-truth-2026-10-23.md section 3.
- Purpose: Who the first page, offer and copy are written for.
- State: Open, 24/10/2026. The reference board names a tradie or small business as the card buyer; /grow speaks to AU and NZ local businesses; the first-buyer question is unanswered.
- Evidence:
  - Grounded 2026-10-24: the film 'plays when someone opens a tradie's or small business's digital card' — Wiki/unite-cards/reference-board-2026-10-23.md line 3 (23/10/2026)
  - Grounded 2026-10-24: question 13 'Who is the first buyer' (tradies, restoration trades, or the founder's own businesses) is open — Wiki/living-business-cards-offer-2026-10-23.md line 337 (24/10/2026)
  - Grounded 2026-10-24: the three buyer sketches are marked inferred — Wiki/unite-group-nexus-ground-truth-2026-10-23.md section 3 (24/10/2026)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: Copy written for everyone converts no one; Website offer scoped for the wrong buyer
- Customer sees on failure: A page that does not speak to their trade or their problem.
- Fix or owner: Phill: name the first buyer.
- Depends on: none recorded; depended by: L01-offer-new-website-standalone, L01-offer-website-update, L02 audience and search, L04 content

### L01-grow-contract-terms: Terms for monthly packages (minimum term, cancellation, refunds) (P1, unknown, customer path)

- Lives at: Nowhere today. Neither /grow nor /terms-of-service carries them.
- Purpose: Tells a monthly buyer what they commit to and how to leave.
- State: 24/10/2026: /grow shows monthly and setup prices only, with no cancel, minimum-term or refund wording; the Terms page has no payment or refund text.
- Evidence:
  - Grounded 2026-10-24: live /grow counts cancel 0, 'minimum term' 0, refund 0 — curl https://unite-group.in/grow and /usr/bin/grep -oi (date not shown)
  - Grounded 2026-10-24: Terms text has 0 matches for refund, GST, payment and Stripe — curl https://unite-group.in/terms-of-service (20/06/2026)
- Check: Live probe (watched failing 24/10/2026): count 'cancel' and 'refund' on /grow, pass >= 1 once terms exist. (watched failing: yes)
- Failure modes: Buyer assumes month to month and disputes the setup fee; Terms written later conflict with what was sold
- Customer sees on failure: No answer to how long they are locked in or how to cancel.
- Fix or owner: Phill: minimum term, cancellation and refund rules, then a legal read. Agent fix: publish them on /grow and in the Terms.
- Depends on: none recorded; depended by: L01-grow-local-growth, L01-grow-website-found, L01-legal-pages

### L01-grow-lead-machine: Lead Machine package (A$995 a month plus A$3,995 setup, ex GST) (P1, partial, customer path)

- Lives at: packages.ts id lead-machine; Vercel prod env STRIPE_PAYMENT_LINK_LEAD_MACHINE (not set); https://unite-group.in/grow
- Purpose: Top package: Website + Found plus monthly AI-answer checks, service-area pages, 4 approved social posts a week and one short video a month.
- State: Live 24/10/2026: price shown, no pay button. Social publishing is blocked on F6, AI-answer checks run in mock mode without a key, and no monthly video pipeline is shown (wiki 23/10/2026).
- Evidence:
  - Grounded 2026-10-24: setupAud 3995, monthlyAud 995, five includes, paymentLinkEnv STRIPE_PAYMENT_LINK_LEAD_MACHINE — packages.ts lines 44-58 (HEAD 2bfd888ef, 23/10/2026)
  - Grounded 2026-10-24: live /grow shows $995 and $3,995 — curl https://unite-group.in/grow (date not shown)
  - Grounded 2026-10-24: F6 'Retrieve/create the three social platform app secrets' is open — FOUNDER-QUEUE.md line 52 (row 06/07/2026, file changed 05/10/2026)
  - Grounded 2026-10-24: wiki reads the AI-answer check as mock without a key, Google signal inferred, and shows no monthly video pipeline — Wiki/customer-capability-inventory-2026-10-23.md lines 341, 490 (24/10/2026)
- Check: Unit test: grow.test.tsx (lead-machine row $995 and $3,995). NONE for delivery. (watched failing: no, so not yet a control)
- Failure modes: Social posts cannot publish (F6); AI-answer checks return mock data; No pipeline for a monthly client video
- Customer sees on failure: Pays A$995 a month with no posts, no real AI-answer numbers and no video.
- Fix or owner: Phill: the F6 app secrets and when to sell. Agent fix: prove each inclusion on our own channels first.
- Depends on: L01-grow-website-found, L07 social connectors (F6); depended by: L06 /grow funnel

### L01-grow-local-growth: Local Growth package (A$397 a month plus A$495 setup, ex GST) (P1, partial, customer path)

- Lives at: apps/web/src/app/grow/packages.ts id local-growth; Vercel prod env STRIPE_PAYMENT_LINK_LOCAL_GROWTH (not set); https://unite-group.in/grow
- Purpose: Entry monthly package: 24/7 AI chat, Google Business Profile upkeep, review requests and replies, monthly report.
- State: Live 24/10/2026: price shown, no pay button (0 buy.stripe.com links on /grow). Inclusions not seen delivered: chat widget on no public page (F9 open), no review engine, no sample report (wiki 23-24/10/2026).
- Evidence:
  - Grounded 2026-10-24: setupAud 495, monthlyAud 397, four includes, paymentLinkEnv STRIPE_PAYMENT_LINK_LOCAL_GROWTH — apps/web/src/app/grow/packages.ts lines 16-29 (HEAD 2bfd888ef, 23/10/2026)
  - Grounded 2026-10-24: live /grow shows $397 and $495, 'Prices in AUD, excluding GST.' and 0 buy.stripe.com links — curl https://unite-group.in/grow (date not shown)
  - Grounded 2026-10-24: wiki finds no public page loading the chat widget, no review engine and no sample report — Wiki/customer-capability-inventory-2026-10-23.md lines 216, 425, 488 (24/10/2026)
- Check: Unit test: apps/web/src/app/grow/__tests__/grow.test.tsx (prices, ex-GST line, no pay button without a link). Live probe: count $397 on /grow (pass >= 1). NONE for delivery. (watched failing: no, so not yet a control)
- Failure modes: Sold before chat, reviews and reports can be delivered; Pay link set before delivery exists; Price changed in packages.ts with no matching Stripe price
- Customer sees on failure: Pays monthly for chat, reviews and reports that never start.
- Fix or owner: Phill: when it may be sold, and its Stripe link (F7). Agent fix: build and prove each inclusion on unite-group.in first.
- Depends on: L01-free-ai-visibility-audit, L01-grow-contract-terms, L01-price-display-gst-rule, L07 site agent key (F9); depended by: L01-grow-website-found, L01-jsonld-price-facts, L06 /grow funnel

### L01-gst-registration-unite-group-nexus: GST registration of Unite-Group Nexus Pty Ltd (P1, known, customer path)

- Lives at: Australian Business Register (public record); the tax account sits with Phill and the bookkeeper
- Purpose: Decides whether the site's named seller may show GST-inclusive prices and issue tax invoices.
- State: Public register, 24/10/2026: GST registered from 01/10/2025.
- Evidence:
  - Grounded 2026-10-24: 'Goods & Services Tax (GST): Registered from 01 Oct 2025' — https://abr.business.gov.au/ABN/View?abn=95691477844 (date not shown)
- Check: Open the ABN Lookup record above and read the GST line (pass = Registered). (watched failing: no, so not yet a control)
- Failure modes: Registration cancelled while the pages still say GST included; Monthly packages invoiced by a different entity than the registered one
- Customer sees on failure: A GST-included price from a seller not registered for GST, or no valid tax invoice.
- Fix or owner: Phill: GST and BAS stay with him and the bookkeeper.
- Depends on: L01-legal-entity-site-seller; depended by: L01-price-display-gst-rule, L01-markets-served-au-nz

### L01-legal-entity-site-seller: Seller named on the site: Unite-Group Nexus Pty Ltd (P1, partial, customer path)

- Lives at: apps/web/src/lib/legal/company.ts COMPANY_NAME; footers of /cards, /cards/order, /grow; Terms and Privacy pages
- Purpose: Names the legal business a buyer is dealing with on every public page.
- State: 24/10/2026: every offer and legal page names Unite-Group Nexus Pty Ltd. The public ABN register shows UNITE-GROUP NEXUS PTY LTD, Australian Private Company, ABN active from 01/10/2025, QLD 4305.
- Evidence:
  - Grounded 2026-10-24: COMPANY_NAME = 'Unite-Group Nexus Pty Ltd' — apps/web/src/lib/legal/company.ts line 9 (HEAD 2bfd888ef, 23/10/2026)
  - Grounded 2026-10-24: 'UNITE-GROUP NEXUS PTY LTD', 'Australian Private Company', 'Active from 01 Oct 2025', 'QLD 4305' — https://abr.business.gov.au/ABN/View?abn=95691477844 (date not shown)
  - Grounded 2026-10-24: footers read 'Unite-Group Nexus Pty Ltd' with 'ABN pending' — curl of /cards, /cards/order and /grow (date not shown)
- Check: Open the ABN Lookup record above (pass = entity name matches COMPANY_NAME and status Active). (watched failing: no, so not yet a control)
- Failure modes: Company details change and COMPANY_NAME is not updated; Brand name and legal name mixed up in copy
- Customer sees on failure: A seller name that does not match the public register.
- Fix or owner: Agent fix for code. Phill: any change to the company itself.
- Depends on: none recorded; depended by: L01-company-abn-display, L01-gst-registration-unite-group-nexus, L01-public-brand-name
- Note: critic: Either name the dependency (for example L01-card-checkout-merchant-carsi depends on L07-stripe-card-payment-links; L02-robots-txt-file on L05-proxy-public-paths; L06-spam-and-abuse-protection on L05-proxy-rate-limiter) or write the explicit value 'none' with a reason; until then status partial.

### L01-machine-business-description: Machine-readable business description (llms.txt, web manifest, root metadata) (P1, known, customer path)

- Lives at: apps/web/public/llms.txt; public/site.webmanifest; src/app/layout.tsx metadata
- Purpose: What AI assistants, crawlers and installed shortcuts are told the business is and sells.
- State: Live 24/10/2026: llms.txt (last updated 14/10/2026) calls the product Unite Hub and says there is no public landing page, contact form or pricing page; the manifest and root layout say 'Private founder CRM and operating cockpit'.
- Evidence:
  - Grounded 2026-10-24: llms.txt line 1 '# Unite Hub' and line 35 'There is no public marketing landing page, contact form, or pricing page on this domain' — curl https://unite-group.in/llms.txt (14/10/2026)
  - Grounded 2026-10-24: manifest description 'Private founder CRM and operating cockpit' — curl https://unite-group.in/site.webmanifest (date not shown)
  - Grounded 2026-10-24: description 'Private founder CRM and operating cockpit' — apps/web/src/app/layout.tsx line 11 (HEAD 2bfd888ef, 23/10/2026)
- Check: Live probe (watched failing 24/10/2026): curl -s https://unite-group.in/llms.txt and count 'Unite Hub', pass = 0. (watched failing: yes)
- Failure modes: Assistants tell buyers there is no pricing page; Retired name Unite Hub surfaces in answers
- Customer sees on failure: An AI answer that says Unite Group sells nothing publicly.
- Fix or owner: Agent fix: rewrite llms.txt and both descriptions to the live offers (PR, Phill merges).
- Depends on: L01-public-brand-name; depended by: L02 crawler policy and AI search

### L01-price-display-gst-rule: One rule for showing prices and GST (P1, partial, customer path)

- Lives at: order-view.tsx line 53 (GST included); grow/page.tsx line 82 (excluding GST)
- Purpose: Keeps every price consistent and lawful across offers.
- State: 24/10/2026: card prices are GST-inclusive one-off totals; /grow prices are ex GST monthly and setup figures; no single rule chosen.
- Evidence:
  - Grounded 2026-10-24: live /grow 'Prices in AUD, excluding GST.' and live /cards/order 'One-off price, GST included.' — curl of both pages (date not shown)
  - lead: the single-price rule and the business-only exemption come from Consumer Affairs Victoria and an ACCC search summary cited in Wiki/living-business-cards-offer-2026-10-23.md lines 130-138; I did not open those pages
- Check: Unit tests: grow.test.tsx asserts the ex-GST line; cards.test.tsx asserts 'GST included'. NONE for a cross-offer rule. (watched failing: no, so not yet a control)
- Failure modes: Ex-GST headline prices shown to consumers; Two GST styles on one site confuse a buyer comparing offers
- Customer sees on failure: A /grow invoice higher than the headline number once GST is added.
- Fix or owner: Phill: the display rule, with the bookkeeper and a legal read. Agent fix: apply it in packages.ts and order-view.tsx.
- Depends on: L01-gst-registration-unite-group-nexus, L01-gst-status-card-merchant, L01-card-price-parity; depended by: L01-grow-local-growth, L01-grow-website-found, L01-grow-lead-machine, L04 content

### L01-proof-inventory: Proof we may cite today (clients, testimonials, results) (P1, known, customer path)

- Lives at: Wiki/unite-group-nexus-ground-truth-2026-10-23.md section 4; the RestoreAssist App Store listing
- Purpose: The only evidence a page may show; anything else is cut.
- State: 24/10/2026: RestoreAssist on the Australian App Store (seller Phill McGurk, v1.0.5, free) checked today; no testimonials on any offer page; CCW and other figures not citable.
- Evidence:
  - Grounded 2026-10-24: RestoreAssist, sellerName 'Phill McGurk', com.restoreassist.app, version 1.0.5, released 2026-05-06, price Free — https://itunes.apple.com/lookup?id=6761808113&country=au (current version released 11/05/2026)
  - Grounded 2026-10-24: 'testimonial' count 0 on /cards, /cards/order and /grow — curl and /usr/bin/grep -oi (date not shown)
  - Grounded 2026-10-24: CCW not citable without consent and a receipt — Wiki/unite-group-nexus-ground-truth-2026-10-23.md section 4 table (24/10/2026)
- Check: Live probe: the iTunes lookup above returns resultCount 1 with sellerName Phill McGurk. (watched failing: no, so not yet a control)
- Failure modes: An invented or unconsented testimonial is added; The listing is removed and still cited
- Customer sees on failure: Claims with nothing behind them, or a dead proof link.
- Fix or owner: Phill: any real customer's written consent. Agent fix: keep the proof slot hidden until one exists.
- Depends on: L01-claims-ledger; depended by: L01-claim-grow-outcome-headline, L04 content

### L01-public-brand-name: Public brand name and mark (P1, partial, customer path)

- Lives at: Page wordmarks; form consent text; COMPANY_NAME; manifest; llms.txt
- Purpose: One name a buyer sees, searches and trusts.
- State: 24/10/2026: four names in use: the UNITE GROUP wordmark, Unite Group in copy, Unite-Group Nexus in the manifest and preview, and the retired Unite Hub in llms.txt. The decision is open (ground truth question 8).
- Evidence:
  - Grounded 2026-10-24: wordmark 'UNITE GROUP' and consent 'Yes, Unite Group may email me marketing updates.' — cards/page.tsx line 28 and cards/order/enquiry-form.tsx line 121 (HEAD 2bfd888ef, 23/10/2026)
  - Grounded 2026-10-24: manifest name 'Unite-Group Nexus' and llms.txt '# Unite Hub' — curl of both live files (date not shown)
  - Grounded 2026-10-24: question 8 on the public name and mark is open — Wiki/unite-group-nexus-ground-truth-2026-10-23.md section 9 (24/10/2026)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: Buyer cannot match the brand to the receipt or the register; The retired name surfaces in search or AI answers
- Customer sees on failure: Several names for one seller, then CARSI Pty Ltd on the card receipt.
- Fix or owner: Phill: pick the public name (the wiki recommends Unite Group with the cracked U).
- Depends on: L01-legal-entity-site-seller; depended by: L01-machine-business-description, L03 design, L02 search

### L01-rule-synthex-not-named: Rule: Synthex is internal and never named on the public site (P1, partial, customer path)

- Lives at: Founder rule in /Users/phillmcgurk/.claude/CLAUDE.md (Synthex scope); every public page and file on unite-group.in
- Purpose: Keeps the internal marketing agency off the public storefront.
- State: 24/10/2026: 0 mentions on /cards, /cards/order and /grow; the public llms.txt names Synthex and lists synthex.social as a marketing automation SaaS.
- Evidence:
  - Grounded 2026-10-24: 'Synthex' count 0 on /cards, /cards/order and /grow, with 'Higgsfield' 13 on /cards as positive control — curl and /usr/bin/grep -oi (date not shown)
  - Grounded 2026-10-24: line 35 'Public marketing for the portfolio lives on Synthex's marketing surface (https://synthex.social)'; line 53 calls it 'marketing automation SaaS' — curl https://unite-group.in/llms.txt (14/10/2026)
- Check: Live probe (watched failing 24/10/2026): curl each public page and /llms.txt, count 'synthex' case-insensitive, pass = 0. (watched failing: yes)
- Failure modes: The internal agency is named, and framed as a product, on a public file
- Customer sees on failure: A reference to a product we do not sell.
- Fix or owner: Agent fix: remove Synthex from llms.txt in the same PR as its rewrite (Phill merges).
- Depends on: none recorded; depended by: L01-machine-business-description, L04 content
- Note: critic: Either name the dependency (for example L01-card-checkout-merchant-carsi depends on L07-stripe-card-payment-links; L02-robots-txt-file on L05-proxy-public-paths; L06-spam-and-abuse-protection on L05-proxy-rate-limiter) or write the explicit value 'none' with a reason; until then status partial.

### L01-brand-pack-source: Brand pack source files (the 'Brand library', 22/10/2026) (P2, unknown, not on customer path)

- Lives at: Unknown. The commit and a test cite folders named 01-approved-logo and 02-favicons.
- Purpose: The approved originals every future asset should be cut from.
- State: Not found, 24/10/2026, on this MacBook or the Mini within the searched scope.
- Evidence:
  - Grounded 2026-10-24: commit body cites 'approved pack files (02-favicons, 01-approved-logo)' — git show HEAD 2bfd888ef (23/10/2026)
  - Grounded 2026-10-24: test comment 'Brand library 22/10/2026, 01-approved-logo' — apps/web/src/lib/email/signature.test.ts line 94 (HEAD 2bfd888ef, 23/10/2026)
  - Grounded 2026-10-24: find for those folder names, depth 6, MacBook home without Library, and Mini SSD, Desktop, Documents, Downloads: no match — find (24/10/2026)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: New assets made from screenshots or memory instead of the approved originals
- Customer sees on failure: A logo or colour that drifts between pages and films.
- Fix or owner: Phill: say where the brand library lives (possibly a drive he holds); the agent then records it in the wiki.
- Depends on: none recorded; depended by: L01-brand-pack-uni-2990, L03 design

### L01-brand-pack-uni-2990: Brand pack on apps/web (UNI-2990, PR #1218) (P2, known, customer path)

- Lives at: apps/web/public favicons, android and apple icons, public/logos/unite-group-nexus-emblem-256.png, src/app opengraph-image.png, twitter-image.png, icon.png, apple-icon.png, public/site.webmanifest
- Purpose: Icons, link-preview image and manifest so unite-group.in shows the approved Unite-Group Nexus emblem, not retired Unite-Hub art.
- State: Merged at HEAD 2bfd888ef (23/10/2026) and live 24/10/2026: 1200x630 og:image with alt 'Unite-Group Nexus — glowing orange U emblem on dark navy'; manifest named Unite-Group Nexus, theme #050d20. Manifest description still says private founder CRM.
- Evidence:
  - Grounded 2026-10-24: commit 'put the Unite-Group Nexus brand pack on apps/web (UNI-2990) (#1218)', 19 files, pack approved by Phill 22/10/2026 — git show --stat HEAD on the Mini clone (23/10/2026)
  - Grounded 2026-10-24: https://unite-group.in/opengraph-image.png answers HTTP 200 image/png, 332,257 bytes, the size of the committed file — curl and git show --stat HEAD (date not shown)
  - Grounded 2026-10-24: manifest name 'Unite-Group Nexus', short_name 'Nexus', theme_color '#050d20' — curl https://unite-group.in/site.webmanifest (date not shown)
- Check: Live probe: curl -s -o /dev/null -w '%{http_code}' https://unite-group.in/opengraph-image.png (pass = 200). Unit test: Sidebar.test.tsx from the same commit. (watched failing: no, so not yet a control)
- Failure modes: Icons revert in a later merge; Manifest keeps the private founder CRM description
- Customer sees on failure: An old Unite-Hub icon, or no preview image, when a link is shared.
- Fix or owner: Agent fix.
- Depends on: L01-brand-pack-source; depended by: L03 design tokens, link previews on every page

### L01-claim-ai-generated-label: Claim: 'AI-generated clip (Higgsfield)' label on every film (P2, partial, customer path)

- Lives at: editions.ts AI_LABEL; /cards tiles and section text
- Purpose: Honest AI disclosure, as Chapter 13 section 13.16 asks.
- State: Live 24/10/2026: 11 tiles carry the label, and the section says each clip is AI-generated in Higgsfield and runs about four seconds.
- Evidence:
  - Grounded 2026-10-24: AI_LABEL = 'AI-generated clip (Higgsfield)' and each edition records a Higgsfield job id — editions.ts lines 18-19, 41-65 (HEAD 2bfd888ef, 23/10/2026)
  - Grounded 2026-10-24: 11 occurrences of 'AI-generated clip (Higgsfield)' on live /cards — curl https://unite-group.in/cards (date not shown)
- Check: Unit test: cards.test.tsx 'each with its poster, clip and AI label'. Live probe: count the label on /cards (pass = 11). (watched failing: no, so not yet a control)
- Failure modes: A new clip added without the label; Films regenerated in another tool while the label still names Higgsfield
- Customer sees on failure: An AI film with no disclosure, or the wrong tool named.
- Fix or owner: Agent fix.
- Depends on: none recorded; depended by: L04 content labels
- Note: critic: Either name the dependency (for example L01-card-checkout-merchant-carsi depends on L07-stripe-card-payment-links; L02-robots-txt-file on L05-proxy-public-paths; L06-spam-and-abuse-protection on L05-proxy-rate-limiter) or write the explicit value 'none' with a reason; until then status partial.

### L01-claims-standard: Claims rulebook (what may be said) (P2, partial, not on customer path)

- Lives at: docs/constitution/CHAPTER-13-communication-brand-representation-and-public-trust-v0.1.md; Wiki/nexus-doctrine.md section 4
- Purpose: The rules for prices, testimonials, scarcity and AI disclosure that every claim is checked against.
- State: 24/10/2026: Chapter 13 (2,165 lines) is marked 'DRAFTED, not LOCKED'; it covers promise-experience parity (13.12), pricing (13.13.2), testimonials (13.13.3) and AI communication (13.16). Doctrine 4.12: advertise only what has shipped and works.
- Evidence:
  - Grounded 2026-10-24: 'DRAFTED, not LOCKED' — CHAPTER-13-communication-brand-representation-and-public-trust-v0.1.md line 12 (HEAD 2bfd888ef, 23/10/2026)
  - Grounded 2026-10-24: headings 13.12 at line 683, 13.13.2 at 770, 13.13.3 at 787, 13.16 at 902 — same file (HEAD 2bfd888ef, 23/10/2026)
  - Grounded 2026-10-24: rule 4.12 'Advertise only what has shipped and works.' — Wiki/nexus-doctrine.md line 70 (23/10/2026)
- Check: NONE (draft; the claim-verifier skill exists but has not been run on unite-group.in) (watched failing: no, so not yet a control)
- Failure modes: Draft rules change before they are locked; Rules not applied because no ledger exists
- Customer sees on failure: Nothing directly; unchecked claims reach the page.
- Fix or owner: Phill: lock or amend Chapter 13 (constitutional).
- Depends on: none recorded; depended by: L01-claims-ledger

### L01-competitor-price-anchors: Competitor price anchors for cards and websites (P2, partial, not on customer path)

- Lives at: Wiki/competitors-nexus-websites-and-cards-2026-10-23.md (Part 1 card table, Part 2 site table)
- Purpose: Sourced, dated comparisons that justify our prices and any comparison copy.
- State: Recorded 23-24/10/2026 by another pass: card apps free to about $10 a month (currency mostly unlabelled); AU done-for-you starter sites $597 to $2,520 one-off; care plans $49 to $200 a month (AUD assumed). Vendor pages not re-opened by me.
- Evidence:
  - Grounded 2026-10-24: page records Blinq Premium $9.99 a month and HiHello Professional $6 a month billed yearly, with free tiers standard — Wiki/competitors-nexus-websites-and-cards-2026-10-23.md lines 63-76 (24/10/2026)
  - Grounded 2026-10-24: page records The Web Shop $597 to $997, Web4Business $1,440 to $2,520 and Help4Bis $200 a month ex GST — same page lines 194-204 (24/10/2026)
  - lead: those vendor prices were read by the competitors pass through page summaries; I did not open the vendor pages
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: Comparison copy quotes a stale or wrong rival price; Rival currency is often unlabelled
- Customer sees on failure: A comparison a rival can disprove.
- Fix or owner: Agent fix: re-open and date each cited vendor page before any comparison copy.
- Depends on: none recorded; depended by: L01-offer-new-website-standalone, L01-offer-website-update

### L01-jsonld-price-facts: Prices in structured data (JSON-LD) (P2, known, customer path)

- Lives at: grow/page.tsx jsonLd() OfferCatalog; nothing on /cards or /cards/order
- Purpose: Machine-readable price facts that search engines and AI assistants may quote.
- State: 24/10/2026: the /grow OfferCatalog sets each Offer price to the setup fee, with Setup and Monthly specs marked ex GST and areaServed AU, NZ. The card pages carry no structured data.
- Evidence:
  - Grounded 2026-10-24: Offer price is pkg.setupAud with Setup and Monthly UnitPriceSpecification, valueAddedTaxIncluded false — grow/page.tsx lines 24-44 (HEAD 2bfd888ef, 23/10/2026)
  - Grounded 2026-10-24: application/ld+json count 2 on /grow and 0 on /cards and /cards/order — curl and /usr/bin/grep -o (date not shown)
- Check: Unit tests: grow.test.tsx 'publishes an OfferCatalog with every package, prices marked ex GST'; grow-jsonld.test.tsx. (watched failing: no, so not yet a control)
- Failure modes: Assistants quote the setup fee as the package price; Card prices absent from structured data; Markup drifts from the visible price
- Customer sees on failure: An AI answer or search snippet with a wrong or missing price.
- Fix or owner: Agent fix: Offer markup for the two card tiers matching the visible AUD prices, and a review of the Offer price field (PR, Phill merges).
- Depends on: L01-grow-local-growth, L01-card-ready-made-249; depended by: L04 structured data, L02 AI search

### L01-markets-served-au-nz: Markets served: Australia and New Zealand (P2, partial, customer path)

- Lives at: grow/page.tsx eyebrow text and JSON-LD areaServed
- Purpose: Says who may buy, and so which currency and tax treatment apply.
- State: 24/10/2026: /grow says 'FOR AUSTRALIAN AND NEW ZEALAND LOCAL BUSINESSES' and marks offers AU and NZ; prices are AUD ex GST with no NZ pricing or tax wording.
- Evidence:
  - Grounded 2026-10-24: eyebrow 'FOR AUSTRALIAN AND NEW ZEALAND LOCAL BUSINESSES' and areaServed AU, NZ — grow/page.tsx lines 41, 62 (HEAD 2bfd888ef, 23/10/2026)
  - model knowledge, unverified: GST treatment of services sold to New Zealand businesses differs from Australian sales and needs the bookkeeper's ruling
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: An NZ buyer is charged Australian GST wrongly, or not at all; Card checkout handling of NZ buyers unknown
- Customer sees on failure: An NZ buyer is unsure of the real price or the tax.
- Fix or owner: Phill: with the bookkeeper, how NZ sales are priced and invoiced.
- Depends on: L01-gst-registration-unite-group-nexus; depended by: L02 audience and search
- Note: critic: Move the line out of evidence[] into state as an open question; status stays partial on the remaining Grounded lines.

### L01-revenue-panel-attribution: Founder revenue panel attribution for unite-group.in sales (P2, partial, not on customer path)

- Lives at: apps/web/src/lib/revenue/cleared-funds.ts HOST_TO_BUSINESS; revenue-snapshot.ts (env STRIPE_AGENCY_READ_KEY, STRIPE_SYNTHEX_READ_KEY)
- Purpose: Shows Phill which business earned each cleared dollar.
- State: 24/10/2026: hosts map only to CARSI, RestoreAssist and DR; unite-group.in has no business key, so a card or /grow sale the panel reads lands in Unattributed. Which account the agency key reads is not established.
- Evidence:
  - Grounded 2026-10-24: HOST_TO_BUSINESS lists carsi.com.au, restoreassist.app and disasterrecovery.com.au; any other host is 'unattributed' — cleared-funds.ts lines 19-48 (HEAD 2bfd888ef, 25/09/2026 last change)
  - Grounded 2026-10-24: agency account label 'Unite-Group Agency (CARSI · RestoreAssist · DR)' read with STRIPE_AGENCY_READ_KEY — revenue-snapshot.ts lines 8-10, 37 (HEAD 2bfd888ef, 25/09/2026 last change)
  - lead: which Stripe account the agency key reads, and any redirect URL on the card Payment Links, were not seen
- Check: NONE seen for this mapping (watched failing: no, so not yet a control)
- Failure modes: Card revenue shows as Unattributed, or under CARSI; Panel reports partial when a key is missing
- Customer sees on failure: Nothing; Phill sees card income mislabelled.
- Fix or owner: Phill: confirm which Stripe account the agency key reads. Agent fix: add a unite-group.in host and business key (PR, Phill merges).
- Depends on: L01-card-sales-record, L01-card-checkout-merchant-carsi; depended by: L11 growth loop measurement

## Pieces that should exist but were not found

- Standalone new-website offer (price, scope, turnaround, terms): Charter purchase 1; a buyer who wants only a site has nothing to buy. (looked: packages.ts and order-view.tsx at 2bfd888ef; live /grow; /usr/bin/grep over Wiki/)
- Website update offer for an existing site: Charter purchase 2 (new page, new offer, fix, redesign). (looked: Repo offer files at 2bfd888ef; /usr/bin/grep over Wiki/)
- Card order terms (turnaround, revisions, refunds, hosting length, licence): Cards take live payment today; buyers need the after-payment rules. (looked: order-view.tsx; live /cards/order and /terms-of-service; wiki open-question lists)
- Monthly package terms (minimum term, cancellation, refunds): Periodic-payment offers need stated terms before any pay button is switched on. (looked: Live /grow and /terms-of-service; packages.ts)
- ABN and GST status of the business behind the CARSI Stripe account: Both card prices say GST included. (looked: ABN Lookup active search for CARSI and CARSI PTY LTD; ABN 62 580 077 456 record; Stripe pages (drawn by script, not read))
- Record of any completed sale: First money is the priority, and done needs a receipt. (looked: apps/web Stripe webhook route; FOUNDER-QUEUE F7; wiki capability inventory)
- Claims substantiation ledger for unite-group.in: Charter: every claim on the site has a source. (looked: git grep in apps/web, docs, .claude at 2bfd888ef; /usr/bin/grep over Wiki/)
- Free audit producer, owner and delivery time: The /grow thank-you promises the audit by email. (looked: grow/page.tsx and lead-form.tsx; wiki capability inventory and ground truth)
- Named person and response time for enquiries: The pages promise a call or an email back. (looked: order-view.tsx, enquiry-form.tsx, lead-form.tsx; wiki living-cards page)
- A finished Made-for-you film or sample: The A$449 tier is on sale. (looked: /Users/phillmcgurk/session-handoffs/unite-cards/signature-449-phill (find and ls, 24/10/2026))
- Test record of the card itself on iPhone and Android: /cards claims one-tap save to contacts. (looked: Wiki living-cards page; the card kit on the Mini was not opened)
- First buyer decision: Offer, copy and site scope are written for one buyer. (looked: /usr/bin/grep 'first buyer' over Wiki/; ground truth section 3)
- Brand library source files (01-approved-logo, 02-favicons): Approved originals for every new asset. (looked: find depth 6 on the MacBook home and the Mini SSD, Desktop, Documents, Downloads; wiki grep; repo references)
- Hosting term behind 'No subscription': A buyer needs to know how long the card stays online. (looked: order-view.tsx; live Terms page; wiki)

## Not looked at by this pass

- Vercel production env values for the STRIPE_PAYMENT_LINK_* and COMPANY_ABN settings (no env reads by rule); their state is inferred from the live HTML
- Rendered Stripe Checkout pages (merchant, amount, fields): loading them creates Checkout Sessions in the merchant account, so the wiki snapshot of 24/10/2026 00:05 was used
- Stripe dashboards and accounts, including which ABN the CARSI Stripe account trades under and whether any card has sold (Phill-held)
- Repo tests were not run: a pnpm install is running on the Mini, so no node or pnpm there
- The card kit on the Mini (the card itself: save to contacts, QR, hosting)
- Google Drive or other cloud folders that may hold the brand library
- ASIC company register, and inactive or cancelled ABNs
- Primary consumer-law pages (Consumer Affairs Victoria, ACCC) and New Zealand GST rules
- Competitor vendor pages behind the price anchors
- Full text of Chapter 13 beyond its status lines and section headings
- The confidential money plan in mission-control, beyond the memory note's price lines
- Sibling wiki pages: seo-aeo-geo-state-of-play, website-connections-socials-consoles, website-build-frontier, landing-page-frontend-references
- cleared-funds tests and the revenue panel route
- Whether contact@unite-group.in reaches a mailbox someone reads

## Sources opened

- /Users/phillmcgurk/2nd Brain/2nd Brain/Wiki/website-operating-system-charter-2026-10-24.md
- /Users/phillmcgurk/2nd Brain/2nd Brain/Wiki/nexus-os.md
- /Users/phillmcgurk/2nd Brain/2nd Brain/Wiki/nexus-doctrine.md
- /Users/phillmcgurk/2nd Brain/2nd Brain/Wiki/customer-capability-inventory-2026-10-23.md
- /Users/phillmcgurk/2nd Brain/2nd Brain/Wiki/unite-group-nexus-ground-truth-2026-10-23.md
- /Users/phillmcgurk/2nd Brain/2nd Brain/Wiki/living-business-cards-offer-2026-10-23.md
- /Users/phillmcgurk/2nd Brain/2nd Brain/Wiki/competitors-nexus-websites-and-cards-2026-10-23.md (lines 1-80, 186-215, plus a heading and price grep)
- /Users/phillmcgurk/2nd Brain/2nd Brain/Wiki/unite-cards/reference-board-2026-10-23.md (lines 1-6)
- /Users/phillmcgurk/.claude/projects/-Users-phillmcgurk/memory/money-plan-v2-2026-10-23.md (card price lines only)
- Mini clone /Volumes/Mini Mini 2T Storage/code/Unite-Group at 2bfd888ef: apps/web/src/app/grow/packages.ts, grow/page.tsx, grow/lead-form.tsx (grep), grow tests (grep)
- Mini clone at 2bfd888ef: apps/web/src/app/cards/order/order-view.tsx, cards/order/page.tsx, cards/page.tsx, cards/editions.ts, cards/order/enquiry-form.tsx, cards tests (grep)
- Mini clone at 2bfd888ef: apps/web/src/lib/legal/company.ts and its test, app/layout.tsx (metadata lines), api/webhooks/stripe/route.ts
- Mini clone at 2bfd888ef: lib/revenue/stripe-account.ts, revenue-snapshot.ts, cleared-funds.ts (heads), lib/integrations/stripe/client.ts (env names), lib/email/signature.test.ts line 94
- Mini clone at 2bfd888ef: FOUNDER-QUEUE.md rows F1 to F11; docs/constitution CHAPTER-13 v0.1 (status lines and headings); git show --stat HEAD
- Live pages 24/10/2026 00:46 AEST: https://unite-group.in/cards, /cards/order, /grow, /terms-of-service, /privacy-policy, /llms.txt, /site.webmanifest, /opengraph-image.png
- https://buy.stripe.com/3cIfZhbus8cA8TB3zV1wY04 and https://buy.stripe.com/00wdR99mkeAY2vd2vR1wY05 (static HTML and status only)
- https://abr.business.gov.au/Search/ResultsActive (Unite-Group Nexus, Unite Group Nexus, CARSI, CARSI PTY LTD)
- https://abr.business.gov.au/ABN/View?abn=95691477844 and https://abr.business.gov.au/ABN/View?abn=62580077456
- https://itunes.apple.com/lookup?id=6761808113&country=au
- dig +short MX unite-group.in
- /Users/phillmcgurk/session-handoffs/unite-cards/signature-449-phill/ (ls and find only)

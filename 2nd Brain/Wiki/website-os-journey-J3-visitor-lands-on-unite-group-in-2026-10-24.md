---
type: wiki
updated: 2026-10-24
---

# Website OS customer journey J3: 3 A visitor lands on unite-group.in and buys (a living business card today; a website when offered) (2026-10-24)

Part of [[website-os-piece-register-2026-10-24]]. Every handover is its own step with its own check. A step marked unknown has no piece or no check behind it yet; the purchase it belongs to is shown as coming, not sold, until it is known.

Counts: 30 steps; unknown 14; piece ids named that do not exist in the register: 0.

## Steps

### Step 1: A buyer searches Google or asks an AI assistant, and should find unite-group.in (customer; partial)

- Pieces: L02-search-phrases-autocomplete, L02-brand-name-collision, L02-entity-record, L02-sitemap-xml, L02-robots-txt-file, L02-llms-txt, L02-crawler-googlebot, L02-crawler-chatgpt-user, L02-cdn-bot-rules, L02-gsc-domain-property, L02-subpillar-living-cards, L04-llms-txt-content
- Check: Partial, manual and not scheduled: the sitemap must list /cards, /cards/order and /grow, llms.txt must describe the public offer, and an Australian search for the brand and for 'video business card' must return a unite-group.in page. Grounded 2026-10-24: sitemap.xml lists only https://unite-group.in/, /privacy-policy and /terms-of-service — curl https://unite-group.in/sitemap.xml and a python3 count of its loc entries (fetched 2026-10-24 02:04 AEST). Grounded 2026-10-24: llms.txt opens with '# Unite Hub' and says once that there is 'no public marketing landing page' — curl https://unite-group.in/llms.txt (fetched 2026-10-24 02:04 AEST). Grounded 2026-10-24: robots.txt (826 bytes) has a ChatGPT-User group — curl https://unite-group.in/robots.txt (fetched 2026-10-24 02:04 AEST). Not read: Search Console and an Australian Google results page.
- Owner: agent: add /cards, /cards/order and /grow to the sitemap and rewrite llms.txt on a branch, then run an Australian search probe. Phill: merge, production deploy and Search Console access, because production and the console account are his.
- Customer sees: Grounded 2026-10-24: a search for 'site:unite-group.in' returned 9 results and none from unite-group.in; all were about the UK-listed Unite Group PLC (justetf, ajbell, stockopedia, parqet, investegate, marketbeat) — WebSearch tool, which returns US results only (searched 2026-10-24). Grounded 2026-10-24: a search for 'video business card that opens like a film ends on your logo Unite Group' returned no unite-group.in page; the results were 4over4, a gumroad listing, flexclip, hihello and moo — WebSearch tool (searched 2026-10-24). An AI assistant that reads llms.txt is told the site has no public landing page.
- Failure path: The buyer finds the UK-listed Unite Group PLC or a competitor's video card and never reaches us. Nobody is told, because no search check runs.

### Step 2: A visitor opens a link to /cards shared in a message, post or email (customer; known)

- Pieces: L06-living-card-referral-loop, L06-attribution-params, L04-share-image-and-alt, L02-root-metadata, L05-route-cards
- Check: Manual, not scheduled: https://unite-group.in/cards must answer 200 with a card-specific share title and image, and a ?ref= tag on the link must survive to the enquiry and the payment. Grounded 2026-10-24: /cards answered 200 (39520 bytes) — curl -s -m 20 -w '%{http_code} %{redirect_url} %{size_download}B' https://unite-group.in/cards (fetched 2026-10-24 02:04 AEST). Grounded 2026-10-24: cards/page.tsx reads no searchParams and its two order buttons link to plain '/cards/order' (lines 30 and 51), while cards/order/page.tsx passes cleanRef(params.ref) to the order view (line 17) — git show 2bfd888ef:apps/web/src/app/cards/page.tsx and 2bfd888ef:apps/web/src/app/cards/order/page.tsx (local clone, commit 2026-10-23).
- Owner: agent: give /cards its own share image and alt text, and carry ?ref= from /cards to /cards/order and into the pay links, on a branch. Phill: merge and production deploy, because production is his.
- Customer sees: Grounded 2026-10-24: the link preview shows the title 'Living business cards | Unite Group', the description 'A business card that opens on a short film ending on your logo. See all ten editions and the signature reveal, then ask us to build yours.' and the site-wide image opengraph-image.png with alt text 'Unite-Group Nexus — glowing orange U emblem on dark navy' — python3 regex over the saved live HTML of /cards (fetched 2026-10-24 02:04 AEST). The preview shows the company emblem, not a card film.
- Failure path: A ?ref= tag on a /cards link is lost when the visitor clicks through to order, so we cannot tell which share brought them. The generic emblem preview gives people little reason to tap. A mistyped link lands on the founder login (step 28).

### Step 3: System: the bare domain sends a signed-out visitor to the founder login (system; known)

- Pieces: L06-root-front-door, L02-home-public-root, L05-root-route-redirect, L02-proxy-public-allowlist, L05-proxy-public-paths, L02-page-founder-login-indexing, L05-route-auth-login, L02-canonical-host
- Check: Manual, not scheduled: https://unite-group.in/ must answer 200 with the public landing page for a signed-out visitor. Grounded 2026-10-24: it answered '307 https://unite-group.in/auth/login?redirectTo=%2F', and https://www.unite-group.in/ answered '307 https://unite-group.in/' — curl -s -m 20 -w '%{http_code} %{redirect_url} %{size_download}B' (fetched 2026-10-24 02:04 AEST). Grounded 2026-10-24: page.tsx sends a signed-in user to /founder/command-centre (line 11) and everyone else to /auth/login (line 14); proxy.ts EXACT_PUBLIC_FILES (lines 71-80) lists /grow, /cards and /cards/order but not '/' — git show 2bfd888ef:apps/web/src/app/page.tsx and 2bfd888ef:apps/web/src/proxy.ts (local clone, commit 2026-10-23).
- Owner: agent: build the public '/' under the D-root default on a branch, with a test that a signed-out request gets 200 and a signed-in one still reaches the command centre. Phill: merge and production deploy, because production is his.
- Customer sees: Grounded 2026-10-24: a page titled 'Unite-Group Nexus' holding the founder sign-in form, with no noindex tag — curl https://unite-group.in/auth/login and a python3 count on the saved HTML (fetched 2026-10-24 02:04 AEST). Grounded 2026-10-24: the spec's adopted default (D-root, reversible) is that '/' becomes the public landing page for signed-out visitors, a signed-in Phill still lands on the command centre, and /auth/login stays at its route behind a small link — Wiki/customer-capability-inventory-2026-10-23.md line 527 (2026-10-24).
- Failure path: Every visitor who types the domain, or follows the sitemap's home entry, meets a login wall and leaves without hearing about cards or websites. Search engines are offered the login page as the home page, because it carries no noindex.

### Step 4: Home page positions 1, 2 and 4 to 8: hero, pillars, how it works, proof, answers, contact band, footer (system; unknown)

- Pieces: L02-home-position-map, L02-home-pos1-hero, L02-home-pos2-pillars, L02-top-nav-pillar-dropdown, L04-home-p1-hero-copy, L04-home-p2-pillars-copy, L03-hero-3d-structure, L03-approved-design-baseline, L05-landing-page-route, L02-home-pos4-how-it-works, L02-home-pos5-proof, L02-home-pos6-answers, L02-home-pos7-contact-band, L02-home-pos8-footer, L04-home-p4-how-it-works-copy, L04-home-p5-proof-copy, L04-home-p6-answers-copy, L04-home-p7-contact-band-copy, L04-home-p8-footer-copy, L01-proof-inventory
- Check: NONE
- Owner: Phill: choose one home-page map and approve the hero line and the public name, because the two maps change which sections exist and the look and order are his call. Agent: then build each chosen position on a branch with a browser check per position.
- Customer sees: Nothing yet: the positions are not built, because '/' goes to the login (step 3). lead: the register records two competing maps, the design brief's 'Hero, Four pillars, Living cards strip, How it works, Proof, Answers, Contact band, Footer' and the Google Business Profile page's 'top bar, Hero, one section per pillar, Proof, Answers, About, Contact, Footer' — register L02-home-position-map (24/10/2026).
- Failure path: Until a map is chosen and built, the visitor gets no explanation of what we sell, no proof and no way to ask a question from the home page.

### Step 5: Home position 3, the living-cards strip, hands the visitor to /cards (system; unknown)

- Pieces: L02-home-pos3-living-cards-strip, L04-home-p3-cards-strip-copy, L03-living-card-strip-visual, L01-card-price-parity
- Check: NONE
- Owner: agent: build the strip on a branch with its prices read from CARD_TIERS rather than typed again, plus a test that its button lands on /cards with 200. Phill: merge and production deploy, because production is his.
- Customer sees: Nothing yet: the strip is not built. Grounded 2026-10-24: /cards itself shows no price (0 '$249' and 0 '$449'); the prices appear only on /cards/order, set in CARD_TIERS — python3 count on the saved live HTML of /cards (fetched 2026-10-24 02:04 AEST) and git show 2bfd888ef:apps/web/src/app/cards/order/order-view.tsx lines 10-25 (local clone, commit 2026-10-23).
- Failure path: With no strip, a home-page visitor never learns the card exists. If the strip types its own prices, they can drift from the order page.

### Step 6: The /cards showroom: the visitor watches the editions and chooses one (customer; known)

- Pieces: L06-cards-showroom-ctas, L05-route-cards, L04-cards-showroom-copy, L04-ai-label-card-tiles, L01-claim-card-features, L03-live-card-contrast-defects, L03-reduced-motion-and-fallbacks, L05-page-weight-media
- Check: Manual, not scheduled: /cards must answer 200 and show every edition with an AI label and a working 'Choose this' link, and every button must reach 4.5:1 contrast. Grounded 2026-10-24: /cards answered 200; its saved HTML holds 11 video elements, 11 links to /cards/order?edition=, 2 links to /cards/order, 13 'AI-generated' strings and 0 links to /grow — curl and a python3 count on the saved live HTML (fetched 2026-10-24 02:04 AEST). Grounded 2026-10-24: white text on the hero button colour #e55a2b computes to 3.60:1 and on its hover colour #cf4b1f to 4.49:1, under the 4.5:1 bar the register sets for this 15 px text — WCAG relative-luminance formula run in python3 on the classes served in the live /cards HTML (fetched 2026-10-24 02:04 AEST).
- Owner: agent: change the 'Get your own card' fill to #b8431c (5.44:1) and add a committed browser check of this page, on a branch. Phill: merge and production deploy, because production is his.
- Customer sees: Grounded 2026-10-24: the heading 'A business card that opens like a film and ends on your logo.', the promise 'One link or QR code. It plays a short opener, then shows your details, saves to contacts in one tap, and links to your businesses.', three steps 'Pick an opener', 'Send your details' and 'Approve a proof', a 'Ten editions' grid and the note 'Every example ends on the Unite Group logo. Yours ends on your own. Each clip is AI-generated in Higgsfield' — git show 2bfd888ef:apps/web/src/app/cards/page.tsx lines 16-20, 43-47 and 68-70 (local clone, commit 2026-10-23).
- Failure path: Low-vision visitors struggle to read the orange 'Get your own card' buttons. The page states no price, so a visitor must click through to learn it, and it offers no route to websites (/grow).

### Step 7: Handover from /cards to the order page, carrying the chosen edition (system; known)

- Pieces: L06-field-opener-picker, L06-attribution-params, L05-route-cards-order
- Check: Manual, not scheduled: /cards/order?edition=forge must answer 200 with the forge edition preselected. Grounded 2026-10-24: it answered 200 (27637 bytes); the forge radio is checked and 'Preselected' appears once — curl and a python3 count on the saved live HTML (fetched 2026-10-24 02:04 AEST). Grounded 2026-10-24: each tile's 'Choose this' links to /cards/order?edition=<name> (edition-tile.tsx lines 71-76), and the order page resolves it with resolveEdition(params.edition)?.name ?? null (order/page.tsx line 17) — git show 2bfd888ef:apps/web/src/app/cards/edition-tile.tsx and 2bfd888ef:apps/web/src/app/cards/order/page.tsx (local clone, commit 2026-10-23).
- Owner: agent: put this handover in a committed browser test with a red control (break the parameter on purpose and watch the test fail), on a branch. Phill: merge, because merge is his.
- Customer sees: Grounded 2026-10-24: the order page opens with their edition already ticked among 11 edition choices and marked 'Preselected' — python3 count on the saved live HTML of /cards/order?edition=forge (fetched 2026-10-24 02:04 AEST).
- Failure path: An unknown or misspelt edition name resolves to nothing, so no edition is ticked and the visitor must pick again. The pick lives only in the enquiry form; it is not carried into the pay buttons (step 10).

### Step 8: The order page: two tiers, their prices and the pay buttons (customer; known)

- Pieces: L06-cards-order-tier-block, L01-card-ready-made-249, L01-card-made-for-you-449, L01-card-price-parity, L04-cards-order-copy, L04-price-gst-abn-wording, L01-company-abn-display, L07-stripe-card-payment-links, L05-route-cards-order, L02-page-cards-order, L04-made-for-you-sample-film, L02-jsonld-product-offer-cards
- Check: Manual, not scheduled: /cards/order must answer 200 with data-state orders-online, both tiers and two buy.stripe.com links. Grounded 2026-10-24: it answered 200 (27595 bytes); its saved HTML holds data-state orders-online 1 and orders-offline 0, data-tier 'ready' and 'custom', 2 buy.stripe.com links, '$249' and '$449', 'One-off price, GST included', 'ABN pending', 0 'refund', 0 video elements and 0 JSON-LD blocks — curl and a python3 count (fetched 2026-10-24 02:04 AEST). Grounded 2026-10-24: a tier renders only when stripePaymentLink() accepts its env link, STRIPE_PAYMENT_LINK_CARD_READY or STRIPE_PAYMENT_LINK_CARD_CUSTOM (lines 10-32); otherwise the 'NOT ONLINE YET' block shows (lines 71-79) — git show 2bfd888ef:apps/web/src/app/cards/order/order-view.tsx (local clone, commit 2026-10-23).
- Owner: Phill: set COMPANY_ABN in Vercel production and redeploy, because the footer shows 'ABN pending' beside 'GST included' and env values and production are his. Agent: add Product and Offer structured data and a labelled sample film for the $449 tier, on a branch.
- Customer sees: Grounded 2026-10-24: 'Ready-made' at $249 ('Pick one of the ten card films below. It ends on your logo and details.') and 'Made for you' at $449 ('We make a film for your business. You approve a private proof before it goes live.'), the line 'One-off price, GST included. No subscription. Pay securely with Stripe.', the buttons 'Order ready-made' and 'Order made for you' (white on #b8431c, 5.44:1 by the same python3 formula), 'Prefer to talk first? Send your details and we'll call you.' and a footer naming Unite-Group Nexus Pty Ltd with 'ABN pending' — git show 2bfd888ef:apps/web/src/app/cards/order/order-view.tsx lines 10-25, 53, 60-66, 83 and 90-92, and 2bfd888ef:apps/web/src/lib/legal/company.ts line 9 (local clone, commit 2026-10-23).
- Failure path: If either env link is missing or is not a buy.stripe.com URL at build time, that tier silently disappears; with both missing the page says 'We're not taking orders online yet' and charges nothing. 'ABN pending' shows whenever COMPANY_ABN is unset, blank or fails the checksum, and a new value needs a redeploy because the page reads it at build time (company.ts lines 4-7 and 29-33). The $449 buyer sees no sample film before paying.

### Step 9: Order terms at the point of purchase: refunds, revisions, turnaround, hosting and licence (customer; unknown)

- Pieces: L06-order-terms-at-purchase, L01-card-order-terms, L04-order-terms-wording, L01-legal-pages, L08-client-terms, L08-refunds, L10-legal-tax-and-merchant-authority
- Check: NONE
- Owner: Phill: set the refund rule, the number of revisions, the turnaround, how long the card stays hosted and the film licence, with a legal read, because these are money and business promises. Agent: then publish them as /cards/terms, link them beside both pay buttons and add a check that the link answers 200.
- Customer sees: Grounded 2026-10-24: the order page mentions no refund (0 'refund') and links only the general Terms in its footer; the Terms page ('Last updated 20 June 2026') contains 0 'refund', 0 'payment' and 0 'deliver' — python3 count on the saved live HTML of /cards/order and /terms-of-service (fetched 2026-10-24 02:04 AEST).
- Failure path: A buyer pays without knowing the refund, revision or delivery terms. If they are unhappy, neither side has a written rule to rely on.

### Step 10: Handover from the buyer to Stripe: they leave our page for the checkout (customer; partial)

- Pieces: L06-opener-pick-not-carried-to-payment, L06-stripe-card-checkouts, L01-card-checkout-merchant-carsi, L04-stripe-checkout-and-receipt-copy, L06-international-buyer-currency
- Check: Manual, not scheduled: each pay button must open the matching Stripe link and carry the edition and ref as client_reference_id. Grounded 2026-10-24: the pay links carry 0 client_reference_id on /cards/order and on /cards/order?edition=forge, because the buttons use href={t.link} unchanged — python3 count on the saved live HTML (fetched 2026-10-24 02:04 AEST) and git show 2bfd888ef:apps/web/src/app/cards/order/order-view.tsx lines 60-66 (local clone, commit 2026-10-23). The buy.stripe.com pages were deliberately not opened, so as to add no views or sessions to the live account.
- Owner: agent: append client_reference_id=<edition>__<ref> to both links on a branch, with a test. Phill: merge and production deploy, and the links themselves in the CARSI Stripe account, because production and the account are his.
- Customer sees: Grounded 2026-10-24: the wiki records Phill's answer of 2026-10-24 that both card links charge under CARSI Pty Ltd, the Stripe account linked to his bank account, 'already set up with a message and everything': 'Settled, not a blocker and not a build item' — Wiki/living-business-cards-offer-2026-10-23.md line 339 (2026-10-24). lead: the same page records a snapshot of both live-mode checkouts showing 'CARSI Pty Ltd', A$249.00 and A$449.00 and the fields email, full name, business name, cardholder name, country and phone number, with no field for the opener, logo or delivery details — Wiki/living-business-cards-offer-2026-10-23.md lines 333 and 344 (24/10/2026).
- Failure path: The edition the buyer ticked, and any ref, are lost at this handover, so a paid order cannot be matched to a film without emailing the buyer. Buyers outside Australia see AUD only. lead: a kit note records a 23/10/2026 decision for US$249 and US$449 outside Australia and New Zealand that is not built — register L06-international-buyer-currency (24/10/2026).

### Step 11: Checkout: the buyer pays, the card is declined, or they leave (customer; unknown)

- Pieces: L06-stripe-card-checkouts, L06-checkout-declined-card, L06-checkout-abandoned
- Check: NONE
- Owner: Phill: create test-mode copies of both links in the CARSI Stripe account, or approve one real purchase followed by a refund, because the account and the money are his. Agent: then walk pay, a declined card (Stripe's decline test card) and abandon on a preview, and record what each shows.
- Customer sees: Not observed: the checkout has never been walked end to end. Grounded 2026-10-24: neither pay href on /cards/order contains 'test_' — python3 count on the saved live HTML (fetched 2026-10-24 02:04 AEST). lead: the wiki records both checkouts showing 'Payment mode: Live mode. Test data not accepted.' — Wiki/living-business-cards-offer-2026-10-23.md line 333 (24/10/2026).
- Failure path: What a buyer sees on a declined card or a dropped connection was not observed (model knowledge, unverified: Stripe keeps them on its page with an error). An abandoned checkout leaves no trace in our systems. Grounded 2026-10-24: stripe_events has never held a checkout.session event (0 rows) — Supabase MCP execute_sql, aggregates only, project lksfwktwtmyznckodsau (live 2026-10-24).

### Step 12: After payment: the buyer is told what happens next (system; partial)

- Pieces: L06-after-payment-confirmation, L04-stripe-checkout-and-receipt-copy
- Check: NONE
- Owner: Phill: confirm or set the after-payment message, or a redirect to our own page, on both links in the CARSI Stripe account, because the account is his. Agent: build /cards/thanks, or the intake page the draft pitch proposes, if a redirect is chosen.
- Customer sees: Grounded 2026-10-24: we have no page of our own after payment; outside the signed-in (founder) and (auth) route groups, the only app files matching thank, success, confirm or receipt are a bookkeeper receipts dry-run route and its test, and app/cards holds only the showroom, order page, order view, enquiry form, edition tile, editions list and a test — git ls-tree -r --name-only 2bfd888ef -- apps/web/src/app (local clone, commit 2026-10-23). lead: the wiki records Phill saying the checkout is 'already set up with a message and everything'; the message itself was not seen — Wiki/living-business-cards-offer-2026-10-23.md line 339 (24/10/2026).
- Failure path: If the message is generic, the buyer is not told to send a logo, to expect a proof or how long it takes, and may email or dispute the charge. Grounded 2026-10-24: the draft pitch proposes sending the buyer on to /cards/order/intake?session_id={CHECKOUT_SESSION_ID}, and its grill has not run — Pitches/01-card-order-backend.md, 'Thinnest end-to-end path' item 3 (2026-10-24).

### Step 13: Handover from Stripe to the buyer: the receipt (system; unknown)

- Pieces: L06-payment-receipt-and-founder-notice, L01-gst-status-card-merchant, L04-stripe-checkout-and-receipt-copy, L10-legal-tax-and-merchant-authority
- Check: NONE
- Owner: Phill: turn on automatic receipts in the CARSI Stripe account (settled as the card merchant) and have the bookkeeper confirm the GST wording they carry, because the account and the tax wording are his.
- Customer sees: Not observed: no receipt has been seen. Grounded 2026-10-24: the order page promises 'One-off price, GST included', and the wiki keeps the GST wording as its own open item ('question 7 stays open on its own'), separate from the settled merchant — git show 2bfd888ef:apps/web/src/app/cards/order/order-view.tsx line 53 (local clone, commit 2026-10-23) and Wiki/living-business-cards-offer-2026-10-23.md line 339 (2026-10-24).
- Failure path: If automatic receipts are off, the buyer has no record of paying and may ask their bank. lead: the receipt and notification settings in the CARSI account have not been seen by any session — register L06-payment-receipt-and-founder-notice (24/10/2026).

### Step 14: Handover from Stripe to our system: the payment event reaches the webhook and stripe_events (system; partial)

- Pieces: L06-card-order-record-and-webhook, L07-stripe-webhook-ledger, L01-card-sales-record, L11-stripe-card-sales-measurement
- Check: Partial: a read-only count of stripe_events by type shows whether card payments arrive; no test sends a signed checkout.session.completed. Grounded 2026-10-24: stripe_events holds 23 rows, 0 of them checkout.session events, the latest dated 2026-10-14 — Supabase MCP execute_sql, aggregates only, project lksfwktwtmyznckodsau (live 2026-10-24). Grounded 2026-10-24: the route verifies the Stripe signature and stores the event with 'NO domain dispatch yet', reads one STRIPE_WEBHOOK_SECRET, answers 503 'webhook not configured' without it and 400 'missing signature' — git show 2bfd888ef:apps/web/src/app/api/webhooks/stripe/route.ts lines 1-7, 20-23 and 26-27 (local clone, commit 2026-10-23).
- Owner: Phill: register the endpoint in the CARSI Stripe account for checkout.session.completed and put its signing secret in Vercel production, because the account and the secret are his. Agent: build the card-order handler with a red control, on a branch.
- Customer sees: Nothing; this handover is invisible to the buyer.
- Failure path: No card payment has ever reached the ledger, so a paid order exists only inside Stripe. lead: which Stripe account the existing endpoint listens to is unproven — Pitches/01-card-order-backend.md, evidence row 4 (24/10/2026). If the secret is missing the route answers 503 and nobody is told.

### Step 15: Handover to Phill: a paid order is recorded and he is told (system; unknown)

- Pieces: L07-stripe-payment-to-fulfilment-handover, L08-payment-to-onboarding-trigger, L09-notify-alert-channel, L10-advertised-equals-shipped, L06-payment-receipt-and-founder-notice
- Check: NONE
- Owner: Phill: choose the alert channel and put its webhook in Vercel production, and turn on all-payment emails in the CARSI Stripe account, because the secret and the account are his. Agent: build the card_orders record and the alert from the draft pitch, after its grill.
- Customer sees: Nothing directly; the buyer waits. Grounded 2026-10-24: the webhook stores events with 'NO domain dispatch yet', so no order record or alert follows a payment — git show 2bfd888ef:apps/web/src/app/api/webhooks/stripe/route.ts lines 1-7 (local clone, commit 2026-10-23). Grounded 2026-10-24: the draft pitch says 'The first sale would be found by Phill reading a Stripe email' — Pitches/01-card-order-backend.md, 'Problem' (2026-10-24).
- Failure path: A paid order sits unseen until Phill happens to read a Stripe email, and the buyer hears nothing. lead: notify() reaches nobody, because SLACK_WEBHOOK_URL is missing in production and user_settings has 0 rows — register L09-notify-alert-channel (24/10/2026).

### Step 16: Handover from the buyer to us after payment: logo, colours, details, links and opener (customer; unknown)

- Pieces: L06-post-payment-intake, L08-card-order-fulfilment, L01-claim-card-ends-on-your-logo
- Check: NONE
- Owner: Phill: decide the intake process and who runs it, because it is a business process and a promise. Agent: build an intake page keyed to the paid order, or an email template, on a branch.
- Customer sees: Grounded 2026-10-24: /cards promises step 2, 'Send your details: Your logo, colours, contact details and the businesses you want linked.', yet the order page has 0 file inputs and app/cards has no intake route — git show 2bfd888ef:apps/web/src/app/cards/page.tsx lines 16-20 and git ls-tree 2bfd888ef (local clone, commit 2026-10-23), and a python3 count on the saved live HTML of /cards/order (fetched 2026-10-24 02:04 AEST).
- Failure path: After paying, the buyer has nowhere to send a logo, and we have no contact for them except Stripe's record. lead: a kit setup page with a logo upload exists only in a Mini worktree (showpiece-business-card-4a0e4b), with its payment switched off — register L06-post-payment-intake (24/10/2026).

### Step 17: Production: the card film is made (a Ready-made end card, or a Made-for-you film) (agent; unknown)

- Pieces: L01-claim-film-quality-bar, L04-made-for-you-sample-film, L04-card-film-assets-and-rights, L10-generation-brief-lock
- Check: NONE
- Owner: Phill: approve any paid generation and judge each film against the reference bar, because spend and final visual acceptance are his. Agent: write the per-order production runbook and render the Ready-made end card on our own compute.
- Customer sees: Nothing until the proof. Grounded 2026-10-24: 11 .mp4 files sit under apps/web/public/cards/media — git ls-tree -r --name-only 2bfd888ef -- apps/web/public/cards/media (local clone, commit 2026-10-23). Grounded 2026-10-24: the generation brief lock is 'built 24/10, not enabled' — Wiki/nexus-os.md line 26 (2026-10-24).
- Failure path: There is no runbook, per-order brief or render step, so each order would be improvised. lead: the $449 folder holds one animatic and an empty renders folder, so no Made-for-you film exists yet — register L04-made-for-you-sample-film (24/10/2026).

### Step 18: Handover from us to the buyer: the private proof, and their approval (agent; unknown)

- Pieces: L08-design-approval, L08-client-portal
- Check: NONE
- Owner: Phill: choose how buyers approve a proof, because it is a production decision. Agent: build a signed, expiring proof link with an approval record, on a branch.
- Customer sees: Grounded 2026-10-24: /cards promises 'We build your card and send you a private link to check before anything goes live.' and the $449 tier says 'You approve a private proof before it goes live.', yet app/cards has no proof route — git show 2bfd888ef:apps/web/src/app/cards/page.tsx lines 16-20, 2bfd888ef:apps/web/src/app/cards/order/order-view.tsx lines 10-25 and git ls-tree 2bfd888ef (local clone, commit 2026-10-23).
- Failure path: The promised proof cannot be sent, so either the card goes live unapproved or the buyer waits. lead: the only client approval ever issued expired unanswered on 27/06/2026, and /clients/... approval links answer 307 to the login — register L08-design-approval (24/10/2026).

### Step 19: Handover from us to the buyer: the live card, its link and QR code, and save to contacts (agent; unknown)

- Pieces: L01-claim-card-features, L06-living-card-referral-loop, L08-card-order-fulfilment
- Check: NONE
- Owner: Phill: approve the host for delivered cards and its DNS, because the domain account and production are his. Agent: build the card page with a save-to-contacts file and a link back to /cards/order?ref=, and test it on a real phone.
- Customer sees: Not built. Grounded 2026-10-24: https://card.unite-group.ink/ answered 404 — curl -s -m 20 -w '%{http_code} %{redirect_url} %{size_download}B' (fetched 2026-10-24 02:04 AEST). Grounded 2026-10-24: apps/web contains no reference to unite-group.ink (a search for 'unite-group.ink' and 'card.unite' found none, while the control search for 'unite-group.in' matched files) — git grep over apps/web at 2bfd888ef (local clone, commit 2026-10-23). lead: the card kit names card.unite-group.ink as the intended host — register L06-living-card-referral-loop (24/10/2026).
- Failure path: The buyer paid for 'One link or QR code' that 'saves to contacts in one tap' and receives nothing to share. lead: each delivered card is meant to carry a link back to our order page, so the referral loop cannot start either — register L06-living-card-referral-loop (24/10/2026).

### Step 20: Handover from the buyer to us after the sale: a question, a change or a refund request (customer; partial)

- Pieces: L08-support-channel, L01-contact-channel, L06-contact-mailbox, L07-inbound-business-email, L08-refunds, L06-sending-domain-auth, L07-email-domain-authentication
- Check: Partial: DNS reads and a page count show where a buyer can write; nobody has tested that a message is read and answered. Grounded 2026-10-24: the order page has 0 mailto: and 0 tel: links, and the privacy page names contact@unite-group.in 12 times — python3 count on the saved live HTML (fetched 2026-10-24 02:04 AEST). Grounded 2026-10-24: MX answered '1 smtp.google.com.', the apex has 1 TXT record and none starting v=spf1 (control: google.com has 1), and _dmarc answered 'v=DMARC1; p=none;' — dig MX, TXT and _dmarc TXT for unite-group.in (live 2026-10-24).
- Owner: Phill: name who reads contact@unite-group.in and the reply time, and add an SPF record, because DNS is an account action. Agent: put the address and the reply time on the order page and the thank-you, on a branch.
- Customer sees: A buyer must find contact@unite-group.in inside the privacy policy; the order page offers no email or phone link, and the Terms say nothing about refunds (step 9).
- Failure path: A buyer who cannot reach us may dispute the charge with their bank. Our replies may land in spam, because the domain has no SPF record and DMARC only monitors (p=none) (model knowledge, unverified).

### Step 21: Handover from the visitor to us: the 'talk first' enquiry posts to /api/leads and lands in crm_leads (customer; partial)

- Pieces: L06-cards-enquiry-form, L06-api-leads-route, L07-crm-lead-capture-api, L06-crm-leads-table, L06-field-name-and-email, L06-field-phone-and-call-promise, L06-field-marketing-consent-and-unsubscribe, L06-spam-and-abuse-protection, L06-lead-capture-failure-paths, L04-form-microcopy, L08-enquiry-intake-form
- Check: Partial: the code paths are known and a read-only row count shows use; no enquiry has been submitted end to end. Grounded 2026-10-24: crm_leads holds 0 rows — Supabase MCP execute_sql, aggregates only, project lksfwktwtmyznckodsau (live 2026-10-24). Grounded 2026-10-24: the form posts first_name, email, phone, company, interests 'living-card:<edition>', message, referral_source 'cards:<ref>', marketing_consent and business_key 'unite-cards' to /api/leads (enquiry-form.tsx lines 13-28 and 38); the route answers 500 'Lead capture unavailable' when FOUNDER_USER_ID is unset, 400 for a bad body, a missing first_name or an invalid email, inserts into crm_leads with source 'website_form', answers 500 'Failed to capture lead' on a failed insert and 201 on success — git show 2bfd888ef:apps/web/src/app/cards/order/enquiry-form.tsx and 2bfd888ef:apps/web/src/app/api/leads/route.ts lines 153-210 and 253 (local clone, commit 2026-10-23).
- Owner: Phill: approve one labelled test enquiry on production, because it writes to the production database. Agent: then submit it, read the row back, and add a committed test with a red control.
- Customer sees: Grounded 2026-10-24: on success 'Thanks, we have your request.' and 'We will email you to talk through your card. Nothing has been charged.'; on an error 'Something went wrong. Please try again.' or the API's own message; with no connection 'Could not reach us. Check your connection and try again.' — git show 2bfd888ef:apps/web/src/app/cards/order/enquiry-form.tsx lines 48-58 (local clone, commit 2026-10-23).
- Failure path: If FOUNDER_USER_ID is unset in production, every enquiry fails with 'Lead capture unavailable' and nobody is told; whether it is set was not checked, because env values are never read. Grounded 2026-10-24: the proxy rate-limits each request before auth and answers 429 past the limit, and the leads route carries no captcha or honeypot — git show 2bfd888ef:apps/web/src/proxy.ts lines 114-128 and 2bfd888ef:apps/web/src/app/api/leads/route.ts (local clone, commit 2026-10-23). No enquiry has ever been stored, so the path is unproven on production.

### Step 22: Handover from the system to Phill: a new-enquiry alert (system; unknown)

- Pieces: L06-founder-new-lead-alert, L07-crm-new-lead-alert, L08-new-enquiry-alert, L09-new-lead-alert, L06-founder-leads-inbox, L06-overnight-digest-lead-count
- Check: NONE
- Owner: Phill: choose the channel the alert goes to and put its webhook in Vercel production, because the secret and the account are his. Agent: call the alert from /api/leads after a successful insert, with a test that fails when the call is removed.
- Customer sees: Nothing directly; the visitor waits for a reply. Grounded 2026-10-24: a case-insensitive search of the leads route for notify, telegram, slack, sendgrid, resend, sendMail and webhook found 0 matches, while the control search for 'crm_leads' found 3 — grep over git show 2bfd888ef:apps/web/src/app/api/leads/route.ts (local clone, commit 2026-10-23).
- Failure path: An enquiry lands silently in crm_leads and is seen only if Phill opens the CRM. lead: the shared notify() path reaches nobody today — register L09-notify-alert-channel (24/10/2026).

### Step 23: Handover from us to the visitor: the first reply (agent; unknown)

- Pieces: L06-follow-up-email-to-lead, L06-thank-you-messages, L01-claim-enquiry-follow-up, L04-follow-up-email-copy, L06-drip-follow-up, L07-sendgrid-email-sending, L06-booking-and-call-back
- Check: NONE
- Owner: Phill: decide call or email, who sends it and within what time, because it is a promise to customers. Agent: then make both lines of copy agree, write the reply template and add a check that every lead older than the promised time has a reply logged.
- Customer sees: Grounded 2026-10-24: the order page says 'Prefer to talk first? Send your details and we'll call you.' but the thank-you says 'We will email you to talk through your card.' — git show 2bfd888ef:apps/web/src/app/cards/order/order-view.tsx line 83 and enquiry-form.tsx line 58 (local clone, commit 2026-10-23). Grounded 2026-10-24: the route enrols a lead in a drip only when the body carries drip_campaign_id and consent (route.ts lines 238-251), and the card form sends no drip_campaign_id (enquiry-form.tsx lines 13-28) — git show 2bfd888ef (local clone, commit 2026-10-23).
- Failure path: No reply is sent automatically and none is scheduled, so the visitor waits on someone noticing the lead (step 22). They were told two different things, so either reply surprises them.

### Step 24: A website buyer reaches /grow, the only page that sells websites (customer; known)

- Pieces: L06-offer-ladder-cross-links, L02-page-grow-packages, L05-route-grow, L01-grow-website-found, L06-grow-ctas, L06-grow-pay-buttons, L07-stripe-grow-payment-links, L04-grow-copy
- Check: Manual, not scheduled: /grow must answer 200, be in the sitemap and be linked from the public pages. Grounded 2026-10-24: /grow answered 200 (40582 bytes); its saved HTML has 0 buy.stripe.com links, 0 'Start' buttons, 5 links to #audit, 'Free audit first', 'excluding GST', 'in days, not months' and 0 links to /cards; /cards, /cards/order and the Terms page have 0 links to /grow, the only link to it among the saved pages sits in privacy policy section 10, and the sitemap omits /grow — curl and a python3 count on the saved live HTML (fetched 2026-10-24 02:04 AEST). Grounded 2026-10-24: a package's 'Start' button renders only when its pay link exists (page.tsx lines 108-112), and Website + Found reads STRIPE_PAYMENT_LINK_WEBSITE_FOUND (packages.ts lines 30-43) — git show 2bfd888ef:apps/web/src/app/grow/page.tsx and 2bfd888ef:apps/web/src/app/grow/packages.ts (local clone, commit 2026-10-23).
- Owner: agent: link /grow from /cards, the order page and the future home page, and add it to the sitemap, on a branch. Phill: merge and production deploy, and the website prices and pay link, because production, money and the Stripe account are his.
- Customer sees: Grounded 2026-10-24: a page titled 'Local business growth: websites, Google profile and AI search | Unite Group' listing Website + Found ('5-page website with chat and lead capture, hosting and care', $2,495 setup and $497 a month in packages.ts), prices marked excluding GST, the promise 'in days, not months', and free-audit buttons where a pay button would be — python3 count on the saved live HTML of /grow (fetched 2026-10-24 02:04 AEST) and git show 2bfd888ef:apps/web/src/app/grow/packages.ts lines 30-43 (local clone, commit 2026-10-23).
- Failure path: Few visitors can reach /grow: of the pages saved for this journey only the privacy policy links to it, the sitemap leaves it out, and '/' goes to the login. A buyer who does arrive cannot pay, and sees prices excluding GST here but 'GST included' on the card order page.

### Step 25: Handover from the website buyer to us: the free-audit request posts to /api/leads (customer; partial)

- Pieces: L06-grow-audit-form, L06-api-leads-route, L06-crm-leads-table, L01-free-ai-visibility-audit, L04-form-microcopy
- Check: Partial: the code path is known and a read-only row count shows use; no request has been submitted. Grounded 2026-10-24: the /grow form posts to /api/leads with business_key 'unite-smb' and referral_source 'grow' or 'grow:<source>' (lead-form.tsx lines 24-26 and 38), the same route as step 21 — git show 2bfd888ef:apps/web/src/app/grow/lead-form.tsx (local clone, commit 2026-10-23). Grounded 2026-10-24: crm_leads holds 0 rows — Supabase MCP execute_sql, aggregates only, project lksfwktwtmyznckodsau (live 2026-10-24).
- Owner: Phill: approve one labelled test request on production, because it writes to the production database. Agent: then submit it, read the row back and add a committed test with a red control.
- Customer sees: Grounded 2026-10-24: the button 'Get my free audit', then 'Thanks, we have your details.' and 'We will email you your free AI-visibility audit and the next steps.' — git show 2bfd888ef:apps/web/src/app/grow/lead-form.tsx lines 57-58 and 108 (local clone, commit 2026-10-23).
- Failure path: The same failures as step 21 apply (FOUNDER_USER_ID unset, a bad body, a failed insert, the rate limit), with the same silence as step 22: no alert reaches anyone.

### Step 26: Handover from us to the website buyer: the promised free AI-visibility audit (agent; unknown)

- Pieces: L06-free-audit-delivery, L01-free-ai-visibility-audit, L04-grow-copy
- Check: NONE
- Owner: Phill: decide whether the audit is manual or automated and how fast it is delivered, because it is a promise to customers. Agent: build an audit producer that needs no paid credential, on a branch.
- Customer sees: Grounded 2026-10-24: outside tests, the strings 'ai-visibility' and 'free audit' appear only in the /grow page, its lead form and privacy section 10, so a search for them finds no code that produces or sends an audit — git grep -i over apps/web/src at 2bfd888ef (local clone, commit 2026-10-23).
- Failure path: The buyer was promised an audit by email and nothing produces one, so our first contact breaks a promise.

### Step 27: The website buyer pays for a new website or an update (when offered) (customer; unknown)

- Pieces: L01-offer-new-website-standalone, L02-subpillar-ai-website, L08-project-brief-capture, L08-scope-and-quote-sow, L08-contract-signature, L08-deposit-payment-link, L08-hour1-provisioner, L08-client-record, L08-client-journey-runbook, L09-client-site-hosting-pipeline, L10-client-site-go-live-authority, L01-offer-website-update, L06-website-update-offer, L02-subpillar-managed-updates, L08-website-update-delivery, L10-advertised-equals-shipped
- Check: NONE
- Owner: Phill: set the new-website and update offers and their fees, and decide when they move from coming to sold, because prices and offers are his. Agent: write both runbooks (journeys 1 and 2) and mark the offer as coming on /grow until every step is known.
- Customer sees: Grounded 2026-10-24: no website can be bought on the site (0 pay links on /grow, step 24), and the wiki records that 'no website-only offer exists' — Wiki/living-business-cards-offer-2026-10-23.md line 171 (2026-10-24). Grounded 2026-10-24: the charter rule is 'If a step is unknown, the purchase is not offered yet; it is shown as coming.' — Wiki/website-operating-system-charter-2026-10-24.md line 26 (2026-10-24).
- Failure path: The page shows fixed prices and 'in days, not months' for a service whose delivery has not been timed and cannot be bought, and nothing on it says coming (0 'coming' and 0 'soon' in the saved /grow HTML). A buyer who asks is handled by hand, with no runbook.

### Step 28: A visitor follows a broken, old or mistyped link (customer; known)

- Pieces: L05-not-found-behaviour, L05-proxy-public-paths, L02-proxy-public-allowlist
- Check: Manual, not scheduled: an unknown public path must answer 404 with a page that leads to /cards. Grounded 2026-10-24: /this-page-does-not-exist-2026 answered '307 https://unite-group.in/auth/login?redirectTo=%2Fthis-page-does-not-exist-2026' — curl -s -m 20 -w '%{http_code} %{redirect_url} %{size_download}B' (fetched 2026-10-24 02:04 AEST). Grounded 2026-10-24: app/not-found.tsx exists, with 'Page Not Found' and a 'Back to Home' link to '/' — git show 2bfd888ef:apps/web/src/app/not-found.tsx (local clone, commit 2026-10-23).
- Owner: agent: let unknown public paths reach a branded 404 that links to /cards and /grow, with a test, on a branch. Phill: merge and production deploy, because production is his.
- Customer sees: Grounded 2026-10-24: the founder login page instead of a page-not-found message, with the lost path kept in redirectTo — curl -s -m 20 -w '%{http_code} %{redirect_url} %{size_download}B' https://unite-group.in/this-page-does-not-exist-2026 (fetched 2026-10-24 02:04 AEST).
- Failure path: The visitor thinks the site is private or broken and leaves. The 404 page never shows to a signed-out visitor, and its 'Back to Home' button would lead to '/', which also goes to the login.

### Step 29: The site is down, or a page crashes (system; partial)

- Pieces: L05-global-error-page, L05-loading-error-public-routes, L09-uptime-monitor, L09-post-promote-smoke-check, L09-client-error-capture, L09-production-environment, L09-rollback-path, L09-health-endpoint, L09-notify-alert-channel
- Check: Partial: /api/health can be probed by hand; nothing found probes it or the funnel pages on a schedule. Grounded 2026-10-24: /api/health answered 200 with {"status":"ok","timestamp":"2026-10-23T16:04:54.948Z","connections":{"supabase":"ok"},"integrations":{"google":true,"xero":true,"social":["linkedin","youtube"]}} — curl -s -m 20 https://unite-group.in/api/health (fetched 2026-10-24 02:04 AEST). Grounded 2026-10-24: a case-insensitive search of apps/web and .github for uptimerobot, betteruptime, checkly, pingdom, cronitor and statuspage matched only an issues file, a status-page skill note, and the founder nexus-status page and its test (in the page the match is the function name NexusStatusPage), and no workflow (control: 'playwright' matched .github/workflows/ci.yml) — git grep at 2bfd888ef (local clone, commit 2026-10-23). Vendor consoles and Mini jobs were not searched.
- Owner: agent: a scheduled read-only probe of /api/health, /cards and /cards/order that alerts the chosen channel, plus a branded public error page with honest copy, on a branch. Phill: merge, any paid monitor and any production rollback, because spend and production are his.
- Customer sees: Grounded 2026-10-24: a crash shows an unbranded page reading 'Something went wrong!', 'Our team has been notified and will look into it.' and 'Reload Page', while the code only reports to the console and Vercel Logs, with no Sentry (its own comment) — git show 2bfd888ef:apps/web/src/app/global-error.tsx lines 19-20, 50, 57 and 74 (local clone, commit 2026-10-23). What a visitor sees during a full outage was not observed.
- Failure path: The page tells the visitor we have been notified when nobody has. An outage is found only when Phill or a buyer notices. lead: two READY rollback candidates exist (builds of f6a691f5c and a07f49a1c), but no timed rollback drill was found — register L09-rollback-path (24/10/2026).

### Step 30: Measurement: we count visits, enquiries and card sales (system; known)

- Pieces: L06-conversion-measurement, L11-vercel-web-analytics-readout, L11-enquiry-count-by-source, L11-conversion-scoreboard, L05-proxy-matcher-analytics-script, L11-stripe-card-sales-measurement
- Check: Manual, not scheduled: the analytics script must load for a signed-out visitor and the project must return a page-view count. Grounded 2026-10-24: the root layout renders <Analytics /> from @vercel/analytics/react — git show 2bfd888ef:apps/web/src/app/layout.tsx lines 7 and 29 (local clone, commit 2026-10-23). Grounded 2026-10-24: /_vercel/insights/script.js answered '307 https://unite-group.in/auth/login?redirectTo=%2F_vercel%2Finsights%2Fscript.js' — curl -s -m 20 -w '%{http_code} %{redirect_url} %{size_download}B' (fetched 2026-10-24 02:04 AEST). Grounded 2026-10-24: count_pageviews answered 400 web_analytics_not_enabled, 'Web Analytics is not enabled for this project' — Vercel MCP count_pageviews for prj_IfUuJNLjXTE8VXqEGwLAleIGhiA0, window 2026-10-01 to 2026-10-23 (live 2026-10-24). Grounded 2026-10-24: crm_leads holds 0 rows and stripe_events 0 checkout.session rows — Supabase MCP execute_sql, aggregates only, project lksfwktwtmyznckodsau (live 2026-10-24).
- Owner: Phill: enable Web Analytics on the Vercel project, because it is an account console change that may affect the bill. Agent: exclude /_vercel from the proxy matcher and build a weekly scoreboard of visits, enquiries by source and card sales, on a branch.
- Customer sees: Nothing; measurement is invisible to the visitor.
- Failure path: No visit is being counted, and no enquiry or card sale has ever been recorded, so nobody can tell which step of this journey loses buyers, and the growth loop has nothing to learn from.

## Gaps (no piece exists yet)

- Step 1: No Australian search check and no Search Console read; the sitemap omits /cards, /cards/order and /grow, and llms.txt says there is no public page.. Proposed piece: L02 Australian search-presence probe (free WebSearch plus a Search Console read, weekly) and a test that fails when a public route is missing from the sitemap or llms.txt.
- Step 2: Shared /cards links lose ?ref= on click-through and preview as the generic company emblem.. Proposed piece: L06 ref carry-through from /cards to /cards/order to the pay links, with a test; L04 /cards share image showing a card film frame, with alt text.
- Step 3: No public '/' for signed-out visitors, and the login page has no noindex.. Proposed piece: L05 public root route under the D-root default, with a signed-out 200 test and a red control; noindex on /auth/login.
- Step 4: No chosen home-page map; positions 1, 2 and 4 to 8 are not built.. Proposed piece: A one-line decision card for Phill choosing between the design-brief map and the Google Business Profile page map, then one L05 component and browser check per position.
- Step 5: No living-cards strip on the home page.. Proposed piece: L05 cards-strip component that imports CARD_TIERS for its prices, with a parity test against /cards/order.
- Step 6: The 'Get your own card' buttons fall under 4.5:1 (3.60:1 and 4.49:1), and no committed browser check walks the live funnel.. Proposed piece: One PR moving the fill to #b8431c, plus a committed e2e funnel walk from '/' to /cards to /cards/order up to the Stripe link, with a red control.
- Step 7: The edition handover is not in a committed browser test.. Proposed piece: The same e2e funnel walk asserting the preselected edition, with a planted broken parameter as its red control.
- Step 8: 'ABN pending' sits beside 'GST included'; no Product or Offer structured data; no $449 sample; nothing watches the live order page.. Proposed piece: Phill sets COMPANY_ABN; L04 Product and Offer JSON-LD; a labelled $449 sample film; a scheduled order-page watch that alerts if data-state turns orders-offline or a tier disappears; a one-line note naming CARSI Pty Ltd as the merchant on the receipt (settled by Phill on 24/10/2026).
- Step 9: No card order terms anywhere on the purchase path.. Proposed piece: A /cards/terms page (refunds, revisions, turnaround, hosting length, licence) linked beside both pay buttons, after Phill's decisions and a legal read.
- Step 10: The edition and ref are not passed to Stripe.. Proposed piece: client_reference_id=<edition>__<ref> appended to both links, with a unit test.
- Step 11: The checkout has never been walked, and both links are live only.. Proposed piece: Test-mode copies of both links (Phill, CARSI account) and a recorded walk of pay, decline and abandon on a preview.
- Step 12: No page of ours after payment.. Proposed piece: /cards/thanks, or the pitch's intake page, set as the after-payment redirect on both links.
- Step 13: Receipt settings and the receipt's GST wording have not been seen.. Proposed piece: Phill's confirmation that automatic receipts are on and the bookkeeper's GST wording, recorded in the wiki with a screenshot.
- Step 14: No checkout.session.completed handler and no order record; the existing endpoint's Stripe account is unproven.. Proposed piece: The draft pitch's stripe-cards webhook route and card_orders table (Pitches/01-card-order-backend.md), built after its grill.
- Step 15: No paid-order alert to Phill.. Proposed piece: Paid-order alert to the channel Phill names, sent by the card-order handler, with a test that fails when the call is removed.
- Step 16: No post-payment intake.. Proposed piece: Single-use intake page keyed to the paid order (logo upload to a private bucket, colours, details, links, opener).
- Step 17: No production runbook or per-order brief, and no Made-for-you film.. Proposed piece: Card film production runbook with a per-order brief, a render cap and an OCR check of the end card (pitch items 4 to 6).
- Step 18: No proof link and no approval record.. Proposed piece: Signed, expiring card proof link with an approval record and a reminder before it expires.
- Step 19: No hosted card, QR or save-to-contacts file; the intended card host answers 404.. Proposed piece: Card hosting record per order, a vCard download and a real-phone save-to-contacts test, with a link back to /cards/order?ref=.
- Step 20: No named support owner or reply time, no SPF record, DMARC at p=none, and no contact link on the order page.. Proposed piece: Support mailbox owner and a reply-time line on the order and thank-you pages; an SPF record for Google Workspace (Phill, DNS).
- Step 21: The enquiry path has never stored a row, and the route has no captcha or honeypot.. Proposed piece: One controlled, labelled test enquiry (Phill approves), a committed integration test with a red control, and a honeypot field.
- Step 22: No new-enquiry alert.. Proposed piece: Lead alert called from /api/leads after insert, to the channel Phill names, with a removal red control.
- Step 23: The page promises a call and the thank-you an email; there is no reply template, sender or time frame.. Proposed piece: First-reply template, named sender and promised reply time, with one consistent line on the order page and the thank-you.
- Step 24: /grow is linked only from the privacy policy and is not in the sitemap.. Proposed piece: Cross-links from /cards, /cards/order and the home page to /grow, plus sitemap entries for /cards, /cards/order and /grow.
- Step 25: The audit request path has never stored a row.. Proposed piece: A controlled test request (Phill approves) and a committed integration test, shared with step 21.
- Step 26: Nothing produces or sends the promised audit.. Proposed piece: Free-audit producer using only free or owned tools (page speed, search presence, profile check), with a delivery log.
- Step 27: No standalone new-website or update offer; /grow shows prices and 'in days, not months' with no way to buy and no coming label.. Proposed piece: New-website and website-update offer specs and runbooks (journeys 1 and 2); a coming label on /grow until every step is known; remove 'in days, not months' until delivery is timed, as the wiki already recommends (living-business-cards-offer line 185).
- Step 28: Unknown public paths go to the login instead of a 404.. Proposed piece: Proxy rule letting unknown public paths reach a branded public 404 that links to /cards and /grow.
- Step 29: No uptime monitor or post-promote smoke check was found, and the error page claims a notification that is never sent.. Proposed piece: Scheduled read-only probe of /api/health and the funnel pages with an alert; branded public error pages with honest copy; a timed rollback drill on a non-production alias.
- Step 30: Web Analytics is not enabled, its script is redirected to the login, and there is no scoreboard.. Proposed piece: Phill enables Web Analytics; /_vercel excluded from the proxy matcher; a weekly conversion scoreboard (visits, enquiries by source, card sales).

## Problems the critic found

- {"journey": "J1", "steps": [3, 4, 5, 7, 8, 9, 10, 11, 12, 13, 14, 16, 17, 18, 20, 21, 23, 24, 25, 26, 27, 28, 29, 30], "problem": "check is 'NONE' at a handover", "detail": "24 of 30 steps carry no check; the charter requires a check at every handover. Each step does name pieces that exist."}
- {"journey": "J2", "steps": [3, 4, 8, 9, 12, 13, 15, 17, 26, 28, 29, 30], "problem": "check is 'NONE' at a handover", "detail": "12 of 30 steps carry no check."}
- {"journey": "J3", "steps": [4, 5, 9, 11, 12, 13, 15, 16, 17, 18, 19, 22, 23, 26, 27], "problem": "check is 'NONE' at a handover", "detail": "15 of 30 steps carry no check, including every step after payment (12 to 19)."}
- {"journey": "J1", "steps": [1, 3, 4, 5, 8, 9, 25, 27, 28], "problem": "gap proposes a piece id that is not a register entry", "detail": "L06-public-front-door, L06-lead-capture-canary, L06-new-lead-alert, L06-first-reply-and-audit, L08-sow-website-template, L10-sow-approval-card, L08-client-leads-view, L09-client-site-smoke-and-uptime, L08-handover-pack. Written as missing_entries where no equivalent exists."}
- {"journey": "J2", "steps": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 24, 25, 27, 28, 29, 30], "problem": "gap proposes a piece id that is not a register entry", "detail": "29 ids (L01-update-rate-card, L04-client-claims-ledger, L06-update-*, L07-*, L08-update-*, L09-client-site-*, L10-*). Written as missing_entries where no equivalent exists."}
- {"journey": "J3", "steps": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30], "problem": "gaps carry no piece ids at all", "detail": "All 30 J3 gaps describe the proposed piece in prose ('L05 cards-strip component', 'Paid-order alert') with no id, so they cannot be traced to or from the register."}
- {"journey": "J1,J2", "steps": [4, 5, 3, 8, 12, 11, 13, 6, 1, 15], "problem": "proposed id duplicates an existing entry under a different name (id drift)", "detail": "L06-new-lead-alert vs L06-founder-new-lead-alert; L06-first-reply-and-audit vs L06-follow-up-email-to-lead and L06-free-audit-delivery; L09-new-request-alert vs L09-new-lead-alert; L08-client-access-checklist vs L08-client-access-grants; L08-esign-method vs L08-contract-signature; L08-update-terms-and-refund-rule vs L08-client-terms; L08-update-payment-link vs L08-deposit-payment-link; L08-update-brief-form vs L08-project-brief-capture; L06-update-offer-section vs L06-website-update-offer; L06-update-payment-notice vs L06-payment-receipt-and-founder-notice. Also L06-founder-new-lead-alert, L07-crm-new-lead-alert, L08-new-enquiry-alert and L09-new-lead-alert are four entries for one alert."}
- {"journey": "J1,J3", "steps": [1, 3, 28], "problem": "step status 'known' on a step whose own check text shows the path failing", "detail": "J1 step 1 is 'known' while its check records / answering 307 to the login and the sitemap omitting /grow; J3 steps 3 and 28 are 'known' for a redirect to the login. The step status vocabulary (known = state known, or known = works) is not defined in the journey files."}

---
type: wiki
updated: 2026-10-24
---

# Website OS Piece Register, layer 04: Content (2026-10-24)

Part of [[website-os-piece-register-2026-10-24]] under the [[website-operating-system-charter-2026-10-24]] (the website module of [[nexus-os]]). Written by the register workflow on 2026-10-24 from the research pages and a read-only probe of the Unite-Group home (repo HEAD seen: 2bfd888ef). Each piece carries the charter's seven fields. A blank field on a known or partial piece is a DEFECT line. An unknown piece on a customer path blocks any claim that the site is ready.

Counts: 44 pieces; known 2, partial 20, unknown 22; unknown on a customer path 21.

## Pieces

### L04-client-claims-ledger: Per-customer claims ledger and a scripted claims check for client sites (HIGH, unknown, customer path)

- Lives at: Nowhere; proposed: one substantiation file per client repository read by a CI check
- Purpose: Every claim on a client's site needs a source, the same rule the charter sets for our own site.
- State: Unknown on 24/10/2026. Nothing covers client sites. where_looked: register L04-claims-ledger (unknown, our site only), L04-claim-verifier-gate (partial), J2 step 19 gap.
- Evidence:
  - Grounded 2026-10-24: J2 gap at step 19 says 'A per-customer claims ledger and a scripted claims check' and proposes L04-client-claims-ledger; no register entry carries that id — /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/website-os/journeys/J2-customer-buys-website-update.json gaps[step 19] and python3 -I cross-check of the 474 entry ids in /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/website-os/register/L01 to L11 (written 2026-10-24)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: A client site publishes an unsourced claim under our build; A planted unsourced claim passes CI
- Customer sees on failure: A client's site makes a claim that draws a complaint, and we built it.
- Fix or owner: Agent: build the ledger format and the CI check with a planted-claim red control; Phill approves the rule.
- Depends on: L04-claims-ledger, L04-claim-verifier-gate, L10-claims-and-publish-gate; depended by: L09-client-site-repo-ci-and-required-checks, L08-website-update-delivery
- Note: added by the completeness critic

### L04-error-page-copy-honesty: Honest copy on the global error page (no 'our team has been notified' while nothing notifies) (HIGH, unknown, customer path)

- Lives at: apps/web/src/app/global-error.tsx
- Purpose: A promise on an error page is a claim; the register found console reporting only, no alert.
- State: Unknown on 24/10/2026. The copy claims a notification that no code sends. where_looked: register L05 unknowns 'Alerting behind Our team has been notified on the global error page', L09-client-error-capture (partial), L04 (no entry), J3 step 29 gap.
- Evidence:
  - Grounded 2026-10-24: L05 unknowns list holds 'Alerting behind Our team has been notified on the global error page' with where_looked 'global-error.tsx comment (console reporting, no Sentry)' — /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/website-os/register/L05-front-end.json unknowns (written 2026-10-24)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: Customer waits for a follow-up that never comes
- Customer sees on failure: A crash page that says we know, when we do not.
- Fix or owner: Agent: change the line to what is true, or build the alert and keep the line; Phill merges.
- Depends on: L05-global-error-page, L09-server-error-logging, L04-rule-advertise-only-shipped; depended by: L03-branded-public-error-pages
- Note: added by the completeness critic

### L04-post-payment-page-copy: Copy for the page a card buyer lands on after paying (/cards/thanks or the intake page) (HIGH, unknown, customer path)

- Lives at: No page exists; the Stripe after-payment message is Phill-set and unseen
- Purpose: Tells the buyer what happens next, when, and how to send their logo and details.
- State: Unknown on 24/10/2026. No page and no approved words. where_looked: register L06-after-payment-confirmation (partial, lead), L06-post-payment-intake (unknown), L04-stripe-checkout-and-receipt-copy (leads only), J3 step 12 gap.
- Evidence:
  - Grounded 2026-10-24: J3 step 12 gap says 'No page of ours after payment' and proposes '/cards/thanks, or the pitch's intake page, set as the after-payment redirect on both links' — /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/website-os/journeys/J3-visitor-lands-on-unite-group-in.json gaps[step 12] (written 2026-10-24)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: Buyer pays and sees only a Stripe message; Buyer does not know how to send their logo
- Customer sees on failure: Paid, then silence.
- Fix or owner: Agent: write the page and its copy through the voice and claims gates; Phill: set the after-payment redirect on both links in the CARSI Stripe account (account).
- Depends on: L06-after-payment-confirmation, L06-post-payment-intake, L04-voice-gate; depended by: L08-card-order-fulfilment, L06-stripe-card-checkouts
- Note: added by the completeness critic

### L04-claims-ledger: Substantiation ledger for unite-group.in (Claim-ID, claim, record, expiry) (P0, unknown, customer path)

- Lives at: Does not exist. apps/web/.claude/data/verified-claims.json is an empty cache. Format in ~/.claude/skills/nexus-copywriter/references/DOCTRINE.md
- Purpose: Every claim on the site has a source; a claim with no row does not ship.
- State: Absent (24/10/2026). By my rough count the live pages carry about 30 checkable claims (about 20 on /grow, about 6 each on /cards and /cards/order) and none has a ledger row.
- Evidence:
  - Grounded 2026-10-24: verified-claims.json holds an empty 'claims' array, last changed 12/06/2026; only apps/web/.claude/README.md and VAULT-INDEX.md mention it — repo file, git log and git grep (HEAD 2bfd888ef, 23/10/2026)
  - Grounded 2026-10-24: no 'Substantiation Ledger' or 'Claim-ID' in the vault or the session scratchpad; control phrase 'advertised equals shipped' found in Wiki/nexus-os.md — /usr/bin/grep -r -i (24/10/2026)
  - Grounded 2026-10-24: charter: 'Every claim on the site has a source; every generated image or film carries its label.' — Wiki/website-operating-system-charter-2026-10-24.md section 3 (updated 24/10/2026)
  - Grounded 2026-10-24: ledger fields are Claim-ID, Claim text, Record, Basis-at-time, Expiry / review date and Puffery flag; 'a claim with no ledger row does not appear in the copy.' — nexus-copywriter DOCTRINE.md lines 178-191 (06/10/2026)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: Unproven claims stay live (the /grow package lines today); A record lapses with no expiry date; Ledger kept away from the copy and drifts from it
- Customer sees on failure: Promises the business cannot back, which is also Australian Consumer Law exposure.
- Fix or owner: agent fix: create the ledger beside the page copy, seed it from the live claims and cut the unproven ones. Phill supplies records only he holds (ABN, GST, consents).
- Depends on: L04-claim-verifier-gate, L01 business truth: claim sources; depended by: L04-home-p1-hero-copy, L04-grow-copy, L04-cards-showroom-copy, L04-home-p5-proof-copy, L04-rule-advertise-only-shipped

### L04-form-microcopy: Form words: labels, consent line, thank-you, error and sending states (both public forms) (P0, partial, customer path)

- Lives at: apps/web/src/app/grow/lead-form.tsx; apps/web/src/app/cards/order/enquiry-form.tsx
- Purpose: Get the lead submitted, record consent, and tell the person what happens next.
- State: Live 24/10/2026. Both forms carry 'Yes, Unite Group may email me marketing updates. You can unsubscribe at any time.' The /grow thank-you promises the audit by email; the cards thank-you promises an email and says nothing was charged.
- Evidence:
  - Grounded 2026-10-24: /grow thank-you: 'We will email you your free AI-visibility audit and the next steps.' — repo apps/web/src/app/grow/lead-form.tsx line 58 (HEAD 2bfd888ef, 23/10/2026)
  - Grounded 2026-10-24: errors show the API's own message or 'Something went wrong. Please try again.' (line 48), and 'Could not reach us. Check your connection and try again.' (line 50) — repo enquiry-form.tsx and lead-form.tsx (HEAD 2bfd888ef, 23/10/2026)
  - Grounded 2026-10-24: consent line at enquiry-form.tsx line 121 and lead-form.tsx line 100; grow.test.tsx line 111 'records marketing consent only when the box is ticked' — repo (HEAD 2bfd888ef, 23/10/2026)
- Check: grow.test.tsx and cards.test.tsx cover the request body and consent (not run by me). NONE checks that the promised email is sent. (watched failing: no, so not yet a control)
- Failure modes: The thank-you promises an audit nobody produces; Unsubscribe promised while no email is sent yet (drip dormant); Raw API error text shown to the visitor
- Customer sees on failure: A thank-you that promises an email which never arrives.
- Fix or owner: agent fix: change both thank-you lines to the real next step. Phill: name who replies and how fast (accounts).
- Depends on: L06 funnel: lead route and alert, L04-follow-up-email-copy; depended by: L04-home-p7-contact-band-copy, L04-cards-order-copy

### L04-grow-copy: /grow copy (H1, meta description, packages, steps, audit promise) (P0, partial, customer path)

- Lives at: apps/web/src/app/grow/page.tsx and packages.ts; live https://unite-group.in/grow
- Purpose: Sell three monthly packages through a free AI-visibility audit form.
- State: Live 24/10/2026, matching the repo. About 20 checkable claims (my count of the live text) have no record; the IA draft marks all three packages as candidates. No pay buttons.
- Evidence:
  - Grounded 2026-10-24: pitch 'Answer every enquiry and earn more 5-star reviews.' and lines '24/7 AI chat ... captures every enquiry', 'Review requests to every customer', '4 social posts a week', 'One short video each month' — repo grow/packages.ts lines 19-55 (HEAD 2bfd888ef, 23/10/2026)
  - Grounded 2026-10-24: steps 'Your package goes live in days, not months.' and 'Every month you see before and after screenshots and scores, not claims.' — repo apps/web/src/app/grow/page.tsx lines 20-21 (HEAD 2bfd888ef, 23/10/2026)
  - Grounded 2026-10-24: 'Free AI-visibility audit | Promised on /grow; no code found that produces the report' and 'no review engine in apps/web' — Wiki/customer-capability-inventory-2026-10-23.md sections 3.9 and 4 (updated 24/10/2026)
  - Grounded 2026-10-24: live meta description 'Unite Group sets up and runs your website, Google Business Profile, reviews and AI-search visibility. Fixed prices in AUD. Free AI-visibility audit.' — saved curl of /grow (date not shown)
  - Grounded 2026-10-24: humanizer scanner on the live /grow text printed 'OK: 2.7 tells per 1k words (limit 3.0); triads=3 uniform=False', exit 0 — python3 -I ai_tells.py text_grow.txt --profile carsi (24/10/2026)
- Check: grow.test.tsx covers prices, the OfferCatalog and no pay button without a link (not run by me). NONE for the claims. (watched failing: no, so not yet a control)
- Failure modes: Advertised lines do not run (chat, reviews, reports, social, video); 'in days, not months' has never been timed; The H1 'More calls, more reviews' has no evidence behind it
- Customer sees on failure: They enquire about or pay for services that are not delivered; the free audit never arrives.
- Fix or owner: agent fix: cut or mark 'coming' every unshipped line and the untimed promise, and attach the ledger. Phill confirms which lines are commercially available.
- Depends on: L04-claims-ledger, L04-rule-advertise-only-shipped, L04-price-gst-abn-wording; depended by: L04-jsonld-grow-offercatalog, L06 funnel: free audit form

### L04-home-p1-hero-copy: Home position 1: hero headline, supporting sentence and CTA labels (P0, unknown, customer path)

- Lives at: Not written. Planned at / for signed-out visitors (apps/web/src/app/page.tsx, today a redirect). Draft words only in the scratchpad file design-discovery/ia/sitemap-and-wireframe.md section 4
- Purpose: Say in five seconds what Unite Group is, who it is for and the one next step; the home text also feeds Google's site name and title link.
- State: Not written as of 24/10/2026 00:48 AEST: / redirects to the login page. A draft H1, sentence and CTA exist in the IA draft, not approved and not claim-checked.
- Evidence:
  - Grounded 2026-10-24: page.tsx redirects to /founder/command-centre (line 11) or else to /auth/login (line 14); there is no hero copy — repo apps/web/src/app/page.tsx (HEAD 2bfd888ef, 23/10/2026)
  - Grounded 2026-10-24: https://unite-group.in/ answered 307 to /auth/login?redirectTo=%2F — curl 24/10/2026 00:48 AEST (date not shown)
  - Grounded 2026-10-24: spec default: '/' becomes the public landing page for signed-out visitors and /auth/login stays behind a small link — Wiki/unite-group-nexus-ground-truth-2026-10-23.md section 9 question 12 (updated 24/10/2026)
  - Grounded 2026-10-24: the brief asks for an outcome-led H1 with no 'AI platform', no '#1', no 'revolutionise', one supporting sentence and primary CTA 'See the living card' or 'Get a free visibility check' — design-discovery/BRIEF.md line 34 (24/10/2026)
  - Grounded 2026-10-24: the founder spec reads the four-dimensional theme as four marketing intelligence layers in a 3D system and bars claiming literal 4D — Sources/2026-10-24-ai-marketing-agency-website-master-spec-paste.md line 40 (24/10/2026)
  - Grounded 2026-10-24: the IA draft proposes H1 'Marketing done for you, so your business gets found and chosen.' and a sentence offering 'a website that works, and the search work behind both' — design-discovery/ia/sitemap-and-wireframe.md lines 196-197 (draft, 24/10/2026)
- Check: NONE. Proposed: a ledger row per hero claim, and curl of / with JavaScript off asserting the H1, sentence and CTA strings (draft acceptance target 14). (watched failing: no, so not yet a control)
- Failure modes: Hero promises websites or search results that do not run yet (the IA draft sentence already does); Primary CTA points at the free visibility check, which has no delivery path; Words painted only inside the 3D canvas, so crawlers and assistants read no H1; A '4D', '#1' or 'AI platform' claim slips in
- Customer sees on failure: Today: a login page instead of a hero. After build: a promise the business cannot keep, or a hero with no readable text.
- Fix or owner: agent fix: write the hero from shipped facts only (the card first), run humanizer and claim-verifier, attach the ledger. Phill approves the words and the public name; merge stays with Phill.
- Depends on: L04-claims-ledger, L04-entity-naming, L04-founder-story-line, L04-rule-advertise-only-shipped, L05 front-end: public route /, L03 design: hero 3D structure; depended by: L04-home-metadata-and-share-text, L04-jsonld-home-organization-website, L02 audience and search: home position map

### L04-home-p3-cards-strip-copy: Home position 3: living cards strip (two prices, GST line, AI label, poster frame, CTA) (P0, unknown, customer path)

- Lives at: Not written. Planned on /. Source facts live in apps/web/src/app/cards/order/order-view.tsx (CARD_TIERS, lines 10-25)
- Purpose: Sell the one shipped paid product from the home page: what it is, what it costs, what it looks like, one link to /cards.
- State: Not written (24/10/2026). The source facts are live on /cards/order: Ready-made $249, Made for you $449, 'One-off price, GST included.'
- Evidence:
  - Grounded 2026-10-24: CARD_TIERS sets Ready-made 249 and Made for you 449, each tied to its own payment-link setting — repo apps/web/src/app/cards/order/order-view.tsx lines 10-25 (HEAD 2bfd888ef, 23/10/2026)
  - Grounded 2026-10-24: the saved live /cards/order text shows '$249', '$449' and 'One-off price, GST included. No subscription. Pay securely with Stripe.' — curl https://unite-group.in/cards/order 24/10/2026 00:48 AEST (date not shown)
  - Grounded 2026-10-24: brief position 3: '$249 and $449, GST included, "AI-generated" label, one real poster frame, CTA to /cards.' — design-discovery/BRIEF.md line 36 (24/10/2026)
- Check: NONE for the home strip. cards.test.tsx line 64 covers both tiers on /cards/order only (not run by me). (watched failing: no, so not yet a control)
- Failure modes: Home prices typed by hand drift from CARD_TIERS; Poster frame shown without the 'AI-generated' label; A Unite-logo example implied to be a customer's card; 'saves to contacts', wallet or NFC claimed (none tested)
- Customer sees on failure: Two different prices for the same card, or an unlabelled AI film frame.
- Fix or owner: agent fix: read prices from CARD_TIERS, add the label, run claim-verifier. The GST wording waits on Phill (see L04-price-gst-abn-wording).
- Depends on: L04-cards-order-copy, L04-price-gst-abn-wording, L04-ai-label-card-tiles, L04-card-film-assets-and-rights, L07 back-end: Stripe Payment Links; depended by: L06 funnel: home to /cards to checkout

### L04-home-p7-contact-band-copy: Home position 7: contact band (one form or CTA, phone and email, the reply promise) (P0, unknown, customer path)

- Lives at: Not written. Planned on /. Nearest live wording: apps/web/src/app/cards/order/enquiry-form.tsx and order-view.tsx
- Purpose: One way to reach a person; repeats the contact details used in the Organization structured data.
- State: Not written (24/10/2026). No phone or email on any live offer page; the legal pages give contact@unite-group.in. Existing order copy promises both a call and an email.
- Evidence:
  - Grounded 2026-10-24: /cards/order says 'Prefer to talk first? Send your details and we’ll call you.' but the thank-you says 'We will email you to talk through your card.' — repo order-view.tsx line 83; enquiry-form.tsx line 58 (HEAD 2bfd888ef, 23/10/2026)
  - Grounded 2026-10-24: brief position 7: 'one form or one CTA; a phone number placeholder "[PHONE]".' — design-discovery/BRIEF.md line 40 (24/10/2026)
  - lead: no code was found that alerts anyone when an enquiry arrives, marked UNVERIFIED system-wide (Wiki/living-business-cards-offer-2026-10-23.md, 'What sits behind the card pages')
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: A call-back or reply-time promise with no alert path behind it; The '[PHONE]' placeholder ships live; A second contact form or a second Contact item added elsewhere
- Customer sees on failure: They send their details and hear nothing, after being told someone will call.
- Fix or owner: Phill: supply the public phone and email and say who answers them (accounts). agent fix: one reply promise that matches the real follow-up path.
- Depends on: L04-rule-one-contact, L04-form-microcopy, L06 funnel: enquiry alert and follow-up, L06 funnel: lead route /api/leads; depended by: L04-jsonld-home-organization-website

### L04-home-p8-footer-copy: Home position 8: footer (legal name, ABN line, Privacy, Terms, founder login) (P0, unknown, customer path)

- Lives at: Not written for home. Existing footers in cards/page.tsx, order-view.tsx and grow/page.tsx read COMPANY_NAME and companyAbnLabel() from apps/web/src/lib/legal/company.ts
- Purpose: Who the buyer deals with; matches the Organization legalName; links the legal pages; a small founder login link.
- State: Not written for home (24/10/2026). Live footers on /cards, /cards/order and /grow read 'Unite-Group Nexus Pty Ltd' and 'ABN pending'.
- Evidence:
  - Grounded 2026-10-24: COMPANY_NAME is 'Unite-Group Nexus Pty Ltd' (line 9) and companyAbnLabel() returns 'ABN pending' when no valid ABN is set (lines 30-32) — repo apps/web/src/lib/legal/company.ts (HEAD 2bfd888ef, 23/10/2026)
  - Grounded 2026-10-24: 'ABN pending' appears in the saved live HTML of /cards, /cards/order, /grow, /privacy-policy and /terms-of-service — python3 count on curl copies 24/10/2026 00:48 AEST (date not shown)
  - Grounded 2026-10-24: test 'renders an explicit "ABN pending" when COMPANY_ABN is unset — never a bare ABN' — repo apps/web/src/lib/legal/__tests__/company.test.ts line 48 (HEAD 2bfd888ef, 23/10/2026)
- Check: company.test.ts line 48 covers the ABN label (not run by me). NONE for the home footer itself. (watched failing: no, so not yet a control)
- Failure modes: Footer legal name differs from the JSON-LD legalName; The founder login link is indexed or reads as a customer login; Social icons for accounts not proven to exist
- Customer sees on failure: 'ABN pending' beside 'GST included', which reads as an unregistered seller.
- Fix or owner: Phill: supply the ABN and set COMPANY_ABN in production (secrets and production). agent fix: reuse one shared footer on the home page.
- Depends on: L04-price-gst-abn-wording, L04-entity-naming, L04-legal-pages-copy; depended by: L04-jsonld-home-organization-website

### L04-legal-pages-copy: Privacy and Terms page copy (P0, partial, customer path)

- Lives at: apps/web/src/app/privacy-policy/page.tsx (LAST_UPDATED '19 October 2026'); apps/web/src/app/terms-of-service/page.tsx (LAST_UPDATED '20 June 2026')
- Purpose: Tell buyers who holds their data and on what terms they buy.
- State: Live 24/10/2026. Privacy section 10 covers requests made at /grow, at events and through referral links, not /cards/order or Stripe payments. Terms describe a private app 'not offered to the general public' while cards sell to the public.
- Evidence:
  - Grounded 2026-10-24: Terms: the Application 'is not a public service and is not offered to the general public.' — repo terms-of-service/page.tsx lines 72-73 (HEAD 2bfd888ef; page dated 20/06/2026)
  - Grounded 2026-10-24: Privacy section 10 'Website Enquiries and Free Audits' covers requests made at /grow, at an event or through a referral link — repo privacy-policy/page.tsx lines 220-224 (HEAD 2bfd888ef; page dated 19/10/2026)
  - Grounded 2026-10-24: saved live Privacy HTML: 0 matches for 'stripe', 0 for '/cards', and 4 for the control word 'anthropic' — python3 count on curl copy 24/10/2026 (date not shown)
  - Grounded 2026-10-24: titles 'Privacy Policy — Unite-Group Application' and 'Terms of Service — Unite-Group Application' — repo line 5 of each page and the saved live pages (HEAD 2bfd888ef, 23/10/2026)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: Terms contradict the public sale of cards; Payment processing (Stripe) not disclosed in Privacy; No order, refund or consumer-guarantee terms for a paid product
- Customer sees on failure: Terms saying the service is not for them, and no stated rights when they pay.
- Fix or owner: Phill: approve public Terms and Privacy wording after a legal read (legal and money). agent fix: draft both from the settled facts.
- Depends on: L04-order-terms-wording, L01 business truth: entity, ABN, GST; depended by: L04-home-p8-footer-copy, L06 funnel: checkout

### L04-llms-txt-content: llms.txt (what the site tells AI assistants about the business) (P0, partial, customer path)

- Lives at: apps/web/public/llms.txt; live https://unite-group.in/llms.txt
- Purpose: A plain description of the public offer for AI assistants.
- State: Live 24/10/2026, identical to HEAD: brands the site 'Unite Hub', says there is no public landing page, contact form or pricing page, and names the internal agency twice.
- Evidence:
  - Grounded 2026-10-24: llms.txt: '# Unite Hub' (line 1); 'There is no public marketing landing page, contact form, or pricing page on this domain' (line 35); synthex.social as 'marketing automation SaaS' (line 53) — saved curl (file says last updated 14/10/2026)
  - Grounded 2026-10-24: the live llms.txt is byte-identical to the HEAD copy — git show HEAD:apps/web/public/llms.txt compared with diff (24/10/2026)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: Assistants tell buyers there is no pricing page; The internal agency named on the public site; A retired name used as the brand
- Customer sees on failure: An AI assistant says Unite Group has no public offer, or points them to an internal tool.
- Fix or owner: agent fix: rewrite llms.txt from the product records in one PR, with no internal agency name and no former names; merge stays with Phill.
- Depends on: L04-product-content-model, L04-rule-synthex-never-named, L02 audience and search: crawler policy; depended by: L02 audience and search: AI answer visibility

### L04-order-terms-wording: Card order terms: refund, revisions, turnaround, hosting length, film licence (P0, unknown, customer path)

- Lives at: Does not exist. Planned at /cards/terms (IA draft), linked beside the order buttons
- Purpose: Say what the buyer gets, when, for how long, and what happens if they are not happy; needed for a live paid product.
- State: Not written (24/10/2026). The only promise shown is the private proof for Made for you, plus 'No subscription' with no hosting period.
- Evidence:
  - Grounded 2026-10-24: 'Order terms | The Terms page is the private-app terms. It has no refund, delivery, revision, hosting or licence text' — Wiki/living-business-cards-offer-2026-10-23.md section (b) (updated 24/10/2026)
  - Grounded 2026-10-24: question 2 asks for a delivery time, number of revisions, a refund rule, who owns the film and how long the card stays hosted — Wiki/unite-group-nexus-ground-truth-2026-10-23.md section 9 (updated 24/10/2026)
  - Grounded 2026-10-24: Higgsfield's help article says 'You own your outputs' and that commercial use needs no separate licence — higgsfield.ai help article on ownership, WebFetch 24/10/2026 (modified 12/09/2026)
  - lead: a 'no refunds' policy cannot override the consumer guarantees (business.gov.au, quoted in Wiki/living-business-cards-offer-2026-10-23.md section (b); not opened by me)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: A refund dispute with no written rule; 'No refunds' wording that the law overrides; Card hosting ends with no notice
- Customer sees on failure: No answer to 'what if I don't like it' or 'how long does my card stay up'.
- Fix or owner: Phill: set refund, revisions, turnaround, hosting length and film licence (money and terms), with a legal read. agent fix: write the one-line-each page.
- Depends on: L01 business truth: prices and entity; depended by: L04-cards-order-copy, L04-home-p6-answers-copy, L04-legal-pages-copy, L04-home-p4-how-it-works-copy

### L04-price-gst-abn-wording: Price and tax wording: one price rule, 'GST included', 'ABN pending' (P0, partial, customer path)

- Lives at: order-view.tsx price line (line 53); grow/page.tsx 'Prices in AUD, excluding GST.' (line 82); apps/web/src/lib/legal/company.ts ABN label
- Purpose: Lawful, consistent price display and buyer trust in who they pay.
- State: 24/10/2026: cards say 'GST included', /grow says 'excluding GST' with the monthly figure largest, every footer says 'ABN pending'. The company's ABN and GST registration are not evidenced in the sources I read.
- Evidence:
  - Grounded 2026-10-24: Consumer Affairs Victoria: the single price includes GST and 'must be as clear and obvious to a consumer as the most prominent component of the price' — consumer.vic.gov.au pricing page via WebFetch (updated 13/10/2023)
  - Grounded 2026-10-24: live /grow shows 'Prices in AUD, excluding GST.' above '$397' and 'plus $495 setup'; /cards/order says 'One-off price, GST included.' — saved curl text 24/10/2026 (date not shown)
  - Grounded 2026-10-24: question 4: 'What is the ABN, and is the company registered for GST?' — Wiki/unite-group-nexus-ground-truth-2026-10-23.md section 9 (updated 24/10/2026)
  - Grounded 2026-10-24: the IA draft asks Phill for one price rule, GST included everywhere or excluded everywhere — design-discovery/ia/sitemap-and-wireframe.md section 8 question 6 (draft, 24/10/2026)
- Check: company.test.ts covers the ABN label only. NONE for the GST wording. (watched failing: no, so not yet a control)
- Failure modes: 'GST included' printed with no GST registration on record; Two GST rules on one site; 'ABN pending' beside live prices; Whether the /grow monthly-plus-setup display meets the single-price rule is not assessed (needs a legal read)
- Customer sees on failure: A seller with no ABN shown and mixed tax wording.
- Fix or owner: Phill: supply the ABN, confirm GST registration and choose one GST rule for the site (money and tax). agent fix: apply it everywhere from one setting.
- Depends on: L01 business truth: ABN and GST; depended by: L04-home-p3-cards-strip-copy, L04-home-p8-footer-copy, L04-jsonld-cards-product-offer, L04-cards-order-copy, L04-grow-copy

### L04-rule-advertise-only-shipped: Rule: advertise only what has shipped and works, and what is shipped today (P0, partial, customer path)

- Lives at: Wiki/nexus-doctrine.md section 4 rule 12; status per item in Wiki/customer-capability-inventory-2026-10-23.md
- Purpose: Advertised must be a subset of shipped; anything not running shows as 'coming'.
- State: 24/10/2026: the shipped public pieces are the card showroom and order page (payment path unproven) and the two enquiry forms (submission untested). /grow advertises partial or candidate items.
- Evidence:
  - Grounded 2026-10-24: doctrine: 'Advertise only what has shipped and works.' — Wiki/nexus-doctrine.md section 4 rule 12 (updated 23/10/2026)
  - Grounded 2026-10-24: living cards 'Shipped (pages live); order payment path unproven' and the website form 'Shipped in code; form visible live; submission not tested by me' — Wiki/customer-capability-inventory-2026-10-23.md sections 3.7 and 3.9 (updated 24/10/2026)
  - Grounded 2026-10-24: charter: 'a product we cannot run yet is shown as coming, not sold' — Wiki/website-operating-system-charter-2026-10-24.md section 5 (updated 24/10/2026)
- Check: NONE automated. Proposed in the IA draft: a build check that fails when a candidate carries a price or a buy path. (watched failing: no, so not yet a control)
- Failure modes: Copy written from the catalogue instead of the inventory; A status changes without Phill confirming availability; The inventory goes stale and copy follows it
- Customer sees on failure: They buy something that is not delivered.
- Fix or owner: agent fix: put the status check into the content model. Phill confirms commercial availability for each status change.
- Depends on: L04-product-content-model, L04-claims-ledger; depended by: L04-grow-copy, L04-home-p1-hero-copy, L04-home-p2-pillars-copy

### L04-rule-synthex-never-named: Rule: the internal marketing agency (Synthex) is never named on the public site (P0, partial, customer path)

- Lives at: Founder rule in ~/.claude/CLAUDE.md ('Synthex scope') and the ground truth page rule; applies to every public page and public file
- Purpose: Keep the internal agency off the public storefront and never frame it as a product.
- State: Broken on 24/10/2026: the live llms.txt names it twice and the public sitemap.xml comment once. Rendered page copy is clean.
- Evidence:
  - Grounded 2026-10-24: git grep -i -c synthex: llms.txt 2, sitemap.xml 1, editions.ts 1 (a header comment, not rendered); no other match in apps/web/public or the cards, grow, privacy, terms, layout and root files — repo (HEAD 2bfd888ef, 23/10/2026)
  - Grounded 2026-10-24: the live sitemap comment says 'This file previously declared synthex.social URLs' — saved curl of https://unite-group.in/sitemap.xml, line 5 (date not shown)
  - Grounded 2026-10-24: page rule: 'no Synthex name, price, user count or product claim' — Wiki/unite-group-nexus-ground-truth-2026-10-23.md section 2.3 (updated 24/10/2026)
- Check: NONE standing. My one-off grep had a positive control (the llms.txt hit). (watched failing: no, so not yet a control)
- Failure modes: The name leaks through machine files, comments or alt text; Copy frames the agency as a product for sale
- Customer sees on failure: A pointer to an internal tool presented as a SaaS they could buy.
- Fix or owner: agent fix: remove the name from llms.txt and the sitemap comment, and add a release grep over the built output that fails on the name.
- Depends on: none recorded; depended by: L04-llms-txt-content, all public copy

### L04-ai-label-order-picker: AI label on the 11 opener posters in the /cards/order picker (P1, partial, customer path)

- Lives at: apps/web/src/app/cards/order/enquiry-form.tsx lines 68-84 (img alt="" then the edition label)
- Purpose: The same disclosure on the page where the buyer chooses and pays.
- State: Live 24/10/2026: 11 AI-generated poster frames are shown with no 'AI-generated' text anywhere on the page.
- Evidence:
  - Grounded 2026-10-24: 'AI-generated' occurs 0 times in the saved live /cards/order HTML and 13 times in /cards — python3 case-insensitive count on curl copies 24/10/2026 (date not shown)
  - Grounded 2026-10-24: the picker renders each poster with alt="" followed by the edition label and no AI line — repo apps/web/src/app/cards/order/enquiry-form.tsx lines 68-84 (HEAD 2bfd888ef, 23/10/2026)
  - Grounded 2026-10-24: charter: 'every generated image or film carries its label' — Wiki/website-operating-system-charter-2026-10-24.md section 3 (updated 24/10/2026)
- Check: NONE (cards.test.tsx checks the label on /cards tiles only). (watched failing: no, so not yet a control)
- Failure modes: Disclosure missing on the purchase page; A future home strip copies the unlabelled picker pattern
- Customer sees on failure: Unlabelled AI images on the page where they pay.
- Fix or owner: agent fix: add one 'AI-generated' line to the picker and a test that fails without it.
- Depends on: L04-ai-label-card-tiles; depended by: L04-cards-order-copy

### L04-card-film-assets-and-rights: Card film and poster files, their source jobs and rights (P1, partial, customer path)

- Lives at: apps/web/public/cards/media (23 files at HEAD); Higgsfield job ids in apps/web/src/app/cards/editions.ts; served at https://unite-group.in/cards/media/
- Purpose: The product samples; the only real media on the site today.
- State: 23 files at HEAD (11 clips, 12 posters), each clip with its Higgsfield job recorded. The two posters I viewed show no watermark. No customer film licence is written. Phill rates the films 2 out of 10.
- Evidence:
  - Grounded 2026-10-24: git ls-tree lists 11 mp4 and 12 jpg files under public/cards/media; clips run from 600,860 to 2,035,766 bytes — repo (HEAD 2bfd888ef, 23/10/2026)
  - Grounded 2026-10-24: editions.ts header: the editions are 'as shipped in the card kit' and the media are 'byte-identical local copies under public/cards/media — never hotlinked' — repo apps/web/src/app/cards/editions.ts lines 1-7 (HEAD 2bfd888ef, 23/10/2026)
  - Grounded 2026-10-24: Higgsfield's help article says 'You own your outputs' and that free-plan outputs may carry watermarks — higgsfield.ai help article, WebFetch 24/10/2026 (modified 12/09/2026)
  - Grounded 2026-10-24: 'Phill rates the current films "2 out of 10, absolute boredom"' — Wiki/unite-cards/reference-board-2026-10-23.md line 3 (23/10/2026, from its title)
- Check: cards.test.tsx line 39 'serves every clip and poster from the local copy, never a CDN' (not run by me). NONE for rights or watermarks. (watched failing: no, so not yet a control)
- Failure modes: A clip made on a free plan carries a watermark (9 of 11 posters and all clips not viewed); Films below Phill's bar sold as finished; No written licence for what the buyer may do with the film; Wordmark in the films may be model-generated, against doctrine rule 14 (not recorded)
- Customer sees on failure: A watermark, or a film the founder himself calls boring.
- Fix or owner: agent fix: view all 11 clips for watermarks and record each job's plan. Phill: decide the customer film licence and whether the ten stay on sale.
- Depends on: L03 design: film quality bar; depended by: L04-ai-label-card-tiles, L04-home-p3-cards-strip-copy, L04-cards-showroom-copy, L04-made-for-you-sample-film

### L04-cards-order-copy: /cards/order copy (tiers, price line, talk-first line, picker, meta description) (P1, partial, customer path)

- Lives at: apps/web/src/app/cards/order/order-view.tsx, page.tsx (metadata) and enquiry-form.tsx; live https://unite-group.in/cards/order
- Purpose: Close the sale: two tiers with prices, Stripe buttons and a talk-first form.
- State: Live 24/10/2026. 'the ten card films below' sits over an 11-opener picker; 'No subscription' with no hosting length; a call and an email both promised; the meta description is enquiry-only. Card payments run through CARSI Pty Ltd's Stripe account: settled by Phill.
- Evidence:
  - Grounded 2026-10-24: tier line 'Pick one of the ten card films below.' (line 15) while the picker maps every entry of EDITIONS (line 68), shown on /cards as 11 labelled clips — repo order-view.tsx; enquiry-form.tsx (HEAD 2bfd888ef, 23/10/2026)
  - Grounded 2026-10-24: description 'Ask Unite Group to build your living business card. Choose your opener and send your details.' — repo cards/order/page.tsx line 8 and the saved live page (HEAD 2bfd888ef, 23/10/2026)
  - Grounded 2026-10-24: Phill's 24/10/2026 answer that the cards sell through the CARSI Pty Ltd Stripe account is recorded as 'Settled, not a blocker and not a build item.' — Wiki/living-business-cards-offer-2026-10-23.md question 15 (updated 24/10/2026)
  - Grounded 2026-10-24: test 'offers both tiers, each with its own price and Stripe link, once both links are configured' — repo apps/web/src/app/cards/__tests__/cards.test.tsx line 64 (HEAD 2bfd888ef, 23/10/2026)
- Check: cards.test.tsx lines 52-99 cover prices, the GST line and link rules (not run by me). NONE for wording consistency or claims. (watched failing: no, so not yet a control)
- Failure modes: Buyer cannot tell whether the signature reveal is a Ready-made choice; The promised call never comes; The search snippet hides that the card can be bought online
- Customer sees on failure: Confusion over which film they bought and whether someone will call or email.
- Fix or owner: agent fix: align the film count and the call or email promise, and refresh the meta description. Phill: set how long a card stays hosted behind 'No subscription' (money).
- Depends on: L04-order-terms-wording, L04-price-gst-abn-wording, L04-form-microcopy, L07 back-end: Stripe Payment Links; depended by: L04-home-p3-cards-strip-copy, L06 funnel: card checkout

### L04-cards-showroom-copy: /cards showroom copy (H1, intro, edition lines, steps, footer) (P1, partial, customer path)

- Lives at: apps/web/src/app/cards/page.tsx; edition lines in apps/web/src/app/cards/editions.ts; live https://unite-group.in/cards
- Purpose: Show the 11 openers, explain the card in one sentence, route to /cards/order.
- State: Live and matching the repo strings on 24/10/2026. Claims with no record: 'saves to contacts in one tap', the QR code, and that a buyer's film ends on their own logo.
- Evidence:
  - Grounded 2026-10-24: H1 'A business card that opens like a film and ends on your logo.' and intro 'One link or QR code. It plays a short opener, then shows your details, saves to contacts in one tap, and links to ...' — repo cards/page.tsx lines 42-46 (HEAD 2bfd888ef, 23/10/2026)
  - Grounded 2026-10-24: the live /cards visible text matches the repo strings I read — curl https://unite-group.in/cards 24/10/2026 00:48 AEST (date not shown)
  - Grounded 2026-10-24: humanizer scanner on the live /cards text printed 'OK: 0.0 tells per 1k words (limit 3.0); triads=0 uniform=False', exit 0 — python3 -I ai_tells.py text_cards.txt --profile carsi (24/10/2026)
  - Grounded 2026-10-24: git grep -n -i card -- 'apps/web/src/app/**/cards/**/*.tsx' printed 0 lines; the direct path or ':(glob)' form printed 64 — git grep on the Mini (HEAD 2bfd888ef, 23/10/2026)
  - lead: the card itself is built in the card kit outside this repo; save-to-contacts, link list and QR were not tested (Wiki/living-business-cards-offer-2026-10-23.md, 'What sits behind the card pages')
- Check: cards.test.tsx renders tiles, labels and local media (not run by me). NONE for the claims. (watched failing: no, so not yet a control)
- Failure modes: 'saves to contacts in one tap' fails on a buyer's phone; Buyer looks for a sample ending on a non-Unite logo and finds none; Oxford comma in the intro, against the voice spec
- Customer sees on failure: A card that does not save to contacts as promised.
- Fix or owner: agent fix: test save-to-contacts on iPhone and Android or cut the line, and add ledger rows. Phill names who tests on real phones.
- Depends on: L04-claims-ledger, L04-card-film-assets-and-rights, L05 front-end: card kit outside the repo; depended by: L04-home-p3-cards-strip-copy, L04-home-p4-how-it-works-copy

### L04-claim-verifier-gate: Cite-or-cut gate (claim-verifier skill) and the brand-guardian one-hallucination rule (P1, partial, not on customer path)

- Lives at: ~/.claude/skills/claim-verifier/SKILL.md (procedure); Wiki/brand-guardian.md rubric
- Purpose: Walk every claim to a record or cut it, run the Australian Consumer Law deny-list, freeze the ledger before publish.
- State: Exists as an agent procedure only (24/10/2026): no script, no CI step, and no record of a run on unite-group.in copy in the places I searched.
- Evidence:
  - Grounded 2026-10-24: claim-verifier 'returns one of two things — a frozen, ship-ready Substantiation Ledger, or a cut-list + BLOCK' — ~/.claude/skills/claim-verifier/SKILL.md lines 10-11 (11/10/2026)
  - Grounded 2026-10-24: the claim-verifier folder holds only SKILL.md and no script — ls -la ~/.claude/skills/claim-verifier/ (11/10/2026)
  - Grounded 2026-10-24: brand-guardian 'One-Hallucination Auto-Reject': one unverifiable specific claim fails client copy — Wiki/brand-guardian.md line 48 (updated 11/05/2026)
- Check: NONE (manual procedure). Proposed: a build step that fails when a claim-tagged string has no ledger row, proven with a planted red case. (watched failing: no, so not yet a control)
- Failure modes: Gate skipped under deadline; Run on a draft, not the final copy; Verdict not stored, so nobody can prove it ran
- Customer sees on failure: Nothing visible; unproven claims reach the page.
- Fix or owner: agent fix: run claim-verifier on every public page before each release and store the verdict beside the ledger.
- Depends on: nexus-copywriter DOCTRINE.md (ledger format); depended by: L04-claims-ledger

### L04-entity-naming: Public name and wordmark (Unite Group, Unite-Group Nexus, the legal name) (P1, partial, customer path)

- Lives at: Header wordmarks in cards/page.tsx, order-view.tsx and grow/page.tsx; COMPANY_NAME; the film and share-image wordmark; page titles
- Purpose: One name a buyer and Google can recognise, matched to the legal name where required.
- State: Mixed on 24/10/2026: headers 'UNITE GROUP', titles 'Unite Group', films and share image 'UNITE-GROUP NEXUS', legal 'Unite-Group Nexus Pty Ltd', login title 'Unite-Group Nexus', llms.txt 'Unite Hub'.
- Evidence:
  - Grounded 2026-10-24: page headers render 'UNITE GROUP' (cards/page.tsx line 28) while the viewed Forge and Skyline posters and the OG image carry 'UNITE-GROUP NEXUS' — repo and images viewed (HEAD 2bfd888ef, 23/10/2026)
  - Grounded 2026-10-24: question 8: 'Public name and mark: "Unite Group", "Unite-Group" or "Unite-Group Nexus"; the cracked U or the older lattice?' — Wiki/unite-group-nexus-ground-truth-2026-10-23.md section 9 (updated 24/10/2026)
  - Grounded 2026-10-24: the live llms.txt brands the site 'Unite Hub' (lines 1 and 7) — saved curl copy (file says last updated 14/10/2026)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: Google picks the wrong site name; Films end on a different name than the page shows; The retired 'Unite Hub' resurfaces
- Customer sees on failure: Several names for one business, which reads as several businesses.
- Fix or owner: Phill: choose the public name and mark (a brand decision only he can make). agent fix: apply it across copy, metadata and JSON-LD.
- Depends on: L01 business truth: entity; depended by: L04-home-metadata-and-share-text, L04-jsonld-home-organization-website, L04-home-p8-footer-copy, L04-share-image-and-alt

### L04-follow-up-email-copy: Follow-up email words (enquiry reply, audit delivery, card proof, drip) (P1, unknown, customer path)

- Lives at: None found under apps/web/src for the unite-cards or unite-smb keys. Drip engine apps/web/src/lib/campaigns/drip-processor.ts is dormant (inventory)
- Purpose: The promised reply that turns an enquiry into a sale.
- State: Not found (24/10/2026). Only the two forms and their tests name the unite-cards and unite-smb keys.
- Evidence:
  - Grounded 2026-10-24: git grep -l -E 'unite-cards|unite-smb' -- apps/web/src lists only enquiry-form.tsx, lead-form.tsx and their two tests — repo on the Mini (HEAD 2bfd888ef, 23/10/2026)
  - Grounded 2026-10-24: the drip 'Sends only when DRIP_LIVE_SEND_ENABLED is exactly true', and F10 (approve one test drip) is open — Wiki/customer-capability-inventory-2026-10-23.md sections 1.5 and 1.6 (updated 24/10/2026)
  - Grounded 2026-10-24: Privacy promises to 'run the audit you asked for, send you the results, and reply to your enquiry' — repo privacy-policy/page.tsx section 10 (HEAD 2bfd888ef; page dated 19/10/2026)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: No template, so replies are improvised or never sent; A marketing email sent without the consent tick; An email names the internal agency or a former name
- Customer sees on failure: Silence after an enquiry, or an off-brand email.
- Fix or owner: agent fix: write reply templates through the voice and claims gates. Phill: approve one test drip (F10) and the sending account.
- Depends on: L04-voice-gate, L04-claims-ledger, L06 funnel: drip and alert; depended by: L04-form-microcopy

### L04-founder-story-line: Founder story line (Phill McGurk, his restoration business) (P1, unknown, customer path)

- Lives at: Not on the site. Planned for the hero spine and /about. Draft lines in Wiki/unite-group-nexus-ground-truth-2026-10-23.md section 1
- Purpose: The voice opens on a named human; Phill is the only real named person the page can use today.
- State: Not on the site (24/10/2026). Three draft lines exist and need Phill's OK. The business name, place and years are not supplied.
- Evidence:
  - Grounded 2026-10-24: 'Three draft lines in Phill's voice. They are inferred from the sources below and need Phill's OK before use.' — Wiki/unite-group-nexus-ground-truth-2026-10-23.md section 1 line 26 (updated 24/10/2026)
  - Grounded 2026-10-24: 'line 1 is safe only once Phill says what he wants said about the restoration business (name, place, years). I found no recorded public bio.' — Wiki/unite-group-nexus-ground-truth-2026-10-23.md line 38 (updated 24/10/2026)
  - Grounded 2026-10-24: voice rule 1: 'Open on a named human in their own context, not a thesis.' — Wiki/nexus-doctrine.md section 4 (updated 23/10/2026)
  - Grounded 2026-10-24: the IAQ Magazine Australia editorial seat is 'Not used' because it could not be confirmed publicly — Wiki/unite-group-nexus-ground-truth-2026-10-23.md line 39 and question 11 (updated 24/10/2026)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: A composite person shown without a 'composite' label; Restoration business details published without Phill's OK; Unconfirmed credentials (the IAQ seat) cited
- Customer sees on failure: A story that cannot be checked, or private details Phill did not agree to publish.
- Fix or owner: Phill: say what may be published about the restoration business (name, place, years). agent fix: write the line and label any composite.
- Depends on: L01 business truth: founder facts; depended by: L04-home-p1-hero-copy, L04-inner-pages-copy

### L04-home-metadata-and-share-text: Home title, meta description and og:site_name, and the domain's current front-door metadata (P1, partial, customer path)

- Lives at: apps/web/src/app/layout.tsx metadata (root default, inherited by pages without their own); planned home metadata in apps/web/src/app/page.tsx
- Purpose: The title link and snippet for the domain in Google and in link previews; feeds Google's site name.
- State: Live 24/10/2026: the domain's front door (/auth/login) shows title 'Unite-Group Nexus' and description 'Private founder CRM and operating cockpit'. No home metadata is written.
- Evidence:
  - Grounded 2026-10-24: root layout title 'Unite-Group Nexus' and description 'Private founder CRM and operating cockpit' — repo apps/web/src/app/layout.tsx lines 10-11 (HEAD 2bfd888ef, 23/10/2026)
  - Grounded 2026-10-24: the saved live /auth/login page carries that title and description and no robots meta tag — curl https://unite-group.in/auth/login 24/10/2026 00:54 AEST (date not shown)
  - Grounded 2026-10-24: the IA draft proposes title 'Unite Group | Done-for-you marketing for small businesses' and a description offering 'websites that work, and the search work behind them' — design-discovery/ia/sitemap-and-wireframe.md line 191 (draft, 24/10/2026)
- Check: NONE. Proposed: curl / and assert the title, description and og:site_name strings. (watched failing: no, so not yet a control)
- Failure modes: Search shows 'Private founder CRM' for the brand; Pages without their own metadata inherit the private description; The proposed description promises websites and search work that do not run
- Customer sees on failure: A search result describing a private CRM, not a business they can buy from.
- Fix or owner: agent fix: write home metadata and a public root default from shipped facts. Phill approves the wording; merge stays with Phill.
- Depends on: L04-entity-naming, L04-home-p1-hero-copy; depended by: L02 audience and search: site name and title links

### L04-home-p2-pillars-copy: Home position 2: the four pillars, one line each, sub-pillar link text and status tags (P1, unknown, customer path)

- Lives at: Not written. Planned on /. Catalogue and status words drafted in design-discovery/ia/sitemap-and-wireframe.md sections 2.2 and 2.3
- Purpose: The internal-linking spine: every pillar and sub-pillar linked once with descriptive anchor text, each showing its honest state.
- State: Not written (24/10/2026). Founder pillars: Visibility, Experience, Conversion, Intelligence. Only living cards is shipped; the other lines are partial or candidate.
- Evidence:
  - Grounded 2026-10-24: brief position 2: 'The four pillars, each with one line and its sub-pillars as links (this is the internal-linking spine).' — design-discovery/BRIEF.md line 35 (24/10/2026)
  - Grounded 2026-10-24: the inventory lists living cards 'Shipped', the public AI chat 'Partial' (needs F9), the follow-up drip 'Partial' (F10) and social publishing 'Needs founder' (F6) — Wiki/customer-capability-inventory-2026-10-23.md section 1.5 (updated 24/10/2026)
  - Grounded 2026-10-24: the IA draft gives every catalogue item a status and a 'Public page may say' limit; Managed website updates and Website CRM may say only 'coming' — design-discovery/ia/sitemap-and-wireframe.md lines 103 and 112 (draft, 24/10/2026)
- Check: NONE. Proposed in the IA draft (section 6.3): a validation check that fails the build when a candidate carries a price or a buy path. (watched failing: no, so not yet a control)
- Failure modes: A candidate line reads as available (no 'coming' tag); Anchor text says 'learn more' instead of the page title; Pillar names drift between the block, the dropdown and the URLs
- Customer sees on failure: A menu of services that looks available, then an enquiry for something that cannot be delivered yet.
- Fix or owner: agent fix: render pillar copy from the product records with status tags. Phill confirms commercial availability before any status moves to shipped.
- Depends on: L04-product-content-model, L04-rule-advertise-only-shipped, L04-nav-and-breadcrumb-labels; depended by: L04-inner-pages-copy, L02 audience and search: pillar and sub-pillar pages

### L04-home-p4-how-it-works-copy: Home position 4: how it works (three steps) (P1, unknown, customer path)

- Lives at: Not written. Planned on /. Nearest live wording: STEPS in apps/web/src/app/cards/page.tsx lines 16-20
- Purpose: Answer 'what happens after I pay' in plain steps an assistant can quote.
- State: Not written for home (24/10/2026). /cards has three live steps. There is no way to send a logo and no turnaround is stated.
- Evidence:
  - Grounded 2026-10-24: /cards steps: 'Pick an opener', 'Send your details' ('Your logo, colours, contact details and the businesses you want linked.') and 'Approve a proof' — repo apps/web/src/app/cards/page.tsx lines 16-20 (HEAD 2bfd888ef, 23/10/2026)
  - Grounded 2026-10-24: the enquiry form fields are opener, first name, company, email, phone, website, message and a consent box, with no file upload — repo apps/web/src/app/cards/order/enquiry-form.tsx lines 64-136 (HEAD 2bfd888ef, 23/10/2026)
  - Grounded 2026-10-24: 'Delivery promise | Three steps, no deadline, no way to send a logo' and 'Turnaround | Stated nowhere' — Wiki/living-business-cards-offer-2026-10-23.md section (b) (updated 24/10/2026)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: A step promises a deadline, revision count or refund nobody has set; Step 2 asks for a logo with no way to send one; Steps describe /grow delivery that does not run
- Customer sees on failure: A buyer pays, then cannot send a logo and does not know when the card arrives.
- Fix or owner: agent fix: reuse the /cards steps and say how a logo is sent. Phill sets turnaround and revision rules before they are printed.
- Depends on: L04-order-terms-wording, L04-cards-showroom-copy, L06 funnel: after-payment step; depended by: L04-home-p6-answers-copy

### L04-home-p5-proof-copy: Home position 5: proof (real artefacts and labelled empty slots) (P1, unknown, customer path)

- Lives at: Not written. Planned on / and /results
- Purpose: Evidence, not adjectives: show what exists and show the gaps as gaps.
- State: Not written (24/10/2026). Citable today: the live card showroom and the RestoreAssist App Store listing. No named client, testimonial or measured result exists.
- Evidence:
  - Grounded 2026-10-24: 'There is no named client, testimonial or measured result we can cite. Write "none yet". CCW cannot be used as proof.' — Wiki/unite-group-nexus-ground-truth-2026-10-23.md 'Read this first' item 3 (updated 24/10/2026)
  - Grounded 2026-10-24: RestoreAssist on the Australian App Store (seller Phill McGurk, v1.0.5) is listed as verified 23/10/2026 and citable — Wiki/unite-group-nexus-ground-truth-2026-10-23.md section 4 (updated 24/10/2026)
  - Grounded 2026-10-24: brief nav item 3: Results shows only real artefacts, 'NO testimonials, NO client names, NO percentages', with '[PROOF TO COME]' placeholders — design-discovery/BRIEF.md line 28 (24/10/2026)
  - lead: the listing itself was checked through the iTunes Search API by the ground truth author on 23/10/2026; I did not reopen it (Wiki/unite-group-nexus-ground-truth-2026-10-23.md section 2.4)
- Check: NONE. Proposed: a ledger row per artefact with a dated URL, and a pre-release grep of the built HTML for bracket placeholders. (watched failing: no, so not yet a control)
- Failure modes: CCW or any client named without written consent and a record; Literal '[PROOF TO COME]' ships to production and reads as broken; Internal counts (RestoreAssist users) presented as customer proof; Films Phill rates 2 out of 10 presented as the quality bar
- Customer sees on failure: Invented or unconsented proof, or bracketed placeholder text that reads as an unfinished site.
- Fix or owner: agent fix: dated artefacts only, plain 'coming' wording for empty slots. Phill supplies any client consent (CCW is not citable today).
- Depends on: L04-claims-ledger, L01 business truth: what we may claim; depended by: L04-inner-pages-copy

### L04-home-p6-answers-copy: Home position 6: answers (four to six buyer questions) (P1, unknown, customer path)

- Lives at: Not written. Planned on / and /resources/faq
- Purpose: Handle objections before the form with plain answers an assistant can quote.
- State: Not written (24/10/2026). Ready to answer: what it is, the price, the tier difference. Not ready: turnaround, changing details later, film ownership, hosting length, refunds.
- Evidence:
  - Grounded 2026-10-24: buyer questions 'How long does it take?', 'Can I change my details later?' and 'Who owns the film and can I use it everywhere?' are marked 'Needs a decision' — Wiki/living-business-cards-offer-2026-10-23.md section (d) (updated 24/10/2026)
  - lead: FAQ rich results stopped appearing in Google Search from 7 May 2026, so FAQPage markup earns nothing visible (carried by design-discovery/ia/sitemap-and-wireframe.md position 6; the Google page was not opened by me)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: An answer states a turnaround or refund rule nobody has set; Invented numbers in an answer; Visible answer differs from FAQPage markup if markup is added
- Customer sees on failure: A promised timeframe or refund the business then does not honour.
- Fix or owner: Phill: decide hosting length, turnaround, refund and film licence (money and terms). agent fix: write the answers from shipped facts only.
- Depends on: L04-order-terms-wording, L04-claims-ledger; depended by: L04-inner-pages-copy

### L04-inner-pages-copy: Copy for pillar, sub-pillar, About, Results, Resources/FAQ and Contact pages (P1, unknown, customer path)

- Lives at: Not at HEAD. Planned routes in design-discovery/ia/sitemap-and-wireframe.md sections 1 and 3. Unmerged draft apps/web/src/app/aiw/page.tsx on branch origin/phillmcgurk/uni-2925-public-aiw-page
- Purpose: One page per pillar and sub-pillar for search and for the reader; About carries the founder story; Results carries the proof.
- State: None written at HEAD (24/10/2026). An unmerged /aiw explainer (130 lines, last commit 06/10/2026) says it holds no prices, statistics, testimonials or delivery promises.
- Evidence:
  - Grounded 2026-10-24: outside the founder area, HEAD has page files only for auth (3), preview, cards (2), docs, grow, root, privacy and terms — git ls-files 'apps/web/src/app/*page.tsx' minus '(founder)' on the Mini (HEAD 2bfd888ef, 23/10/2026)
  - Grounded 2026-10-24: branch origin/phillmcgurk/uni-2925-public-aiw-page adds apps/web/src/app/aiw/page.tsx (130 lines), last commit 06/10/2026, not in HEAD — git log and git diff --stat HEAD...branch on the Mini (06/10/2026)
  - Grounded 2026-10-24: the IA draft's top bar is 'What we do, Living cards, Results, About, Resources, Contact', with pillar pages /visibility, /experience, /conversion and /intelligence — design-discovery/ia/sitemap-and-wireframe.md line 161 and section 8 (draft, 24/10/2026)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: Thin near-duplicate pages (AEO and GEO, IA open question 3); Candidate services written as available; Pages ship with bracket placeholders
- Customer sees on failure: Dropdown links that lead to a 404, or pages that sell what does not run.
- Fix or owner: agent fix: write from product records and reuse the /aiw draft after a claim check. Phill approves the About wording.
- Depends on: L04-product-content-model, L04-founder-story-line, L04-claims-ledger; depended by: L04-nav-and-breadcrumb-labels

### L04-jsonld-home-organization-website: Home Organization and WebSite structured data (the entity record) (P1, unknown, customer path)

- Lives at: Not built. Planned on /. Entity record drafted in design-discovery/ia/sitemap-and-wireframe.md section 5.3
- Purpose: Tell Google who the business is (name, legal name, logo, contact) for an online-only business with no Business Profile.
- State: Not built (24/10/2026). A 256x256 cracked-U PNG is already public, though the IA draft says no logo file exists. Phone, email, ABN and sameAs values are not set.
- Evidence:
  - Grounded 2026-10-24: https://unite-group.in/logos/unite-group-nexus-emblem-256.png answered 200; it is a 256x256 cracked-U emblem (viewed) — curl, sips and image view (24/10/2026)
  - Grounded 2026-10-24: the IA entity record: trading name 'Unite Group', legal name 'Unite-Group Nexus Pty Ltd', phone and email 'none shown', sameAs 'none provable', logo 'no standalone file exists' — design-discovery/ia/sitemap-and-wireframe.md section 5.3 (draft, 24/10/2026)
  - Grounded 2026-10-24: Google: 'Don't use structured data to deceive or mislead users.' — developers.google.com/search/docs/appearance/structured-data/sd-policies (updated 10/07/2026)
- Check: NONE. Proposed: parse the JSON-LD on / and assert name, legalName and contactPoint equal the visible footer and contact band text. (watched failing: no, so not yet a control)
- Failure modes: LocalBusiness type used, which needs a street address the business does not have; JSON-LD phone or email differs from the visible text; sameAs lists accounts that do not exist
- Customer sees on failure: Wrong business details in search panels or AI answers.
- Fix or owner: agent fix: build from one entity record and point the logo at the live 256 px file. Phill: supply the phone, email and ABN (accounts).
- Depends on: L04-entity-naming, L04-home-p7-contact-band-copy, L04-home-p8-footer-copy; depended by: L02 audience and search: site name and entity

### L04-made-for-you-sample-film: Made-for-you ($449) sample film (P1, unknown, customer path)

- Lives at: Working folder /Users/phillmcgurk/session-handoffs/unite-cards/signature-449-phill/ (renders/ empty)
- Purpose: Show what $449 buys; the page sells it today with no sample.
- State: Does not exist as of 24/10/2026: one animatic (the-seam/animatic-the-seam-540x960.webm) and an empty renders folder.
- Evidence:
  - Grounded 2026-10-24: find for mp4, mov, webm and m4v returns only the-seam/animatic-the-seam-540x960.webm (23/10/2026 15:00) and renders/ is empty — find and ls in the signature-449-phill folder (24/10/2026)
  - Grounded 2026-10-24: draft ladder for the $449 tier: 'Show no sample as "yours". State no film length' — Wiki/living-business-cards-offer-2026-10-23.md section (c) (updated 24/10/2026)
  - Grounded 2026-10-24: 'Examples | 11 posters, all ending on the Unite logo. No finished Made-for-you sample exists' — Wiki/living-business-cards-offer-2026-10-23.md section (b) (updated 24/10/2026)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: An animatic or a Unite-logo film shown as a customer sample; No sample, so $449 is hard to judge
- Customer sees on failure: A $449 offer with nothing to show what they will get.
- Fix or owner: agent fix: finish one film to the reference-board bar, labelled 'sample' and 'AI-generated'. Phill judges it against the bar and approves any spend.
- Depends on: L03 design: film quality bar, L04-card-film-assets-and-rights; depended by: L04-home-p3-cards-strip-copy, L04-cards-order-copy

### L04-nav-and-breadcrumb-labels: Top bar, dropdown and breadcrumb labels (P1, unknown, customer path)

- Lives at: Not built. Rules in design-discovery/BRIEF.md section 1; labels drafted in design-discovery/ia/sitemap-and-wireframe.md sections 1 and 3
- Purpose: Words a first-time visitor understands; anchor text that tells Google what each page is; exactly one Contact.
- State: Not built (24/10/2026). Founder rules: no Home item, the pillar dropdown first, exactly one Contact. The dropdown label is an open question.
- Evidence:
  - Grounded 2026-10-24: 'No "Home" item in the top bar', 'The FIRST nav item is the pillar pages as a dropdown' and 'Exactly ONE Contact. No duplicate items.' — design-discovery/BRIEF.md lines 16-18 (24/10/2026)
  - Grounded 2026-10-24: the IA draft labels the dropdown 'What we do' (open founder question 1) and makes the breadcrumb root 'Unite Group', not 'Home' — design-discovery/ia/sitemap-and-wireframe.md lines 68 and 154, section 8 (draft, 24/10/2026)
- Check: NONE. Proposed: a DOM check that the header has exactly one link named Contact and no item named Home. (watched failing: no, so not yet a control)
- Failure modes: A 'Grow' label (one of the brief's suggestions) collides with the /grow page name; Living cards shows twice in the header (IA open question 4); The word 'Home' appears in breadcrumbs
- Customer sees on failure: A confusing menu with two routes to the same page, or two Contacts.
- Fix or owner: agent fix: one shared nav with these labels. Phill confirms the dropdown label.
- Depends on: L04-product-content-model, L04-rule-one-contact; depended by: L04-home-p2-pillars-copy, L04-inner-pages-copy

### L04-product-content-model: Product content model (one record per product with status, price and proof) (P1, unknown, not on customer path)

- Lives at: Not built. Specified in design-discovery/ia/sitemap-and-wireframe.md section 6; asked for in the founder spec section 10
- Purpose: Names, descriptions, availability and prices change through one controlled record, and the nav, pillar pages, llms.txt and JSON-LD all derive from it.
- State: Not built (24/10/2026). Prices live in two code lists (CARD_TIERS in order-view.tsx, GROW_PACKAGES in packages.ts) with no availability field.
- Evidence:
  - Grounded 2026-10-24: founder spec: 'Design the content model so public product names, descriptions, screenshots and service availability can be updated through a controlled content workflow.' — master spec paste line 114 (24/10/2026)
  - Grounded 2026-10-24: CARD_TIERS (order-view.tsx lines 10-25) and the GrowPackage type (packages.ts lines 4-13) hold names, prices and lines but no status or availability field — repo (HEAD 2bfd888ef, 23/10/2026)
  - Grounded 2026-10-24: the IA draft defines a record with status shipped, partial, candidate or hidden, and a check that fails the build when a candidate carries a price or a buy path — design-discovery/ia/sitemap-and-wireframe.md sections 6.1 and 6.3 (draft, 24/10/2026)
- Check: NONE (a build validation is proposed in the IA draft). (watched failing: no, so not yet a control)
- Failure modes: Prices copied by hand into new pages and drifting; A status flips without founder confirmation; llms.txt and JSON-LD written separately and disagreeing
- Customer sees on failure: Different prices or availability on different pages.
- Fix or owner: agent fix: build the record folder and the validation check, proven with a planted red case. Phill confirms each status change to shipped.
- Depends on: L04-rule-advertise-only-shipped; depended by: L04-home-p2-pillars-copy, L04-inner-pages-copy, L04-llms-txt-content, L04-nav-and-breadcrumb-labels

### L04-rule-one-contact: Rule: exactly one Contact, and the public contact details (P1, partial, customer path)

- Lives at: Nav rules in design-discovery/BRIEF.md; CONTACT_EMAIL in the legal pages; planned /contact and home contact band
- Purpose: One clear way to reach a person, with the same details on the page, in JSON-LD and in the footer.
- State: 24/10/2026: no Contact item yet (no nav). Offer pages show no phone or email; the legal pages show contact@unite-group.in. The domain's mail goes to Google; whether that mailbox is read is unknown.
- Evidence:
  - Grounded 2026-10-24: CONTACT_EMAIL = 'contact@unite-group.in' in both legal pages — repo privacy-policy/page.tsx line 11 and terms-of-service/page.tsx line 11 (HEAD 2bfd888ef, 23/10/2026)
  - Grounded 2026-10-24: dig +short MX unite-group.in printed '1 smtp.google.com.' — DNS lookup (24/10/2026)
  - Grounded 2026-10-24: 'Exactly ONE Contact. No duplicate items.' — design-discovery/BRIEF.md line 18 (24/10/2026)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: Mail to contact@ goes unread; Two Contact items, or two forms on one page; Different email or phone on the page and in JSON-LD
- Customer sees on failure: No reply from the address the site gives.
- Fix or owner: Phill: confirm which mailbox and phone are public and who reads them (accounts). agent fix: render them from one record.
- Depends on: L07 back-end: email account; depended by: L04-home-p7-contact-band-copy, L04-nav-and-breadcrumb-labels, L04-jsonld-home-organization-website

### L04-stripe-checkout-and-receipt-copy: Stripe checkout product text, confirmation message and receipt wording (P1, partial, customer path)

- Lives at: Stripe account behind STRIPE_PAYMENT_LINK_CARD_READY and STRIPE_PAYMENT_LINK_CARD_CUSTOM (the CARSI Pty Ltd account, settled by Phill)
- Purpose: The words the buyer reads while paying and straight after paying.
- State: Checkout text was read by another session on 24/10/2026; I did not open it. The confirmation and receipt wording were not seen in any source I read.
- Evidence:
  - lead: the Ready-made checkout shows 'Pay CARSI Pty Ltd', A$249.00 and 'Living Business Card - Ready-made: Pick one of the ten Unite Group card films. It ends on your logo and details. One-off price, GST included.' (cards offer wiki question 15)
  - lead: both checkouts collect email, full name, business name, billing address and phone, with no opener, logo or delivery field (Wiki/living-business-cards-offer-2026-10-23.md question 9, 24/10/2026)
  - lead: Phill said the checkout is 'already set up with a message and everything' (Wiki/living-business-cards-offer-2026-10-23.md question 15, 24/10/2026)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: Checkout says 'ten films' while the page shows 11 openers; No opener or logo field, so the order lacks the chosen film; Confirmation gives no next step
- Customer sees on failure: After paying, no clear next step and no way to say which film they chose.
- Fix or owner: Phill: change the product text and confirmation message in the Stripe dashboard (account access). agent fix: draft wording that matches the page.
- Depends on: L04-cards-order-copy, L07 back-end: Stripe account; depended by: L06 funnel: after-payment step
- Note: critic: Set status unknown: nothing was observed. Phill reads the Payment Link and receipt settings in the CARSI Stripe account and records the text, or the agent reads the rendered checkout in a browser without submitting.

### L04-voice-gate: Voice gate: humanizer scanner, unslop edit pass, voice rules (P1, partial, not on customer path)

- Lives at: ~/.agents/skills/humanizer/scripts/ai_tells.py; ~/.claude/skills/unslop/SKILL.md; Wiki/nexus-human-voice-2026-05-11.md; repo apps/empire/scripts/brand-guardian-lint.ts
- Purpose: Copy reads like Phill, not like AI: banned phrases, triads, em dashes, hedges, Australian register.
- State: The humanizer scanner passed all three live pages on 24/10/2026. unslop is a checklist with no script. The voice linter in apps/empire targets other paths and no CI job runs it.
- Evidence:
  - Grounded 2026-10-24: ai_tells.py exited 0 on the live /cards, /cards/order and /grow text (0.0, 0.0 and 2.7 tells per 1k words, limit 3.0) — python3 -I ai_tells.py --profile carsi (24/10/2026)
  - Grounded 2026-10-24: brand-guardian-lint.ts targets src/app/[locale], src/app/(public) and src/components/marketing; 'brand:lint' is only in apps/empire/package.json lines 112-113, not in .github — git grep on the Mini (HEAD 2bfd888ef, 23/10/2026)
  - Grounded 2026-10-24: the voice spec says 'No oxford comma in series of three'; the live /grow H1 reads 'More calls, more reviews, and found on Google and in AI answers.' — Wiki/nexus-human-voice-2026-05-11.md line 124; grow/page.tsx line 64 (HEAD 2bfd888ef, 23/10/2026)
  - Grounded 2026-10-24: VOICE-unite-group.md reads 'Status: APPROVED (SSOT) — locked by Phill McGurk 2026-07-08.' while the human voice spec shows 'voice-lint-pass: false' — nexus-copywriter references line 14; voice spec line 9 (06/10/2026)
- Check: python3 -I ~/.agents/skills/humanizer/scripts/ai_tells.py <page text> --profile carsi (manual, not in CI). Not watched failing. (watched failing: no, so not yet a control)
- Failure modes: Scanner passes copy that is still generic (it is a filter, not a judge); Two voice sources disagree and nobody picks one; Human sign-off skipped
- Customer sees on failure: Copy that sounds machine-written or generic.
- Fix or owner: agent fix: wire a voice linter to apps/web public copy in CI and name one voice source. Phill gives the human sign-off.
- Depends on: Wiki/nexus-human-voice-2026-05-11.md, nexus-copywriter VOICE-unite-group.md; depended by: L04-home-p1-hero-copy, L04-follow-up-email-copy, all L04 copy entries

### L04-ai-label-card-tiles: 'AI-generated' label on the /cards film tiles (P2, known, customer path)

- Lives at: apps/web/src/app/cards/editions.ts (AI_LABEL, line 65), rendered by apps/web/src/app/cards/edition-tile.tsx line 79; live https://unite-group.in/cards
- Purpose: Disclose AI generation on every film (charter: every generated image or film carries its label).
- State: Live 24/10/2026: all 11 tiles show 'AI-generated clip (Higgsfield)'; the intro also says 'Each clip is AI-generated in Higgsfield'.
- Evidence:
  - Grounded 2026-10-24: AI_LABEL = 'AI-generated clip (Higgsfield)' — repo apps/web/src/app/cards/editions.ts line 65 (HEAD 2bfd888ef, 23/10/2026)
  - Grounded 2026-10-24: the saved live /cards HTML contains 'AI-generated clip (Higgsfield)' 11 times — python3 count on curl copy 24/10/2026 00:48 AEST (date not shown)
  - Grounded 2026-10-24: test 'shows the signature reveal and all ten editions, each with its poster, clip and AI label' asserts each tile contains AI_LABEL — repo cards.test.tsx lines 22-32 (HEAD 2bfd888ef, 23/10/2026)
  - Grounded 2026-10-24: founder spec: 'The public site should market the agency's products, not explain which internal software was used to create its visuals.' — master spec paste line 92, section 7 (24/10/2026)
- Check: cards.test.tsx line 22 test (not run by me), plus a live count of the label string. (watched failing: no, so not yet a control)
- Failure modes: The test compares tiles with the constant, so a label reworded to drop 'AI-generated' would still pass (read from the test body); Naming the tool conflicts with the founder spec section 7
- Customer sees on failure: AI films with no disclosure.
- Fix or owner: agent fix: make the test assert the literal words 'AI-generated'. Phill decides whether the label keeps the tool name.
- Depends on: L04-card-film-assets-and-rights; depended by: L04-home-p3-cards-strip-copy, L04-ai-label-order-picker

### L04-home-media-labels-and-alt: Labels and text alternatives for new home media (hero renders, poster frame, any film) (P2, unknown, customer path)

- Lives at: Not built. Hero pipeline drafted in design-discovery/ia/pipeline-and-acceptance.md
- Purpose: Disclose AI generation where used, give the 3D hero a text alternative, keep every word in HTML and none in the canvas.
- State: Not built (24/10/2026). The draft pipeline keeps the canvas decorative and requires the H1, CTAs and pillar links in the server HTML.
- Evidence:
  - Grounded 2026-10-24: acceptance target 14: the H1, supporting sentence, both CTAs, the nav and the pillar links are in the server HTML with JavaScript disabled — design-discovery/ia/pipeline-and-acceptance.md line 296, section 5 (draft, 24/10/2026)
  - Grounded 2026-10-24: the canvas is decorative (aria-hidden) with the meaning carried by the DOM text beside it — pipeline-and-acceptance.md line 104, section 2.1 (draft, 24/10/2026)
  - Grounded 2026-10-24: doctrine rule 14: 'No text or logos generated by the model; composite real logos in post.' — Wiki/nexus-doctrine.md section 3 (updated 23/10/2026)
- Check: NONE. Proposed: curl / with JavaScript off asserting the strings (draft target 14). (watched failing: no, so not yet a control)
- Failure modes: Model-generated lettering or logo inside a render; Hero has no text alternative for screen readers; AI-made frames shown unlabelled
- Customer sees on failure: Garbled lettering in the hero, or a screen reader that announces nothing useful.
- Fix or owner: agent fix: record each hero asset's tool and rights when it is made, label AI-made ones, and keep the meaning in text beside an aria-hidden canvas.
- Depends on: L03 design: hero 3D structure, L04-home-p1-hero-copy; depended by: L05 front-end: hero component

### L04-jsonld-cards-product-offer: Product and Offer structured data for the two card tiers (P2, unknown, customer path)

- Lives at: None on /cards or /cards/order; would sit on /cards/order
- Purpose: Machine-readable price and availability for the one shipped product.
- State: None (24/10/2026): no JSON-LD block on /cards or /cards/order.
- Evidence:
  - Grounded 2026-10-24: no application/ld+json block in the saved live /cards and /cards/order HTML, and one on /grow — python3 parse of curl copies 24/10/2026 (date not shown)
  - Grounded 2026-10-24: 'add Product and Offer markup for the two card tiers only if it matches the visible price and AUD' — Wiki/living-business-cards-offer-2026-10-23.md section (d) (updated 24/10/2026)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: Markup price differs from the visible $249 or $449; GST flag wrong (card prices include GST); Markup added for a candidate product
- Customer sees on failure: A wrong price in a search result.
- Fix or owner: agent fix: generate the Offer data from CARD_TIERS with valueAddedTaxIncluded true and test it against the rendered text.
- Depends on: L04-cards-order-copy, L04-price-gst-abn-wording; depended by: L02 audience and search: product results

### L04-jsonld-grow-offercatalog: /grow OfferCatalog structured data (P2, known, customer path)

- Lives at: apps/web/src/app/grow/page.tsx lines 30-39, serialised by serializeJsonLd in grow/packages.ts line 64
- Purpose: Machine-readable prices for the three packages, matching the visible page.
- State: Live 24/10/2026: one OfferCatalog; each Offer's price is the setup fee, with Setup and Monthly price specifications (AUD, GST not included) that match the visible prices. Descriptions repeat the pitch lines; provider.name is the legal name.
- Evidence:
  - Grounded 2026-10-24: parsed live JSON-LD: Offers priced 495, 2495 and 3995 AUD with monthly specs 397, 497 and 995 (unitCode MON), valueAddedTaxIncluded false, provider 'Unite-Group Nexus Pty Ltd' — python3 parse of saved /grow (24/10/2026)
  - Grounded 2026-10-24: the markup is built from COMPANY_NAME and the Setup and Monthly UnitPriceSpecification lines — repo apps/web/src/app/grow/page.tsx lines 30-39 (HEAD 2bfd888ef, 23/10/2026)
  - Grounded 2026-10-24: test 'publishes an OfferCatalog with every package, prices marked ex GST' — repo apps/web/src/app/grow/__tests__/grow.test.tsx line 30 (HEAD 2bfd888ef, 23/10/2026)
  - Grounded 2026-10-24: Google: 'Your structured data must be a true representation of the page content.' — developers.google.com/search/docs/appearance/structured-data/sd-policies (updated 10/07/2026)
- Check: grow.test.tsx line 30 (not run by me) plus a live parse of the script block. (watched failing: no, so not yet a control)
- Failure modes: A description carries a claim with no record ('Answer every enquiry and earn more 5-star reviews.'); Offer price holds the setup fee, so a result could show $495 for a $397-a-month package (inference); provider.name is the legal name, not the planned trading name
- Customer sees on failure: Search or an assistant quoting an unproven promise as a package description.
- Fix or owner: agent fix: take descriptions from the same claim-checked source as the copy, and align provider naming with the entity record.
- Depends on: L04-grow-copy, L04-entity-naming; depended by: L02 audience and search: rich results

### L04-rule-australian-english: Rule: Australian English in all public copy (P2, partial, customer path)

- Lives at: Wiki/nexus-doctrine.md section 4 rule 5; repo .au-english.json and scripts/check-au-english.mjs (CI job au-english)
- Purpose: Spelling and register for an Australian buyer (colour, enquiry, -ise).
- State: The CI guard exists but its include list names 7 paths, none under apps/web, and it scans JSON and Markdown, not .tsx. Live pages were clean in my one-off scan (24/10/2026); llms.txt has 'optimization'.
- Evidence:
  - Grounded 2026-10-24: .au-english.json includes 7 paths (ccw-service markdown, 4 skills, 1 rule, 1 research doc) and none under apps/web — repo .au-english.json (last changed 19/08/2026)
  - Grounded 2026-10-24: ci.yml runs 'node scripts/check-au-english.mjs' (line 36) and the script header says 'JSON string values and Markdown prose are scanned' — repo (HEAD 2bfd888ef, 23/10/2026)
  - Grounded 2026-10-24: a US-spelling regex found nothing in the live /cards, /cards/order and /grow text and found 'optimizer' and 'optimization' in llms.txt; planted controls 'color' and 'center' found — python3 -I (24/10/2026)
- Check: NONE for page copy (the CI guard does not cover it). (watched failing: no, so not yet a control)
- Failure modes: US spelling ships unnoticed in .tsx copy; The guard reads green while blind to the pages (a scope gap, not a pass)
- Customer sees on failure: US spellings that read as not local.
- Fix or owner: agent fix: move page strings into a scanned content file or extend the guard to page text, proven with a planted red control.
- Depends on: none recorded; depended by: all public copy

### L04-rule-no-emoji: Rule: no emoji anywhere in public copy and files (P2, partial, customer path)

- Lives at: Wiki/nexus-doctrine.md section 3 anti-patterns (founder directive 23/10/2026)
- Purpose: Plain words only; emoji fail repo guards and read as AI slop.
- State: Live pages clean on 24/10/2026 (one-off scan). No standing check in the Unite-Group repo paths searched, and no emoji hook in this MacBook's settings.
- Evidence:
  - Grounded 2026-10-24: a code-point scan of 10 saved live pages and files found no pictographs; the planted control U+1F680 was found — python3 -I recheck_live.py on curl copies (24/10/2026)
  - Grounded 2026-10-24: git grep -l -i emoji over scripts/, .github/, the apps/web eslint config files and .husky printed nothing; control 'au-english' found in .github/workflows/ci.yml — repo (HEAD 2bfd888ef, 23/10/2026)
  - Grounded 2026-10-24: ~/.claude/settings.json has 0 lines matching 'emoji' and 30 matching '"hooks"' (control) — /usr/bin/grep -c (24/10/2026)
- Check: NONE standing. (watched failing: no, so not yet a control)
- Failure modes: An emoji enters through a pasted brief or a generated draft; Tick or cross symbols used as bullets
- Customer sees on failure: Emoji in copy, which the founder has ruled out.
- Fix or owner: agent fix: add a code-point check over public copy to CI, proven with a planted red control.
- Depends on: none recorded; depended by: all public copy

### L04-share-image-and-alt: Share image (Open Graph and Twitter) and its alt text (P2, partial, customer path)

- Lives at: apps/web/src/app/opengraph-image.png and twitter-image.png (same file), opengraph-image.alt.txt, twitter-image.alt.txt
- Purpose: The picture and words shown when any page is shared or previewed.
- State: Live on every public page checked (24/10/2026): a 1200x630 cracked U with 'UNITE-GROUP NEXUS'; alt 'Unite-Group Nexus — glowing orange U emblem on dark navy'. How the art was made is not recorded.
- Evidence:
  - Grounded 2026-10-24: og:image and og:image:alt are identical on /cards, /cards/order, /grow, /privacy-policy, /terms-of-service and /auth/login — python3 parse of saved curl copies 24/10/2026 (date not shown)
  - Grounded 2026-10-24: commit message: 'Phill approved the Unite-Group Nexus brand pack for the live sites (22/10/2026)', and the OG card uses 'the pack's 1200x630 image' — git log -1 2bfd888ef on the Mini (23/10/2026)
  - Grounded 2026-10-24: the image shows a cracked U with the wordmark 'UNITE-GROUP NEXUS' at 1200x630 — image viewed and sips, from git show HEAD:apps/web/src/app/opengraph-image.png (23/10/2026)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: One image and alt on every page, so a shared card link never shows a card; Alt text uses an em dash (a voice tell); If the art is AI-made, it carries no label
- Customer sees on failure: A generic logo preview when someone shares the card page.
- Fix or owner: agent fix: per-page share images for / and /cards with plain alt text, and record the pack art's origin from the brand pack source.
- Depends on: L04-entity-naming, L03 design: brand pack; depended by: L04-home-metadata-and-share-text

## Pieces that should exist but were not found

- Substantiation ledger for unite-group.in: The charter requires a source for every claim; the live pages carry about 30 checkable claims. (looked: repo apps/web/.claude/data/verified-claims.json (empty), git grep for readers, /usr/bin/grep of the vault and the session scratchpad)
- Copy for home positions 1 to 8: The landing page is the first product of the Website Operating System. (looked: repo apps/web/src/app/page.tsx (a redirect); design-discovery drafts (proposals only))
- Card order terms (refund, revisions, turnaround, hosting length, licence): A paid product is live at $249 and $449. (looked: repo page list (no /cards/terms), the Terms page source, cards offer wiki section (b))
- Reply and follow-up email templates for unite-cards and unite-smb leads: Both forms and the Privacy page promise an email. (looked: git grep under apps/web/src only; not database rows, other repos or the mail account)
- Stripe confirmation and receipt wording: The buyer reads it straight after paying. (looked: cards offer wiki (checkout text only); Stripe dashboard not opened (Phill's account))
- Pillar, sub-pillar, About, Results, Resources/FAQ and Contact page copy: The founder nav and the IA draft link to them. (looked: git ls-files of page.tsx outside the founder area; one unmerged /aiw draft branch)
- Customer film licence wording: Buyers will ask who owns the film and where they may use it. (looked: the Terms page source, the cards pages, cards offer wiki buyer questions)
- Origin and rights record for the brand pack share image and emblem: Charter: every generated image carries its label; rights must be known. (looked: commit 2bfd888ef message (says approved, not how it was made))
- Standing checks for emoji, US spelling, the internal agency name and bracket placeholders in public copy: These founder rules have no automated control on the page copy. (looked: repo scripts/, .github/, apps/web eslint config files, .husky, .au-english.json scope; ~/.claude/settings.json)
- Public phone number and a confirmed monitored contact mailbox: The contact band, JSON-LD contactPoint and the reply promises need them. (looked: live offer and legal pages; MX lookup only shows the domain accepts mail)
- Made-for-you sample film: The $449 tier is sold with no example. (looked: /Users/phillmcgurk/session-handoffs/unite-cards/signature-449-phill/ (animatic only, renders empty))
- Watermark and quality status of 9 posters and all 11 clips: Free-plan Higgsfield outputs may carry watermarks. (looked: viewed 2 posters (Forge, Skyline) only)
- Product and Offer structured data for the card tiers: The only shipped paid product has no machine-readable price. (looked: saved live /cards and /cards/order HTML (no JSON-LD block))

## Not looked at by this pass

- The card itself in the card kit (save-to-contacts, QR, link list)
- Stripe checkout, confirmation and receipt pages (wiki lead only; no payment made)
- Reply or drip templates stored as database rows, in other repos or in the mail account
- Nine of eleven posters and all eleven clips, for watermarks or quality
- Sibling wiki pages: competitors, seo-aeo-geo state of play, connections, build frontier, landing-page references
- Login, reset and forgot-password page copy; /docs; site.webmanifest text
- package.json scripts and lint-staged config as homes for an emoji or copy guard (only scripts/, .github/, eslint config files and .husky were searched)
- Tests were not run (no node on the Mini by house rule); the humanizer selftest was not run (no deliberate failures)
- Search Console, Bing and Google's rendered view of any page
- Whether contact@unite-group.in is a monitored mailbox
- Phill's restoration business details and any client consent records

## Sources opened

- Wiki (base /Users/phillmcgurk/2nd Brain/2nd Brain/Wiki/): website-operating-system-charter-2026-10-24, nexus-os, nexus-doctrine, customer-capability-inventory-2026-10-23, unite-group-nexus-ground-truth-2026-10-23
- Wiki: living-business-cards-offer-2026-10-23, nexus-human-voice-2026-05-11, brand-guardian, unite-cards/reference-board-2026-10-23 (lines 1-4)
- /Users/phillmcgurk/2nd Brain/2nd Brain/Sources/2026-10-24-ai-marketing-agency-website-master-spec-paste.md
- Scratchpad design-discovery/BRIEF.md; design-discovery/ia/sitemap-and-wireframe.md (draft); design-discovery/ia/pipeline-and-acceptance.md sections 2.1, 4.3 and 5 (draft)
- ~/.claude/skills/claim-verifier/SKILL.md; ~/.claude/skills/humanizer (scripts/ai_tells.py under ~/.agents); ~/.claude/skills/unslop/SKILL.md
- ~/.claude/skills/nexus-copywriter/references/DOCTRINE.md (ledger section) and VOICE-unite-group.md (status line)
- Repo via ssh unite-mac-mini, /Volumes/Mini Mini 2T Storage/code/Unite-Group at HEAD 2bfd888ef: apps/web/src/app/cards/ (page.tsx, editions.ts, edition-tile.tsx, order/page.tsx, order/order-view.tsx, order/enquiry-form.tsx)
- Repo: apps/web/src/app/grow/ (page.tsx, packages.ts, lead-form.tsx), layout.tsx, page.tsx, privacy-policy/page.tsx, terms-of-service/page.tsx, lib/legal/company.ts
- Repo: apps/web/public/llms.txt, robots.txt, sitemap.xml; opengraph-image.png and alt text; public/cards/media and public/logos listings; commit 2bfd888ef message
- Repo: cards.test.tsx, grow.test.tsx, grow-jsonld.test.tsx, company.test.ts (test names and the AI label test body); .au-english.json; scripts/check-au-english.mjs header; .github/workflows/ci.yml
- Repo: apps/web/.claude/data/verified-claims.json; apps/web/.claude/rules/slop-prevention.md head; apps/empire/scripts/brand-guardian-lint.ts; apps/empire/package.json; branch origin/phillmcgurk/uni-2925-public-aiw-page
- Live via curl 24/10/2026 00:48 AEST: https://unite-group.in/ , /cards, /cards/order, /grow, /llms.txt, /robots.txt, /sitemap.xml, /privacy-policy, /terms-of-service, /auth/login, two posters, the emblem and the OG image
- WebFetch 24/10/2026: Higgsfield ownership help article; Google structured data general policies; Consumer Affairs Victoria pricing page
- DNS: dig +short MX unite-group.in
- Local: ~/.claude/settings.json (grep counts only), ~/.claude/hooks/PreToolUse listing, memory note no-emoji-hard-block-founder-directive-2026-10-23.md
- /Users/phillmcgurk/session-handoffs/unite-cards/signature-449-phill/ (ls and find for video files)

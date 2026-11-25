---
type: wiki
updated: 2026-11-25
---

# Living business cards: the offer as shipped, and how to sell it

Checked on 23/10/2026 against the live site (https://unite-group.in), the Unite-Group working checkout and the earlier card research. It feeds the spec for the new unite-group.in landing page. House rules applied: [[nexus-doctrine]]. Film references: [[unite-cards/reference-board-2026-10-23]].

Labels: **UNVERIFIED** means no current source was opened. **Second-hand** means a note from another research pass that I did not re-open. **Live** means read from the public site on 23/10/2026.

## Update 25/11/2026: what changed since this page was written

The sections below describe the site on 23/10/2026. Re-read on 25/11/2026, several gaps are closed. Where the two disagree, this update wins.

- Tiers are now named Starter pack ($249, 3 rounds of changes) and Business Pack ($449, 10 rounds), plus staff cards at $199 each with no limit, all GST included. Payment is taken by CARSI Pty Ltd. Grounded 2026-11-25: https://unite-group.in/cards/order (fetched 2026-11-25).
- "ABN pending" is gone: every footer shows ABN 95 691 477 844. Card order terms now exist with delivery targets (preview within 5 business days of receiving details), revisions, 12 months' hosting, refunds and ACL wording. Grounded 2026-11-25: https://unite-group.in/cards/terms (fetched 2026-11-25).
- Crawler files now match the pages: sitemap lists /cards, /cards/order and /cards/terms; llms.txt describes the card and links the order page; robots.txt no longer blocks GPTBot or ChatGPT-User. Grounded 2026-11-25: https://unite-group.in/sitemap.xml, /llms.txt, /robots.txt (fetched 2026-11-25).
- First-party privacy-safe analytics (site_events) is live and keeps utm tags, except tags with 6+ digits in a row (UNI-3570).
- Still open: 0 live sales and 0 enquiries as of 25/11/2026; the $199 Stripe product text does not match the site (UNI-3569); card follow-up emails are switched off. How to sell it now: [[income-plan-ranked-2026-11-25]].

## What this means for the Unite-Group landing page

1. Lead with the card. Two one-off prices are live and sit in the page's own HTML (Ready-made $249, Made for you $449, GST included), so show them above the fold and go straight to checkout.
2. Advertise only what has been seen working. Save-to-contacts, wallet pass, NFC, turnaround, guarantees, analytics and any film that ends on a customer's logo are not shown or not proven today.
3. Fix trust before traffic. Every footer says "ABN pending", the Terms page describes a private internal platform, and no page states refund, delivery, revision or licence terms.
4. Build for answers. The sitemap says "private console", robots.txt says "private founder CRM" and llms.txt says there is no public pricing page. Write answer-first copy around "video business card" and "digital business card Australia", never "living business card".
5. Make /grow the second rung, not a twin. Its prices are monthly and exclude GST, no pay button is live and most lines are unverified. Use the free audit as the bridge and name only what is delivered.

## (a) The offer as it exists today

Facts only. Each table is followed by the lines that ground it.

### The card offer (live)

| Part | What the live page says | Page |
|---|---|---|
| Promise | "A business card that opens like a film and ends on your logo." One link or QR code. It plays a short opener, shows your details, saves to contacts in one tap and links to your businesses. | /cards |
| Openers | 11 clips: the Signature reveal plus ten editions (Blueprint, Forge, Constellation, Ink, Rewind, Skyline, Origami, Portal, Restoration, Magnet). Each runs about four seconds and is labelled "AI-generated clip (Higgsfield)". Every example ends on the Unite Group logo. | /cards |
| Ready-made, $249 | "Pick one of the ten card films below. It ends on your logo and details." Button "Order ready-made" goes to Stripe. | /cards/order |
| Made for you, $449 | "We make a film for your business. You approve a private proof before it goes live." Button "Order made for you" goes to Stripe. | /cards/order |
| Terms shown | "One-off price, GST included. No subscription. Pay securely with Stripe." | /cards/order |
| Talk first | "Prefer to talk first? Send your details and we'll call you." Form: opener, name, business name, email, phone, website, notes, marketing-consent tick. | /cards/order |
| Process | Pick an opener. Send your details (logo, colours, contact details, the businesses to link). Approve a proof ("a private link to check before anything goes live"). | /cards |
| Seller line | "Unite-Group Nexus Pty Ltd · ABN pending", with Privacy and Terms links. | all three pages |

Grounded 2026-10-23: the promise, the 11 labelled clips, the "Every example ends on the Unite Group logo" line, the three steps and the footer — https://unite-group.in/cards (no date on page; fetched 2026-10-23)
Grounded 2026-10-23: the two tiers, the price line, the talk-first form and the ABN footer — https://unite-group.in/cards/order (no date on page; fetched 2026-10-23)
Grounded 2026-10-23: the price and "GST included" are in the raw HTML returned to a plain HTTP request with no JavaScript run — https://unite-group.in/cards/order (no date on page; fetched with curl 2026-10-23)
Grounded 2026-10-23: the two order buttons are plain links to buy.stripe.com with no `/test_` path prefix, and the page HTML contains no `client_reference_id`, so nothing ties the chosen opener to the payment — https://unite-group.in/cards/order (no date on page; fetched 2026-10-23). I did not open the Stripe links, so that they take payment is UNPROVEN.
Grounded 2026-10-23: the founder set the tiers and prices ("Please use $249 and $449 as the 2 tiers pricing"; Ready-made = pick one of the 10 existing card films; Made for you = a film made for the business with a private proof; one-off, GST included) — /Users/phillmcgurk/.claude/projects/-Users-phillmcgurk/memory/money-plan-v2-2026-10-23.md lines 25-28 (modified 2026-10-23)
Grounded 2026-10-23: the working checkout I read still has the enquiry-only order page ("We're not taking orders online yet.", no Stripe or price strings), so live is ahead of it — /Users/phillmcgurk/.claude-worktrees/Unite-Group-nexus-brand/apps/web/src/app/cards/order/order-view.tsx line 26 (read 2026-10-23). The memory file above names the commits that added the prices as 5eb5469c6 and ce25b64d6 on branch fix/cards-order-poster-crop. Whether that branch is merged to main is not established here.
Grounded 2026-10-24: merged. origin/main 2bfd888ef (the Mini home clone) carries f967ab68d "feat(cards): public living-card showroom" (#1215, 23/10) and f6a691f5c "Fix/cards order poster crop" (#1217, 23/10); its order-view.tsx shows each tier only while STRIPE_PAYMENT_LINK_CARD_READY or STRIPE_PAYMENT_LINK_CARD_CUSTOM holds an https buy.stripe.com link and renders a NOT ONLINE YET banner otherwise, so the live page showing both tiers means both links are set in production — ssh read of /Volumes/Mini Mini 2T Storage/code/Unite-Group at 2bfd888ef

### What sits behind the card pages

| Part | State | Evidence |
|---|---|---|
| Enquiry form | Posts to the public lead route, which writes the CRM leads table. The form sends `business_key: 'unite-cards'` | repo lines below |
| Alert to the founder | No code found that emails or messages anyone when an enquiry arrives (UNVERIFIED system-wide) | search scope below |
| Logo upload | None. The form has no file field, yet step 2 asks for a logo | live page text |
| Analytics | None of the common markers found in /cards, /cards/order or /grow | marker list below |
| The card itself | Built in the Synthex card kit, outside the folder I read. Save-to-contacts, link list and QR behaviour were not tested | `editions.ts` header |
| Media | 22 files, 13 MB: ten edition clips of 0.6 to 2.0 MB, the signature reveal (1.0 MB) and 11 posters. A clip plays on hover or tap, muted, loaded on demand | media folder, tile file |

Grounded 2026-10-23: the enquiry form sends `business_key: 'unite-cards'` and the growth form sends `business_key: 'unite-smb'` — /Users/phillmcgurk/.claude-worktrees/Unite-Group-nexus-brand/apps/web/src/app/cards/order/enquiry-form.tsx line 27 and .../grow/lead-form.tsx line 26 (read 2026-10-23)
Grounded 2026-10-23: the lead route writes the CRM leads table and a `lead_captured` event — /Users/phillmcgurk/.claude-worktrees/Unite-Group-nexus-brand/apps/web/src/app/api/leads/route.ts (read earlier this session, 2026-10-23)
Grounded 2026-10-23: the public allowlist includes /cards, /cards/order, /grow, /api/leads and /cards/media, and the comment on line 79 still says "no payment", which is stale — /Users/phillmcgurk/.claude-worktrees/Unite-Group-nexus-brand/apps/web/src/proxy.ts lines 62-79 (read 2026-10-23)
Grounded 2026-10-23: the non-test files that mention the leads table or the `lead_captured` event are the lead route, the front-desk webhook, the overnight summary, the activity timeline, the auto-executor, the lead-conversion executor and the generated types. A search of the five files other than the route and the types for notify, telegram, email, sendMail, resend and slack found column names, a redaction pattern and comments, and no sending call. The lead route was checked earlier for email-sending code with the same result — /Users/phillmcgurk/.claude-worktrees/Unite-Group-nexus-brand/apps/web/src/ (`lib/command-centre/overnight-summary.ts` line 218, `lib/crm/`, `app/api/webhooks/front-desk/route.ts`; searched 2026-10-23). Not searched: database triggers, Vercel jobs, Stripe's own emails, the Hermes agents, any other repo.
Grounded 2026-10-23: no Google Tag Manager, gtag, Plausible, Vercel Insights, PostHog, Meta pixel, Hotjar, Clarity or Segment marker appears in the HTML of the three pages; other tools would not show — https://unite-group.in/cards, /cards/order, /grow (fetched 2026-10-23)
Grounded 2026-10-23: the card kit is the source of the clips and all end on "the cracked-U logo Phill made current on 22/10/2026" — /Users/phillmcgurk/.claude-worktrees/Unite-Group-nexus-brand/apps/web/src/app/cards/editions.ts lines 1-7 (read 2026-10-23)
Grounded 2026-10-23: a tile shows a poster at rest and plays its 4 second clip on hover or tap, with `preload="none"`, muted — /Users/phillmcgurk/.claude-worktrees/Unite-Group-nexus-brand/apps/web/src/app/cards/edition-tile.tsx lines 8, 34-48 (read 2026-10-23)
Grounded 2026-10-23: the media folder holds 22 files and 13 MB — /Users/phillmcgurk/.claude-worktrees/Unite-Group-nexus-brand/apps/web/public/cards/media (listed 2026-10-23)

### The growth offer (/grow)

| Package | Monthly | Setup | What it lists |
|---|---|---|---|
| Local Growth | $397 | $495 | 24/7 AI chat on your website; Google Business Profile set up and kept active; review requests and replies; monthly report |
| Website + Found | $497 | $2,495 | Everything in Local Growth; 5-page website with chat, lead capture, hosting and care; structured data and llms.txt; before and after speed and visibility scores |
| Lead Machine | $995 | $3,995 | Everything in Website + Found; monthly AI-answer checks (ChatGPT, Perplexity, Google) and fixes; a page per service area; 4 approved social posts a week; one short video a month |

All AUD and excluding GST ("Prices in AUD, excluding GST."). No Stripe link is rendered. Every call to action goes to a free AI-visibility audit form. Step 1 promises "You get the numbers", step 2 "Your package goes live in days, not months", and step 3 monthly before and after screenshots and scores.

Grounded 2026-10-23: packages, prices, the ex-GST line, the audit form and the steps — https://unite-group.in/grow (no date on page; fetched 2026-10-23)
Grounded 2026-10-23: the live /grow HTML holds zero buy.stripe.com links, and the code shows a pay button only when a Stripe Payment Link variable is set and valid — https://unite-group.in/grow (fetched 2026-10-23) and /Users/phillmcgurk/.claude-worktrees/Unite-Group-nexus-brand/apps/web/src/app/grow/packages.ts lines 72-85 (read 2026-10-23)
Grounded 2026-10-23: /grow carries two JSON-LD blocks and /cards and /cards/order carry none — https://unite-group.in/grow, /cards, /cards/order (fetched 2026-10-23)
Grounded 2026-10-23: I found no code that produces the audit or sends the follow-up email; the search was not exhaustive (it covered the lead route, its consumers and the grow and cards folders) — /Users/phillmcgurk/.claude-worktrees/Unite-Group-nexus-brand/apps/web/src/app/api/leads/route.ts and the folders above (searched 2026-10-23)

### Already decided by the founder

- Business card films are the first-money priority. Grounded 2026-10-23: [[nexus-doctrine]] section 2 line "Business card films: first money priority now" — /Users/phillmcgurk/2nd Brain/2nd Brain/Wiki/nexus-doctrine.md line 26 (2026-10-23)
- Prices are $249 and $449 (the earlier $490 is superseded). Source: the money-plan memory file above, lines 25-28.
- The founder rates the current films "2 out of 10, absolute boredom". Grounded 2026-10-23: /Users/phillmcgurk/2nd Brain/2nd Brain/Wiki/unite-cards/reference-board-2026-10-23.md line 3 (2026-10-23); same verdict on an earlier card-film session in /Users/phillmcgurk/.claude/projects/-Users-phillmcgurk/memory/look-at-real-work-and-your-own-output.md lines 11-14 (2026-10-23). Under the doctrine, work below the bar is a preview, never done.
- No finished Made-for-you film was found. Grounded 2026-10-23: the only video file in the $449 working folder is an animatic (file not opened); budget.md, written 15:36 on 2026-10-23, says 0 of 30 generations were used because both generators needed a login — /Users/phillmcgurk/session-handoffs/unite-cards/signature-449-phill/ (the-seam/animatic-the-seam-540x960.webm, budget.md, tools-check.md; all 2026-10-23, folder searched to any depth for mp4, mov, webm and m4v). A render prompt was written later that day (16:20), so later work may exist elsewhere.
- Per-build usage caps for the card factory (Phill, 24/10/2026, state as of that date): Level 1 (Ready-made, $249) 3 iterations and at most $25 of usage (about $8 an iteration); Level 2 (Made for you, $449) 10 iterations and at most $45 (about $4.50 an iteration); extra-business add-on on Level 2, $199 each, at most $25 of usage each. An iteration edits the locked recipe and never rebuilds the film. Usage is tracked per client per iteration and flagged before a cap is crossed. "Usage" is Claude Max subscription usage expressed as dollar-equivalents, not API billing (Phill: "We are not using API - We are using Max Claude"). The $199 add-on was not on the live site on 24/10/2026. Source: Phill's two pastes to session phillmcgurk-e4 on 24/10/2026; the factory (Margot's first piece) is built by session phillmcgurk-1f on branch feat/margot-orchestrator.

### How the pages are found today

| File | What it says | Effect |
|---|---|---|
| robots.txt | Allows everything except /founder/, /api/ and /docs. Blocks GPTBot, ChatGPT-User, CCBot, anthropic-ai and Claude-Web outright. Comment: "Block AI training crawlers from private business data." | OAI-SearchBot, ClaudeBot, Claude-SearchBot and Claude-User are not blocked. ChatGPT-User is. |
| sitemap.xml | Lists only /, /privacy-policy and /terms-of-service (lastmod 2026-08-10). Comment: "This is a private console, not a marketing site." | /cards, /cards/order and /grow are not listed. |
| llms.txt | "There is no public marketing landing page, contact form, or pricing page on this domain." Names the product "Unite Hub". | Tells machines the opposite of the live pages. |
| / | Redirects to the login page | The domain's front door is a sign-in. |

Grounded 2026-10-23: robots.txt content, including its header comments "Unite-Group Nexus — private founder CRM" and "authenticated routes are blocked" — https://unite-group.in/robots.txt (no date on file; fetched 2026-10-23)
Grounded 2026-10-23: sitemap content and comment — https://unite-group.in/sitemap.xml (lastmod 2026-08-10; fetched 2026-10-23)
Grounded 2026-10-23: llms.txt content — https://unite-group.in/llms.txt (no date on file; fetched 2026-10-23)
Grounded 2026-10-23: `/` answers HTTP 307 to /auth/login?redirectTo=%2F — https://unite-group.in/ (fetched 2026-10-23)

## (b) What is missing before a landing page can sell this

Founder decisions are facts or choices only a person can supply. Build work is what agents can do once the fact exists.

| Item | State today | Founder decides or supplies | Build does |
|---|---|---|---|
| Pricing display | On /cards/order only. /cards shows no price | Confirm $249 and $449 stay. Say whether /grow shows GST-inclusive figures | Both card prices above the fold on the landing page, one GST rule across the offer |
| Checkout versus enquiry | Both exist. The opener pick is not tied to the Stripe buttons | Whether a paid order needs a call before work starts | Pick the opener first, then pay, and carry the pick into the order record |
| Seller identity | "ABN pending": the ABN setting is unset or fails its check | The company's ABN and GST status (UNVERIFIED) | Set the ABN setting so the footer prints it |
| Order terms | The Terms page is the private-app terms. It has no refund, delivery, revision, hosting or licence text | Refund, revision, hosting-length and licence rules in plain words, then a legal check | An order-terms page linked from the buttons and footer |
| Delivery promise | Three steps, no deadline, no way to send a logo | What the buyer sends and how (reply, upload, form) | An upload or reply step after payment and a thank-you page that says what happens next |
| Turnaround | Stated nowhere | A number of days per tier that the team can meet (capacity UNVERIFIED) | Show it only after the founder sets it |
| Examples | 11 posters, all ending on the Unite logo. No finished Made-for-you sample exists (one animatic in a working folder) | Which real or own-brand logos may appear as samples | One or two samples ending on a non-Unite logo, labelled "sample" |
| Testimonials | None on any of the three pages | Any real customer, with written permission | A hidden slot until one exists. Never invented |
| Guarantees | The private proof is the only promise | Any promise beyond the law, for example a refund before approval | Print it once, beside the buttons |
| Who is alerted | No alert code found for enquiries or payments (UNVERIFIED system-wide) | Who answers "we'll call you", and how fast | Send each enquiry and payment to that person |
| Measurement | No analytics markers found | Which free tool to use | Count visits, tile plays, button clicks, Stripe clicks and enquiries |
| Discovery | Crawler files call the site a private console or founder CRM. The order-page description is stale | Whether AI assistants may read the public pages | Rewrite sitemap, llms.txt and robots rules. Update metadata |

Grounded 2026-10-23: the Terms page is titled "Terms of Service — Unite-Group Application", "Last updated: 20 June 2026", describes a private single-operator business platform, and has no line containing refund, cancel, deliver, order, payment, GST, consumer guarantee or proof — https://unite-group.in/terms-of-service (fetched 2026-10-23; keyword count on the extracted text). I did not read the Privacy page, so whether it covers enquiry data and marketing consent is UNVERIFIED.
Grounded 2026-10-23: "ABN pending" prints whenever the ABN setting is "unset, blank or fails the ABN checksum" — /Users/phillmcgurk/.claude-worktrees/Unite-Group-nexus-brand/apps/web/src/lib/legal/company.ts lines 4-6 (read 2026-10-23). Whether the company holds an ABN or GST registration is UNVERIFIED.
Grounded 2026-10-23: the order page title is "Get your own living card | Unite Group" and its description is "Ask Unite Group to build your living business card. Choose your opener and send your details."; /cards says "then ask us to build yours" — https://unite-group.in/cards/order and /cards (fetched 2026-10-23). Neither mentions a price or payment.
Grounded 2026-10-23: all three pages use the same social-share image — the og:image tag on https://unite-group.in/cards, /cards/order and /grow (fetched 2026-10-23)
Grounded 2026-10-23: the poster images visible in my render (about 8 of 11; the right-hand column is cropped away) each show the same cracked U on a different background with the "UNITE-GROUP NEXUS" wordmark — render of https://unite-group.in/cards/order at about 500 px layout cropped to 390 px, taken this session and not kept in the vault. The crop hides the right edge, so I draw no conclusion about clipping.

### Consumer-law limits on what the page may say

This is a research summary, not legal advice. A lawyer should read the final copy.

- A price shown to the public must be the single price including GST, at least as prominent as any part price. Business-only price statements are exempt, but a public landing page is not business-only (inference).
- A "no refunds" sign or policy cannot override the consumer guarantees. Services must be done with due care and skill, fit for purpose and within a reasonable time.
- For contracts with periodic payments, such as the /grow monthly fees, the page allows the total to be less prominent than the part prices, as long as it is not deceptive.
- Those rights cover a business buying for its own use when the cost is under $100,000, so they appear to cover the card prices and the /grow prices shown (inference).

Grounded 2026-10-23: "The single price is the total of all measurable costs ... including the amount of any tax, duty, fee, levy or charges (for example, GST)"; "The single price must be as clear and obvious to a consumer as the most prominent component of the price"; civil and criminal penalties apply; for contracts with periodic payments the total can be less prominent than the part prices but must not be deceptive (as read by the page-reading tool, so check the wording) — https://www.consumer.vic.gov.au/consumers-and-businesses/products-and-services/business-practices/advertising-and-promotions/pricing (Consumer Affairs Victoria; last updated 2023-10-13)
Grounded 2026-10-23: the exemption for business-to-business price representations is as reported by a search summary of the ACCC guide; the guide itself returned HTTP 403, so it is second-hand — https://www.accc.gov.au/publications/advertising-selling/advertising-and-selling-guide/pricing/component-pricing (ACCC; date not seen)
Grounded 2026-10-23: "You can't have a store policy that overrides a consumer guarantee rights, such as 'no refunds' signs", and a business has consumer rights when it buys to help run the business at a cost under $100,000 — https://business.gov.au/legal/fair-trading/australian-consumer-law-and-your-business (business.gov.au; no date shown)
Grounded 2026-10-23: service guarantees are "Due care and skill", fit for purpose and "Reasonable time", with the $100,000 limit for purchases from 1 July 2021 — https://www.consumer.vic.gov.au/consumers-and-businesses/products-and-services/refunds-repairs-and-returns/guarantees-that-apply-automatically (Consumer Affairs Victoria; last updated 2023-10-13)

### Stale or wrong framings found (do not copy)

| Claim | Where | What is true today |
|---|---|---|
| "ten editions", "ten card films" | /cards, /cards/order | 11 openers: the signature plus ten. Say whether Ready-made includes the signature |
| "cards not live" | description line of the money-plan memory | The order page shows prices and Stripe buttons today |
| $490 price | money-plan memory lines 25-26 | Superseded by $449 the same day (line 28) |
| "no pricing page on this domain" | llms.txt | /cards/order and /grow both show prices |
| "no payment" | `proxy.ts` line 79 comment, order-page description | The page now sells. Comment and description are stale |
| Synthex as a live product with prices and users | [[businesses-overview]] (2026-05-11), [[synthex-evidence-brief-2026-05-13]] | Founder rule: Synthex is the internal marketing agency. Keep it off the landing page |
| "$799 freelancer anchor" | money plan v2 line 11 | UNVERIFIED. The listing returned HTTP 404 on 2026-10-23 |

Grounded 2026-10-23: the money plan says "Freelance animated intros sell at about $799, and NFC tap cards at $50 to $100" next to the superseded $490 price — /Users/phillmcgurk/mission-control/money/2026-10-23-MONEY-PLAN-v2.md line 11 (2026-10-23)
Grounded 2026-10-23: the Gumroad listing for the $799 animated card returned HTTP 404 to a direct fetch, while a search snippet still describes it as a 30 to 40 second video and does not mention NFC — https://harmonicove.gumroad.com/l/Animated-Video-Business-Cards (seller Harmonicove; undated)
Grounded 2026-10-23: both wiki pages describe Synthex as a live product with prices and users, which the founder's standing rule rejects — /Users/phillmcgurk/2nd Brain/2nd Brain/Wiki/businesses-overview.md line 14 (2026-05-11) and /Users/phillmcgurk/2nd Brain/2nd Brain/Wiki/synthex-evidence-brief-2026-05-13.md (2026-05-13). Neither page mentions business cards.

## (c) Draft offer ladder: card, site, growth

Draft only. Prices are the ones live today. Nothing here is a founder decision.

| Rung | Offer | Price shown today | Copy rule |
|---|---|---|---|
| 1 | Ready-made card | $249 one-off, GST included | Say: pick one of the films, it ends on your logo and details. Do not say how fast, or that it saves to contacts, until both are timed and tested |
| 2 | Made-for-you card | $449 one-off, GST included | Say: we make a film for your business and you approve a private proof first. Show no sample as "yours". State no film length |
| 3 | Free AI-visibility audit | Free | Say what is checked: site speed, Google Business Profile, whether ChatGPT, Perplexity and Google mention you. Promise the numbers only once a named person produces them |
| 4 | Local Growth | $397/month plus $495 setup, excl. GST | List only lines already running for a paying customer |
| 5 | Website + Found (the site rung) | $497/month plus $2,495 setup, excl. GST | Describe llms.txt and structured data as files we publish, never as a promise of AI citations |
| 6 | Lead Machine | $995/month plus $3,995 setup, excl. GST | Same rule. Social posts and videos only if the approval step exists |

Gaps in the ladder:

- The first website step is about 5.5 times the Made-for-you price in setup alone, and no website-only offer exists. Whether to add a smaller step is a founder decision. I have not invented one.
- The bridge from card to growth is the free audit that already has a form. It only works if someone delivers the audit.
- Pitching /grow on the same page as the cards may split the attention of a buyer who wants one cheap thing (inference). Put the card first, give /grow its own section lower down, and keep its prices in the same GST style as the card.

Rules for every line of copy:

1. One price, GST included, as the biggest number. Show an ex-GST figure only beside it and smaller.
2. No "no refunds" wording. Write the real refund and revision rule once the founder sets it.
3. Name what the buyer gets (a film, a private proof, a link and a QR code). Do not promise outcomes such as more calls or more customers. The doctrine fails copy with one unverifiable specific claim.
4. Keep the "AI-generated" label on every clip. Naming the tool is optional.
5. A sample is a sample. Never imply a customer result.
6. Do not offer a wallet pass or an NFC card. Neither exists. An NFC pass needs an Apple-issued entitlement, and a Google pass that holds personal details may need Google's approval (see the grounded lines below).
7. Do not mention Synthex.
8. "No subscription" stays only if the card page stays online without a fee, and the page says for how long.
9. Remove "in days, not months" from /grow until delivery has been timed.

Price anchors (all UNVERIFIED or second-hand):

- Done-for-you animated card intro: about $799, currency unknown, from a listing that is now a 404.
- Self-serve digital card apps start free. Paid tiers run from about $5 to $30 a month per person, with outliers such as V1CE at GBP 49.99, and currencies are mostly not stated. NFC cards run from $5 to about $100 one-off. Tapt prices Australian teams by profile count from $99 a year (5 to 9 profiles).
- Inference: $249 and $449 sit above apps and NFC cards and below the $799 lead, so the page has to justify the price with the produced film and the done-for-you proof, not with wallet, CRM or analytics features that competitors give away.

Grounded 2026-10-23: competitor and price notes (Blinq, Popl, HiHello, Linq, V1CE, Mobilo, Dot, Tapt, Bunnings NFC cards; wallet passes free on Blinq and HiHello; video on the card is small, HiHello clips of 3 to 5 seconds dated 2025-06-06) — /Users/phillmcgurk/session-handoffs/wiki-pilot/unite-cards/market.md (second-hand; its pricing pages were opened 2026-10-23 by an earlier pass and I did not re-open them; Popl, Linq and Dot official pages were unreadable there)
Grounded 2026-10-23: "No competitor I read sells" a produced film that ends on your own logo, and every competitor is self-serve — /Users/phillmcgurk/session-handoffs/wiki-pilot/unite-cards/market.md "Genuinely different" (second-hand; within that pass's reading only). My own search for done-for-you film cards with NFC found a $799 video seller (page now 404), a physical video card (Vidcard) and NFC profile cards (Wave), and no single seller of all three together (search results, not opened, 2026-10-23).
Grounded 2026-10-23: seven marketing tests are written and all are "pending", none measurable until analytics exist — /Users/phillmcgurk/session-handoffs/wiki-pilot/unite-cards/angles.md (UC-A1 to UC-A7, 2026-10-23)
Grounded 2026-10-23: Google says sensitive data such as personal information must use the Generic Private pass type, which is for pre-approved use cases and needs an eligibility document — https://developers.google.com/pay-wallet/products/wallet/generic-private-pass (Google; no date seen, read through a search summary). Whether a card pass holding a phone number and email counts as sensitive is not confirmed.
Grounded 2026-10-23: Apple says adding NFC to a pass needs a special entitlement issued by Apple — https://developer.apple.com/documentation/walletpasses/pass/nfc-data.dictionary (Apple; no date seen, read through a search summary). A QR-only pass is not covered in what I read.
Grounded 2026-10-23: the founder's rule is that Synthex is internal and never framed as launch, payments, billing, pricing or customer readiness — /Users/phillmcgurk/.claude/CLAUDE.md "Synthex scope" (founder rule, undated)

## (d) SEO and AEO: keyword candidates and buyer questions

### Keyword candidates

These are phrases people type, taken from search autocomplete. Autocomplete shows wording, not volume. **Search volumes are UNVERIFIED.** The endpoints are unofficial, so results may shift by day and place.

| Phrase | Seen in | Use |
|---|---|---|
| digital business card (australia) | Google AU, Bing AU | Head term for the page title and H1 area |
| video business card, business card with video | Google AU, Bing AU, YouTube | Closest to the product. Use in headings |
| digital business card with video | Google AU | Secondary heading |
| animated business card | Google AU, Bing AU, YouTube | Secondary. Mixed with mock-up and anime results |
| qr code business card | Google AU | Supporting. The card opens by link or QR |
| nfc business card australia | Google AU, Bing AU | Comparison section only. NFC is not sold |
| digital business card apple wallet | Google AU, Bing AU, YouTube | Comparison or FAQ only. Wallet is not shipped |
| business card video production | Google AU | Weak. Reads as a videographer search |
| living business card | Google AU, Bing AU | Avoid as a headline. It returns "forever living", "young living" and "assisted living" business cards |
| website for tradies, websites for tradies australia | Google AU | /grow section |
| marketing for tradies, digital marketing for tradies | Google AU | /grow section |
| how much does a website cost australia | Google AU | /grow answer block |
| ai marketing for small business | Google AU | /grow secondary |

"digital business card for tradies" and "video business card australia" returned nothing from Google AU, and "restoration software australia" and "nfc card australia price" returned nothing from Google AU either (Bing and YouTube were not asked for the last two). A missing suggestion means no suggested phrasing, not that nobody searches.

Grounded 2026-10-23: the phrases and the "living business card" collision (live business card, lifestyle business card, forever living, assisted living, independent living, young living business cards) — Google suggest (suggestqueries.google.com, hl=en, gl=au), Bing suggest (api.bing.com/osjson.aspx, mkt=en-AU) and YouTube suggest, queried 2026-10-23 (live results, undated). Method note: model knowledge, unverified, says volume needs Google Keyword Planner or Search Console after launch.

### Answer-first and AI-assistant findings

- Google says no extra optimisation, schema or AI-specific file is needed to appear in AI Overviews or AI Mode, a page must be indexed and snippet-eligible, and structured data must match visible text. Grounded 2026-10-23: https://developers.google.com/search/docs/appearance/ai-features (Google Search Central; last updated 2025-12-10)
- Forrester says pricing should be readable without login or client-side JavaScript, and that AI buying agents "are going to look elsewhere" when they meet "Contact Us" forms. Our card prices already pass the first test. Grounded 2026-10-23: https://www.forrester.com/blogs/ai-agents-cant-read-your-pricing-and-its-becoming-a-revenue-problem/ (Forrester, Lisa Singer and Beth Caplow; 2026-08-05)
- OpenAI separates three bots. OAI-SearchBot decides whether a site shows in ChatGPT search. GPTBot is for training. ChatGPT-User fetches pages for a user's request, "robots.txt rules may not apply", and "is not used to determine whether content may appear in Search". Grounded 2026-10-23: https://developers.openai.com/api/docs/bots (OpenAI; no date shown)
- Anthropic separates ClaudeBot (training), Claude-User (fetches for a user) and Claude-SearchBot (search quality). It honours robots.txt. It does not name anthropic-ai or Claude-Web on that page, so those two are probably older tokens (model knowledge, unverified). Grounded 2026-10-23: https://support.claude.com/en/articles/8896518-anthropic-crawlers (Anthropic; shows 2026-04-07)
- The current robots.txt says it blocks AI training crawlers, yet it blocks ChatGPT-User (not a training bot per OpenAI) and leaves ClaudeBot (a training bot per Anthropic) open. Choose the policy on purpose: keep private paths closed to all, let search and user-fetch bots read the public pages, and decide training access as a founder call.
- llms.txt: I found no controlled study that it changes citations. Search results are vendor and blog posts, and one says Perplexity may read it, which I could not confirm from Perplexity. Google says AI-specific files are not needed. The file is cheap to publish, so rewrite it to describe the public offers, but promise nothing from it. Grounded 2026-10-23: web search for evidence on llms.txt and citations (results were blog and vendor posts such as https://alejandrorioja.com/llms-txt-explained-what-it-is-and-whether-it-actually-moves-citations/, not opened; 2026)
- Schema: add Product and Offer markup for the two card tiers only if it matches the visible price and AUD. FAQ markup will probably not earn rich results (model knowledge, unverified), but a visible FAQ still serves people and assistants.
- Sitemap: list the landing page, /cards, /cards/order and /grow with real dates.

### Buyer questions an answer-first page should answer

| Question | Answer from shipped facts | Ready? |
|---|---|---|
| What is it? | A card link or QR code that opens on a short film ending on your logo, then shows your details | Yes |
| How much? | $249 Ready-made, $449 Made for you, one-off, GST included | Yes |
| Is there a subscription? | Page says none. Hosting length is not stated | Needs a decision |
| What is the difference between the two? | Ready-made: pick a film. Made for you: a film made for your business with a private proof | Yes, but sample missing |
| What do you need from me? | Logo, colours, contact details, businesses to link. No way to send a logo yet | Needs build |
| How long does it take? | Not stated anywhere | Needs a decision |
| Can I see one with my logo? | Only Unite-logo examples exist | Needs build |
| What if I don't like it? | You approve a private proof before it goes live. No refund rule written | Needs a decision |
| Does it save to my contacts and work on iPhone and Android? | Page says one tap. Not tested | Needs a test |
| Can I change my details later? | Not stated | Needs a decision |
| Who owns the film and can I use it everywhere? | Higgsfield says outputs belong to the user and commercial use is allowed. Our own customer licence is not written | Needs a decision |
| Are digital business cards worth it? | Honest comparison with free apps and NFC cards (second-hand notes above) | Needs copy |
| For /grow: how much does a website cost? | $2,495 setup plus $497 a month, excluding GST, within Website + Found | Needs a decision on GST style and delivery |

Grounded 2026-10-23: "You own your outputs", Higgsfield "does not restrict the commercial use of outputs", and "There is no separate commercial license to purchase" — https://higgsfield.ai/creator-hub/help-center/account/who-owns-my-generations-and-can-i-use-them-commercially (Higgsfield help centre; page metadata published 2026-08-02, modified 2026-09-12). That article is the vendor's terms, not a promise Unite can pass on to its own customers.

## (e) What the live showroom does well and badly, from a buyer's seat

### Does well

- One sentence says what it is and what the buyer ends up with. The H1 is large and high contrast, with a clear orange primary button (my render is cropped to 390 px, so I did not judge edge clipping).
- The order page shows two clear tiers, one price each, and "GST included, no subscription" before the buttons.
- On /cards each opener has a name and a one-line picture of what happens (for example "Molten metal pours into a stone mould and sets as the logo"), so a buyer can choose without watching all 11.
- Clips stay off until hovered or tapped, so the first load is posters, not 13 MB of video (inference from `preload="none"`; load size not measured).
- The "AI-generated" label is honest and visible on every tile.
- The proof step ("a private link to check before anything goes live") answers the biggest fear for a buyer who cannot judge a film in advance.
- The signature poster, a glowing cracked U with sparks, gives the page one clear focal image (my reading of the render, not a verdict on the clip, which the founder rates 2 out of 10).

### Does badly

- Every example ends on Unite's logo, so a buyer never sees their own. The page admits it ("Every example ends on the Unite Group logo"), which weakens "yours ends on your own".
- The posters look alike at thumbnail size: in my render every visible one is the same cracked U on a different background. Choosing between them from the picker is hard.
- No price on /cards. A buyer has to click through to learn it.
- The showroom is dark and the order page is light cream with rust buttons. It reads as two sites.
- The tier buttons sit above the opener picker and do not carry the pick, so a paying buyer has no step to say which film they chose.
- Step 2 asks for a logo, and neither the page nor the form has a way to send one.
- No turnaround, no refund rule, no customer sample, no testimonial, no phone number or named person.
- The footer says "ABN pending" next to "GST included", and the Terms link leads to private-app terms.
- "Living business card" is the name, but no one searches it and it collides with unrelated brands.
- The founder judges the current films "2 out of 10". Clips are about 4 seconds, while the reference board describes the film as 6 to 15 seconds.
- Nothing can be measured: no analytics, and no alert when an enquiry arrives.
- Performance is UNVERIFIED. The PageSpeed service returned an HTTP 429 quota error, so there are no Lighthouse numbers.

Grounded 2026-10-23: the tile names and one-line descriptions — https://unite-group.in/cards (fetched 2026-10-23)
Grounded 2026-10-23: my renders show large high-contrast type, an orange primary button, the signature poster as the first image, a dark showroom and a light order page — renders of https://unite-group.in/cards and /cards/order at about 500 px layout cropped to 390 px, taken this session and not kept in the vault
Grounded 2026-10-23: the film is described as "a 6 to 15 second vertical (9:16) film" in the product brief — /Users/phillmcgurk/2nd Brain/2nd Brain/Wiki/unite-cards/reference-board-2026-10-23.md line 3 (2026-10-23). The showroom clips are about four seconds on /cards.
Grounded 2026-10-23: the PageSpeed Insights API answered HTTP 429, "Quota exceeded ... limit 'Queries per day'", for a request about https://unite-group.in/cards, so there are no Lighthouse numbers — pagespeedonline.googleapis.com (Google; response received 2026-10-23)

## Sources

Live pages (fetched 2026-10-23, none shows a date):
- https://unite-group.in/cards, /cards/order, /grow, /terms-of-service, /robots.txt, /sitemap.xml, /llms.txt, / (unite-group.in)

Working checkout, read 2026-10-23 (/Users/phillmcgurk/.claude-worktrees/Unite-Group-nexus-brand/apps/web/):
- src/app/cards/{page,editions,edition-tile}.tsx, src/app/cards/order/{page,order-view,enquiry-form}.tsx, src/app/grow/{page,packages,lead-form}.tsx, src/app/api/leads/route.ts, src/proxy.ts, src/lib/legal/company.ts, src/lib/command-centre/overnight-summary.ts, src/lib/crm/, public/cards/media/ (Unite-Group; undated checkout)

Local notes:
- /Users/phillmcgurk/.claude/projects/-Users-phillmcgurk/memory/money-plan-v2-2026-10-23.md and look-at-real-work-and-your-own-output.md (founder decisions; 2026-10-23)
- /Users/phillmcgurk/mission-control/money/2026-10-23-MONEY-PLAN-v2.md (2026-10-23)
- /Users/phillmcgurk/session-handoffs/wiki-pilot/unite-cards/{index,market,angles,product-gaps}.md (earlier research pass; 2026-10-23; second-hand)
- /Users/phillmcgurk/session-handoffs/unite-cards/signature-449-phill/ (budget.md, tools-check.md, the-seam/; 2026-10-23)
- [[nexus-doctrine]] (2026-10-23), [[unite-cards/reference-board-2026-10-23]] (2026-10-23), [[businesses-overview]] (2026-05-11, stale on Synthex), [[synthex-evidence-brief-2026-05-13]] (2026-05-13, stale on Synthex)

External, opened:
- https://developers.google.com/search/docs/appearance/ai-features (Google Search Central; 2025-12-10)
- https://www.forrester.com/blogs/ai-agents-cant-read-your-pricing-and-its-becoming-a-revenue-problem/ (Forrester; 2026-08-05)
- https://developers.openai.com/api/docs/bots (OpenAI; no date)
- https://support.claude.com/en/articles/8896518-anthropic-crawlers (Anthropic; 2026-04-07)
- https://www.consumer.vic.gov.au/consumers-and-businesses/products-and-services/business-practices/advertising-and-promotions/pricing (Consumer Affairs Victoria; 2023-10-13)
- https://www.consumer.vic.gov.au/consumers-and-businesses/products-and-services/refunds-repairs-and-returns/guarantees-that-apply-automatically (Consumer Affairs Victoria; 2023-10-13)
- https://business.gov.au/legal/fair-trading/australian-consumer-law-and-your-business (business.gov.au; no date)
- https://higgsfield.ai/creator-hub/help-center/account/who-owns-my-generations-and-can-i-use-them-commercially (Higgsfield; 2026-08-02, modified 2026-09-12)
- Search suggest endpoints for Google, Bing and YouTube (queried 2026-10-23)

External, read only through search summaries (not opened):
- https://www.accc.gov.au/publications/advertising-selling/advertising-and-selling-guide/pricing/component-pricing (ACCC; page fetch returned HTTP 403)
- https://developers.google.com/pay-wallet/products/wallet/generic-private-pass (Google Wallet)
- https://developer.apple.com/documentation/walletpasses/pass/nfc-data.dictionary (Apple)
- https://harmonicove.gumroad.com/l/Animated-Video-Business-Cards (page returns HTTP 404)
- Vidcard and Wave results in a web search on video and NFC business cards (2026-10-23)
- Blog and vendor posts on llms.txt, for example https://alejandrorioja.com/llms-txt-explained-what-it-is-and-whether-it-actually-moves-citations/

## Open questions

1. Which branch is the build baseline? The live order page matches commits on fix/cards-order-poster-crop, and the checkout I read is older. Answered 24/10/2026: origin/main 2bfd888ef, in the Mini home clone; #1215 and #1217 are merged (see the Grounded 2026-10-24 line in section (a)).
2. Does the card itself save to contacts and link the businesses on iPhone and Android? No one has tested it. Who tests it, and on which phones?
3. What does "no subscription" cover? How long is the card hosted, and who pays after that?
4. Does Ready-made include the Signature reveal? The page says ten films and the picker shows 11.
5. What turnaround can the team keep for each tier?
6. What refund, revision and licence rule applies, and who checks the wording?
7. What are the company's ABN and GST status, and when does the ABN setting get filled?
8. Who is alerted when an enquiry or a payment arrives, and who makes the "we'll call you" calls?
9. Do the Stripe Payment Links take live payments, and do they collect the opener and delivery details? I did not open them. Answered in part 24/10/2026: both links open a live-mode Stripe Checkout ("Payment mode: Live mode. Test data not accepted.") for "Living Business Card - Ready-made" at A$249.00 and "Living Business Card - Made for you" at A$449.00, collecting email, full name, business name, billing address and phone; there is no opener, logo or delivery field. The merchant shown at the top of both checkouts is **CARSI Pty Ltd**, not the "Unite-Group Nexus Pty Ltd" named in the order-page footer, so the buyer's receipt and card statement will name CARSI. No payment was made. Phill confirmed on 24/10/2026 that this is deliberate (question 15).
10. Is /grow ready to sell? Which of its listed lines run today for a paying customer, and who produces the free audit?
11. May AI assistants read the public pages, and may training crawlers?
12. Where does the landing page live? The root answers with a login redirect, so the spec must choose between a new route and changing `/`. Founder context 24/10/2026: the login is Phill's personal one and nobody else can log in, so the default is `/` as the public landing page with /auth/login kept behind a small link (see [[customer-capability-inventory-2026-10-23]] question 1).
13. Who is the first buyer: tradies (the earlier test plan), restoration trades, or the founder's own businesses?
14. Does the money plan's 28/10/2026 GST date set a target for the first card sale?
15. (Added 24/10/2026) Which entity sells the cards? The checkout, receipt and card statement say CARSI Pty Ltd; the page says Unite-Group Nexus Pty Ltd, ABN pending. Answered by Phill, 24/10/2026: already authorised; both are his businesses, the CARSI Stripe account is the one linked to his bank account, and the checkout is "already set up with a message and everything". Settled, not a blocker and not a build item. Grounded 2026-10-24: the Ready-made checkout shows "Pay CARSI Pty Ltd", A$249.00, and the product line "Living Business Card - Ready-made: Pick one of the ten Unite Group card films. It ends on your logo and details. One-off price, GST included." — Playwright accessibility snapshot of https://buy.stripe.com/3cIfZhbus8cA8TB3zV1wY04, 24/10/2026, no form submitted. The GST wording still follows whichever entity is registered (question 7 stays open on its own).

## What I could not verify

- That the Stripe links take payment, and whether any card has been sold. I opened no Stripe link and queried no Stripe account. (24/10/2026: both links were opened read-only in Playwright; see open question 9. Whether a payment completes, and whether any card has been sold, is still unverified.)
Grounded 2026-10-24: https://buy.stripe.com/3cIfZhbus8cA8TB3zV1wY04 renders "CARSI Pty Ltd", "Living Business Card - Ready-made", "A$249.00", fields email, Full name, Business name, Cardholder name, Country, Phone number, and "Payment mode: Live mode. Test data not accepted."; https://buy.stripe.com/00wdR99mkeAY2vd2vR1wY05 renders the same with "Living Business Card - Made for you" and "A$449.00" — Playwright accessibility snapshots, 24/10/2026 00:05 AEST, no form submitted
- Anything about the card page itself (save-to-contacts, QR, wallet). It sits in the Synthex card kit outside the folder I read.
- Page speed. The PageSpeed service returned an HTTP 429 quota error.
- Search volumes of any phrase.
- Whether llms.txt changes AI citations. No controlled study found.
- Competitor prices. They come from the earlier research pass, and the official Popl, Linq and Dot pages were unreadable there.
- The ACCC component-pricing guide (HTTP 403), the Google Wallet and Apple NFC pages (search summaries only) and the $799 listing (HTTP 404).
- The Privacy page, the delivery state of every line on /grow, and how the audit is produced.

Doctrine applied: S1.3 never quote a price or status from memory, S3.7 references first with tools, S4.2 cite every load-bearing claim, S4.5 Australian English, S4.7 one unverifiable claim fails client copy, S4.12 advertise only what has shipped and works, S5.8 open the source before reporting a conclusion
References followed: Google Search Central, https://developers.google.com/search/docs/appearance/ai-features, 2025-12-10; Lisa Singer and Beth Caplow (Forrester), https://www.forrester.com/blogs/ai-agents-cant-read-your-pricing-and-its-becoming-a-revenue-problem/, 2026-08-05; OpenAI, https://developers.openai.com/api/docs/bots, undated; Anthropic, https://support.claude.com/en/articles/8896518-anthropic-crawlers, 2026-04-07; Consumer Affairs Victoria, https://www.consumer.vic.gov.au/consumers-and-businesses/products-and-services/business-practices/advertising-and-promotions/pricing, 2023-10-13; business.gov.au, https://business.gov.au/legal/fair-trading/australian-consumer-law-and-your-business, undated; Higgsfield, https://higgsfield.ai/creator-hub/help-center/account/who-owns-my-generations-and-can-i-use-them-commercially, 2026-08-02

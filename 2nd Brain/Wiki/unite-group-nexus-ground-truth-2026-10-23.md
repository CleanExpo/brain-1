---
type: wiki
updated: 2026-10-24
---

# Unite-Group Nexus: ground truth for the unite-group.in landing page

One brief to read before any copy or design for the new public page at unite-group.in. It also seeds the reusable harness for later client websites. Written on 23/10/2026 by a research sub-agent. Every quote was re-opened from its primary source for this page, and the quoted lines were checked again at 00:13 AEST on 24/10/2026.

Read with: [[founder]], [[businesses-overview]], [[exit-thesis]], [[nexus-doctrine]], [[nexus-design-system]], [[nexus-human-voice-2026-05-11]], [[brand-guardian]], [[marketing-agency-blueprint-2026]], [[marketing-insights-2026]], [[atia-brand-brief-v1]], [[nexus-operating-model]], [[dr-nrpg]], [[restore-assist]], [[carsi]], [[synthex-evidence-brief-2026-05-13]], [[ccw]], [[reference-board-2026-10-23]]. Same-day sibling pages, read in part only (headings and targeted lines): [[living-business-cards-offer-2026-10-23]], [[customer-capability-inventory-2026-10-23]].

How to read it. A "Grounded" line gives the fact, the file or URL, and the date on that source. "Inferred" is my reasoning from named facts. "UNPROVEN" means I did not see it working. A failed or empty lookup is never counted as a pass. The path prefixes (Wiki/, memory/, repo:) are explained under Sources.

## Read this first

1. The only thing a stranger can buy online today is a card, at $249 or $449 (seen live). A completed paid order has not been proven (F7, the Stripe connection, is still open). No finished Made-for-you film exists (only a rough animatic; its working folder was rewritten at 00:04 on 24/10/2026 and the renders folder was still empty at 00:13). All three live footers say "ABN pending", and the card prices say "GST included".
2. /grow sells three monthly packages ($397 to $995). Most of what they include is not seen working anywhere: the AI chat waits on F9, social posting on F6, drip sends on F10, and the free audit has no generator in the app code. Phill's rule is that advertised must be a subset of shipped and working.
3. There is no named client, testimonial or measured result we can cite. Write "none yet". CCW cannot be used as proof.
4. The one public asset we can verify is RestoreAssist on the Australian App Store (checked live today).
5. Synthex is internal. Never name it, price it or call it a launch.
6. The reference board records Phill rating the current card films "2 out of 10" (which films he scored is uncertain, see 2.1). The doctrine calls anything below the bar a preview.
7. The site's own plumbing still says "private founder CRM": the root redirects to login, llms.txt says "Unite Hub", robots.txt blocks the AI crawlers, the sitemap leaves out /cards and /grow, and the Terms page describes a private internal platform.

## 1. Who we are

Three draft lines in Phill's voice. They are inferred from the sources below and need Phill's OK before use.

> I'm Phill McGurk, and I run a restoration business in Australia.
> We build software and sites for trades: RestoreAssist for restoration crews, a business card that opens like a film, and local-search work for small businesses.
> If it doesn't work yet, it isn't on this page.

Why these lines:

- Grounded 2026-10-23: Unite-Group is founded by Phill McGurk (Australia and NZ). Purpose: run the portfolio well; "a buyout is a side effect of running well" — Wiki/nexus-doctrine.md section 2 (2026-10-23); Wiki/founder.md line 39 (2026-05-11).
- Grounded 2026-10-23: DR/NRPG is "tenant zero" for RestoreAssist, "the CRM the user's own restoration business ... will run on" — Wiki/restore-assist.md section "Strategic positioning" (2026-05-14). The verb is future tense, so whether his business runs on RestoreAssist today is UNPROVEN. Line 1 rests on this plus "DR Method (Phill's proprietary restoration approach)" in the same page.
- Grounded 2026-10-23: the division of labour is "The LLM builds the backend engineering structure; Phill sells the front end." (Phill, 23/10/2026) — Wiki/nexus-doctrine.md section 2 (2026-10-23).
- Grounded 2026-10-23: every live page footer reads "Unite-Group Nexus Pty Ltd" and "ABN pending" — https://unite-group.in/cards, /cards/order and /grow (fetched 2026-10-23, no date on page); repo:apps/web/src/lib/legal/company.ts.
- Inferred: line 1 is safe only once Phill says what he wants said about the restoration business (name, place, years). I found no recorded public bio.
- Not used: the IAQ Magazine Australia editorial seat. It is called the "primary E.E.A.T. authority signal" in Wiki/founder.md line 14 (2026-05-11) but I could not confirm it publicly (section 4).

Name check. The page wordmark is "UNITE GROUP". The legal entity is "Unite-Group Nexus Pty Ltd". The canonical project name in the repo is "Unite-Group" (repo:CLAUDE.md line 37), and "Unite Group" is a listed current alias (repo:apps/web/CLAUDE.md line 7). "Unite Hub" is a former name (repo:docs/agent-governance-playbook.md line 156 lists Unite-Hub among the former repos). Which name the public page uses is open (section 9).

## 2. What we sell

Status words. Shipped means I saw it working today or in a primary source. Unproven means built or claimed but not seen working. Planned means intent only.

### 2.1 Living business cards (the first-money priority)

Shipped and seen:

- Grounded 2026-10-23: Phill's order of play is "Business card films: first money priority now" — Wiki/nexus-doctrine.md section 2 (2026-10-23); memory/founder-let-loose-business-card-first-2026-10-23.md (2026-10-23).
- Grounded 2026-10-23: /cards is live. Headline: "A business card that opens like a film and ends on your logo." Each clip is "AI-generated in Higgsfield" and runs about four seconds. No price on this page. Footer "Unite-Group Nexus Pty Ltd" and "ABN pending" — https://unite-group.in/cards (fetched 2026-10-23, no date on page).
- Grounded 2026-10-23: the page copy says "One link or QR code. It plays a short opener, then shows your details, saves to contacts in one tap, and links to your businesses." — repo:apps/web/src/app/cards/page.tsx (repo copy, 2026-10-23). The live wording was not re-fetched sentence by sentence.
- Grounded 2026-10-23: eleven clips ship. The Signature reveal sits in the hero tile; ten editions sit in the grid under the "Ten editions" heading (Blueprint, Forge, Constellation, Ink, Rewind, Skyline, Origami, Portal, Restoration, Magnet). Each is labelled "AI-generated clip (Higgsfield)". All end on the cracked-U logo "Phill made current on 22/10/2026" — repo:apps/web/src/app/cards/editions.ts header and EDITIONS array. I found no contradiction in "Ten editions".
- Grounded 2026-10-23: /cards/order is live. "Get your own living card". Ready-made $249. Made for you $449 ("You approve a private proof before it goes live"). "One-off price, GST included. No subscription. Pay securely with Stripe." The buttons link to buy.stripe.com (link paths deliberately not copied here). I saw no turnaround, refund, revision or after-payment wording — https://unite-group.in/cards/order (fetched 2026-10-23, no date on page).
- Grounded 2026-10-23: Phill fixed the tiers: "Please use $249 and $449 as the 2 tiers pricing." Ready-made is a pick from the 10 films, ending on the customer's logo and details. Made for you is a film for their business with a private proof. Both one-off, GST included — memory/money-plan-v2-2026-10-23.md lines 25 to 28 (2026-10-23).
- Grounded 2026-10-23: the enquiry form posts to /api/leads with business_key "unite-cards" and interests "living-card:<edition>". Its success text is "We will email you to talk through your card. Nothing has been charged." — repo:apps/web/src/app/cards/order/enquiry-form.tsx. The repo order page is the enquiry-only version; live is ahead of it.

Unproven or planned:

- Payment end to end. I found no receipt, test payment or fulfilment record. FOUNDER-QUEUE F7 reads "Stripe connection ... Blocks paying customers directly" and is open — repo:FOUNDER-QUEUE.md line 53. The sibling page reports that the Stripe links carry nothing tying the chosen edition to the payment; I did not re-check that.
- The Made-for-you film. Grounded 2026-10-24 (00:13 AEST): the $449 working folder holds one rough animatic (the-seam/animatic-the-seam-540x960.webm) and no other mp4, mov, webm or m4v at any depth; renders/ is empty. budget.md (rewritten at 00:04) sets a cap of 30 generations on Artlist only and logs none yet. tools-check.md (same time) reports the Artlist connector OK and Higgsfield not used — /Users/phillmcgurk/session-handoffs/unite-cards/signature-449-phill/. My read of the same two files on 23/10 found the generator logins blocked; both files have since been rewritten, so treat the film status as moving. run.log (23/10, 14:59) ends with a usage-limit message and "EXIT=1"; it does not say which account.
- Quality. Grounded 2026-10-23: "Phill rates the current films '2 out of 10, absolute boredom'" — Wiki/unite-cards/reference-board-2026-10-23.md line 3 (23/10/2026). The primary quote in memory is about the Mini card-film session working "from memory" (memory/look-at-real-work-and-your-own-output.md, 23/10/2026), and the board uses the same phrase for a competitor's flyer at its item 14. So which films he scored is UNPROVEN. I found no blind side-by-side of the shipped editions against a named reference (Wiki/unite-cards/ holds one page). Doctrine rule 10: below the bar is a "preview", never "done".
- The card itself. The details page, save-to-contacts and link-outs live in the Synthex card kit on the Mini (editions.ts header: "Synthex business-card/site/media + brand-kits/phill-mcgurk.json"), not in this repo. I did not open it, so the buyer's experience is UNPROVEN. Wallet pass, NFC and analytics: not seen anywhere.
- New enquiries. I searched repo:apps/web/src/app/api/leads/route.ts for notify, telegram, sendMail, resend, slack and webhook and found none (one file; "email" matches there, so the search can match). The sibling page reports the same for the files that read the leads table (not re-checked). So nobody is alerted the moment someone enquires. UNPROVEN until Phill sees one arrive.
- The research pages that the money-plan memory names (market, angles, product-gaps, index under Wiki/unite-cards/) do not exist in this vault checkout. Only the reference board does.

Claim rule for this lane: say what the page shows today (the film, the two prices, "ends on your logo", the AI label). Do not say guarantee, turnaround, wallet, NFC or any customer result until it has been seen working.

### 2.2 Done-for-you websites and growth (/grow)

Shipped and seen:

- Grounded 2026-10-23: /grow is live with three packages, "Prices in AUD, excluding GST." Local Growth $397 a month plus $495 setup. Website + Found $497 a month plus $2,495 setup. Lead Machine $995 a month plus $3,995 setup. No pay buttons. No minimum-term, cancellation or refund wording. Footer "ABN pending" — https://unite-group.in/grow (fetched 2026-10-23, no date on page); repo:apps/web/src/app/grow/packages.ts.
- Grounded 2026-10-23: a pay button renders only when an https buy.stripe.com link variable is set; the live page has none, so /grow is enquiry only — repo:apps/web/src/app/grow/packages.ts function paymentLinkFor.
- Grounded 2026-10-23: the page carries OfferCatalog JSON-LD, and the audit form posts to /api/leads with business_key "unite-smb" — repo:apps/web/src/app/grow/page.tsx; repo:apps/web/src/app/grow/lead-form.tsx.

What each package promises, against what I found:

| Promised (package) | What I found | Status |
|---|---|---|
| 24/7 AI chat that answers questions and captures every enquiry (Local Growth and up) | Engine built (chat route, widget script, site keys). F9 reads "Mint the first production site key ... `site_keys` holds 0 rows on 05/10/2026". Voice also waits on F11. No public page loads the widget (sibling page, not re-checked). | UNPROVEN |
| Google Business Profile set up and kept active; review requests; a reply to every review (Local Growth and up) | No delivered profile, request or reply found in the sources I read. | UNPROVEN |
| Monthly report: calls, enquiries, reviews (Local Growth and up) | No sample report found. | UNPROVEN |
| 5-page website with chat, lead capture, hosting and care (Website + Found) | No client site named. The sibling page reads the AI-Websites factory as one live stage (generate) in code, with embed, capture, follow-up and deploy pending. | UNPROVEN, none yet |
| Structured data and llms.txt so assistants can cite you (Website + Found) | Our own /grow ships JSON-LD. Our own llms.txt exists but says "Unite Hub" and "not a public marketing surface", and robots.txt blocks GPTBot. | Shown on our own site only, and half-wrong |
| Before and after speed and visibility scores (Website + Found) | No before and after for a real business found. | UNPROVEN |
| Monthly AI-answer checks (ChatGPT, Perplexity, Google) and fixes (Lead Machine) | No run for any business found. | UNPROVEN |
| A real page for each service area (Lead Machine) | None seen. | UNPROVEN |
| 4 social posts a week, approved by you (Lead Machine) | F6 is open (FACEBOOK_APP_SECRET, LINKEDIN_* and TIKTOK_* missing). Synthex "posts: 0 ever published, 164 failed (as at 02/10/2026)". | Not working as far as seen |
| One short video each month (Lead Machine) | Film tooling exists for the cards, but its logins were blocked on 23/10. No monthly client video found. | UNPROVEN |
| "We will email you your free AI-visibility audit" (all) | Among app pages, "ai-visibility" appears only in grow/page.tsx and grow/lead-form.tsx. A repo-wide search (ts, tsx, sql, md, json, mjs, py; node_modules, .next and .git excluded) also finds an ai_visibility_results column on the consistency_audits table (a copy-consistency feature) and no code that writes it. No generator found. It may be run by hand or elsewhere. No delivery time is stated. | UNPROVEN |

Grounded 2026-10-23 for the table: F6 (line 52, row dated 2026-07-06), F9 (line 55, 2026-10-05) and F11 (line 57, 2026-07-13) in repo:FOUNDER-QUEUE.md. The F9 count was 18 days old on 23/10 and was not re-checked. Synthex posts figure — memory/synthex-linkedin-posts-failed-on-retired-me-endpoint.md. llms.txt and robots.txt — repo:apps/web/public/llms.txt and robots.txt. Package contents — repo:apps/web/src/app/grow/packages.ts.

Claim rule for this lane: name only what is delivered. The "You approve anything public before it goes out" line is a process promise and is fine. "Monthly proof: before and after screenshots and scores, not claims" needs a report that exists.

### 2.3 AI marketing operations (Synthex): internal only

- Grounded 2026-10-23: Synthex is internal. "No billing, no paying customers, no pricing/trial/GTM/commercialization"; "launch" means internal rollout — memory/synthex-internal-no-billing.md (undated); memory/business-ecosystem.md (CEO decision 2026-04-28, note edited 2026-07-16).
- Grounded 2026-10-23: it produced the card kit the editions come from — repo:apps/web/src/app/cards/editions.ts header (22/10/2026). Internal use.
- Grounded 2026-10-23: social publishing is not working: "0 ever published, 164 failed (as at 02/10/2026)" — memory/synthex-linkedin-posts-failed-on-retired-me-endpoint.md. That is a real reliability defect in our own marketing operations, not a launch matter.
- Grounded 2026-10-23: for CCW, "Synthex has CCW event mappings and draft content packets, but no approved publication or attributable engagement, lead or revenue outcome was proven." — Wiki/ccw.md, section "Programme oversight baseline — 12/08/2026".
- Page rule: no Synthex name, price, user count or product claim. "We run our own marketing the same way" is a claim about internal operations and needs evidence we do not have.

### 2.4 RestoreAssist

Shipped and seen:

- Grounded 2026-10-23: on the Australian App Store. Seller "Phill McGurk", bundle com.restoreassist.app, version 1.0.5, first released 2026-05-06, current version released 2026-05-11 — https://itunes.apple.com/search?term=restoreassist&country=au&entity=software&limit=5 (fetched 2026-10-23). Listing: https://apps.apple.com/au/app/restoreassist/id6761808113
- Grounded 2026-10-23: web health. restoreassist.app/api/health returned HTTP 200 with status ok and database ok on 13/08/2026; the page keeps its May incident note only as history — Wiki/restore-assist.md (13/08/2026 correction). Not re-checked today.
- Grounded 2026-10-23: model. The iOS app is a free field tool, all billing is on the web, and the app loads the web layer from restoreassist.app — Wiki/restore-assist.md "Current State (2026-05-08)" and its 2026-05-09 notes.

Unproven or planned:

- Price. "$99/mo desktop org subscription + $11/mo per-user mobile seat" sits in a spec marked "NOT for T-day. 6-week Wave 3 post-launch build" — Wiki/restore-assist.md (2026-05-15). The memory index says "$99 = 0 seats". Current price not checked. Do not publish one until Phill confirms.
- Capabilities. Three pillars (Business CRM, Job Management, Scope and Quotes), six AI-assisted capabilities, IICRC S500 and S520 guided workflows, and Xero, QuickBooks, ServiceM8 and Ascora integrations — repo:.claude/skills/restore/SKILL.md. That is a claim list. I did not see them working.
- Customers, revenue, reviews: none public found. The internal production counts in the wiki (72 users, 56 organisations, 4 reports, May 2026) are internal and may include test or team accounts.
- Data location. The brand skill says "Your data, stored safe on your server" (self-hosted). The wiki shows a hosted production database and an app that loads restoreassist.app. Treat the skill line as contradicted and unverified; do not use it.

Claim rule: link the App Store listing. Claims stay inside the skill's lists. Say "guided by IICRC S500 and S520", never "IICRC-approved".

### 2.5 NRPG and Disaster Recovery

- Grounded 2026-10-23: NRPG (nrpg.business) is the National Restoration Practitioners Group, for contractors and firms. "Certified Firm" is NRPG's own programme. CARSI is the "mandatory platform component (25 points)" in NRPG's 100-point certification — Wiki/carsi.md line 32 (2026-07-13). The name and the "Certified Firm" line come from repo:.claude/skills/nrpg/SKILL.md lines 14 and 34.
- Grounded 2026-10-23: Disaster Recovery (disasterrecovery.com.au) is the consumer front door that routes to accredited contractors — repo:.claude/skills/dr/SKILL.md; Wiki/dr-nrpg.md "Production site: disasterrecovery.com.au" (2026-07-17).
- Grounded 2026-10-23: engineering health only. "151/151 tests", a README "95% complete / production-ready code (dated 2025-12-27)", and "DR-908 rollback fully proven on main" (2026-07-17) — Wiki/dr-nrpg.md. That is not customer proof.
- Planned: the job-import step from DR/NRPG into RestoreAssist ("Missing: the job-import UX", 2026-05-14) and the online-first service-area search plan (2026-05-20, "live publishing remains evidence/QA gated") — Wiki/dr-nrpg.md.
- Not found: member or contractor counts, membership pricing, job volumes, response times. The sibling pages cite operational-priorities-q2-2026.md for membership pricing; I did not open it.

Claim rule: DR speaks to property owners and NRPG to contractors; never blur them. No guarantees, counts, awards or "#1".

### 2.6 CARSI

- Grounded 2026-10-23: carsi.com.au is a learning platform for restoration and cleaning professionals with Stripe checkout and certificates, hosted on DigitalOcean. 37 courses are priced by length: $29 (14 courses), $49 (8), $99 (15), none free. A $149 Senior tier exists by level and no current course qualifies — Wiki/carsi.md "Catalogue + content state (July 2026)", line 10 (updated 2026-07-13).
- Grounded 2026-10-23: only the 38 IICRC-listed classes carry CEC hours (1 hour each). Every other course shows 0 CEC hours everywhere. On 04/10 the guard found 33 off-list courses (68 hours) still carrying hours in the production database. Clearing them is a production write waiting for Phill's "clear CEC" go, and the current state is not checked — memory/carsi-cec-only-the-iicrc-list.md (Phill, 04/10/2026).
- Grounded 2026-10-23: CARSI is a CEC provider and cannot issue IICRC certification. Promote Clean & Restore Institute for that (Phill, 17/09/2026) — memory/carsi-promotes-clean-and-restore-institute.md.
- Grounded 2026-10-23: the AI Course Advisor exists only on a flag-gated branch, off by default — Wiki/carsi.md (2026-07-13).
- Not found: learner counts, reviews, completion outcomes.
- Trap: 37 catalogue courses and 38 approved classes are different sets. Some approved classes are legacy and not in the catalogue. Never mix the two numbers.

### 2.7 Unite CRM at CCW

- Grounded 2026-10-23: Unite CRM is a CRM-ERP for equipment suppliers. CCW (Carpet Cleaners Warehouse) is an independent client, not a portfolio business. Storefront ccwonline.com.au, never ccw.com.au — Wiki/businesses-overview.md line 18 (2026-05-11); repo:.claude/skills/ccw/SKILL.md.
- Grounded 2026-10-23: the decision on record is "CCW remains internal/draft-only as prospect proof until healthy authentication, a corrected current product report, source-bound reference consent and one attributable operational outcome are all verified." — Wiki/ccw.md, "Programme oversight baseline — 12/08/2026".
- Grounded 2026-10-23: that baseline found the CRM's /api/health returning HTTP 503 (database unreachable) and a legacy portal seed saying $2,400 a year against the $33,000 claim — same section.
- Not read: Wiki/unite-crm.md.

Claim rule: no CCW name, logo, dollar figure or quote on the page without CCW's written, source-bound consent and a current receipt.

### 2.8 Not lanes for this page

- ITR Button (ato-ai.app) is a tool, not the government ATO, and every claim stays inside TASA s90-5 (tool, not tax-agent service) — repo:.claude/skills/ato/SKILL.md description.
- 4plan-designer is "Conceptual/Design" — Wiki/businesses-overview.md line 20 (2026-05-11).
- ATIA is a brand brief only (issued 2026-05-14). It flags a live registered "ATIA — Australian Travel Industry Association" mark held by the Australian Federation of Travel Agents on the IP Australia register — Wiki/atia-brand-brief-v1.md line 27.

## 3. Who buys

Three buyers. Where a line is not from a page I name, it is inferred. Any named character in page copy is a composite and must say so.

### 3.1 The tradie with a card in the ute (cards)

- Who. Owner of a one-to-five-person trade or small shop (electrician, cleaner, plumber, mobile mechanic). Grounded 2026-10-23: the card "plays when someone opens a tradie's or small business's digital card" — Wiki/unite-cards/reference-board-2026-10-23.md line 3 (23/10/2026).
- Their day (inferred). On the tools until mid-afternoon, quotes and invoices at night on a phone, work from word of mouth and a Google listing. Hands over a card or a QR at the end of a job.
- The moment they search (inferred). A customer asks "got a card or a website?" and all they can offer is paper or a logo screenshot, or they see a rival send a slick link. Phrases to test, not facts: "digital business card Australia", "video business card".
- What they fear (inferred). $249 spent on a gimmick. It looks cheap or obviously AI. The link breaks on a customer's phone. Surprise costs. Being locked in.
- Proof they need. Their own logo on a film on their own phone before they pay (the $449 tier promises a private proof). A plain price with GST. What happens after they pay. Who owns the film. A refund rule.
- Honest gap. None of that proof exists yet: no finished customer film, no testimonial, no payment receipt.

### 3.2 The local business owner nobody can find (/grow)

- Who. Owner of a clinic, café, dental practice or office-based firm with a tired website. Grounded 2026-10-23: the page speaks "FOR AUSTRALIAN AND NEW ZEALAND LOCAL BUSINESSES" and promises "More calls, more reviews, and found on Google and in AI answers." — https://unite-group.in/grow (fetched 2026-10-23).
- Their day (inferred). Runs the front desk and the books. The website is a few years old and the Google profile is half filled in.
- The moment they search (inferred). A customer says "I asked ChatGPT and you didn't come up", or a rival gets the reviews. Phrases to test: "get my business found in ChatGPT", "website for small business cost".
- What they fear (inferred). Paying monthly for jargon and screenshots. Lock-in. A cheap agency that vanishes. No numbers.
- Proof they need. Their own audit numbers. A real before and after. A month-to-month price. What a person does and what software does.
- Honest gap. No before and after, no client site and no sample report exist yet.

### 3.3 The restoration firm owner (RestoreAssist, NRPG, CARSI)

- Who. Owner or manager of a restoration crew. Grounded 2026-10-23: the voice guide's example, "Karen has run a five-van crew out of Caboolture for eleven years. The scope she sent her insurer last March was for forty-two hours of structural drying. The desk-based adjuster ... approved seventeen." — Wiki/nexus-human-voice-2026-05-11.md line 38 (2026-05-11). It is illustrative, not a customer.
- Their day (inferred). On site with moisture readings and photos, then evenings writing scopes and reports for insurers, then chasing payment.
- The moment they search (inferred). An adjuster cuts a scope or knocks back a report, a technician leaves with the know-how, or a renewal or CEC question lands.
- What they fear (inferred). Software that slows the crew. Reports insurers reject. Data in the wrong place. Vendors who say "IICRC-approved".
- Proof they need. An anonymised real report accepted by an insurer. S500 and S520 workflow detail. Another restorer's name. A price. The App Store listing is the only item that exists today.
- Honest gap. No named restorer, no insurer acceptance, no confirmed price.

## 4. Proof we can cite today

| Item | Status | Source | Publish? |
|---|---|---|---|
| RestoreAssist on the Australian App Store (seller Phill McGurk, v1.0.5) | Verified 2026-10-23 | iTunes Search API URL in 2.4 | Yes. Link the listing. |
| /cards and /cards/order live, with eleven clips and two prices | Observed 2026-10-23 | https://unite-group.in/cards and /cards/order | Yes, our own pages. Show prices only after payment is proven. |
| Clips labelled AI-generated (Higgsfield) | Observed 2026-10-23 | https://unite-group.in/cards | Yes. Keep the label (Chapter 13 section 13.16.4, AI disclosure). |
| Phill's IAQ Magazine Australia editorial seat | Claimed in founder.md and carsi.md. The one public article I checked, the magazine's launch story, does not mention McGurk. | Wiki/founder.md line 14; https://hvacrnews.com.au/news/indoor-air-quality-magazine-launches/ | No, until a magazine page or Phill's written word is linked. |
| CCW: $33,000 a year, $2,750 a month, logo rights | Not usable (no receipt, no consent, health check failed) | Wiki/ccw.md, 12/08/2026 | No |
| Synthex "1,000+ users" | Not usable (internal tool, unverified) | Wiki/businesses-overview.md line 14 | No |
| RestoreAssist internal production counts (72, 56, 4) | Internal, May 2026, may include test or team accounts | Wiki/restore-assist.md | No |
| NRPG "23 days faster", "QBE panel" | An illustrative example in the voice guide. No audit exists in the Wiki. | Wiki/nexus-human-voice-2026-05-11.md lines 211 to 220 | No |
| CORE Network and Zolman Restoration testimonials | Third-party material about a US network | Wiki/restore-assist.md lines 330 to 341 | No, not ours |
| Competitor price anchors ($799 freelance animated cards, $50 to $100 NFC cards) | Unverified (sibling reports the listing returned 404) | /Users/phillmcgurk/mission-control/money/2026-10-23-MONEY-PLAN-v2.md line 11 | No |
| $2B valuation, June 2028 exit | Internal target | Wiki/exit-thesis.md (2026-05-09) | Never |
| Debts, GST deadline and collection figures in the money plan | Confidential | Same money plan | Never |
| Named clients, testimonials, measured results for cards or /grow | none yet | None | Nothing to publish |

## 5. Banned claims and words

Voice (from [[nexus-human-voice-2026-05-11]], [[nexus-doctrine]] section 4 and [[brand-guardian]]):

- Open on a named human in their own context, not a thesis. Speak to one person: "you". Hold the verdict to the last 20%, with the evidence on screen.
- Australian English. "Look" or "right" once or twice, at the pivot. No profanity.
- Banned: "not just X, but Y" triplets, "in today's fast-paced world", rhetorical questions to the reader, hedge stacks, and the words leverage, unleash, transformative, holistic, synergy, journey.
- One unverifiable specific claim in client copy fails the copy (brand-guardian).
- Each brand speaks in its own voice.
- No emoji anywhere: files, copy, commits, PR bodies (founder directive 23/10/2026, via nexus-doctrine section 3).
- No COACH8 in any branding, marketing or copy (founder directive 2026-07-09, the memory note matching no-coach*-in-branding.md; sweep pattern `coach[ -_]?8`). It is named here once so the rule can be found.
- Keep former names out of active copy: "Unite Hub" and "Unite-Hub" are former names (repo:CLAUDE.md line 37, "Do not reintroduce retired product names"; repo:docs/agent-governance-playbook.md line 156).

Claims:

- Advertise only what has shipped and works (Phill, 01/09/2026) — memory/paying-customer-means-advertised-equals-shipped.md (2026-09-01).
- No invented numbers, clients, testimonials, awards or composite customers presented as real. Chapter 13 section 13.16.3 bars AI from fabricating "customers or testimonials"; section 13.13.3 requires testimonials to come "from real, identifiable experiences unless anonymity is justified" and to have "documented consent" — repo:docs/constitution/CHAPTER-13-communication-brand-representation-and-public-trust-v0.1.md. That chapter is "DRAFTED, not LOCKED" (version 0.1). I treat it as the working standard.
- No manufactured scarcity or countdowns. Section 13.13.1 lists "fabricated scarcity" and "false countdowns" among prohibited practices.
- Price disclosure. Section 13.13.2 asks for total payable, taxes, recurring charges, minimum terms, renewal and cancellation conditions and usage limits. /grow shows none of the terms; /cards/order shows the total and tax line but not how long the card stays hosted.
- Promise and experience must match (section 13.12). The free audit, the monthly reports and the "goes live in days" line each need a working delivery path first.
- Disclose AI use where it matters (sections 13.16.4 and 13.16.5). The clip label already does this for the films.
- No before-and-after comparisons that are staged or "manipulated" (section 13.13.1).
- No "Australia's #1", "industry-recognised", "guaranteed", member or contractor counts, response times, or accreditation phrasing unless sourced.
- No valuation, exit or "$2B" language, and no Synthex name, price or user count.

Per brand (from the repo brand skills):

| Brand | Never claim | Source |
|---|---|---|
| RestoreAssist | Domain as .com.au (it is restoreassist.app). Capabilities outside the six AI features, three pillars and four integrations. IICRC certifying or endorsing the product. Australia-only (NZ is in scope). "Stored on your server". | repo:.claude/skills/restore/SKILL.md |
| CARSI | "IICRC-approved", "certified with CARSI". A CEC hour figure unless the course is on the 38-class list. CEC hours inferred from length. CARSI as an accreditation body. When unsure, say nothing about CECs. | repo:.claude/skills/carsi/SKILL.md; memory/carsi-cec-only-the-iicrc-list.md |
| NRPG | Addressing consumers. Membership numbers, "industry-recognised" or accreditation-body status unless sourced. Implying government, IICRC or third-party backing for "Certified Firm". Invented partners. | repo:.claude/skills/nrpg/SKILL.md |
| Disaster Recovery | Blurring DR with NRPG. Response-time, turnaround or coverage guarantees. Contractor counts. Implying DR performs the works. Awards or "#1". | repo:.claude/skills/dr/SKILL.md |
| CCW | Calling it a portfolio business or acquisition target. Using ccw.com.au. Presenting CRM features as storefront features. Invented SKUs or prices. | repo:.claude/skills/ccw/SKILL.md |
| ITR Button | Any suggestion it is the government ATO or a tax-agent service. | repo:.claude/skills/ato/SKILL.md |

## 6. Brand tokens

"Recorded" means I read the value in a named file. "Missing" means no source I read holds it.

| Surface | Recorded | Source | Missing or in conflict |
|---|---|---|---|
| /cards and /cards/order (public) | Near-black #0b0d10 page and #04080e poster ground. Ember orange #e55a2b (hover #cf4b1f), text accents #ff8a5c and #b8431c. Light order page on #fbfaf6. Tailwind utility classes, rounded-sm. | repo:apps/web/src/app/cards/page.tsx, order/order-view.tsx, order/enquiry-form.tsx | No token file. Hex values are hard-coded in components. |
| /grow (public) | #fbfaf6 ground, Tailwind stone text, green-700 and green-800 accents, mono "UNITE GROUP" wordmark. | repo:apps/web/src/app/grow/page.tsx | Same. A different accent from /cards. |
| Command deck (private app) | Gun Metal canvas #0e1014 with green signals #2dbb57 (UNI-2339). The CSS modules are the token source. | repo:apps/web/CLAUDE.md | Not a public register. |
| Nexus design system (wiki) | Gun Metal foundation with Candy Red #b30000 as the primary accent. Syne for display and UI, JetBrains Mono for data. | Wiki/nexus-design-system.md (2026-05-10) | Dated May. Conflicts with the green deck and the orange cards. I found no public-marketing register. |
| App-level tokens | Teal #0D9488 primary. Inter, Cal Sans and JetBrains Mono. layout.tsx loads Geist. | repo:apps/web/.claude/data/design-tokens.json; repo:apps/web/src/app/layout.tsx | A third and fourth typeface family. |
| Logo | The cracked U, "made current on 22/10/2026", exists as the reveal video and a square poster. public/logos/unite-group-nexus-logo.png is a cyan lattice (viewed). unite-hub-logo.png carries the retired name. | repo:apps/web/src/app/cards/editions.ts; repo:apps/web/public/logos/ | No standalone cracked-U file. No clear-space, minimum size, colour or misuse rules. |
| RestoreAssist | Name, restoreassist.app, tagline "One Software does all your Professional Restoration Needs." | repo:.claude/skills/restore/SKILL.md | No colours, type or logo rules. The tagline claims completeness and needs proof. |
| CARSI, DR, NRPG, CCW, ITR Button | Names and domains only: carsi.com.au, disasterrecovery.com.au, nrpg.business, ccwonline.com.au, ato-ai.app. | repo:.claude/skills/*/SKILL.md | No colours, fonts or logos in the skills. Per-brand BrandConfig files not read. |
| ATIA (planned) | Palette direction C: eucalypt green #3E5641, ochre #B7791F, sand #E7D9C2 (given as examples). Recommends B for the seal and C for marketing, and a serif wordmark. | Wiki/atia-brand-brief-v1.md (issued 2026-05-14) | Undecided. Name clash flagged in 2.8. |

House look rules (not tokens): "bold 3D kinetic type, chrome, tech screen mockups, data made physical", through each brand's own tokens. No text or logos generated by the model; composite real logos in post — Wiki/nexus-doctrine.md section 3, rules 13 and 14 (2026-10-23).

Phill dislikes the Tailwind and shadcn default look; the bespoke CSS-modules deck is the house style — memory/founder-dislikes-tailwind-look.md (Phill, 01/09/2026) and nexus-doctrine section 3. /cards/order and /grow are both written in Tailwind utility classes (/grow in stone and green).

## 7. The one idea

The doctrine asks for three different story concepts, each with a named buyer, a turn, a hook in the first two seconds and a logo earned at the end. The reference board adds that "something happens in the first 0.4 seconds". Characters marked composite are not customers and must be labelled on the page.

**Concept 1: Tenant zero.**
Line 1: Phill McGurk runs a restoration business on software he had built for it, so when a plumber or a physio asks if the thing works, he opens his own phone and shows them.
Line 2: Turn: the demo is his own business, not a pitch deck. Hook (0.4 to 2 seconds): a phone lights up on a ute dash and a card film cracks open on his name. Logo earned: the cracked U assembles only after we have shown something running. Proof needed: his card and the RestoreAssist listing exist today; his business details need his OK.

**Concept 2: Four seconds.**
Line 1: Dale, a sparky (composite), hands a customer his card at the end of a job, the customer plays it on the spot, and a month later he is the one they ring.
Line 2: Turn: the card is the one thing in the customer's pocket that still moves. Hook (0.4 seconds): glowing shards fly together into a shape. Logo earned: it lands in the last second as Dale's logo, not ours. Proof needed: a finished film at the reference-board bar for a real, consenting customer. None exists, and the $449 tier has no sample.

**Concept 3: Not mentioned.**
Line 1: Mel, who runs a physio clinic (composite), is told by a patient that ChatGPT recommended three other clinics, so she checks.
Line 2: Turn: we show her the numbers, free: what the assistants say, her site speed, her profile. Hook (0.4 seconds): an answer on screen listing three rivals and not her. Logo earned: after her own before and after. Proof needed: the audit generator and a real before and after. Neither exists, so this one cannot run yet.

Recommendation: use Concept 1 as the spine. It is the only one whose proof exists today (a named real person, the live card pages, the App Store listing), and it obeys "advertise only what has shipped". Concept 2 becomes its first scene once a film clears the board's bar. Hold Concept 3 until the audit runs.

## 8. Contradictions and stale facts

Rule used: the later or primary source wins; where neither can win, it goes to Phill in section 9.

1. Synthex, product or internal tool.
   - Wiki/businesses-overview.md line 14 (2026-05-11): "Marketing-automation SaaS | Live — synthex.social, 1,000+ users". Wiki/synthex-evidence-brief-2026-05-13.md line 292 asks whether the pricing page still shows "public Pro/Growth/Scale tiers".
   - memory/synthex-internal-no-billing.md: "Synthex is an internal Unite-Group platform, NOT a customer-facing SaaS. There is no billing, no paying customers". memory/business-ecosystem.md: "now an internal Unite-Group SaaS (no external billing)".
   - Ruling: the founder rule wins. Those two wiki lines are stale or wrong framing. The page never names Synthex. The sibling page reaches the same view.
2. CCW as a paying client.
   - Wiki/businesses-overview.md line 8: "first paying external client at $2,750/month ($33,000/year SaaS contract signed 2026-05-08)". Wiki/ccw.md line 13: "Status (locked 2026-05-03): Live and paying SaaS subscription. Logo rights agreed." A status locked on 05-03 cannot rest on a contract signed on 05-08.
   - Wiki/ccw.md, 12/08/2026: "no fresh signed-contract, invoice, payment, renewal, outcome or reference-consent receipt was recovered. A legacy portal seed still says $2,400/year." The money plan, Phill 23/10: Toby "pays a monthly salary". Also, businesses-overview counts CCW among its "portfolio businesses" while the ccw skill says "NOT a Unite-Group portfolio business".
   - Ruling: not citable until a receipt and consent exist.
3. The card order page, repo against live.
   - repo:apps/web/src/app/cards/order/order-view.tsx: "NOT ONLINE YET ... We're not taking orders online yet ... nothing is charged on this page."
   - Live, 2026-10-23: "One-off price, GST included. No subscription. Pay securely with Stripe." with $249 and $449 buttons.
   - Ruling: live is ahead of this checkout (the sibling page notes a stale "no payment" comment in proxy.ts too). The memory names the tiers commit as ce25b64d6 and the payment-link code as 5eb5469c6. Both exist in the local repo but neither is an ancestor of this worktree's HEAD, so I read the older enquiry-only page and have not read the live code. Payment path UNPROVEN (F7).
   - Resolved 24/10/2026: origin/main 2bfd888ef (the Mini home clone) carries #1215 and #1217, and its order-view.tsx matches the live page; both Stripe links open live-mode checkouts headed "Pay CARSI Pty Ltd" at A$249.00 and A$449.00, which Phill confirmed is deliberate (the CARSI Stripe account is the one linked to his bank account). A completed payment is still unproven; no order was placed. See [[living-business-cards-offer-2026-10-23]] questions 9 and 15.
4. Card price and the money-plan memory.
   - memory/money-plan-v2-2026-10-23.md line 25: "$490 one-off, GST included confirmed". Lines 26 to 28 then fix "$249" and "$490", and finally "FOUNDER FINAL 23/10/2026 (supersedes $490): ... $249 and $449". Its own description line still says "cards not live" and it points at research pages that do not exist.
   - Ruling: $249 and $449, as live. The Mini kit calls them "Living Card" and "Signature" (A$249 and A$449); the public names are "Ready-made" and "Made for you".
5. Selling the films against Phill's rating.
   - reference-board line 3: "Phill rates the current films '2 out of 10, absolute boredom'". Live: "Ready-made $249 ... Pick one of the ten card films".
   - Caveat as in 2.1: the primary quote is about the from-memory session, and the board reuses the phrase for a competitor's flyer. Doctrine rule 10 says below the bar is a "preview". Ruling: Phill's call (section 9).
6. The $449 film does not exist yet.
   - Live: "We make a film for your business. You approve a private proof before it goes live." Working folder at 00:13 on 24/10: one animatic, no logged generations, an empty renders folder. An earlier read found the generator logins blocked; those files have since been rewritten. Ruling: do not show a Made-for-you sample until a finished film exists.
7. Higgsfield.
   - memory/higgsfield-owned-but-banned-in-harness.md (04/09/2026): Phill holds a paid subscription but "Higgsfield is on Pi-Dev-Ops' BLOCKING banned-tools list". memory/goal-frontier-not-generic-2026-10-23.md: "this is a new direction against the 04/09 ban ... merge stays Phill's". The live /cards names Higgsfield as the generator. Whether the ban is lifted is not checked.
8. Manufactured scarcity.
   - Wiki/nexus-operating-model.md (spec dated 2026-07-02), marketing lane: "a launch-cadence engine manufactures FOMO (scarcity, waitlists, drops)"; its step 5 tests "a FOMO mechanic".
   - Chapter 13 section 13.13.1 (draft v0.1): "fabricated scarcity" and "false countdowns" are prohibited. The vault also holds a creator's "only 17 spots left" play as a benchmark (Wiki/claude-code-club-skool-2026-07-08-ingest.md).
   - Ruling: no scarcity, countdown or "spots left" on the page unless true and dated.
9. Exit thesis against the doctrine.
   - Wiki/exit-thesis.md (2026-05-09): "$2B by June 2028", "the single non-negotiable filter for every strategic decision".
   - Wiki/founder.md line 39 (2026-05-11) and nexus-doctrine section 2 (2026-10-23): buyout "is a side effect of running well". Ruling: no valuation or exit language on the page.
10. The site describes itself as a private CRM.
    - repo:apps/web/src/app/layout.tsx: title "Unite-Group Nexus", description "Private founder CRM and operating cockpit". repo:apps/web/public/llms.txt: "Brand Name: Unite Hub", "predominantly internal use", "not a public marketing surface", and a root redirect to /founder/dashboard, while repo:apps/web/src/app/page.tsx sends signed-in users to /founder/command-centre. robots.txt opens "private founder CRM" and disallows GPTBot and ChatGPT-User (first 20 lines read). sitemap.xml lists only /, /privacy-policy and /terms-of-service. The Terms page (repo:apps/web/src/app/terms-of-service/page.tsx line 71) says "The Application is a private, single-operator business management platform".
    - Ruling: all five need rewriting for a public page. Code changes go through a PR, and merge stays Phill's.
11. Names and marks. "UNITE GROUP" (page wordmark), "Unite Group may email me" (form consent text), "Unite-Group" (repo and doctrine), "Unite-Group Nexus Pty Ltd" (legal), "Unite Hub" (a former name, still in llms.txt and in logo file names). The cracked U is current; the cyan lattice file is older (inferred from the 22/10 note).
12. Palettes. Candy Red on Gun Metal (wiki, May), green on Gun Metal (repo, UNI-2339), teal (design-tokens.json), ember orange (cards), green on cream (/grow). Five answers to "what colour are we".
13. RestoreAssist.
    - iTunes API: first released 2026-05-06. Wiki/restore-assist.md: "build 1.0(10) approved and published 2026-05-08". Two days apart; use the store's date or none.
    - memory/business-ecosystem.md: RestoreAssist "Mature but NOT ship-ready (RLS P0 RA-4956)". Wiki (13/08/2026): health 200 and the App Store listing live. The memory line is stale.
    - Brand skill "Your data, stored safe on your server" against a hosted production database. Unverified.
14. Wiki counts. Wiki/businesses-overview.md line 8 says "7 portfolio businesses under Unite-Group (5 internal products + 2 paying external clients)", its heading says "The Six Businesses", and its table shows seven rows with one paying client.
15. Examples that read like facts. The "23 days faster" and "QBE panel" figures sit in a worked example (nexus-human-voice lines 211 to 220) that cites an "Audit, 2026 Q1, on file". I searched the whole Wiki folder for "23 days" and "QBE" and found no such audit.
16. Checked and not a contradiction. "Ten editions" over eleven clips: the signature is in the hero and the grid holds ten. The sibling pages say eleven openers; so does the code.
17. Dates on the wiki pages. Wiki/ccw.md carries "updated: 2026-06-09" in its frontmatter but holds a section dated 12/08/2026. Treat frontmatter dates on this vault as unreliable.
18. Where the wiki lives. repo:CLAUDE.md ("No writes to other repos") says "brain-1, hermes-workspace, and pi-ceo-operator-mcp are frozen pending deletion per the runbook". This wiki is a brain-1 checkout (the vault's own CLAUDE.md gives the remote as CleanExpo/brain-1), and the doctrine and this week's pages were written here on 23/10 and 24/10. Ruling: a Phill decision (section 9, question 13). Until then this page sits in a repo the Unite-Group instructions call frozen. Narrowed 24/10/2026: the same repo CLAUDE.md (origin/main 2bfd888ef, lines 160-178) already states the exception: sessions may write to the local vault working tree at ~/2nd Brain/2nd Brain under its own capture paths; pushing, merging or deleting the CleanExpo/brain-1 GitHub repo stays behind the runbook gates and Phill's typed approval; the freeze-versus-canonical tension is "FLAGGED for founder confirmation". So writing these pages here is within the stated rule; pushing the vault is not ours to do.

## 9. Open questions only Phill can answer

1. Which lane leads? My recommendation: the card, because it is the only offer with live prices and it is your stated first-money priority. /grow follows as a "free audit" page only once the audit actually runs.
2. Are $249 and $449 final, and what are the terms? The page needs a delivery time, number of revisions, a refund rule, who owns the film, and how long the card stays hosted. My recommendation: answer those five in one line each and I write one plain order-terms page, linked from both buttons.
3. Has a real test payment reached you (F7), with a receipt and a next step for the buyer? My recommendation: make one test purchase yourself before any traffic is sent. I cannot do it.
4. What is the ABN, and is the company registered for GST? The pages say "GST included" and "ABN pending". My recommendation: put the ABN in the footer, and check the GST wording with your bookkeeper first. I am not giving tax advice.
5. Do the ten stock films stay on sale at $249, given that the reference board records you rating the current films 2 out of 10? My recommendation: yes for now, described honestly as the standard set, while the Made-for-you film is rebuilt to the board's bar. Show no $449 sample until one exists.
6. What may the page say about your restoration business: name, place, years? My recommendation: one line with the business name, as the spine of the story.
7. Is the free AI-visibility audit run by a person or by software, and how fast? My recommendation: run it by hand for the first customers and state the delivery time you can keep.
8. Public name and mark: "Unite Group", "Unite-Group" or "Unite-Group Nexus"; the cracked U or the older lattice? My recommendation: "Unite Group" with the cracked U, which is what the live pages and films already use.
9. Which colours and type for the public page? My recommendation: keep the ember orange on near-black used by /cards and the board's films, and drop the Tailwind stone and green look on /grow.
10. May the page name RestoreAssist and link its App Store listing, and what is its current price? My recommendation: link the listing, show no price until you confirm one.
11. May we cite your IAQ Magazine Australia editorial seat? My recommendation: yes once you send the magazine's own page link.
12. May I rewrite llms.txt, robots.txt, the sitemap, the Terms page and the site metadata for a public page? My recommendation: yes, in one PR, with merge left to you. Founder context 24/10/2026 (Phill): the login the root redirects to is his personal pi-dev-ops login and nobody else can log in; default adopted for the spec: `/` becomes the public landing page for signed-out visitors, /auth/login stays at its route behind a small link, the public files are rewritten in the same PR, merge stays with Phill.
13. Is the 2nd Brain repo (brain-1) staying? The Unite-Group repo's CLAUDE.md lists it as "frozen pending deletion", yet the wiki is written there. My recommendation: keep it as the wiki until you name another home.

## Sources

Path prefixes used in the Grounded lines:

- `Wiki/` is `/Users/phillmcgurk/2nd Brain/2nd Brain/Wiki/`. The vault is CleanExpo/brain-1, main at 6dc583d9b4bea9c8ecd9fd22e081c92faed78c08. Its working tree is dirty: nexus-doctrine.md and Wiki/unite-cards/ are untracked and restore-assist.md has uncommitted edits. I read the working-tree copies. Dates are the page's own `updated:` line unless the line says otherwise.
- `memory/` is `/Users/phillmcgurk/.claude/projects/-Users-phillmcgurk/memory/`. Dates are the file's `modified:` line, or the date Phill is quoted. Four notes carry no date (synthex-internal-no-billing, business-ecosystem, the branding-rule note and founder-dislikes-tailwind-look); I used the dates inside them.
- `repo:` is the worktree `/Users/phillmcgurk/.claude-worktrees/Unite-Group-nexus-brand` (CleanExpo/Unite-Group, branch feat/nexus-brand-assets), HEAD a3e576e6ebe56af39e0aeb3e1073bccdc23eaa63, committed 2026-10-23 13:15 AEST, clean tree. This branch is behind the live site for /cards/order.
- Live pages: https://unite-group.in/cards, /cards/order and /grow, fetched 2026-10-23. The fetch tool returns a summary, so quotes are the tool's extraction. The root https://unite-group.in/ redirects to a login page.
- Public checks 2026-10-23: the iTunes Search API URL in 2.4; one public article (https://hvacrnews.com.au/news/indoor-air-quality-magazine-launches/, date not captured); two web searches. No paid connector was used.
- Re-checks: the quoted lines were checked again at 00:13 AEST on 24/10/2026 and several citations were corrected where they differed. The $449 working-folder files were rewritten at 00:04 that morning and are quoted as they stood at 00:13. Sibling pages under Wiki/ were still being edited between 00:00 and 00:11, so my notes on them may be out of date.
- Local: /Users/phillmcgurk/session-handoffs/unite-cards/signature-449-phill/ (budget.md, tools-check.md, a find for video files); /Users/phillmcgurk/mission-control/money/2026-10-23-MONEY-PLAN-v2.md (only the lines quoted; the rest is confidential and kept out of this page).

Read in full or in the parts quoted: Wiki pages founder, businesses-overview, exit-thesis, nexus-doctrine, nexus-design-system, nexus-human-voice-2026-05-11, brand-guardian, atia-brand-brief-v1, dr-nrpg, restore-assist, carsi, ccw, synthex-evidence-brief-2026-05-13, nexus-operating-model and unite-cards/reference-board-2026-10-23. Heads only, nothing used as fact: marketing-agency-blueprint-2026 and marketing-insights-2026. Sibling pages, headings and targeted lines only: living-business-cards-offer-2026-10-23 and customer-capability-inventory-2026-10-23. Memory notes named in the Grounded lines. Repo: CLAUDE.md, FOUNDER-QUEUE.md rows F3, F6, F7, F9, F10 and F11, apps/web/CLAUDE.md, the five brand skills plus ato, the cards and grow pages, editions.ts, packages.ts, both lead forms, the leads route, layout.tsx, page.tsx, the Terms page, llms.txt, robots.txt, sitemap.xml, design-tokens.json, Chapter 13 sections 13.11 to 13.16 (headings and the lines quoted).

Not read: Wiki/unite-crm.md, Wiki/synthex.md, the hub pages, operational-priorities-q2-2026.md, iaq-building-science-initiative.md (search lines only), the per-brand BrandConfig files, the CSS-module tokens, the Synthex card kit on the Mini, the Synthex worktree, and these same-day sibling pages, still being edited: [[competitors-nexus-websites-and-cards-2026-10-23]], [[seo-aeo-geo-state-of-play-2026-10-23]], [[website-connections-socials-consoles-2026-10-23]], [[website-build-frontier-2026-10-23]] and [[landing-page-frontend-references-2026-10-23]].

Could not verify: the live Stripe payment path and any completed order; the live Terms and Privacy pages (repo copies only); whether an enquiry raises an instant alert; the current RestoreAssist price and health today; the F9 and F10 counts today; the state of the CEC clearing; how the card page behaves for a buyer; any delivered /grow work; the live code behind the tiers (its commit is not in the worktree I read); whether a finished Made-for-you film exists after 00:13 on 24/10, since another session is writing to that folder; and the IAQ Magazine seat. An earlier-session transcript could not be reused because the secrets gate blocked it, so every quote here was re-fetched from its primary source.

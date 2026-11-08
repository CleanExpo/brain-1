---
type: wiki
updated: 2026-10-24
---

# Website OS Piece Register, layer 06: Funnel (2026-10-24)

Part of [[website-os-piece-register-2026-10-24]] under the [[website-operating-system-charter-2026-10-24]] (the website module of [[nexus-os]]). Written by the register workflow on 2026-10-24 from the research pages and a read-only probe of the Unite-Group home (repo HEAD seen: 2bfd888ef). Each piece carries the charter's seven fields. A blank field on a known or partial piece is a DEFECT line. An unknown piece on a customer path blocks any claim that the site is ready.

Counts: 48 pieces; known 13, partial 20, unknown 15; unknown on a customer path 13.

## Pieces

### L06-lead-capture-canary: Weekly labelled canary enquiry proving a live form submission is stored, with a fallback contact on failure (HIGH, unknown, customer path)

- Lives at: Nowhere; proposed: a scheduled job posting a marked lead to POST /api/leads and a read of crm_leads
- Purpose: crm_leads has 0 rows ever; without a canary nobody knows the form works until a real buyer is lost.
- State: Unknown on 24/10/2026. No canary; no production write has ever been approved. where_looked: register L06-api-leads-route (partial, live unproven), L06-crm-leads-table (known, 0 rows), L06-lead-capture-failure-paths (partial), J1 step 3 gap.
- Evidence:
  - Grounded 2026-10-24: J1 gap at step 3 says 'Proof that a live enquiry is stored, and a fallback contact when the form fails' and proposes L06-lead-capture-canary; no register entry carries that id — /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/website-os/journeys/J1-customer-buys-new-website.json gaps[step 3] and python3 -I cross-check of the 474 entry ids in /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/website-os/register/L01 to L11 (written 2026-10-24)
  - Grounded 2026-10-24: register L06-crm-leads-table reads 'crm_leads count 0, n_tup_ins 0' since stats reset on 10/11/2025 — /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/website-os/register/L06-funnel.json entry L06-crm-leads-table (written 2026-10-24)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: Insert blocked by RLS and the form still says thanks; Rate limiter blocks the canary and the check goes green anyway
- Customer sees on failure: Sends an enquiry that is never stored, with no other way to reach us.
- Fix or owner: Phill: approve the first labelled production write (production). Agent: build the canary and watch it fail when the insert is blocked.
- Depends on: L06-api-leads-route, L06-crm-leads-table, L05-proxy-rate-limiter; depended by: L06-founder-new-lead-alert, L09-new-lead-alert, L11-enquiry-count-by-source
- Note: added by the completeness critic

### L06-public-front-door: Public home at / showing the offer ladder and linking /grow and /cards (HIGH, unknown, customer path)

- Lives at: apps/web/src/app/page.tsx (redirects to /auth/login today); proxy.ts PUBLIC_PATHS
- Purpose: The first funnel step for every buyer; today the domain opens a staff login.
- State: Unknown on 24/10/2026. Three overlapping entries and no single funnel piece with a check for the public home. where_looked: register L06-root-front-door (known: the redirect), L02-home-public-root (known, planned), L05-landing-page-route (unknown); J1 step 1 proposes id L06-public-front-door, which no entry carries. Overlap: three entries describe the same future piece under three ids.
- Evidence:
  - Grounded 2026-10-24: J1 gap at step 1 says 'A public front door: / redirects to the staff login, /grow is not in the sitemap and nothing links to it' and proposes L06-public-front-door; no register entry carries that id — /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/website-os/journeys/J1-customer-buys-new-website.json gaps[step 1] and python3 -I cross-check of the 474 entry ids in /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/website-os/register/L01 to L11 (written 2026-10-24)
  - Grounded 2026-10-24: https://unite-group.in/ answered '307 https://unite-group.in/auth/login?redirectTo=%2F' — curl -s -o /dev/null -w '%{http_code} %{redirect_url}' https://unite-group.in/ (live, 24/10/2026)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: / keeps redirecting to the login; Home links /grow but the sitemap does not
- Customer sees on failure: Types the domain and sees a staff login.
- Fix or owner: Agent: build the public home on a branch; Phill: approve the production merge.
- Depends on: L05-landing-page-route, L02-home-public-root, L05-proxy-public-paths; depended by: L06-grow-ctas, L06-cards-showroom-ctas, L02-sitemap-xml
- Note: added by the completeness critic

### L06-stripe-test-mode-walkthrough: Test-mode copies of both card links and a recorded walk of pay, decline and abandon (HIGH, unknown, customer path)

- Lives at: CARSI Stripe account test mode (Phill-held); a preview deployment reading the test links
- Purpose: The charter requires every failure path walked; both live links are live mode only, so decline and abandon have never been seen.
- State: Unknown on 24/10/2026. No test-mode links exist; nothing has been walked. where_looked: register L06-checkout-declined-card (unknown, lead), L06-checkout-abandoned (unknown), L06 unknowns 'Declined-card and abandoned-checkout walk-throughs', J3 step 11 gap; not looked: any Stripe dashboard.
- Evidence:
  - Grounded 2026-10-24: J3 step 11 gap says 'The checkout has never been walked, and both links are live only' and proposes 'Test-mode copies of both links (Phill, CARSI account)' — /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/website-os/journeys/J3-visitor-lands-on-unite-group-in.json gaps[step 11] (written 2026-10-24)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: A declined card shows an unbranded dead end; An abandoned checkout leaves no trace and no follow-up
- Customer sees on failure: Card declined, no way back to the page or to us.
- Fix or owner: Phill: create test-mode copies of both links in the CARSI Stripe account (account). Agent: walk pay, decline and abandon on a preview and record each screen.
- Depends on: L07-stripe-card-payment-links, L01-card-checkout-merchant-carsi, L09-preview-deployments; depended by: L06-checkout-declined-card, L06-checkout-abandoned, L06-after-payment-confirmation
- Note: added by the completeness critic

### L06-update-request-form: Intake form for an existing customer's website update request (HIGH, unknown, customer path)

- Lives at: Nowhere; the only live forms are the free-audit form on /grow and the 'talk first' form on /cards/order
- Purpose: Charter purchase 2 has no way in: the audit form promises an audit and has no update choice.
- State: Unknown on 24/10/2026. No form, no field list, no thank-you text for updates. where_looked: register L06-website-update-offer (unknown), L06-grow-audit-form (partial), L08-website-update-delivery (partial), J2 step 2 gap.
- Evidence:
  - Grounded 2026-10-24: J2 gap at step 2 says 'An intake for existing customers: the only form is the free-audit lead form' and proposes L06-update-request-form; no register entry carries that id — /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/website-os/journeys/J2-customer-buys-website-update.json gaps[step 2] and python3 -I cross-check of the 474 entry ids in /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/website-os/register/L01 to L11 (written 2026-10-24)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: Update request arrives as an audit lead and gets the audit thank-you; No site URL or approver captured
- Customer sees on failure: Asks for a change and is promised an audit instead.
- Fix or owner: Agent: build the form after Phill defines the update offer; Phill: approve one controlled production submission.
- Depends on: L06-website-update-offer, L06-api-leads-route, L04-form-microcopy; depended by: L08-update-request-ticket, L08-update-acknowledgement-email
- Note: added by the completeness critic

### L06-after-payment-confirmation: Thank-you after paying (P0, partial, customer path)

- Lives at: Stripe Payment Link 'After the payment' setting (CARSI Stripe account); no success route on unite-group.in
- Purpose: Tell a buyer who just paid what happens next and what to send.
- State: 24/10/2026: no thank-you, success or confirm route exists in the app; what Stripe shows after payment (default, custom message or redirect) was not seen. Phill said a message is set (second-hand).
- Evidence:
  - Grounded 2026-10-24: files under apps/web/src/app matching thank, success, confirm, checkout, receipt, complete or order are only bookkeeper receipts, experiments complete and the cards/order files — git ls-files on the Mini at 2bfd888ef (commit 2026-10-23)
  - Grounded 2026-10-24: after payment Stripe shows a localised thank-you that can be replaced by a custom message or a redirect carrying {CHECKOUT_SESSION_ID} — https://docs.stripe.com/payment-links/post-payment (date not shown)
  - lead: Phill said the checkout is 'already set up with a message and everything' — Wiki/living-business-cards-offer-2026-10-23.md open question 15 (24/10/2026)
- Check: NONE (only a real or test-mode purchase shows it). (watched failing: no, so not yet a control)
- Failure modes: Generic Stripe thank-you with no next steps; Buyer does not know to send logo and details; No page of ours to count paid conversions
- Customer sees on failure: A plain Stripe thank-you, then silence.
- Fix or owner: Phill: confirm or set the after-payment message or redirect on both links (CARSI account); agent fix: build a /cards/thanks page if a redirect is chosen.
- Depends on: L06-stripe-card-checkouts; depended by: L06-post-payment-intake, L06-conversion-measurement

### L06-api-leads-route: Public lead capture route POST /api/leads (P0, partial, customer path)

- Lives at: repo apps/web/src/app/api/leads/route.ts; public in proxy.ts; needs FOUNDER_USER_ID and the Supabase service role in Vercel env (values not read)
- Purpose: Store every website enquiry as a CRM lead and a timeline event.
- State: Code at 24/10/2026: validates, inserts crm_leads (source website_form, business_key in additional_data), writes a lead_captured row to agent_actions, enrols a drip only with a campaign id and consent. No email or alert. Live behaviour unproven.
- Evidence:
  - Grounded 2026-10-24: insert into crm_leads, then agent_actions; returns 201 with the id — repo@2bfd888ef:apps/web/src/app/api/leads/route.ts lines 186-253 (commit 2026-10-23)
  - Grounded 2026-10-24: /api/leads is on PUBLIC_PATHS and rate-limited before auth — repo@2bfd888ef:apps/web/src/proxy.ts lines 62 and 114-133 (commit 2026-10-23)
  - Grounded 2026-10-24: live /api/health answered status ok, supabase ok (anon client only, not the service-role insert) — curl https://unite-group.in/api/health (fetched 2026-10-24)
- Check: route.test.ts, 9 cases (not run in this pass); no production check exists. (watched failing: no, so not yet a control)
- Failure modes: FOUNDER_USER_ID unset gives 500; Service role or table missing gives 500; Live app may use a different database than the one CLAUDE.md names (not proven either way)
- Customer sees on failure: 'Lead capture unavailable' or 'Failed to capture lead' under the button.
- Fix or owner: agent fix: a synthetic check with a marked test lead, run only with Phill's go; Phill: approve the production write and any clean-up.
- Depends on: L06-crm-leads-table, layer 07 Supabase, L06-spam-and-abuse-protection; depended by: L06-grow-audit-form, L06-cards-enquiry-form, L06-lead-capture-failure-paths

### L06-card-order-record-and-webhook: Card order record and Stripe webhook (P0, partial, not on customer path)

- Lives at: POST /api/webhooks/stripe (repo apps/web/src/app/api/webhooks/stripe/route.ts); table public.stripe_events in prod Supabase lksfwktwtmyznckodsau; STRIPE_SECRET_KEY and STRIPE_WEBHOOK_SECRET in Vercel env (values not read)
- Purpose: Turn a completed payment into an order the team can fulfil.
- State: 24/10/2026: the route verifies and stores raw events only; no order table or dispatch. Prod stripe_events holds 23 rows (types not read). Whether the CARSI account sends events here is unknown.
- Evidence:
  - Grounded 2026-10-24: the route verifies the signature and inserts into stripe_events; header says 'NO domain dispatch yet' — repo@2bfd888ef:apps/web/src/app/api/webhooks/stripe/route.ts lines 3-7 and 41-48 (commit 2026-10-23)
  - Grounded 2026-10-24: prod stripe_events count is 23; a per-type breakdown was refused by the permission classifier — Supabase read-only SQL on lksfwktwtmyznckodsau (2026-10-24)
  - Grounded 2026-10-24: one STRIPE_WEBHOOK_SECRET is read, so events signed by a second Stripe account would fail verification (inference from code) — same file line 20 (commit 2026-10-23)
- Check: Unit test apps/web/src/app/api/webhooks/stripe/__tests__/route.test.ts, 6 cases (not run in this pass). No check proves a card payment reaches it. (watched failing: no, so not yet a control)
- Failure modes: CARSI account has no endpoint pointing here; Second account's events rejected with 400 under one secret; Event stored but nobody acts on it; Paid buyer never appears in the CRM
- Customer sees on failure: Nothing at payment; the card is simply never started.
- Fix or owner: Phill: register the endpoint in the CARSI Stripe account and hold its signing secret (account and secret); agent fix: checkout.session.completed handler writing an order row and an alert (branch).
- Depends on: L06-stripe-card-checkouts, L06-opener-pick-not-carried-to-payment, layer 07 Stripe and Supabase connections; depended by: L06-post-payment-intake, layer 08 delivery

### L06-cards-enquiry-form: /cards/order enquiry form ('talk first') (P0, partial, customer path)

- Lives at: https://unite-group.in/cards/order ; repo apps/web/src/app/cards/order/enquiry-form.tsx ; posts to /api/leads
- Purpose: Capture a card buyer who wants to talk first, or every buyer while payment is off.
- State: Live 24/10/2026 under 'Prefer to talk first? Send your details and we'll call you.'; sends business_key unite-cards. Never seen to store a lead (crm_leads 0).
- Evidence:
  - Grounded 2026-10-24: buildCardEnquiryBody sends business_key 'unite-cards', interests 'living-card:<edition>', referral_source 'cards:<ref>' — repo@2bfd888ef:apps/web/src/app/cards/order/enquiry-form.tsx lines 13-29 (commit 2026-10-23)
  - Grounded 2026-10-24: live order form fields edition (11 options), first_name, company, email, phone, website, message, marketing_consent — curl https://unite-group.in/cards/order (fetched 2026-10-24)
  - Grounded 2026-10-24: prod crm_leads count 0 — Supabase read-only SQL on lksfwktwtmyznckodsau (2026-10-24)
- Check: cards.test.tsx buildCardEnquiryBody cases (not run); end to end needs one approved test enquiry. (watched failing: no, so not yet a control)
- Failure modes: Same failures as the /grow form; Says 'we'll call you' while phone is optional
- Customer sees on failure: Red error text, or 'Thanks, we have your request.' then nothing.
- Fix or owner: Phill: approve one controlled test enquiry (production write); agent: run it and record it.
- Depends on: L06-api-leads-route, L06-crm-leads-table, L06-field-opener-picker; depended by: L06-cards-order-tier-block, L06-thank-you-messages

### L06-cards-order-tier-block: Card order tiers and pay buttons (/cards/order) (P0, known, customer path)

- Lives at: https://unite-group.in/cards/order ; repo apps/web/src/app/cards/order/order-view.tsx ; Vercel prod env STRIPE_PAYMENT_LINK_CARD_READY and STRIPE_PAYMENT_LINK_CARD_CUSTOM (values not read)
- Purpose: Show the two one-off prices and send the buyer to Stripe to pay.
- State: Live 24/10/2026: data-state orders-online, tiers ready ($249) and custom ($449), 2 buy.stripe.com links, no test_ path. A tier shows only while its variable holds an https buy.stripe.com link.
- Evidence:
  - Grounded 2026-10-24: live /cards/order has data-state='orders-online', data-tier ready and custom, 2 buy.stripe.com hrefs, 0 'buy.stripe.com/test_', prices $249 and $449 — curl https://unite-group.in/cards/order (fetched 2026-10-24)
  - Grounded 2026-10-24: a tier renders only when stripePaymentLink(process.env[...]) returns a link, else the NOT ONLINE YET banner shows — repo@2bfd888ef:apps/web/src/app/cards/order/order-view.tsx lines 10-33 and 51-80 (commit 2026-10-23)
  - Grounded 2026-10-24: stripePaymentLink accepts only https on buy.stripe.com with no username or password — repo@2bfd888ef:apps/web/src/app/grow/packages.ts lines 80-90 (commit 2026-10-23)
- Check: curl /cards/order: data-state='orders-online' once and 2 buy.stripe.com hrefs (run 24/10/2026); cards.test.tsx tier cases (not run in this pass). (watched failing: no, so not yet a control)
- Failure modes: Variable unset or mistyped: page silently drops to NOT ONLINE YET and nobody is told; Link archived in Stripe: the button opens a dead checkout; A changed link value needs a redeploy (model knowledge, unverified)
- Customer sees on failure: 'NOT ONLINE YET. We're not taking orders online yet.' with the enquiry form, or a Stripe page that will not take payment.
- Fix or owner: agent fix: scheduled read-only check that the page shows orders-online and both links resolve; Phill: the Payment Links (CARSI Stripe account) and the Vercel env.
- Depends on: L06-stripe-card-checkouts, Vercel production env (Phill); depended by: L06-after-payment-confirmation, L06-opener-pick-not-carried-to-payment

### L06-crm-leads-table: Lead store: public.crm_leads (production) (P0, known, not on customer path)

- Lives at: Supabase project lksfwktwtmyznckodsau (named prod in repo CLAUDE.md), table public.crm_leads; migration apps/web/supabase/migrations/20260612020000_crm_leads.sql
- Purpose: Hold every enquiry with its source, consent and state.
- State: 24/10/2026: table exists with row security on and forced; 0 rows and 0 inserts since stats reset on 10/11/2025, so no enquiry has ever been stored there.
- Evidence:
  - Grounded 2026-10-24: crm_leads count 0, n_tup_ins 0, RLS forced; control: crm_contacts count 1908 with the same read-only role (which bypasses RLS) — Supabase read-only SQL on lksfwktwtmyznckodsau (2026-10-24)
  - Grounded 2026-10-24: prod is lksfwktwtmyznckodsau — repo@2bfd888ef:CLAUDE.md lines 41-45 (commit 2026-10-23)
  - Grounded 2026-10-24: the migration header says 'PENDING SANDBOX VERIFICATION' — repo@2bfd888ef:apps/web/supabase/migrations/20260612020000_crm_leads.sql line 4 (commit 2026-10-23)
- Check: Read-only count of crm_leads by business_key after one controlled test enquiry; 0 rows in total on 24/10/2026. (watched failing: no, so not yet a control)
- Failure modes: Leads never arrive (failing route or no traffic; cannot yet tell which); Rows arrive and nobody reads them
- Customer sees on failure: Nothing directly; their enquiry is lost or ignored.
- Fix or owner: Phill: approve one controlled test enquiry (production write); agent: verify the row and report.
- Depends on: layer 07 Supabase; depended by: L06-api-leads-route, L06-lead-states-and-conversion, L06-overnight-digest-lead-count

### L06-follow-up-email-to-lead: First reply to an enquiry (P0, unknown, customer path)

- Lives at: Not found: no template, sender, owner or time frame
- Purpose: Keep the thank-you promise: email the audit, or talk through the card.
- State: Not found on 24/10/2026: no code replies on capture; the forms send no drip campaign id; prod drip_campaigns holds 0 rows.
- Evidence:
  - Grounded 2026-10-24: neither form body includes drip_campaign_id, so the route never enrols — repo@2bfd888ef:apps/web/src/app/grow/lead-form.tsx lines 17-27; cards/order/enquiry-form.tsx lines 18-28 (commit 2026-10-23)
  - Grounded 2026-10-24: prod drip_campaigns 0 and drip_enrollments 0 — Supabase read-only SQL on lksfwktwtmyznckodsau (2026-10-24)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: No reply at all; Reply from a personal inbox with no record; Reply lands in spam (see L06-sending-domain-auth)
- Customer sees on failure: Silence after the thank-you.
- Fix or owner: Phill: name who replies, from which address and within what time (business decision); agent fix: reply templates and an acknowledgement email on capture (branch).
- Depends on: L06-founder-new-lead-alert, L06-sending-domain-auth, L06-contact-mailbox; depended by: L06-thank-you-messages, L06-free-audit-delivery

### L06-founder-leads-inbox: Place to see and work leads (P0, unknown, not on customer path)

- Lives at: Not found in the founder app
- Purpose: List new leads with their details so someone can act on them.
- State: Not found on 24/10/2026: no page under the founder app mentions leads; only the API route, the overnight summary (counts) and the conversion executor read crm_leads.
- Evidence:
  - Grounded 2026-10-24: non-test files mentioning crm_leads are api/leads/route.ts, overnight-summary.ts, crm-auto-executor.ts, executors/lead-conversion.ts and types/database.ts — git grep -l on the Mini at 2bfd888ef (commit 2026-10-23)
  - Grounded 2026-10-24: none of the 301 files under apps/web/src/app/(founder) has 'lead' in its path — git ls-files on the Mini at 2bfd888ef (commit 2026-10-23)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: Leads readable only by direct database query; Details never reach the person replying
- Customer sees on failure: A slow reply or none.
- Fix or owner: agent fix: a founder leads list reading crm_leads (branch); Phill: merge.
- Depends on: L06-crm-leads-table; depended by: L06-follow-up-email-to-lead, L06-lead-states-and-conversion

### L06-founder-new-lead-alert: Alert to the team when an enquiry arrives (P0, unknown, not on customer path)

- Lives at: Not found
- Purpose: Tell a person within minutes so the promised call or email happens.
- State: Not found on 24/10/2026: the lead route sends no email, Telegram or notification; no database trigger on crm_leads in the repo's SQL.
- Evidence:
  - Grounded 2026-10-24: route.ts imports only next/server, the Supabase service client and the timeline builders; no email or notify call — repo@2bfd888ef:apps/web/src/app/api/leads/route.ts lines 11-16 (commit 2026-10-23)
  - Grounded 2026-10-24: every *.sql line naming crm_leads is a table, constraint, index, RLS, policy, foreign-key or comment line; none creates a trigger — git grep -n -i crm_leads on the Mini (commit 2026-10-23)
  - Grounded 2026-10-24: code only inserts into agent_actions (api/leads line 231, webhooks/front-desk line 111); activity-data.ts says there is 'no live agent_actions source wired yet' in the founder app — git grep on the Mini (commit 2026-10-23)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: Enquiry sits unseen; Promise of a reply broken
- Customer sees on failure: No call or email after 'Thanks, we have your request.'
- Fix or owner: Phill: name the responder; agent fix: send a Telegram or email alert on each new lead (branch); Phill: merge.
- Depends on: L06-api-leads-route; depended by: L06-follow-up-email-to-lead, L06-free-audit-delivery

### L06-free-audit-delivery: Free AI-visibility audit delivery (P0, unknown, customer path)

- Lives at: Promised on /grow; no generator in apps/web
- Purpose: Deliver the audit the /grow form promises: site speed, Google profile, AI-assistant mentions.
- State: Not found on 24/10/2026: 'ai-visibility' appears only in /grow copy, the privacy page and a types column; nothing produces or sends the audit.
- Evidence:
  - Grounded 2026-10-24: outside tests, free audit and AI-visibility appear only in /grow copy, the form, privacy section 10 and a consistency_audits type no other apps/web code uses — git grep on the Mini at 2bfd888ef (commit 2026-10-23)
  - Grounded 2026-10-24: /grow says 'We check your site speed, your Google Business Profile, and whether ChatGPT, Perplexity and Google mention your business.' — repo@2bfd888ef:apps/web/src/app/grow/page.tsx lines 136-139 (commit 2026-10-23)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: Audit never sent; Paid SEO data tool not configured (lead: DataForSEO preflight exited 2 on the MacBook on 23/10/2026, per the capability inventory)
- Customer sees on failure: No audit after being told it is on its way.
- Fix or owner: Phill: decide manual or automated audit and the delivery time; agent fix: build the audit from tools that need no paid credential (branch).
- Depends on: L06-founder-new-lead-alert, L06-follow-up-email-to-lead, L06-field-optional-details; depended by: L06-grow-audit-form, L06-grow-ctas

### L06-grow-audit-form: /grow free audit form (P0, partial, customer path)

- Lives at: https://unite-group.in/grow#audit ; repo apps/web/src/app/grow/lead-form.tsx ; posts to /api/leads
- Purpose: Capture a local business lead and its request for a free AI-visibility audit.
- State: Live 24/10/2026; sends business_key unite-smb. Never seen to store a lead: prod crm_leads holds 0 rows.
- Evidence:
  - Grounded 2026-10-24: live /grow form fields company, email, first_name, marketing_consent, message, package, phone, website; first_name and email required — curl https://unite-group.in/grow (fetched 2026-10-24)
  - Grounded 2026-10-24: buildLeadBody sends business_key 'unite-smb', interests from package, website folded into message, referral_source grow:<src> — repo@2bfd888ef:apps/web/src/app/grow/lead-form.tsx lines 13-28 (commit 2026-10-23)
  - Grounded 2026-10-24: prod crm_leads count 0, inserts since stats reset 0 — Supabase read-only SQL on lksfwktwtmyznckodsau (2026-10-24)
- Check: grow.test.tsx buildLeadBody cases (not run); end to end: one marked test enquiry, then a read-only count of unite-smb rows (writes a prod row, so needs Phill's go). (watched failing: no, so not yet a control)
- Failure modes: Insert fails and the lead is lost; Lead stored but nobody sees it; Audit promised but never produced
- Customer sees on failure: Red error text under the button, or a thank-you followed by silence.
- Fix or owner: Phill: approve one controlled test enquiry (production write); agent: run it and record the row.
- Depends on: L06-api-leads-route, L06-crm-leads-table, L06-free-audit-delivery; depended by: L06-grow-ctas, L06-thank-you-messages

### L06-payment-receipt-and-founder-notice: Payment emails: buyer receipt and founder notice (P0, unknown, customer path)

- Lives at: CARSI Pty Ltd Stripe account settings (customer receipts; owner notification preferences)
- Purpose: Give the buyer a receipt and tell the founder a card was sold.
- State: Unknown on 24/10/2026: receipt and notification settings not seen; no payment alert code in the repo.
- Evidence:
  - Grounded 2026-10-24: Stripe emails the owner after the first payment only; all-payment emails need notification preferences; receipts can be sent automatically or manually — https://docs.stripe.com/payment-links/post-payment (date not shown)
  - Grounded 2026-10-24: the Stripe webhook route stores events with no domain dispatch, so it sends no alert — repo@2bfd888ef:apps/web/src/app/api/webhooks/stripe/route.ts lines 1-7 (commit 2026-10-23)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: Paid order unnoticed for days; Buyer gets no receipt; Notice goes to an inbox nobody watches
- Customer sees on failure: No receipt and no contact after paying.
- Fix or owner: Phill: turn on automatic receipts and all-payment notifications in the CARSI Stripe account (account and money).
- Depends on: L06-stripe-card-checkouts; depended by: L06-post-payment-intake

### L06-post-payment-intake: Post-payment intake: logo, colours, details, links, opener (P0, unknown, customer path)

- Lives at: Not on unite-group.in; a kit setup page with logo upload exists only in the Mini worktree Synthex/.claude/worktrees/showpiece-business-card-4a0e4b
- Purpose: Collect what /cards step 2 asks the buyer to send so the card can be built.
- State: Not found live on 24/10/2026: no upload or intake step after payment, no file field on the order form, and (second-hand) no logo or opener field at checkout. The kit page is not hosted.
- Evidence:
  - Grounded 2026-10-24: /cards step 2 is 'Your logo, colours, contact details and the businesses you want linked.' — repo@2bfd888ef:apps/web/src/app/cards/page.tsx lines 16-20 (commit 2026-10-23)
  - Grounded 2026-10-24: live order form fields are edition, first_name, company, email, phone, website, message, marketing_consent; no file input — curl https://unite-group.in/cards/order (fetched 2026-10-24)
  - Grounded 2026-10-24: the kit's setup page takes a logo upload and its payment is 'switched off' — Mini worktree showpiece-business-card-4a0e4b: business-card/purchase-flow.md lines 12-20 (commit 32825d48a, 2026-10-23)
  - Grounded 2026-10-24: https://card.unite-group.ink/ and /get-your-card.html answered 404 — curl (fetched 2026-10-24)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: Paid buyer waits with no instructions; Logo sent by email gets lost; Wrong details on the finished card
- Customer sees on failure: Silence after paying, or a later email asking for everything.
- Fix or owner: Phill: decide the intake process and who runs it; agent fix: intake page or email template keyed to the order (branch).
- Depends on: L06-after-payment-confirmation, L06-card-order-record-and-webhook, L06-payment-receipt-and-founder-notice; depended by: layer 08 proof and delivery

### L06-root-front-door: Domain front door (/) (P0, partial, customer path)

- Lives at: https://unite-group.in/ ; repo apps/web/src/app/page.tsx and apps/web/src/proxy.ts
- Purpose: First view for anyone who types the domain; should send a visitor to the offers (cards, website packages).
- State: 24/10/2026: answers HTTP 307 to /auth/login?redirectTo=%2F, so a visitor lands on a sign-in page. The spec default (/ becomes the public landing page) is adopted but not built.
- Evidence:
  - Grounded 2026-10-24: https://unite-group.in/ answered 307 with redirect https://unite-group.in/auth/login?redirectTo=%2F — curl -s -w '%{http_code} %{redirect_url}' (fetched 2026-10-24)
  - Grounded 2026-10-24: the proxy sends any non-public path without a session to /auth/login with redirectTo — repo@2bfd888ef:apps/web/src/proxy.ts lines 165-170 (commit 2026-10-23)
  - Grounded 2026-10-24: the wiki records the adopted default: / becomes the public landing page for signed-out visitors, /auth/login stays behind a small link — Wiki/customer-capability-inventory-2026-10-23.md open question 1 (updated 2026-10-24)
- Check: curl -s -o /dev/null -w '%{http_code}' https://unite-group.in/ must return 200 with the public landing page; on 24/10/2026 it returned 307. (watched failing: yes)
- Failure modes: Root redirects to the login page; Login page has no route to /cards or /grow; Bare-domain links on cards, emails or profiles dead-end
- Customer sees on failure: A sign-in page with no way to buy or enquire.
- Fix or owner: agent fix: build the public landing page at / on a branch per the adopted default; Phill: merge and production deploy.
- Depends on: layer 05 landing page build, L06-cards-showroom-ctas, L06-grow-ctas; depended by: L06-offer-ladder-cross-links, layer 02 sitemap entry for /
- CONTESTED by the refuters on 2026-10-24: Verdict: the 307 and the missing front door are confirmed word for word. Only the clause "/grow is reachable only by direct link" is wrong, because the public privacy policy page links to /grow. The refutation is narrow: the headline problem is real.

Grounded 2026-10-24: the bare domain returned "307 https://unite-group.in/auth/login?redirectTo=%2F", which is identical to the value recorded in the claim. Source: curl -s -o /dev/null -w '%{http_code} %{redirect_url}' https://unite-group.in/ (run 23/10/2026 17:06 UTC, which is 24/10/2026 AEST).
Grounded 2026-10-24: https://www.unite-group.in/ returned "307 https://unite-group.in/" and http://unite-group.in/ returned "308 https://unite-group.in/", so both end at the same login redirect. Source: curl with the same -w format (date not shown).
Grounded 2026-10-24: the login page answers 200 with title "Unite-Group Nexus". It has 0 anchor tags

### L06-stripe-card-checkouts: Stripe Checkout for the two card tiers (P0, partial, customer path)

- Lives at: Two live Stripe Payment Links (buy.stripe.com) in the CARSI Pty Ltd Stripe account; link paths kept out of this register
- Purpose: Take the A$249 or A$449 one-off payment.
- State: 24/10/2026: both links answer HTTP 200 'Stripe Checkout'. Rendered content (merchant, live mode, amounts, fields) is from another session's read-only snapshot. CARSI Pty Ltd as merchant is settled by Phill.
- Evidence:
  - Grounded 2026-10-24: both buy.stripe.com hrefs from /cards/order answered HTTP 200 with title 'Stripe Checkout' (script shell; content not rendered by curl) — curl -L of each link (fetched 2026-10-24)
  - lead: both checkouts show merchant CARSI Pty Ltd, live mode, A$249.00 or A$449.00, and collect email, full name, business name, billing address and phone, with no opener, logo or delivery field — Wiki/living-business-cards-offer-2026-10-23.md open question 9 (24/10/2026)
  - Grounded 2026-10-24: the wiki records Phill's answer that CARSI Pty Ltd as card merchant is authorised and settled, and that the CARSI Stripe account is the one linked to his bank account — Wiki/living-business-cards-offer-2026-10-23.md open question 15 (24/10/2026)
- Check: curl -L each link and expect 200 (weak: a dead link may also return 200); stronger: read-only Playwright snapshot of product name and amount, no form submitted. (watched failing: no, so not yet a control)
- Failure modes: Link deactivated or price changed in Stripe; Stripe outage; Live mode only, so no safe test purchase; No completed paid order has ever been observed
- Customer sees on failure: A Stripe error or inactive-link page instead of the payment form.
- Fix or owner: Phill: one real end-to-end purchase and refund in the CARSI Stripe account (money and account), or test-mode copies of both links.
- Depends on: CARSI Pty Ltd Stripe account (Phill), L06-cards-order-tier-block; depended by: L06-after-payment-confirmation, L06-payment-receipt-and-founder-notice, L06-card-order-record-and-webhook

### L06-booking-and-call-back: Booked call or meeting (P1, unknown, customer path)

- Lives at: Not found: no booking link, calendar or phone number on the funnel pages
- Purpose: The 'booked' end of the funnel: a time to talk, as /cards/order offers a call.
- State: Not found on 24/10/2026: no tel: link and no Calendly, cal.com or booking text on the three pages; a call-back depends on someone reading the lead.
- Evidence:
  - Grounded 2026-10-24: 0 tel: links and 0 matches for calendly, cal.com, 'book a call' or booking on live /cards, /cards/order and /grow — curl and grep -i (fetched 2026-10-24)
  - lead: online booking is 'Planned: none found; the chat agent prompt mentions booking only' — Wiki/customer-capability-inventory-2026-10-23.md section 3.13 (updated 2026-10-24)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: A buyer who wants to talk has no time to pick; Call promised, nobody scheduled
- Customer sees on failure: A form, then a wait.
- Fix or owner: Phill: decide whether to offer bookable calls and with whom (business decision); agent: add the booking link once chosen.
- Depends on: L06-founder-new-lead-alert; depended by: L06-field-phone-and-call-promise

### L06-cards-showroom-ctas: /cards showroom buttons (P1, known, customer path)

- Lives at: https://unite-group.in/cards ; repo apps/web/src/app/cards/page.tsx, edition-tile.tsx, editions.ts
- Purpose: Turn a viewer of the film editions into an order-page visit that carries the chosen edition.
- State: Live 24/10/2026 (HTTP 200): header and hero 'Get your own card' to /cards/order, 'See the editions' to #editions, 11 'Choose this' links to /cards/order?edition=<name>. No price on the page.
- Evidence:
  - Grounded 2026-10-24: live /cards has 2 links to /cards/order, 11 links to /cards/order?edition=<name> (signature plus ten) and one #editions anchor — curl https://unite-group.in/cards and grep of hrefs (fetched 2026-10-24, no date on page)
  - Grounded 2026-10-24: each tile's 'Choose this' links to /cards/order?edition=<edition.name> — repo@2bfd888ef:apps/web/src/app/cards/edition-tile.tsx lines 71-76 (commit 2026-10-23)
  - Grounded 2026-10-24: live /cards shows no $249 or $449 price (control: /cards/order shows each twice) — curl and grep -o of dollar amounts (fetched 2026-10-24)
- Check: curl https://unite-group.in/cards and count 11 '/cards/order?edition=' and 2 '/cards/order' links (run 24/10/2026); unit test apps/web/src/app/cards/__tests__/cards.test.tsx (not run in this pass). (watched failing: no, so not yet a control)
- Failure modes: Clip fails to load and the poster stays; No price, so the buyer must click through to learn it; No link to /grow or a home page
- Customer sees on failure: A still poster instead of the film, or no price; the buttons still reach the order page.
- Fix or owner: agent fix: copy and link changes on a branch; Phill: merge.
- Depends on: layer 04 card media under /cards/media, L06-cards-order-tier-block; depended by: L06-field-opener-picker, L06-root-front-door

### L06-checkout-declined-card: Declined card at checkout (P1, unknown, customer path)

- Lives at: Stripe-hosted checkout (CARSI Stripe account)
- Purpose: Tell the buyer the card failed and let them retry without losing the order.
- State: Never walked as of 24/10/2026; no evidence of the decline screen for these two links.
- Evidence:
  - Grounded 2026-10-24: the standard requires every funnel step walked end to end, including declined card, empty form and lost connection — Wiki/website-operating-system-charter-2026-10-24.md section 3 (updated 2026-10-24)
  - lead: both links run in live mode ('Payment mode: Live mode. Test data not accepted.'), so a test card cannot be used on them — Wiki/living-business-cards-offer-2026-10-23.md open question 9 (24/10/2026)
- Check: NONE (test-mode copies of the links plus Stripe's published decline test card would make one). (watched failing: no, so not yet a control)
- Failure modes: Buyer gives up after a decline; No record that a buyer tried and failed
- Customer sees on failure: Stripe's own decline message on the checkout page (model knowledge, unverified).
- Fix or owner: Phill: test-mode copies of both links or a test key (money and account); agent: then walk the decline path and record it.
- Depends on: L06-stripe-card-checkouts; depended by: L06-checkout-abandoned

### L06-contact-mailbox: contact@unite-group.in mailbox (P1, partial, customer path)

- Lives at: Named on the privacy page; mail handled by Google (MX smtp.google.com)
- Purpose: The fallback address for enquiries, opt-outs and privacy requests.
- State: 24/10/2026: published on the privacy page; MX points to Google; whether the mailbox exists and is watched was not checked.
- Evidence:
  - Grounded 2026-10-24: CONTACT_EMAIL = 'contact@unite-group.in' — repo@2bfd888ef:apps/web/src/app/privacy-policy/page.tsx line 11 (commit 2026-10-23)
  - Grounded 2026-10-24: MX for unite-group.in is smtp.google.com — dig +short MX (2026-10-24)
  - lead: the card kit README lists contact@unite-group.in among known addresses — Mini worktree showpiece-business-card-4a0e4b: business-card/README.md line 125
- Check: NONE (only a test message and a reply would prove it). (watched failing: no, so not yet a control)
- Failure modes: Mailbox missing, so mail bounces; Mailbox nobody watches; Address not shown on the funnel pages
- Customer sees on failure: A bounce, or no answer.
- Fix or owner: Phill: confirm the mailbox exists and who reads it (account).
- Depends on: L06-sending-domain-auth; depended by: L06-lead-capture-failure-paths, L06-field-marketing-consent-and-unsubscribe, L06-follow-up-email-to-lead

### L06-conversion-measurement: Funnel measurement (visits, clicks, enquiries, payments) (P1, partial, not on customer path)

- Lives at: <Analytics /> in apps/web/src/app/layout.tsx; Payment Link metrics in the CARSI Stripe dashboard
- Purpose: Count each step so drop-off can be seen and fixed.
- State: 24/10/2026: no track() events in the cards or grow pages; the Vercel Analytics script path answers 307 to the login page, so visits are likely not recorded (inference); no thank-you URL.
- Evidence:
  - Grounded 2026-10-24: git grep for track( and @vercel/analytics in app/cards, app/grow and layout.tsx found only layout.tsx line 7 — git grep on the Mini at 2bfd888ef (commit 2026-10-23)
  - Grounded 2026-10-24: /_vercel/insights/script.js answered 307 to /auth/login?redirectTo=%2F_vercel%2Finsights%2Fscript.js; /_vercel/speed-insights/script.js answered 200 — curl -D - (fetched 2026-10-24)
  - Grounded 2026-10-24: Stripe shows views, sales and revenue per Payment Link — https://docs.stripe.com/payment-links/post-payment (date not shown)
- Check: curl -s -o /dev/null -w '%{http_code}' https://unite-group.in/_vercel/insights/script.js must be 200; 307 on 24/10/2026. (watched failing: yes)
- Failure modes: No visit counts; No click or submit events; Paid conversions visible only in Stripe
- Customer sees on failure: Nothing.
- Fix or owner: Phill: turn on Web Analytics in the Vercel project (console); agent fix: add events for order clicks and form submits, then re-check the script answers 200.
- Depends on: L06-thank-you-messages, L06-after-payment-confirmation; depended by: layer 11 growth loop

### L06-field-marketing-consent-and-unsubscribe: Marketing consent box and unsubscribe (P1, partial, customer path)

- Lives at: Both forms (unticked checkbox); crm_leads.marketing_consent; privacy policy section 10
- Purpose: Record opt-in before any marketing email (Spam Act) and honour opt-out.
- State: 24/10/2026: box reads 'Yes, Unite Group may email me marketing updates. You can unsubscribe at any time.'; consent gates drip enrolment; no unsubscribe route exists and the drip code lists that gate as still to come; privacy section 10 covers /grow, not /cards.
- Evidence:
  - Grounded 2026-10-24: marketing_consent is true only when the box is ticked; drip enrolment needs it (UNI-2918) — repo@2bfd888ef:apps/web/src/app/api/leads/route.ts lines 199 and 241-250 (commit 2026-10-23)
  - Grounded 2026-10-24: none of the 2007 files under apps/web/src has unsub, suppress or opt-out in its path — git ls-files on the Mini at 2bfd888ef (commit 2026-10-23)
  - Grounded 2026-10-24: drip live sends stay off 'until the UNI-2291 consent, unsubscribe and suppression gates are on main and the founder sets it' — repo@2bfd888ef:apps/web/src/lib/campaigns/drip-processor.ts lines 50-56 (commit 2026-10-23)
  - Grounded 2026-10-24: the live privacy page mentions /cards 0 times and Stripe 0 times — curl https://unite-group.in/privacy-policy and grep (fetched 2026-10-24)
  - Grounded 2026-10-24: privacy section 10 is titled 'Website Enquiries and Free Audits' and covers /grow enquiries — repo@2bfd888ef:apps/web/src/app/privacy-policy/page.tsx lines 220-247 (commit 2026-10-23)
- Check: route.test.ts 'captures the lead but never enrols it in a drip without marketing consent (UNI-2918)' (not run in this pass). (watched failing: no, so not yet a control)
- Failure modes: Opt-out handled by hand only; Card enquiries and card payment data not covered by the privacy notice
- Customer sees on failure: Must email contact@unite-group.in to stop emails.
- Fix or owner: agent fix: unsubscribe link and suppression list before any marketing send, plus privacy text for cards (branch); Phill: merge.
- Depends on: L06-drip-follow-up, L06-contact-mailbox; depended by: L06-grow-audit-form, L06-cards-enquiry-form

### L06-field-phone-and-call-promise: Phone field and the 'we'll call you' promise (P1, partial, customer path)

- Lives at: Both forms (phone, type tel, optional); /cards/order line above the form
- Purpose: Let the team call the buyer back as promised.
- State: 24/10/2026: phone is optional with no format check; the card thank-you then says 'We will email you', not call.
- Evidence:
  - Grounded 2026-10-24: the phone input has no required attribute and the server stores it up to 256 characters with no format check — repo@2bfd888ef:apps/web/src/app/cards/order/enquiry-form.tsx lines 105-108; api/leads/route.ts line 193 (commit 2026-10-23)
  - Grounded 2026-10-24: 'Prefer to talk first? Send your details and we'll call you.' against 'We will email you to talk through your card.' — order-view.tsx line 83; enquiry-form.tsx line 58 (commit 2026-10-23)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: Call promised with no number given; No one assigned to make calls; Mixed call and email promise
- Customer sees on failure: Waits for a call that never comes.
- Fix or owner: Phill: decide call or email and who does it (business decision); agent fix: align the copy and require phone if calls stay.
- Depends on: L06-follow-up-email-to-lead; depended by: L06-cards-enquiry-form, L06-booking-and-call-back
- Note: critic: Set status partial until a check exists (a unit test asserting one consistent promise line on order-view.tsx and enquiry-form.tsx).

### L06-grow-ctas: /grow buttons (P1, known, customer path)

- Lives at: https://unite-group.in/grow ; repo apps/web/src/app/grow/page.tsx
- Purpose: Move a local business owner to the free audit form or the package list.
- State: Live 24/10/2026: 5 links to #audit (header 'Free audit', hero 'Get a free AI-visibility audit', three 'Free audit first') and 1 to #packages; no pay buttons.
- Evidence:
  - Grounded 2026-10-24: live /grow has 5 href='#audit', 1 href='#packages', 0 buy.stripe.com links and no 'Start' button — curl https://unite-group.in/grow (fetched 2026-10-24)
  - Grounded 2026-10-24: 'Free audit first' on every package and 'Start <package>' only when a pay link exists — repo@2bfd888ef:apps/web/src/app/grow/page.tsx lines 107-116 (commit 2026-10-23)
- Check: curl /grow and count href='#audit' (5) and '#packages' (1), run 24/10/2026; apps/web/src/app/grow/__tests__/grow.test.tsx (not run in this pass). (watched failing: no, so not yet a control)
- Failure modes: Every path ends at an audit that is never produced; No link to the card offer
- Customer sees on failure: Buttons work; the promised audit never arrives.
- Fix or owner: agent fix: copy changes on a branch once the audit path exists; Phill: merge.
- Depends on: L06-grow-audit-form, L06-free-audit-delivery; depended by: L06-root-front-door

### L06-grow-pay-buttons: New-website paid path (/grow 'Start <package>') (P1, known, customer path)

- Lives at: /grow package cards; Vercel prod env STRIPE_PAYMENT_LINK_LOCAL_GROWTH, STRIPE_PAYMENT_LINK_WEBSITE_FOUND, STRIPE_PAYMENT_LINK_LEAD_MACHINE (values not read)
- Purpose: Let a buyer start Website + Found (the new-website offer) or another package by paying.
- State: Off on 24/10/2026: 0 Stripe links on live /grow, so all three variables are unset or invalid; the names appear nowhere outside app code and tests; F7 (Stripe connection) is open.
- Evidence:
  - Grounded 2026-10-24: live /grow has 0 buy.stripe.com links — curl https://unite-group.in/grow (fetched 2026-10-24)
  - Grounded 2026-10-24: STRIPE_PAYMENT_LINK_ names appear only in 4 files under apps/web/src and in no env example or doc — git grep on the Mini at 2bfd888ef (commit 2026-10-23)
  - Grounded 2026-10-24: F7 'Stripe connection ... Blocks paying customers directly' is open — repo@2bfd888ef:FOUNDER-QUEUE.md line 53 (row dated 2026-08-16)
- Check: curl /grow and count buy.stripe.com links (0 on 24/10/2026); grow.test.tsx 'shows no pay button until a Stripe Payment Link is configured' (not run). (watched failing: no, so not yet a control)
- Failure modes: A buyer ready to pay can only ask for an audit; Turning links on before delivery exists breaks 'advertise only what has shipped'
- Customer sees on failure: No way to pay; only 'Free audit first'.
- Fix or owner: Phill: decide when packages are sellable and create the Payment Links (money and account); agent fix: document the env names and build the after-payment steps first.
- Depends on: L06-order-terms-at-purchase, layer 08 client onboarding, layer 01 prices; depended by: L06-grow-ctas

### L06-lead-capture-failure-paths: Enquiry failure paths (empty form, lost connection, server errors) (P1, partial, customer path)

- Lives at: onSubmit in both forms; /api/leads; proxy rate limit
- Purpose: Tell the visitor what went wrong and give another way to reach us.
- State: Code at 24/10/2026: lost connection shows 'Could not reach us. Check your connection and try again.'; server errors show the route's error text; the rate limit shows 'Too many requests'. No phone or email link on any funnel page.
- Evidence:
  - Grounded 2026-10-24: catch shows 'Could not reach us...'; a non-OK reply shows data.error or 'Something went wrong. Please try again.' — repo@2bfd888ef:apps/web/src/app/cards/order/enquiry-form.tsx lines 43-51 (commit 2026-10-23)
  - Grounded 2026-10-24: the proxy answers 429 with error 'Too many requests' past the limit — repo@2bfd888ef:apps/web/src/proxy.ts lines 118-133 (commit 2026-10-23)
  - Grounded 2026-10-24: 0 mailto: and 0 tel: links on live /cards, /cards/order and /grow; control: the privacy page has 3 mailto: links — curl and grep (fetched 2026-10-24)
- Check: route.test.ts error cases (not run); the empty-form, offline and error paths have never been walked in a browser. (watched failing: no, so not yet a control)
- Failure modes: Lead lost with no fallback contact; Raw technical text shown; Retry creates duplicate leads
- Customer sees on failure: Red error text and no other way to reach us on the page.
- Fix or owner: agent fix: show a fallback email on error and walk the three failure paths in a browser (branch); Phill: merge.
- Depends on: L06-api-leads-route, L06-contact-mailbox; depended by: L06-grow-audit-form, L06-cards-enquiry-form

### L06-lead-states-and-conversion: Lead states and conversion (P1, partial, not on customer path)

- Lives at: crm_leads.status check constraint; apps/web/src/lib/crm/executors/lead-conversion.ts
- Purpose: Track each lead from new to converted, disqualified or spam.
- State: 24/10/2026: states new (default), qualified, nurture, converted, disqualified, spam; default owner 'Margot'. Only the conversion executor changes status, and it is flagged for founder confirmation before arming.
- Evidence:
  - Grounded 2026-10-24: status check lists new, qualified, nurture, converted, disqualified, spam; assigned_owner defaults to 'Margot' — repo@2bfd888ef:apps/web/supabase/migrations/20260612020000_crm_leads.sql lines 35-50 (commit 2026-10-23)
  - Grounded 2026-10-24: conversion writes crm_contacts and sets converted; header says 'FLAGGED for founder confirmation before arming' — repo@2bfd888ef:apps/web/src/lib/crm/executors/lead-conversion.ts lines 1-13 and 81-137 (commit 2026-10-23)
  - Grounded 2026-10-24: outside tests and types, 'disqualified' appears nowhere and 'nurture' only in a read set (overnight-summary.ts line 211) and a recommendation-only scorer (qualify-lead.ts) that never touches crm_leads — git grep on the Mini (commit 2026-10-23)
- Check: NONE for the full state set; conversion unit tests not read. (watched failing: no, so not yet a control)
- Failure modes: Leads stay 'new' forever; Spam cannot be marked; Paid card buyers never become leads or clients
- Customer sees on failure: Nothing directly; follow-up depends on someone tracking state.
- Fix or owner: agent fix: founder action to change a lead's state from the CRM (branch); Phill: confirm conversion arming and merge.
- Depends on: L06-crm-leads-table; depended by: L06-founder-leads-inbox, layer 08 intake

### L06-living-card-referral-loop: 'Get your own card' button on a living card (P1, partial, customer path)

- Lives at: Card kit: Mini worktree Synthex/.claude/worktrees/showpiece-business-card-4a0e4b, business-card/brand-kits/phill-mcgurk.json shopUrl; intended host card.unite-group.ink
- Purpose: Make every card sell the next one by linking to the order page with ?ref=.
- State: 24/10/2026: shopUrl is 'get-your-card.html' with a note to switch to https://unite-group.in/cards/order once it returns 200, which it now does; card.unite-group.ink answers 404.
- Evidence:
  - Grounded 2026-10-24: shopUrl 'get-your-card.html' and note 'Change to https://unite-group.in/cards/order only once curl -sI on it returns 200 (22/10/2026: 307 to the login page)' — business-card/brand-kits/phill-mcgurk.json lines 114-115 (commit 95d840096, 2026-10-24)
  - Grounded 2026-10-24: https://card.unite-group.ink/ and /get-your-card.html answered 404 — curl (fetched 2026-10-24)
  - Grounded 2026-10-24: https://unite-group.in/cards/order answered 200 — curl (fetched 2026-10-24)
- Check: curl -s -o /dev/null -w '%{http_code}' https://card.unite-group.ink/ must be 200 and the card button must point to /cards/order?ref=; 404 on 24/10/2026. (watched failing: yes)
- Failure modes: Card not hosted, so nobody can tap through; Button points to a kit page whose payment is switched off
- Customer sees on failure: A 404, or a 'Coming soon' setup page.
- Fix or owner: agent fix: switch shopUrl to the order page with ?ref= (branch); Phill: approve hosting the card at card.unite-group.ink and merge.
- Depends on: L06-cards-order-tier-block, L06-attribution-params; depended by: layer 11 growth loop

### L06-opener-pick-not-carried-to-payment: Chosen opener and referrer hand-off to payment (P1, known, customer path)

- Lives at: /cards/order?edition=<name>&ref=<card> ; order-view.tsx tier links ; Stripe Payment Link URL parameters
- Purpose: Make sure a paying buyer's chosen film and referring card reach the order.
- State: Not carried on 24/10/2026: with ?edition=forge the picker preselects Forge, but both Stripe links have no client_reference_id; the pick only reaches the enquiry form.
- Evidence:
  - Grounded 2026-10-24: /cards/order?edition=forge renders the forge radio checked and 2 buy.stripe.com hrefs with 0 client_reference_id and 0 prefilled_email — curl https://unite-group.in/cards/order?edition=forge (fetched 2026-10-24)
  - Grounded 2026-10-24: Payment Links accept client_reference_id (letters, digits, dashes, underscores, up to 200 characters) and send it in checkout.session.completed — https://docs.stripe.com/payment-links/url-parameters (date not shown)
  - Grounded 2026-10-24: the Ready-made line says 'Pick one of the ten card films below' but the picker below sits inside the enquiry form — repo@2bfd888ef:apps/web/src/app/cards/order/order-view.tsx lines 15 and 82-85 (commit 2026-10-23)
- Check: curl /cards/order?edition=forge and count client_reference_id in the Stripe hrefs; 0 on 24/10/2026. (watched failing: yes)
- Failure modes: Paid buyer's film choice unknown; Referring card lost on paid orders; Buyer believes the pick below applies to the payment
- Customer sees on failure: Nothing at checkout; later someone must ask which film they wanted, or the wrong film is made.
- Fix or owner: agent fix: append client_reference_id=<edition>__<ref> to each tier link and put the picker above the tiers (branch); Phill: merge.
- Depends on: L06-cards-order-tier-block, L06-field-opener-picker; depended by: L06-card-order-record-and-webhook, L06-post-payment-intake

### L06-order-terms-at-purchase: Order terms at the point of purchase (P1, unknown, customer path)

- Lives at: Footer 'Terms' link on /cards/order and /grow to https://unite-group.in/terms-of-service
- Purpose: State refund, revision, delivery time, hosting length and film licence before the buyer pays.
- State: Absent on 24/10/2026: the live Terms page has no refund, payment, cancel or deliver wording and twice calls itself a single-operator platform. The footer reads 'ABN pending'.
- Evidence:
  - Grounded 2026-10-24: live terms page keyword counts: refund 0, payment 0, cancel 0, deliver 0, single-operator 2 — curl https://unite-group.in/terms-of-service and grep -o -i (fetched 2026-10-24)
  - Grounded 2026-10-24: /cards/order HTML holds 'ABN pending' twice — curl https://unite-group.in/cards/order (fetched 2026-10-24)
  - lead: a no-refunds policy cannot override the consumer guarantees — Wiki/living-business-cards-offer-2026-10-23.md citing business.gov.au (no date shown)
- Check: curl the terms page and expect at least one refund and one delivery line; 0 of each on 24/10/2026. (watched failing: yes)
- Failure modes: Disputes and chargebacks with no written terms; Consumer-law exposure on refunds; Buyer hesitates and leaves
- Customer sees on failure: Terms for a private internal app instead of order terms.
- Fix or owner: Phill: set refund, revision, turnaround, hosting and licence rules (business decision); agent fix: write the order-terms page and link it from both buttons.
- Depends on: layer 01 business truth (ABN, GST); depended by: L06-cards-order-tier-block, L06-grow-pay-buttons

### L06-sending-domain-auth: Email sending records for unite-group.in (P1, known, customer path)

- Lives at: Public DNS for unite-group.in (MX, SPF, DMARC)
- Purpose: Let replies and follow-ups from @unite-group.in reach the inbox.
- State: 24/10/2026: MX is smtp.google.com; no SPF record (1 apex TXT record, none with spf); DMARC 'v=DMARC1; p=none;'.
- Evidence:
  - Grounded 2026-10-24: dig +short MX unite-group.in returned '1 smtp.google.com.'; TXT at _dmarc returned 'v=DMARC1; p=none;' — dig (2026-10-24)
  - Grounded 2026-10-24: 1 apex TXT record, 0 containing spf; control: google.com returned 1 v=spf1 record — dig +short TXT (2026-10-24)
- Check: dig +short TXT unite-group.in, count of v=spf1 must be 1; 0 on 24/10/2026 (control google.com returned 1). (watched failing: yes)
- Failure modes: Replies and drips land in spam; Domain easier to spoof
- Customer sees on failure: Our email lands in spam or is never seen.
- Fix or owner: Phill: add an SPF record for Google Workspace (and SendGrid if used) at the DNS host (account).
- Depends on: DNS host account (Phill); depended by: L06-follow-up-email-to-lead, L06-drip-follow-up, L06-contact-mailbox

### L06-thank-you-messages: In-page thank-you after an enquiry (P1, partial, customer path)

- Lives at: role=status block that replaces the form in grow/lead-form.tsx and cards/order/enquiry-form.tsx
- Purpose: Confirm receipt and set the next step.
- State: Code at 24/10/2026: /grow promises an emailed audit and next steps; cards promises an email to talk it through and says nothing was charged. No URL, reference number or time frame. Not seen rendered (no form submitted).
- Evidence:
  - Grounded 2026-10-24: 'Thanks, we have your details.' and 'We will email you your free AI-visibility audit and the next steps.' — repo@2bfd888ef:apps/web/src/app/grow/lead-form.tsx lines 54-60 (commit 2026-10-23)
  - Grounded 2026-10-24: 'Thanks, we have your request.' and 'We will email you to talk through your card. Nothing has been charged.' — repo@2bfd888ef:apps/web/src/app/cards/order/enquiry-form.tsx lines 54-60 (commit 2026-10-23)
- Check: NONE run (a browser walk with an approved test enquiry would show it). (watched failing: no, so not yet a control)
- Failure modes: Promises an email nobody is set up to send; No time frame; No thank-you URL to count conversions
- Customer sees on failure: A thank-you, then nothing.
- Fix or owner: Phill: set the response time; agent fix: state it and a fallback email in the message (branch).
- Depends on: L06-follow-up-email-to-lead, L06-free-audit-delivery; depended by: L06-conversion-measurement

### L06-website-update-offer: Website update purchase path (P1, unknown, customer path)

- Lives at: Not found on unite-group.in
- Purpose: Sell a change to an existing site (new page, new offer, fix, redesign), the charter's second purchase.
- State: Not found on 24/10/2026: the only public offer pages are /grow, /cards and /cards/order, and the /grow packages describe a new 5-page site, not an update.
- Evidence:
  - Grounded 2026-10-24: the charter names three purchases: a new website, an update to an existing website and our own storefront — Wiki/website-operating-system-charter-2026-10-24.md section 0 (updated 2026-10-24)
  - Grounded 2026-10-24: public pages are /grow, /cards and /cards/order plus legal and sign-in paths — repo@2bfd888ef:apps/web/src/proxy.ts lines 53-80 (commit 2026-10-23)
  - Grounded 2026-10-24: Website + Found lists '5-page website with chat and lead capture, hosting and care' — repo@2bfd888ef:apps/web/src/app/grow/packages.ts lines 30-43 (commit 2026-10-23)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: Update buyers have no path; They squeeze into the new-site package or the audit form
- Customer sees on failure: No offer that fits; they leave or send a general audit request.
- Fix or owner: Phill: define the update offer and its price (business decision); agent: then build its page and path.
- Depends on: layer 01 business truth; depended by: none recorded

### L06-ai-chat-lead-path: AI chat as a lead path (P2, partial, not on customer path)

- Lives at: Widget apps/web/public/widget/nexus-agent.js and POST /api/agent; site_keys table
- Purpose: Answer questions and capture enquiries on the public pages (sold in Local Growth).
- State: 24/10/2026: no funnel page loads the widget; prod site_keys holds 1 row (0 on 05/10/2026); F9 is still marked open.
- Evidence:
  - Grounded 2026-10-24: 0 'nexus-agent' and 0 '/widget/' references in live /cards, /cards/order and /grow — curl and grep (fetched 2026-10-24)
  - Grounded 2026-10-24: prod site_keys count 1 — Supabase read-only SQL on lksfwktwtmyznckodsau (2026-10-24)
  - Grounded 2026-10-24: F9 (mint the first production site key) is open and says site_keys held 0 rows on 05/10/2026 — repo@2bfd888ef:FOUNDER-QUEUE.md line 55 (row 2026-10-05)
- Check: curl a funnel page and count nexus-agent; 0 on 24/10/2026. (watched failing: no, so not yet a control)
- Failure modes: Selling 24/7 chat we do not run on our own site; Key's allowed origins for unite-group.in not checked
- Customer sees on failure: No chat on the page.
- Fix or owner: Phill: confirm the minted key and close F9; agent fix: load the widget on the funnel pages once origins are confirmed (branch).
- Depends on: layer 07 site agent and site_keys; depended by: L06-grow-ctas

### L06-aiw-intake-path: AI-Website lead intake design (aiw_lead_intake) (P2, partial, not on customer path)

- Lives at: repo apps/web/supabase/migrations/20260710120000_aiw_engine.sql; apps/web/src/lib/aiw/ (capture-schema.ts, public-paths.ts, drip-idempotency.ts, corpus.ts)
- Purpose: A safer capture path: visitors write to an append-only intake table through an RPC, and a trusted job promotes the rows into crm_leads.
- State: Not wired on 24/10/2026: the migration says 'NOT YET APPLIED', no code calls aiw_submit_lead, no /aiw route exists and /aiw answers 307 to login. Live forms use /api/leads, which writes crm_leads directly with the service role.
- Evidence:
  - Grounded 2026-10-24: header says 'STATUS: NOT YET APPLIED' and that public visitors never write crm_leads directly; intake goes through aiw_submit_lead and a promotion job — repo@2bfd888ef:apps/web/supabase/migrations/20260710120000_aiw_engine.sql lines 1-13 (commit 2026-10-23)
  - Grounded 2026-10-24: no file under apps/web/src calls aiw_submit_lead and no apps/web/src/app path contains aiw — git grep and git ls-files on the Mini (commit 2026-10-23)
  - Grounded 2026-10-24: https://unite-group.in/aiw answered 307 to /auth/login?redirectTo=%2Faiw — curl (fetched 2026-10-24)
- Check: git grep aiw_submit_lead in apps/web/src and git ls-files apps/web/src/app filtered for aiw, both empty on 24/10/2026; production state of aiw_lead_intake not checked. (watched failing: no, so not yet a control)
- Failure modes: Two capture designs drift apart; The direct service-role insert stays the only path; Migration applied to production without the promotion job
- Customer sees on failure: Nothing directly; the risk is to how lead data is protected and promoted.
- Fix or owner: agent: compare both capture designs and propose one in layer 07 (branch); Phill: any migration applied to production.
- Depends on: L06-crm-leads-table, layer 07 Supabase; depended by: layer 08 client website delivery (inference)

### L06-attribution-params: Where-from tags (?src= on /grow, ?ref= on /cards/order) (P2, known, not on customer path)

- Lives at: grow/lead-form.tsx (src); cards/editions.ts cleanRef and enquiry-form.tsx (ref); crm_leads.referral_source
- Purpose: Record which card, event or channel sent each enquiry.
- State: 24/10/2026: /grow stores grow:<src> (64 characters); /cards/order stores cards:<ref> (letters, digits and dashes, 60 characters); neither reaches the Stripe links.
- Evidence:
  - Grounded 2026-10-24: referral_source is grow:<src cut to 64 characters> — repo@2bfd888ef:apps/web/src/app/grow/lead-form.tsx line 24 (commit 2026-10-23)
  - Grounded 2026-10-24: cleanRef keeps only letters, digits and dashes (case-insensitive), up to 60 characters; the body uses cards:<ref> — editions.ts lines 75-80; enquiry-form.tsx line 25 (commit 2026-10-23)
- Check: cards.test.tsx 'reduces ?ref= to the card’s own safe alphabet' (not run in this pass). (watched failing: no, so not yet a control)
- Failure modes: Paid orders carry no source; UTM tags are not captured
- Customer sees on failure: Nothing.
- Fix or owner: agent fix: pass ref and edition as client_reference_id on the pay links (branch); Phill: merge.
- Depends on: L06-living-card-referral-loop; depended by: L06-conversion-measurement

### L06-checkout-abandoned: Abandoned checkout (P2, unknown, customer path)

- Lives at: Stripe-hosted checkout; nothing in Unite-Group systems
- Purpose: Notice a buyer who opened checkout and left, and follow up.
- State: Unknown on 24/10/2026: nothing on unite-group.in records a checkout start; no recovery step in the repo; Stripe-side recovery settings not seen.
- Evidence:
  - Grounded 2026-10-24: the tier buttons are plain links with no tracking or session record — repo@2bfd888ef:apps/web/src/app/cards/order/order-view.tsx lines 60-66 (commit 2026-10-23)
  - Grounded 2026-10-24: the Dashboard shows views, sales and revenue per Payment Link, and Stripe 'can delay data for up to 18 hours' — https://docs.stripe.com/payment-links/post-payment (date not shown)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: Lost sale with no follow-up; No measure of checkout drop-off
- Customer sees on failure: Nothing; they leave and hear nothing.
- Fix or owner: Phill: read views against sales for both links in the CARSI Stripe dashboard (console); agent: propose a recovery step once an order record exists.
- Depends on: L06-stripe-card-checkouts, L06-conversion-measurement; depended by: none recorded

### L06-drip-follow-up: Automated follow-up email sequence (drip) (P2, known, customer path)

- Lives at: apps/web/src/lib/campaigns/drip-processor.ts; cron /api/cron/drip-process every 30 minutes; tables drip_campaigns, drip_steps, drip_enrollments; SendGrid
- Purpose: Send consented follow-up emails to new leads.
- State: Dormant on 24/10/2026: live sends need DRIP_LIVE_SEND_ENABLED to be exactly 'true'; the forms never pass a campaign id; prod holds 0 campaigns and 0 enrolments; F10 is open.
- Evidence:
  - Grounded 2026-10-24: isDripLiveSendEnabled() returns process.env.DRIP_LIVE_SEND_ENABLED === 'true' — repo@2bfd888ef:apps/web/src/lib/campaigns/drip-processor.ts lines 50-59 (commit 2026-10-23)
  - Grounded 2026-10-24: the sender falls back to noreply@<businessKey>.com.au when SENDGRID_FROM_EMAIL and DEFAULT_FROM are unset (inference: key unite-cards gives noreply@unite-cards.com.au) — drip-processor.ts lines 70-78 (commit 2026-10-23)
  - Grounded 2026-10-24: F10 'approve one test drip campaign' is open, drip_campaigns 0 on 05/10/2026 — repo@2bfd888ef:FOUNDER-QUEUE.md line 56 (row 2026-10-05)
- Check: route.test.ts drip cases (not run); prod counts read 24/10/2026: 0 campaigns, 0 enrolments. (watched failing: no, so not yet a control)
- Failure modes: Never fires from the website forms; Fallback sender on a made-up domain; No unsubscribe route
- Customer sees on failure: No follow-up, or one from an odd noreply address.
- Fix or owner: Phill: F10 test recipient and approval, and the sender address (secrets and spend); agent fix: pass a campaign id from the forms once approved.
- Depends on: L06-field-marketing-consent-and-unsubscribe, L06-sending-domain-auth, layer 07 SendGrid; depended by: L06-follow-up-email-to-lead

### L06-field-name-and-email: Required fields: name and email (P2, known, customer path)

- Lives at: Both forms (first_name, email); server checks in apps/web/src/app/api/leads/route.ts
- Purpose: Make sure every lead can be answered.
- State: 24/10/2026: the browser requires both; the server trims, needs a first name and an email with an @ and a dot after it, and cuts each to 256 characters.
- Evidence:
  - Grounded 2026-10-24: inputs first_name and email carry required on live /grow and /cards/order — curl and grep (fetched 2026-10-24)
  - Grounded 2026-10-24: the server returns 400 'first_name is required' or 'A valid email is required' — repo@2bfd888ef:apps/web/src/app/api/leads/route.ts lines 166-174 (commit 2026-10-23)
- Check: route.test.ts cases 'returns 400 when first_name is missing' and 'returns 400 when email is invalid' (not run in this pass). (watched failing: no, so not yet a control)
- Failure modes: A name of only spaces passes the browser and shows the raw text 'first_name is required'; A mistyped email makes the lead unanswerable
- Customer sees on failure: The browser's fill-in prompt, or red text 'first_name is required'.
- Fix or owner: agent fix: plain-English server messages (branch); Phill: merge.
- Depends on: L06-api-leads-route; depended by: L06-grow-audit-form, L06-cards-enquiry-form

### L06-field-opener-picker: Opener picker (edition radio, 11 options) (P2, known, customer path)

- Lives at: /cards/order enquiry form; repo enquiry-form.tsx and editions.ts resolveEdition
- Purpose: Record which film the buyer wants.
- State: 24/10/2026: 11 radios; ?edition=forge preselects Forge and shows 'Preselected: the edition you just saw. You can change it.'; unknown values are ignored; blank allowed.
- Evidence:
  - Grounded 2026-10-24: /cards/order?edition=forge renders the forge radio checked and the 'Preselected' line — curl https://unite-group.in/cards/order?edition=forge (fetched 2026-10-24)
  - Grounded 2026-10-24: resolveEdition returns null for any name not in the catalogue — repo@2bfd888ef:apps/web/src/app/cards/editions.ts lines 67-73 (commit 2026-10-23)
- Check: curl ?edition=forge and find the checked forge radio (run 24/10/2026); cards.test.tsx 'opens with the chosen edition already selected' (not run). (watched failing: no, so not yet a control)
- Failure modes: The choice applies to the enquiry only, not to a payment; Posters look alike at thumbnail size (lead: wiki section (e), 23/10/2026)
- Customer sees on failure: The pick looks saved, but a paid order loses it.
- Fix or owner: agent fix: see L06-opener-pick-not-carried-to-payment.
- Depends on: L06-cards-showroom-ctas; depended by: L06-cards-enquiry-form, L06-opener-pick-not-carried-to-payment

### L06-field-optional-details: Optional fields: business name, website, notes, package (P2, known, customer path)

- Lives at: Both forms: company, website, message; /grow only: package select ('Not sure yet' or one of three packages)
- Purpose: Give the team enough to prepare the audit or the card.
- State: 24/10/2026: website and notes are merged into one message ('Website: <url>' then the notes, up to 4000 characters); package goes to interests; no URL check.
- Evidence:
  - Grounded 2026-10-24: message joins 'Website: ' plus the website and the notes; interests takes the package — repo@2bfd888ef:apps/web/src/app/grow/lead-form.tsx lines 15-24 (commit 2026-10-23)
  - Grounded 2026-10-24: message is capped at 4000 characters and short fields at 256 — repo@2bfd888ef:apps/web/src/app/api/leads/route.ts lines 44-52 (commit 2026-10-23)
- Check: grow.test.tsx 'sends the /api/leads contract ... website in the message' (not run in this pass). (watched failing: no, so not yet a control)
- Failure modes: No website given, so the audit cannot run; A malformed URL is accepted
- Customer sees on failure: Nothing at submit; later a question or a thinner audit.
- Fix or owner: agent fix: require a website on the audit form (branch); Phill: merge.
- Depends on: L06-api-leads-route; depended by: L06-free-audit-delivery

### L06-international-buyer-currency: Buyer outside Australia and New Zealand (P2, partial, customer path)

- Lives at: /cards/order prices; the two Stripe Payment Links (AUD only)
- Purpose: Charge the decided currency to overseas buyers.
- State: 24/10/2026: the live page and both checkouts are AUD only. A kit design note records a 23/10/2026 decision for US$249 and US$449 outside AU and NZ; not built on unite-group.in.
- Evidence:
  - Grounded 2026-10-24: tiers are hard-coded priceAud 249 and 449 — repo@2bfd888ef:apps/web/src/app/cards/order/order-view.tsx lines 14 and 21 (commit 2026-10-23)
  - lead: 'A$249 / A$449 inc GST in Australia and New Zealand, US$249 / US$449 elsewhere (decided by Phill 23/10/2026)' — Mini worktree showpiece-business-card-4a0e4b: business-card/purchase-flow.md lines 18-19 (commit 32825d48a)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: Overseas buyer pays AUD against the recorded decision; Currency confusion at checkout
- Customer sees on failure: An A$ price and an A$ charge.
- Fix or owner: Phill: confirm the USD decision still stands (pricing); agent fix: add USD links and display once confirmed.
- Depends on: layer 01 prices; depended by: L06-stripe-card-checkouts

### L06-offer-ladder-cross-links: Links between the card offer and the website packages (P2, known, customer path)

- Lives at: /cards, /cards/order and /grow pages
- Purpose: Let a card buyer find the website packages and the reverse, the ladder the offer plan describes.
- State: None on 24/10/2026: /cards and /cards/order link only to each other, Privacy and Terms; /grow links only to its own anchors, Privacy and Terms.
- Evidence:
  - Grounded 2026-10-24: internal hrefs on live /cards, /cards/order and /grow hold no /grow or /cards cross-link — curl of the three pages and grep of href='/...' (fetched 2026-10-24)
  - Grounded 2026-10-24: a draft ladder marked 'Nothing here is a founder decision' runs Ready-made card, Made-for-you card, free audit, Local Growth, Website + Found, Lead Machine — Wiki/living-business-cards-offer-2026-10-23.md section (c) (updated 2026-10-24)
- Check: curl each page and count href='/grow' on the card pages and href='/cards' on /grow; both 0 on 24/10/2026. (watched failing: no, so not yet a control)
- Failure modes: A card buyer never sees the website offer; A website prospect never sees the cheaper card
- Customer sees on failure: Nothing looks broken; the next offer is simply never shown.
- Fix or owner: Phill: decide whether the ladder is the plan (offer decision); agent fix: add the links in the landing page build.
- Depends on: L06-root-front-door; depended by: layer 11 growth loop

### L06-overnight-digest-lead-count: Morning digest count of new leads (P2, partial, not on customer path)

- Lives at: Cron /api/cron/overnight-digest, '30 19 * * *' UTC (apps/web/vercel.json); apps/web/src/lib/command-centre/overnight-summary.ts
- Purpose: Show the founder each morning how many leads are new or waiting.
- State: Code at 24/10/2026: counts new and reviewable leads and writes a wiki daily note (best-effort). Whether the cron runs and anyone reads the note was not checked.
- Evidence:
  - Grounded 2026-10-24: cron path /api/cron/overnight-digest with schedule '30 19 * * *' — repo@2bfd888ef:apps/web/vercel.json lines 116-119 (commit 2026-10-23)
  - Grounded 2026-10-24: newCount and needsReviewCount come from crm_leads status — repo@2bfd888ef:apps/web/src/lib/command-centre/overnight-summary.ts lines 211-248 (commit 2026-10-23)
- Check: NONE seen (Vercel cron logs not read). (watched failing: no, so not yet a control)
- Failure modes: Counts only, no names or contact details; Up to a day late; Wiki write is best-effort and can fail quietly
- Customer sees on failure: A reply a day late, or none.
- Fix or owner: agent: read the cron's runtime log read-only to confirm it runs; Phill: Vercel console access if needed.
- Depends on: L06-crm-leads-table; depended by: L06-founder-leads-inbox

### L06-spam-and-abuse-protection: Form spam and abuse protection (P2, partial, not on customer path)

- Lives at: apps/web/src/lib/middleware/rate-limit.ts via proxy.ts; no captcha or honeypot
- Purpose: Keep junk out of the lead store without blocking real people.
- State: 24/10/2026: /api/leads sits in the standard tier, 30 requests a minute per IP, held in memory per isolate; no captcha, honeypot or duplicate check; the 'spam' state is never set.
- Evidence:
  - Grounded 2026-10-24: standard tier 30 a minute; the store is in memory 'per-isolate on Vercel Edge' — repo@2bfd888ef:apps/web/src/lib/middleware/rate-limit.ts lines 42-58 and 87-112 (commit 2026-10-23)
  - Grounded 2026-10-24: the route inserts every valid body with no duplicate lookup — repo@2bfd888ef:apps/web/src/app/api/leads/route.ts lines 186-206 (commit 2026-10-23)
- Check: apps/web/src/lib/middleware/__tests__/rate-limit.test.ts (not run in this pass). (watched failing: no, so not yet a control)
- Failure modes: Bot floods fill crm_leads; Duplicate leads on resubmit; Limit resets across isolates
- Customer sees on failure: Rarely 'Too many requests'; mainly a noisy lead list for the team.
- Fix or owner: agent fix: honeypot field and duplicate guard (branch); Phill: merge.
- Depends on: none recorded; depended by: L06-api-leads-route
- Note: critic: Either name the dependency (for example L01-card-checkout-merchant-carsi depends on L07-stripe-card-payment-links; L02-robots-txt-file on L05-proxy-public-paths; L06-spam-and-abuse-protection on L05-proxy-rate-limiter) or write the explicit value 'none' with a reason; until then status partial.

## Pieces that should exist but were not found

- Alert to a person when an enquiry arrives: Both thank-you messages promise an email or call; without an alert nobody knows a lead exists. (looked: api/leads/route.ts imports and body, repo SQL for crm_leads triggers, readers of agent_actions; Mini repo at 2bfd888ef. Not looked: Hermes agents, live database triggers.)
- Founder view of leads: Leads must be read and worked; crm_leads has states that nothing in the app sets. (looked: git grep crm_leads and git ls-files of apps/web/src/app/(founder) at 2bfd888ef.)
- First reply to an enquiry (owner, sender, template, time frame): The thank-you messages say 'We will email you'. (looked: Both forms, the leads route, drip processor; prod drip tables (0 rows).)
- Free AI-visibility audit generator or manual procedure: /grow promises the audit on every button and in the thank-you. (looked: git grep in non-test apps/web/src at 2bfd888ef. Not looked: Synthex app code, skills outside the repo.)
- After-payment message or redirect on both card Payment Links: A paying buyer must be told what happens next and what to send. (looked: App routes (none), Stripe docs; second-hand note that Phill set a message. CARSI Stripe dashboard not opened.)
- Buyer receipt and founder payment notice settings: Buyer needs a receipt; the founder must know a card was sold. (looked: Stripe docs and the webhook route. CARSI Stripe settings not opened.)
- Card order record (CARSI account events reaching /api/webhooks/stripe): A paid order needs a record to fulfil from; the route stores events only. (looked: Webhook route code, prod stripe_events count (23); per-type read refused by the permission classifier.)
- Post-payment intake for logo, colours, details, links and opener: /cards step 2 asks for them and the checkout does not collect them (second-hand). (looked: Live /cards and /cards/order, repo cards folder, Mini card-kit worktree; card.unite-group.ink 404.)
- Order terms: refund, revisions, turnaround, hosting length, licence: Required before taking money; the Terms link leads to private-app terms. (looked: Live terms page keyword counts; order and grow pages.)
- Website update offer and purchase path: The charter names updating an existing website as one of three purchases. (looked: proxy.ts public pages, grow/packages.ts, live /grow.)
- Booking path for a call: The funnel ends at paid or booked, and /cards/order promises a call. (looked: Live /cards, /cards/order and /grow HTML.)
- Declined-card and abandoned-checkout walk-throughs: The charter requires every failure path walked with evidence. (looked: No test-mode links exist to walk them safely; live mode only (second-hand).)
- Which database the live app writes leads to: The 0-row finding only holds if the live deployment uses lksfwktwtmyznckodsau as CLAUDE.md says. (looked: repo CLAUDE.md; Vercel env not read (no env dumps).)
- Whether contact@unite-group.in exists and is watched: It is the only fallback address and the opt-out route. (looked: Privacy page source and MX record only.)
- Vercel Web Analytics setting: The layout loads the Analytics component, but its script path answers 307. (looked: layout.tsx and live script paths; Vercel project settings not opened.)
- Drip sender variables SENDGRID_FROM_EMAIL and DEFAULT_FROM in production: Without them drips fall back to noreply@<businessKey>.com.au. (looked: drip-processor.ts and env example names; Vercel env not read.)

## Not looked at by this pass

- CARSI Pty Ltd and Unite-Group Stripe dashboards and APIs: payment link settings, receipts, owner notices, webhook endpoints, sessions, any sales (money accounts, Phill only)
- Rendered Stripe checkout pages: not opened in a browser so no Checkout Sessions are created in the live account; field list taken from the wiki as a lead
- stripe_events breakdown by type and date: the read was refused by the auto-mode permission classifier after the total count
- Vercel project settings, env values, deployments, cron runtime logs and the Web Analytics setting
- Gmail or Google Workspace for contact@unite-group.in
- Unit and end-to-end tests: not run (no pnpm, npm or node in apps/web on the Mini while its install runs)
- Any form submission or order: forbidden by the task, so no path was walked end to end
- The card page itself (card.html, save to contacts, QR) and the private proof flow (layer 08)
- Live database triggers and edge functions (only repo SQL was searched)
- Hermes agents, Telegram, other repos and other machines
- Production state of aiw_lead_intake and the other AIW tables (no production reads after the classifier refusal)
- The earlier session transcript: the secrets gate refused a grep of it, so line checks were redone from the sources

## Sources opened

- /Users/phillmcgurk/2nd Brain/2nd Brain/Wiki/website-operating-system-charter-2026-10-24.md
- /Users/phillmcgurk/2nd Brain/2nd Brain/Wiki/nexus-os.md
- /Users/phillmcgurk/2nd Brain/2nd Brain/Wiki/nexus-doctrine.md
- /Users/phillmcgurk/2nd Brain/2nd Brain/Wiki/customer-capability-inventory-2026-10-23.md
- /Users/phillmcgurk/2nd Brain/2nd Brain/Wiki/unite-group-nexus-ground-truth-2026-10-23.md
- /Users/phillmcgurk/2nd Brain/2nd Brain/Wiki/living-business-cards-offer-2026-10-23.md
- repo@2bfd888ef means unite-mac-mini:/Volumes/Mini Mini 2T Storage/code/Unite-Group (main = origin/main 2bfd888ef, commit 2026-10-23), read with git show HEAD:<path>, git grep and git ls-files
- repo@2bfd888ef: apps/web/src/app/cards/page.tsx, edition-tile.tsx, editions.ts; cards/order/page.tsx, order-view.tsx, enquiry-form.tsx
- repo@2bfd888ef: apps/web/src/app/grow/page.tsx, packages.ts, lead-form.tsx
- repo@2bfd888ef: apps/web/src/app/api/leads/route.ts, api/webhooks/stripe/route.ts, api/health/route.ts (head), api/cron/overnight-digest/route.ts (head)
- repo@2bfd888ef: apps/web/src/proxy.ts, lib/middleware/rate-limit.ts, lib/legal/company.ts, lib/integrations/stripe/client.ts
- repo@2bfd888ef: apps/web/src/lib/crm/executors/lead-conversion.ts, lib/command-centre/overnight-summary.ts (parts), lib/campaigns/drip-processor.ts (lines 1-100)
- repo@2bfd888ef: apps/web/src/app/privacy-policy/page.tsx (constants and section 10), app/layout.tsx (grep), apps/web/vercel.json lines 112-130
- repo@2bfd888ef: apps/web/supabase/migrations/20260612020000_crm_leads.sql lines 1-90, CLAUDE.md lines 38-50, FOUNDER-QUEUE.md rows F7, F9, F10, F11
- repo@2bfd888ef: test case names in cards.test.tsx, grow.test.tsx, api/leads route.test.ts, webhooks/stripe route.test.ts; head of apps/web/e2e/lead-scoring.spec.ts
- unite-mac-mini:/Volumes/Mini Mini 2T Storage/code/Synthex/.claude/worktrees/showpiece-business-card-4a0e4b (HEAD 95d840096): business-card/purchase-flow.md lines 1-80, brand-kits/phill-mcgurk.json lines 108-120, grep for order-page links
- Live, read-only GET on 24/10/2026: https://unite-group.in/, /cards, /cards/order, /cards/order?edition=forge, /grow, /privacy-policy, /terms-of-service, /api/health, /_vercel/insights/script.js, /_vercel/speed-insights/script.js
- Live, read-only GET on 24/10/2026: the two buy.stripe.com links from /cards/order (status and title only); https://card.unite-group.ink/ and /get-your-card.html
- Supabase read-only SQL on prod lksfwktwtmyznckodsau, 24/10/2026: table existence, row counts and table statistics only, no row contents
- DNS on 24/10/2026: dig MX and TXT unite-group.in, TXT _dmarc.unite-group.in; controls MX gmail.com and TXT google.com
- https://docs.stripe.com/payment-links/url-parameters (date not shown)
- https://docs.stripe.com/payment-links/post-payment (date not shown; re-fetched 24/10/2026 to confirm the 18-hour delay and owner email wording)
- repo@2bfd888ef, re-read 24/10/2026 for line checks: cards/order files, grow/lead-form.tsx, api/leads/route.ts, api/webhooks/stripe/route.ts lines 1-25, proxy.ts lines 50-135, grow/packages.ts lines 25-45, FOUNDER-QUEUE.md lines 52-57
- repo@2bfd888ef: supabase/migrations/20260710120000_aiw_engine.sql lines 1-40, lib/aiw/public-paths.ts lines 1-15, lib/crm/qualify-lead.ts lines 1-30, activity-data.ts lines 1-8, test names in the four funnel test files
- Live, read-only GET on 24/10/2026: https://unite-group.in/aiw (status only); dollar amounts on /cards and /cards/order

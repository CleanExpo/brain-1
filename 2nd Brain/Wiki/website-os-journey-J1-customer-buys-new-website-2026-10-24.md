---
type: wiki
updated: 2026-10-24
---

# Website OS customer journey J1: 1 A small service business buys a new website from Unite Group (2026-10-24)

Part of [[website-os-piece-register-2026-10-24]]. Every handover is its own step with its own check. A step marked unknown has no piece or no check behind it yet; the purchase it belongs to is shown as coming, not sold, until it is known.

Counts: 30 steps; unknown 13; piece ids named that do not exist in the register: 0.

## Steps

### Step 1: Buyer finds Unite Group and reaches the offer page (customer; known)

- Pieces: L06-root-front-door, L02-home-public-root, L02-page-grow-packages, L02-sitemap-xml, L02-robots-txt-file, L02-crawler-chatgpt-user, L02-llms-txt, L04-llms-txt-content, L01-rule-synthex-not-named, L06-offer-ladder-cross-links, L02-subpillar-ai-website, L01-first-buyer-profile, L02-buyer-local-business
- Check: Manual read-only probe, not scheduled: curl -s -o /dev/null -w '%{http_code} %{redirect_url}' on https://unite-group.in/ and https://unite-group.in/grow, plus reads of /sitemap.xml, /robots.txt and /llms.txt. Pass = / returns 200 with a link to /grow, the sitemap lists /grow and llms.txt describes the offer. Grounded 2026-10-24: https://unite-group.in/ returned '307 https://unite-group.in/auth/login?redirectTo=%2F' and https://www.unite-group.in/ returned '307 https://unite-group.in/' — curl -s -o /dev/null -w '%{http_code} %{redirect_url}' (live 2026-10-24). Grounded 2026-10-24: https://unite-group.in/grow returned '200' — same curl (live 2026-10-24). Grounded 2026-10-24: sitemap.xml lists only <loc>https://unite-group.in/</loc>, <loc>https://unite-group.in/privacy-policy</loc> and <loc>https://unite-group.in/terms-of-service</loc> — curl -s https://unite-group.in/sitemap.xml (live 2026-10-24).
- Owner: agent: build the public home, the sitemap entry and the llms.txt rewrite; Phill: approve the production merge and the robots rule for user-triggered AI fetchers (production)
- Customer sees: Typing the domain shows a staff login page, not an offer. /grow loads only for someone holding the direct link: the sitemap does not list it and the home page cannot link to it because the home page is the login redirect. An AI assistant reading the site is told there is no pricing page here and is pointed at another domain, and robots.txt asks ChatGPT-User, anthropic-ai and Claude-Web to stay out of every page, including /grow, which sells websites that AI assistants can read. Grounded 2026-10-24: robots.txt opens '# Unite-Group Nexus — private founder CRM' and has 'User-agent: ChatGPT-User' then 'Disallow: /', with the same pair for GPTBot, CCBot, anthropic-ai and Claude-Web — curl -s https://unite-group.in/robots.txt (live 2026-10-24). Grounded 2026-10-24: llms.txt says 'There is no public marketing landing page, contact form, or pricing page on this domain (https://unite-group.in).' and then sends readers to the internal agency's domain — curl -s https://unite-group.in/llms.txt (live 2026-10-24). Grounded 2026-10-24: llms.txt (3709 bytes) has 0 matches for 'grow' and 0 for '497' — /usr/bin/grep -o on the saved file (live 2026-10-24).
- Failure path: This is the live state, not a hypothetical: a buyer who types the domain meets a login form with no public way to reach us and leaves, and an AI assistant asked about Unite Group websites finds no offer to cite. Nothing measures it, so nothing alerts. Fix path: a public home that links /grow, /grow in the sitemap, llms.txt rewritten without the internal agency name, and a robots rule that lets user-triggered fetchers read public pages while private paths stay shut.

### Step 2: Buyer reads the Website + Found offer, price and terms (customer; partial)

- Pieces: L01-grow-website-found, L01-offer-new-website-standalone, L04-grow-copy, L01-claim-grow-process-promises, L01-price-display-gst-rule, L01-grow-contract-terms, L06-order-terms-at-purchase, L04-order-terms-wording, L01-legal-pages, L01-company-abn-display, L01-legal-entity-site-seller, L01-gst-registration-unite-group-nexus, L04-claims-ledger, L10-advertised-equals-shipped, L06-grow-pay-buttons, L07-stripe-grow-payment-links
- Check: Manual read-only probe: fetch /grow and /terms-of-service and count the offer, price, GST, term and ABN strings. Pass = a website offer with its price ex GST, terms that state term, renewal, cancellation and refund, and the live ABN. Grounded 2026-10-24: /grow HTML (40582 bytes) counts '$497' 2, '2,495' 2, 'excluding GST' 2, 'Website + Found' 8, 'refund' 0, 'cancel' 0, 'minimum term' 0, 'buy.stripe.com' 0, 'ABN pending' 2, 'testimonial' 0, links to '#audit' 5 — curl -s https://unite-group.in/grow then python3 str.count (live 2026-10-24). Grounded 2026-10-24: the Terms page (43377 bytes) counts 'refund' 0, 'payment' 0, 'GST' 0, 'cancel' 0, 'single-operator' 2, 'ABN pending' 2 — curl -s https://unite-group.in/terms-of-service then python3 str.count (live 2026-10-24).
- Owner: Phill: set the website-only price and scope and approve the contract terms (money and legal); agent: page copy, the ABN line and the claims ledger that ties each promise to a shipped piece
- Customer sees: Three packages. Website + Found is $2,495 setup and $497 a month, both excluding GST, and lists 'Everything in Local Growth', '5-page website with chat and lead capture, hosting and care', 'Structured data and llms.txt so AI assistants can read and cite your business' and 'Before and after speed and visibility scores'. There is no website-only price and no buy button (the calls to action point to the audit form), no term, renewal, cancellation or refund wording, and the footer says 'ABN pending'. Grounded 2026-10-24: packages.ts defines id 'website-found' (line 31) with setupAud 2495 (line 34), monthlyAud 497 (line 35) and the four includes quoted above (lines 37-40); the other ids are 'local-growth' (495 setup, 397 monthly) and 'lead-machine' (3995 setup, 995 monthly) — apps/web/src/app/grow/packages.ts via gh api at 2bfd888ef (commit 2026-10-23). Grounded 2026-10-24: ABR shows 'Entity name: UNITE-GROUP NEXUS PTY LTD ABN status: Active from 01 Oct 2025' and 'Goods & Services Tax (GST): Registered from 01 Oct 2025' — curl https://abr.business.gov.au/ABN/View?abn=95691477844 (live 2026-10-24).
- Failure path: A buyer who wants only a website, or wants to know how long they are locked in and how to cancel, finds no answer and must enquire or leave. The page promises before and after scores and hosting and care that are not built (steps 27 to 29), so taking money on it today would break advertised-equals-shipped; the charter says 'a product we cannot run yet is shown as coming, not sold' (charter line 79). The 'ABN pending' line contradicts the active ABN at the moment of decision.

### Step 3: Handover customer to us: buyer sends the free-audit enquiry form (customer; partial)

- Pieces: L06-grow-audit-form, L08-enquiry-intake-form, L06-api-leads-route, L07-crm-lead-capture-api, L06-crm-leads-table, L06-spam-and-abuse-protection, L06-thank-you-messages, L04-form-microcopy, L06-lead-capture-failure-paths, L06-field-marketing-consent-and-unsubscribe, L06-attribution-params
- Check: NONE
- Owner: agent: build the canary check and a fallback contact line in the error message; Phill: approve one controlled test submission to production (production write)
- Customer sees: A form with first name, email, phone, website and package fields. On success: 'Thanks, we have your details.' then 'We will email you your free AI-visibility audit and the next steps.' On failure: 'Something went wrong. Please try again.' or 'Could not reach us. Check your connection and try again.', with no phone number or email address on the page to fall back on. Grounded 2026-10-24: live /grow has one each of the field names first_name, email, phone, website and package, and 0 'tel:' and 0 'mailto:' — python3 str.count on curl of https://unite-group.in/grow (live 2026-10-24). Grounded 2026-10-24: line 38 posts to '/api/leads', lines 48 and 50 hold the two error messages and lines 57-58 the two success lines — apps/web/src/app/grow/lead-form.tsx via gh api at 2bfd888ef (commit 2026-10-23). Grounded 2026-10-24: the route inserts into crm_leads (line 187) and returns 'Failed to capture lead' with status 500 when the insert fails (line 210) — apps/web/src/app/api/leads/route.ts via gh api at 2bfd888ef (commit 2026-10-23). lead: crm_leads holds 0 rows and 0 inserts since 10/11/2025 (register L06-crm-leads-table, written 24/10/2026).
- Failure path: If the insert fails the buyer sees a retry message and has no other way to reach us, so the enquiry is lost with no record. If it succeeds, nobody is told (step 4). No end-to-end production test has ever run, so whether a real submission lands is unproven; proving it means writing one row to production.

### Step 4: Handover system to us: new-enquiry alert reaches a named person (system; unknown)

- Pieces: L06-founder-new-lead-alert, L07-crm-new-lead-alert, L08-new-enquiry-alert, L09-new-lead-alert, L09-notify-alert-channel, L06-founder-leads-inbox
- Check: NONE
- Owner: agent: build the alert and its red control; Phill: choose where alerts go and hold that channel's secret (secrets)
- Customer sees: Nothing: the buyer has been told an email is coming and waits. Grounded 2026-10-24: apps/web/src/app/api/leads/route.ts (254 lines) has 0 lines matching notify|telegram|sendgrid|resend|slack|sendMail, while the control term crm_leads matches 3 lines — /usr/bin/grep -c on the file fetched via gh api at 2bfd888ef (commit 2026-10-23). lead: the alert channel 'Reaches nobody. SLACK_WEBHOOK_URL is missing in production and user_settings has 0 rows' (register L09-notify-alert-channel, written 24/10/2026).
- Failure path: Silent: a stored enquiry sits unseen and no one knows to reply. Search scope was the leads route only; database triggers, crons and other apps were not read, so an alert elsewhere is not ruled out, only not found.

### Step 5: Handover us to customer: first reply with the free audit and a call booking (agent; unknown)

- Pieces: L06-follow-up-email-to-lead, L04-follow-up-email-copy, L06-free-audit-delivery, L01-free-ai-visibility-audit, L06-booking-and-call-back, L01-claim-enquiry-follow-up, L06-drip-follow-up, L06-sending-domain-auth, L07-email-domain-authentication, L07-sendgrid-email-sending, L08-client-email-identity, L06-contact-mailbox, L11-before-after-scores
- Check: NONE
- Owner: Phill: name who replies, approve the reply and audit wording (client-facing) and add the SPF record in the DNS account (accounts and consoles); agent: build the audit producer, the templates and the booking link
- Customer sees: No reply and no audit arrive, although the thank-you message promised both. Grounded 2026-10-24: unite-group.in has 1 apex TXT record and 0 containing 'v=spf1'; _dmarc returns '"v=DMARC1; p=none;"'; MX returns '1 smtp.google.com.'; control: google.com returns 1 'v=spf1' record — dig +short (live 2026-10-24). lead: no code replies on capture and drip_campaigns holds 0 rows (register L06-follow-up-email-to-lead, written 24/10/2026). lead: nothing produces or sends the audit (register L06-free-audit-delivery, written 24/10/2026).
- Failure path: The first promise to the buyer breaks. A reply sent later by hand from the domain has no SPF record behind it and DMARC is set to p=none. With no audit there is no stored 'before' baseline, so the before and after scores promised on /grow (step 29) have nothing to compare against.

### Step 6: Handover customer to us: project brief and discovery (customer; unknown)

- Pieces: L08-project-brief-capture, L06-aiw-intake-path, L10-generation-brief-lock, L02-gbp-online-only
- Check: Manual read-only probe: curl -s -o /dev/null -w '%{http_code} %{redirect_url}' https://unite-group.in/clients/<slug>/discovery. Pass = 200 and a brief form for that client. Grounded 2026-10-24: with slug test-slug it returned '307 https://unite-group.in/auth/login?redirectTo=%2Fclients%2Ftest-slug%2Fdiscovery' — curl (live 2026-10-24).
- Owner: agent
- Customer sees: No brief form; a discovery link would open a staff login page. Grounded 2026-10-24: the ai-website skill's stage 1 reads '| 1 | **Intake** | inline — collect business + GBP location, brand, deploy target | ready |', an operator step run inline, not a buyer form — /Users/phillmcgurk/.claude/skills/ai-website/SKILL.md line 25 (date not shown). lead: no discovery route exists and the discovery-12q skill does not exist (register L08-project-brief-capture, written 24/10/2026).
- Failure path: The brief is taken by email or phone with no stored record, so design and build work from memory. The operator intake asks for a Business Profile location, and the charter records that online-only businesses are ineligible for one (charter line 52), so that path stalls for online-only buyers.

### Step 7: System: the enquiry becomes one client record (system; partial)

- Pieces: L08-lead-to-client-conversion, L06-lead-states-and-conversion, L08-client-record, L08-client-lifecycle-status
- Check: NONE
- Owner: Phill: sign off the P9 arming checklist, open since 07/08/2026, before conversion runs in production (production); agent: one client record the live app reads, linked to the lead
- Customer sees: Nothing directly; this is internal. Grounded 2026-10-24: FOUNDER-QUEUE.md line 54 reads '| P9 | Sign off the arming checklist | 2026-08-07 | — | P9 go-live | Per `.spm/2026-08-07-p9-board-meetings-collision.md` | open |' — FOUNDER-QUEUE.md via gh api at 2bfd888ef (commit 2026-10-23). lead: conversion code exists but is held for founder confirmation, writes a crm_contacts row and leaves converted_client_id null; crm_leads and crm_opportunities hold 0 rows (register L08-lead-to-client-conversion, written 24/10/2026). lead: nexus_clients holds 3 clients and the live app's code never reads it (register L08-client-record, written 24/10/2026).
- Failure path: The buyer's details sit in tables that do not link, so the SOW, deposit and provisioner steps each look the client up by hand and can pick a wrong or stale record.

### Step 8: Agent drafts scope, milestones and the SOW (agent; partial)

- Pieces: L08-scope-and-quote-sow, L08-provider-abn-gst, L01-legal-entity-site-seller, L01-gst-registration-unite-group-nexus, L08-client-terms, L01-markets-served-au-nz, L08-client-journey-runbook
- Check: NONE
- Owner: agent
- Customer sees: Nothing yet; the SOW stays internal until Phill approves it. Grounded 2026-10-24: the skill names the provider as 'Unite-Group Nexus Pty Ltd, ABN `95 691 477 844`, GST registered' (line 25), copies its structure from [[playbook-client-onboarding-7stage]] (line 32), marks every fee '$<TBD>' with a 'Pre-send Phill checklist' (line 38) and writes to '~/pi-seo-workspace/unite-group/docs/sows/sow-{client}-{YYYY-MM-DD}.md' (line 40) — /Users/phillmcgurk/.claude/skills/sow-draft/SKILL.md (date not shown). Grounded 2026-10-24: the folder ~/pi-seo-workspace/unite-group/docs/sows and the wiki page playbook-client-onboarding-7stage.md both do not exist — ls -d (live 2026-10-24).
- Failure path: The skill writes to a folder that does not exist and copies a template page that does not exist, so the run fails or the file lands where no later step looks; the provisioner (step 14) only accepts a signed SOW matching sow-${SLUG}-*.md in the wiki folder. lead: the only SOW ever drafted (CCW v1.2, 09/06/2026) is framed as a marketing retainer under the internal agency's name, which is the wrong frame for a website buyer (register L08-scope-and-quote-sow, written 24/10/2026).

### Step 9: Handover us to Phill: Phill sets the fees and approves the SOW (Phill; partial)

- Pieces: L08-scope-and-quote-sow, L10-phill-only-steps-register, L10-founder-queue, L01-price-display-gst-rule
- Check: NONE
- Owner: Phill: set the milestone fees and approve the SOW before it is sent (money and legal)
- Customer sees: Nothing; the buyer waits for a proposal. Grounded 2026-10-24: the skill tells the agent to 'mark every fee as `$<TBD>` and surface a `Pre-send Phill checklist` at the end of the document for him to fill' — /Users/phillmcgurk/.claude/skills/sow-draft/SKILL.md line 38 (date not shown). lead: the founder queue holds 11 open rows and the oldest, F2, is 110 days old (register L10-founder-queue, written 24/10/2026).
- Failure path: If the approval waits in the founder queue the buyer gets no update and may go elsewhere; nothing measures the wait or alerts on it.

### Step 10: Handover us to customer and back: SOW sent and signed by both parties (customer; unknown)

- Pieces: L08-contract-signature, L08-client-terms, L01-grow-contract-terms, L06-order-terms-at-purchase, L04-order-terms-wording
- Check: NONE
- Owner: Phill: choose the signing method and sign for Unite-Group Nexus (legal)
- Customer sees: No signing method exists, so the buyer would get a document by email with no signing step or record. Grounded 2026-10-24: the onboarding skill's pre-flight requires a SOW file matching sow-${SLUG}-*.md in the wiki folder before it runs (line 37) — /Users/phillmcgurk/.claude/skills/client-portal-provision/SKILL.md (date not shown). lead: no signing method is recorded and no signed CCW contract receipt had been recovered by 12/08/2026 (register L08-contract-signature, written 24/10/2026).
- Failure path: Without a signed SOW onboarding stops at the pre-flight; with an unsigned one the deposit (step 11) would be taken without agreed terms.

### Step 11: Handover agent to Phill: deposit link prepared and Phill approves sending it (Phill; partial)

- Pieces: L08-deposit-payment-link, L10-legal-tax-and-merchant-authority, L01-price-display-gst-rule
- Check: NONE
- Owner: Phill: approve the deposit amount and send the link (money); agent: fix the plan value in the skill and dry-run it in Stripe test mode
- Customer sees: Nothing until Phill sends it. Grounded 2026-10-24: the skill creates a Payment Link for '30% of first milestone, AUD, GST exclusive' with Stripe Tax (line 51), back-fills nexus_clients with plan='build-milestone' (line 65), reads its Stripe key from ~/.hermes/.env (line 21; location only, value not read) and says 'DO NOT send the email automatically' (line 68) — /Users/phillmcgurk/.claude/skills/stripe-milestone-invoice/SKILL.md (date not shown). lead: the live check on nexus_clients.plan rejects 'build-milestone' and the skill has no run record (register L08-deposit-payment-link, written 24/10/2026).
- Failure path: The back-fill fails on the plan check, so a Payment Link can exist while the client record never learns its Stripe customer, and step 14 cannot match the payment to the client. If Phill does not see the approval request, the buyer waits.

### Step 12: Handover customer to Stripe: buyer pays the deposit (customer; partial)

- Pieces: L08-deposit-payment-link, L07-stripe-grow-payment-links, L06-grow-pay-buttons, L10-legal-tax-and-merchant-authority
- Check: NONE
- Owner: Phill: resolve F7 (Stripe connection) and name the Stripe account for website deposits so the receipt shows the same legal name as the SOW, Unite-Group Nexus Pty Ltd (money and accounts)
- Customer sees: Stripe's hosted payment page for the deposit, then Stripe's receipt. No website deposit has ever been taken, so the page, legal name and tax lines the buyer would see are unproven. Grounded 2026-10-24: FOUNDER-QUEUE.md line 53 reads '| F7 | Stripe connection | 2026-08-16 | — | billing, and therefore the metric of record | Blocks paying customers directly | open |' — FOUNDER-QUEUE.md via gh api at 2bfd888ef (commit 2026-10-23). Grounded 2026-10-24: live /grow has 0 'buy.stripe.com' links — python3 str.count on curl of https://unite-group.in/grow (live 2026-10-24).
- Failure path: If the card fails, Stripe shows its own error and nothing on our side follows up. If it succeeds, everything the buyer gets next depends on steps 13 and 14, neither of which has ever run for a deposit.

### Step 13: Handover Stripe to us (system to system): payment event reaches our webhook ledger (system; partial)

- Pieces: L07-stripe-webhook-ledger, L07-stripe-payment-to-fulfilment-handover
- Check: NONE
- Owner: agent: add the checkout.session.completed handler; Phill: the webhook signing secret and the production merge (secrets and production)
- Customer sees: Nothing; this is between Stripe and our server. Grounded 2026-10-24: the route header reads '`stripe_events` ledger. This is the audited baseline: NO domain dispatch yet' (line 4) and 'specific event handlers (checkout, invoice, etc.) are added when a concrete' (line 5), and the route inserts into stripe_events (line 42) — apps/web/src/app/api/webhooks/stripe/route.ts via gh api at 2bfd888ef (commit 2026-10-23). lead: 23 live events from 15/05/2026 to 14/10/2026 with 0 processing errors, and no checkout.session event has ever arrived (register L07-stripe-webhook-ledger, written 24/10/2026).
- Failure path: The event is stored and nothing else happens: no handler reads it, so a paid deposit starts no onboarding. Whether a rejected or failed event alerts anyone was not checked.

### Step 14: Handover system to system: the paid deposit starts onboarding (queue, then Hour-1 provisioner) (system; partial)

- Pieces: L08-payment-to-onboarding-trigger, L08-hour1-provisioner, L08-delivery-tracker-linear, L08-client-intake-bot
- Check: NONE
- Owner: agent: the queue writer and a scheduled provisioner with a heartbeat; Phill: where it runs, which keys it may hold, and whether the value the secrets gate flagged in provisioner.py is a live key (secrets)
- Customer sees: Nothing; the buyer has paid and hears nothing. Grounded 2026-10-24: the skill runs 'python3 -m swarm.inbox.provisioner' (line 21), says 'The worker is also wired as `ai.pidev.provisioner` LaunchAgent on /60s' (line 23) and on failure 'escalates to the Pi-CEO Board (NOT Phill' (line 30) — /Users/phillmcgurk/.claude/skills/client-portal-provision/SKILL.md (date not shown). lead: no apps/web code writes stripe_provisioning_queue, whose only row is from 15/05/2026; the provisioner ran once (dimitri-itr, 15/05/2026) and no LaunchAgent or log exists on the MacBook or the Mini (registers L08-payment-to-onboarding-trigger and L08-hour1-provisioner, written 24/10/2026). lead: the secrets gate flagged a possible live credential in provisioner.py, unconfirmed (register L08-hour1-provisioner, written 24/10/2026).
- Failure path: A paid client waits indefinitely because nothing schedules the provisioner. When it does run, a missing client row fails the run and a missing email key only logs a warning and skips the welcome email (lead: register L08-hour1-provisioner failure modes). Failures go to the Board, not to Phill, so a stuck paid client may never reach him.

### Step 15: Handover us to customer: welcome email and client portal (system; partial)

- Pieces: L08-welcome-email, L08-client-portal, L08-client-email-identity, L08-delivery-tracker-linear
- Check: Portal only, manual read-only probe: curl -s -o /dev/null -w '%{http_code} %{redirect_url}' https://unite-group.in/clients/<slug>. Pass = 200 showing that client's portal without a staff login. The welcome email has no check. Grounded 2026-10-24: with slug test-slug it returned '307 https://unite-group.in/auth/login?redirectTo=%2Fclients%2Ftest-slug' — curl (live 2026-10-24).
- Owner: agent: a per-offer welcome email and a token-scoped portal page; Phill: approve the client-facing welcome wording
- Customer sees: An email whose copy was written for an earlier fintech client, with a portal button that opens a staff login page. lead: the welcome email is hard-coded with a brand-name vote, a trademark-sweep claim, AU and US fintech collisions, a 14-day plan and an ABN, and its portal button opens a login page (register L08-welcome-email, written 24/10/2026). lead: client_portals holds 0 rows and apps/web has no clients route (register L08-client-portal, written 24/10/2026).
- Failure path: The buyer's first message after paying talks about a different kind of business and its only link fails, so trust drops where it matters most. If the email key is missing, the email is skipped with only a log warning.

### Step 16: Handover customer to us: access to the domain, DNS and Google and Bing accounts (customer; unknown)

- Pieces: L08-client-access-grants, L10-client-account-access-custody, L09-domain-registration
- Check: NONE
- Owner: agent: the access checklist with an API check per grant; Phill: the custody rule for client logins and which of our accounts receives client invites (secrets and accounts)
- Customer sees: No checklist or form, so the buyer would be asked by email for logins or invites with no record of what was granted. Grounded 2026-10-24: the kit catalogue lists client grants as founder gates: K1 'Client grants webmasters and indexing scopes at onboarding (decided 22/10/2026)' (line 95), K2 'Client grants analytics.edit at onboarding ... (decided 22/10/2026)' (line 176) and K5 'Client grants business.manage at onboarding (decided 22/10/2026)' (line 435) — /Users/phillmcgurk/.claude-worktrees/syn-1070/lib/kits/catalogue.ts (branch feature/k2-ga4-authority, head a6e07b719, last commit 2026-10-22). lead: no procedure, form or store for client access exists, and no rule covers custody of client logins (registers L08-client-access-grants and L10-client-account-access-custody, written 24/10/2026).
- Failure path: Without grants, steps 21 to 24 cannot start. If the buyer shares passwords instead of adding us as a user, we hold client secrets with no custody rule.

### Step 17: Handover customer to us: brand assets, photos, services and proof (customer; unknown)

- Pieces: L06-post-payment-intake, L08-client-intake-bot, L04-claims-ledger
- Check: NONE
- Owner: agent
- Customer sees: No upload step. lead: there is no upload or intake step after payment (register L06-post-payment-intake, written 24/10/2026). lead: the two client intake bots have intake switched off since 15/06/2026 and no intake-router agent runs (register L08-client-intake-bot, written 24/10/2026).
- Failure path: Assets arrive scattered across email with no record of what was supplied or cleared for use, so the build stalls or uses material nobody approved, and claims on the client's site have no source to check against.

### Step 18: Agent designs the site concept against a named reference (agent; unknown)

- Pieces: L03-client-site-design-kit, L03-blind-side-by-side, L03-approved-design-baseline, L03-accessibility-target, L10-generation-brief-lock
- Check: NONE
- Owner: agent
- Customer sees: Nothing until the concept is shown in step 19. Grounded 2026-10-24: the site generator is listed as 'Site generator with carsi and restoreassist brand presets and industry starters' — /Users/phillmcgurk/.claude-worktrees/syn-1070/lib/kits/catalogue.ts lines 504-510 (branch feature/k2-ga4-authority, head a6e07b719, last commit 2026-10-22). lead: no client design kit exists: no client token template, no per-client DESIGN.md or PRODUCT.md, no CSS Modules component kit (register L03-client-site-design-kit, written 24/10/2026).
- Failure path: The concept has nothing client-specific to start from and no blind comparison against a named reference, so nobody can say it is good enough before the buyer sees it.

### Step 19: Handover us to customer and back: client approves the design (customer; partial)

- Pieces: L08-design-approval, L10-client-approval-rights, L08-change-requests, L08-progress-updates, L08-client-portal
- Check: Manual read-only probe: curl -s -o /dev/null -w '%{http_code} %{redirect_url}' https://unite-group.in/clients/<slug>/approvals/<token>. Pass = 200 with approve and request-changes actions. Grounded 2026-10-24: with test values it returned '307 https://unite-group.in/auth/login?redirectTo=%2Fclients%2Ftest-slug%2Fapprovals%2Ftest-token' — curl (live 2026-10-24).
- Owner: agent: a token approval page on a preview URL with approve and request-changes; Phill: the change-request rate for website buyers (money)
- Customer sees: An approval link that opens a staff login page, so the buyer cannot approve or ask for changes online. lead: the only approval ever issued (ccw-crm, 13/06/2026) expired unanswered on 27/06/2026, and no website-specific sign-off step exists (register L08-design-approval, written 24/10/2026). lead: change requests are defined for CCW only, at $280 an hour through a portal that is not served (register L08-change-requests, written 24/10/2026).
- Failure path: Approval happens by email with no stored record of what was approved, so a later scope dispute has no evidence, and a website buyer's change request has no price or path.

### Step 20: Agent builds the site and runs the pre-launch gates (agent; partial)

- Pieces: L08-website-delivery-handover, L10-done-contract-website-build, L04-claim-verifier-gate, L04-voice-gate, L03-accessibility-check-harness, L05-accessibility-checks, L05-browser-check-real-page, L05-e2e-playwright, L05-cwv-targets-vs-heron, L08-progress-updates
- Check: NONE
- Owner: agent: generalise the build to a new client repo and lock a done contract per build; Phill: GitHub access for client repos and every merge (accounts and merge)
- Customer sees: Nothing until a preview is shared. Grounded 2026-10-24: K7 'Website build' lists 'Repo writer hardcoded to the Disaster Recovery repo', its missing piece is to 'Generalise lib/dr-repo-writer to write a branch + PR to the client source repo (CleanExpo/CARSI, CleanExpo/RestoreAssist)', its verifier status is 'to-build' and readiness 'partial' — /Users/phillmcgurk/.claude-worktrees/syn-1070/lib/kits/catalogue.ts lines 498-567 (branch feature/k2-ga4-authority, head a6e07b719, last commit 2026-10-22). Grounded 2026-10-24: the ai-website skill marks stages 3 to 6 (embed agent, capture to CRM, follow-up drip, deploy) 'pending Phase 2' — /Users/phillmcgurk/.claude/skills/ai-website/SKILL.md lines 27-30 (date not shown).
- Failure path: There is no path to build and deploy a site for an outside business: the planned generaliser targets our own CARSI and RestoreAssist repos, not a new client repo, and no done contract locks the pre-launch criteria, so a site could ship without the claims, voice, accessibility and speed gates.

### Step 21: Connection: client domain, DNS and hosting with TLS (agent; unknown)

- Pieces: L09-client-site-hosting-pipeline, L09-dns-and-tls, L07-vercel-dns-and-domain, L09-domain-registration
- Check: NONE
- Owner: Phill: the hosting account and its billing, and registrar access on our side (money and accounts); agent: the per-client hosting runbook and a DNS change check
- Customer sees: No client site has ever been hosted. Grounded 2026-10-24: K7's missing piece says 'DigitalOcean builds main on merge; each client repo keeps its own release gate and human merge.' and gives the reason 'hosting is DigitalOcean App Platform (founder 22/10/2026)' — catalogue.ts lines 534-538 (branch feature/k2-ga4-authority, head a6e07b719, last commit 2026-10-22). lead: no per-client hosting project, template, runbook or monitor was found, and the Vercel team's full project list was not read (register L09-client-site-hosting-pipeline, written 24/10/2026).
- Failure path: The buyer's domain cannot be pointed at anything we run. A DNS change made by hand has no check that the buyer's existing mail and verification records survive it.

### Step 22: Connection: Google Business Profile and Bing Places, only for a business that meets customers face to face (agent; partial)

- Pieces: L07-google-business-profile, L02-gbp-online-only, L02-bing-places
- Check: K5 has a verifier in code: 'NAP audit route reports zero mismatches between the manifest NAP and GBP' (app/api/google-business/nap-audit/route.ts). Whether it is deployed, or has run for any client, was not checked. Grounded 2026-10-24: K5 verifier status 'exists', readiness 'partial', founder gates 'Client grants business.manage at onboarding (decided 22/10/2026)' and 'Whether GBP API posting needs Google approval [UNVERIFIED]' — catalogue.ts lines 425-449 (branch feature/k2-ga4-authority, head a6e07b719, last commit 2026-10-22).
- Owner: agent: the K5 client runbook and a scheduled NAP audit; Phill: which of our Google accounts receives client manager invites (accounts)
- Customer sees: If the buyer meets customers face to face, their profile shows the same name, service area and phone as the site, with the street address hidden. If they are online only, no profile, by design. Grounded 2026-10-24: the charter says Business Profile and Bing Places 'apply only to a business that meets customers face to face' and, for client sites that do, 'one service-area profile with the address hidden' — /Users/phillmcgurk/2nd Brain/2nd Brain/Wiki/website-operating-system-charter-2026-10-24.md line 52 (2026-10-24). lead: whether any client profile has been connected is unknown; no Business Profile API code or business.manage scope exists in the live app (register L07-google-business-profile, written 24/10/2026).
- Failure path: A profile created for an online-only buyer breaks Google's eligibility rule (lead: register L02-gbp-online-only), and a name, address or phone mismatch between profile and site goes unnoticed because no audit is scheduled.

### Step 23: Connection: Search Console, Bing Webmaster Tools and IndexNow for the client domain (agent; partial)

- Pieces: L07-google-search-console, L07-bing-webmaster-tools, L02-gsc-domain-property, L02-bing-webmaster-import, L02-indexnow, L07-indexnow
- Check: NONE
- Owner: agent: finish K1 for client domains; Phill: which of our Google and Microsoft accounts receives the client grants (accounts and consoles)
- Customer sees: Nothing visible; this decides whether the new site is found. Grounded 2026-10-24: K1 'Search-engine onboarding (GSC, Bing Webmaster, IndexNow)' has readiness 'partial', verifier status 'to-build' ('GSC and Bing report the sitemap as submitted and an IndexNow POST returns 200/202 for a published URL'), two missing pieces ('Bing Webmaster AddSite / VerifySite / SubmitFeed client' and 'IndexNow key file plus ping-on-publish'), and a sitemap ping client that 'Sends nothing' because the Google and Bing ping endpoints are retired — catalogue.ts lines 18-108 (branch feature/k2-ga4-authority, head a6e07b719, last commit 2026-10-22).
- Failure path: The site launches but Google and Bing are not told about it, and no console reports its indexing errors to us.

### Step 24: Connection: analytics with consent defaults and lead events (agent; partial)

- Pieces: L07-ga4-measurement, L11-client-site-measurement-kit, L11-ga4-ai-assistant-channel, L11-connect-google-f2, L07-google-oauth-client, L06-conversion-measurement
- Check: NONE
- Owner: Phill: click Connect Google (F2, open since 06/07/2026) and approve the analytics.edit scope (accounts and consoles); agent: finish K2
- Customer sees: Nothing until the first report, which then has real visit and lead numbers or none. Grounded 2026-10-24: K2 'Measurement (GA4, GTM, consent)' notes 'Line 130 requests analytics.readonly; property creation needs analytics.edit' (line 138) and 'GA4 is not wired yet' (line 146), lists GA4 Admin and Data API work and the tracking plan, GTM container and consent-mode defaults as missing, and has verifier status 'to-build' — catalogue.ts lines 111-189 (branch feature/k2-ga4-authority, head a6e07b719, last commit 2026-10-22). Grounded 2026-10-24: FOUNDER-QUEUE.md line 48 reads '| F2 | Click Connect Google in the CRM Integrations panel | 2026-07-06 | ... | open |' — FOUNDER-QUEUE.md via gh api at 2bfd888ef (commit 2026-10-23).
- Failure path: Visits and leads are not counted, so the monthly report (step 29) has nothing real to show and the before and after promise cannot be met; consent defaults are missing (K2 lists them as missing).

### Step 25: Handover system to system and to the client: client-site enquiries reach the CRM and the client sees their leads (system; unknown)

- Pieces: L07-crm-lead-capture-api, L06-api-leads-route, L07-site-chat-agent-anthropic, L06-ai-chat-lead-path, L06-spam-and-abuse-protection, L06-field-marketing-consent-and-unsubscribe
- Check: NONE
- Owner: agent: a client lead view and one email to the client per lead, tagged by client id; Phill: mint the production site key for the chat agent (F9, production write)
- Customer sees: There is no place where a client sees their own leads and no email to the client per lead. Grounded 2026-10-24: the ai-website skill marks '| 4 | **Wire capture → CRM** | Unite-Group `crm_leads` + lead-capture route | pending Phase 2 |' — /Users/phillmcgurk/.claude/skills/ai-website/SKILL.md line 28 (date not shown). Grounded 2026-10-24: FOUNDER-QUEUE.md line 55, F9 'Mint the first production site key for the public site agent, with a non-empty `allowed_origins`', dated 2026-10-05, ends '| open |' — FOUNDER-QUEUE.md via gh api at 2bfd888ef (commit 2026-10-23).
- Failure path: The client's enquiries land in our CRM where they cannot see them, or are not stored at all, and the client learns of a lost lead from their own customer. The site chat agent cannot run because no production site key exists.

### Step 26: Handover customer to us to Phill: client signs off go-live, then Phill gives the production yes (Phill; unknown)

- Pieces: L10-client-site-go-live-authority, L10-production-deploy-authority, L10-client-approval-rights, L10-one-change-path
- Check: NONE
- Owner: Phill: give the production yes for each client launch and settle which production-deploy rule wins (production)
- Customer sees: No sign-off page or record exists. Grounded 2026-10-24: the ai-website skill says 'Deploy is a human gate. Never push to production without the founder's authorisation.' — /Users/phillmcgurk/.claude/skills/ai-website/SKILL.md line 50 (date not shown). lead: no go-live rule exists for client sites; for our own site production is Class 3 and Phill's (register L10-client-site-go-live-authority, written 24/10/2026). lead: the rules say production is Phill only, while the MacBook pre-allows production commands with no deploy gate registered (register L10-production-deploy-authority, written 24/10/2026).
- Failure path: A site could go live without the client's written yes, inviting a dispute, or wait on Phill with no alert; the conflicting deploy rules leave room for an agent to deploy after green checks without his yes.

### Step 27: Launch, post-launch smoke check and uptime monitoring (system; unknown)

- Pieces: L09-post-promote-smoke-check, L09-uptime-monitor, L09-rollback-path, L09-robots-build-gate, L09-deploy-event-alerts, L07-vercel-logs-and-error-alerting, L10-emergency-rollback-authority
- Check: NONE
- Owner: agent: per-client smoke check, uptime monitor and robots gate with alerts; Phill: who may roll back a client site (production)
- Customer sees: The new site on their domain; if it breaks after launch, nothing of ours would notice first. Grounded 2026-10-24: our own health endpoint returned '{"status":"ok","timestamp":"2026-10-23T16:08:10.958Z","connections":{"supabase":"ok"},"integrations":{"google":true,"xero":true,"social":["linkedin","youtube"]}}', which covers unite-group.in only, not any client site — curl -s https://unite-group.in/api/health (live 2026-10-24). lead: no post-promote smoke check, uptime monitor or robots build gate was found (registers L09-post-promote-smoke-check, L09-uptime-monitor and L09-robots-build-gate, written 24/10/2026).
- Failure path: A broken page, a robots file that blocks search engines or an expired certificate goes unnoticed until the client complains, and rollback for a client site has no tested path and no rule for who may trigger it.

### Step 28: Handover us to customer: ownership, logins, care terms and how to get help (agent; unknown)

- Pieces: L08-website-delivery-handover, L08-hosting-and-care, L08-offboarding-data-return, L08-support-channel, L08-support-triage, L10-client-account-access-custody
- Check: NONE
- Owner: Phill: the ownership and exit terms (legal); agent: the handover pack and a signed receipt stored on the client record
- Customer sees: No handover pack exists, so the buyer is not told what they own (domain, content, data, code), which logins are theirs, what hosting and care covers, or how to leave. lead: no handover checklist exists (register L08-website-delivery-handover, written 24/10/2026). lead: hosting and care are promised but not built (register L08-hosting-and-care, written 24/10/2026). lead: offboarding and data return are not built (register L08-offboarding-data-return, written 24/10/2026). lead: whether contact@ is a real mailbox, and who reads it, is unknown (register L08-support-channel, written 24/10/2026).
- Failure path: An ownership dispute at the end of the relationship has no written answer, and a client who wants to leave has no data-return path.

### Step 29: Handover us to customer: first monthly report with before and after scores (agent; unknown)

- Pieces: L08-monthly-client-report, L11-before-after-scores, L11-ai-answer-monthly-run, L11-ai-citation-tracker, L11-gsc-search-and-gen-ai-readout
- Check: NONE
- Owner: agent
- Customer sees: No report is produced. Grounded 2026-10-24: K14 'Monthly client report' has readiness 'missing', a missing 'Report-as-code template', a 'to-build' verifier ('Report renders with GA4 and GSC data for the month, and a missing source shows as unavailable, not zero') and the founder gate 'Depends on K2 GA4 access' — catalogue.ts lines 958-1008 (branch feature/k2-ga4-authority, head a6e07b719, last commit 2026-10-22). Grounded 2026-10-24: the offer promises 'Before and after speed and visibility scores' — apps/web/src/app/grow/packages.ts line 40 via gh api at 2bfd888ef (commit 2026-10-23). lead: the AI citation tracker is a mock (register L11-ai-citation-tracker, written 24/10/2026).
- Failure path: The buyer reaches the second monthly charge with no proof of results, the before and after promise on /grow is broken, and there is no step 5 baseline to compare against.

### Step 30: Handover Stripe to us: monthly fee, failed payments, cancellation and refunds (system; partial)

- Pieces: L08-renewals, L08-refunds, L08-feedback-and-consent, L08-client-lifecycle-status, L01-grow-contract-terms
- Check: NONE
- Owner: Phill: renewal, cancellation and refund terms and any refund issued (money); agent: handlers for failed payments and cancellations with alerts
- Customer sees: How the monthly fee would be charged is not defined for a website buyer, and nothing tells them about renewal, cancellation or refunds. Grounded 2026-10-24: live /grow has 0 'refund', 0 'cancel' and 0 'minimum term' — python3 str.count on curl of https://unite-group.in/grow (live 2026-10-24). lead: 2 invoice.payment_failed events arrived in 07/2026 and no code reacted, because the webhook dispatches nothing (register L08-renewals, written 24/10/2026). lead: no refund rule is published on any offer page and refunds are a Phill money action in each Stripe account (register L08-refunds, written 24/10/2026).
- Failure path: A failed card goes unnoticed, so the client either keeps service unpaid or is cut off with no warning; a client who wants to cancel has no stated path, and a refund request has no rule.

## Gaps (no piece exists yet)

- Step 1: A public front door: / redirects to the staff login, /grow is not in the sitemap and nothing links to it.. Proposed piece: L06-public-front-door (new): a public home at / showing the offer ladder and linking /grow, with /grow added to sitemap.xml. Check: curl / returns 200 and its HTML links /grow; sitemap.xml lists /grow. Phill merges.
- Step 1: llms.txt and robots.txt contradict the offer: llms.txt says this domain has no pricing page and points readers to the internal agency's domain; robots.txt asks ChatGPT-User, anthropic-ai and Claude-Web to stay out of every page.. Proposed piece: L04-llms-txt-content (rewrite) plus a robots rule decision: llms.txt describes the public offers with no internal agency name; user-triggered fetchers may read public pages while private paths stay shut. Check: llms.txt contains /grow and 0 matches for the internal agency name; a robots parser test per named agent passes.
- Step 2: A website-only offer: no standalone price, scope, timeline or page section.. Proposed piece: L01-offer-new-website-standalone (define): Phill sets price and scope; /grow gets a section with an enquire or pay button. Check: /grow HTML shows the offer name and its price ex GST.
- Step 2: Contract terms for the website and monthly care: no term, renewal, cancellation, refund or ownership wording on /grow or the Terms page, which describes a single-operator platform.. Proposed piece: L01-grow-contract-terms (write): website-service terms approved by Phill and linked from /grow, the SOW and the deposit page. Check: /grow and the terms page each contain the approved cancellation and refund wording.
- Step 2: The footer says 'ABN pending' although ABR shows the ABN active and GST registered from 01/10/2025.. Proposed piece: L01-company-abn-display (fix): the footer shows UNITE-GROUP NEXUS PTY LTD and ABN 95 691 477 844. Check: /grow has 0 'ABN pending' and at least 1 '95 691 477 844'.
- Step 2: A claims ledger tying each /grow promise to a shipped piece; before and after scores, hosting and care and 'in days, not months' are not built.. Proposed piece: L04-claims-ledger (build): one row per public promise with its shipped piece id; an unshipped promise is removed or shown as coming. Check: every promise string on /grow maps to a ledger row marked shipped.
- Step 3: Proof that a live enquiry is stored, and a fallback contact when the form fails.. Proposed piece: L06-lead-capture-canary (new): a Phill-approved weekly canary submission tagged as a test, checked in crm_leads; the error message shows a fallback email address. Check: the canary row appears within 60 seconds, and the check turns red when the insert is blocked.
- Step 4: An alert that tells a named person about each new enquiry.. Proposed piece: L06-new-lead-alert (new): one alert per crm_leads insert to a Phill-chosen channel, with a red control watched failing. Check: the canary lead produces exactly one alert; disabling the channel turns the check red.
- Step 5: A first reply with the promised audit, a named responder and a booking link.. Proposed piece: L06-first-reply-and-audit (new): reply template and audit producer that send within one business day and store the audit as the 'before' baseline. Check: the canary lead receives the reply and an audit record exists for it.
- Step 5: An SPF record for unite-group.in (0 'v=spf1' records) and an enforcing DMARC policy (p=none today).. Proposed piece: L06-sending-domain-auth (fix): Phill adds an SPF record covering the sending services, then moves DMARC to quarantine once reports are clean. Check: dig TXT unite-group.in returns one 'v=spf1' record and _dmarc shows p=quarantine.
- Step 6: A brief form for buyers: the discovery URL opens a login page, and the operator intake needs a Business Profile location that an online-only buyer cannot have.. Proposed piece: L08-project-brief-capture (build): a token-scoped public brief form (business, services, service area, face to face or online, domain, competitors, reference sites) writing to the client record. Check: the tokened URL returns 200 and a test brief appears on the client record.
- Step 7: One client record the live app reads, linked to the original lead.. Proposed piece: L08-client-record (one home): conversion armed after Phill signs P9; lead, client, SOW and Stripe customer share one client id. Check: converting a test lead creates exactly one client row linked to it.
- Step 8: A working SOW path: the skill's output folder and template page do not exist, and its file name does not match what the provisioner pre-flight looks for.. Proposed piece: L08-sow-website-template (new): a website-build SOW template (deposit, design approval, launch, care) saved as sow-{slug}-{date}.md where the provisioner reads. Check: the provisioner pre-flight ls finds the SOW for a test slug.
- Step 8: The written journey runbook; playbook-client-onboarding-7stage does not exist.. Proposed piece: L08-client-journey-runbook (write): this journey as a wiki runbook with one check per handover. Check: the page exists and every handover step names a runnable check.
- Step 9: A single approval card for the SOW and fees, with an age alert.. Proposed piece: L10-sow-approval-card (new): one card per drafted SOW with fees, milestones and yes or no, alerting at 2 business days. Check: every drafted SOW has a card and its age is shown.
- Step 10: A signing method and a stored signed copy.. Proposed piece: L08-contract-signature (choose): Phill picks the method; the signed PDF is stored at the path the provisioner checks. Check: a signed file with signer name and date exists before step 11 runs.
- Step 11: A deposit flow that has run once: the skill back-fills plan 'build-milestone', which the live check rejects.. Proposed piece: stripe-milestone-invoice (fix): write an allowed plan value, or add the value through a reviewed migration, then dry-run in Stripe test mode. Check: a test-mode run creates the link and the back-fill row passes the check.
- Step 12: A named Stripe account for website deposits whose receipts match the SOW's legal name; F7 Stripe connection open since 16/08/2026.. Proposed piece: Phill: resolve F7 and name the deposit account; agent: a test-mode deposit end to end. Check: the test receipt shows UNITE-GROUP NEXUS PTY LTD, the ABN and GST.
- Step 13: A handler that acts on checkout.session.completed; the route stores events only.. Proposed piece: L08-payment-to-onboarding-trigger (build): the handler writes stripe_provisioning_queue with the client slug, idempotent on event id. Check: a test-mode event creates exactly one queue row and a replay creates none.
- Step 14: A scheduled provisioner with a log and heartbeat, and a stuck paid client routed to Phill rather than only the Board.. Proposed piece: L08-hour1-provisioner (schedule): a supervised job with a heartbeat file and an alert to Phill after 15 minutes stuck. Check: the heartbeat is younger than 5 minutes and a test queue row is consumed.
- Step 15: A website-buyer welcome email and a portal link that works without a staff login.. Proposed piece: L08-welcome-email (per-offer template) and L08-client-portal (token route), with copy taken from the signed SOW. Check: a test client gets the website welcome and its portal link returns 200 without a login.
- Step 16: An access-grant checklist and a custody rule for client logins.. Proposed piece: L08-client-access-grants (build) and L10-client-account-access-custody (rule): the client adds us as user or manager on registrar, DNS, Business Profile, Search Console, GA4 and Bing; we never take passwords; each grant is recorded with role and date. Check: an API read verifies each grant before build starts.
- Step 17: A post-payment intake for logo, photos, services and proof.. Proposed piece: L06-post-payment-intake (build): an upload step in the portal, each file tagged with the client's permission to use it. Check: a test client uploads 3 files and they appear on the client record.
- Step 18: A client-site design kit and a named reference to beat.. Proposed piece: L03-client-site-design-kit (build): per-client tokens, DESIGN.md and a CSS Modules kit, plus one named reference site per job judged blind. Check: a blind judge prefers our concept to the reference.
- Step 19: A website design sign-off page and a change-request rule for website buyers.. Proposed piece: L08-design-approval (website version): a token page on a preview URL with approve and request-changes, recording timestamp and approver; Phill sets the change rate. Check: an approval record exists before build continues, and an expired approval raises an alert.
- Step 20: A build path for an outside business: the repo writer is hard-coded to our DR repo, the planned generaliser targets CARSI and RestoreAssist only, and no done contract locks the pre-launch gates.. Proposed piece: K7 client generaliser plus L10-done-contract-website-build: a new client repo from a template, a pull request per change, and claims, voice, accessibility, speed and browser checks as locked criteria. Check: donectl verify passes on the client build commit.
- Step 21: A hosting pipeline for client sites on the chosen host (DigitalOcean App Platform per the founder decision of 22/10/2026) with a DNS change check.. Proposed piece: L09-client-site-hosting-pipeline (build): one app per client, a staging URL, the custom domain with TLS and a DNS snapshot before any change. Check: curl https://<client-domain>/ returns 200 with the merged commit id, and the client's MX records match the snapshot.
- Step 22: A K5 runbook for client Business Profiles that applies only to face-to-face businesses, with a scheduled NAP audit.. Proposed piece: K5 client runbook: face to face yes or no recorded at the brief; if yes, one service-area profile with the address hidden and the client adds us as manager; NAP audit monthly. Check: the NAP audit route reports zero mismatches for the client.
- Step 23: K1 for client domains: the Bing Webmaster client and the IndexNow key file and ping.. Proposed piece: K1 (finish): Bing AddSite, VerifySite and SubmitFeed client; IndexNow key file and ping on publish. Check: GSC and Bing report the sitemap submitted and an IndexNow POST returns 200 or 202.
- Step 24: K2: the analytics.edit scope, GA4 property creation and data pull, tracking plan and consent defaults; F2 Connect Google open since 06/07/2026.. Proposed piece: K2 (finish) plus Phill's F2 click. Check: the GA4 Data API returns a report for the client property and a test generate_lead event appears in DebugView.
- Step 25: A client lead view and one email to the client per lead; a production site key for the chat agent (F9).. Proposed piece: L08-client-leads-view (new): client-site forms post to our CRM tagged with the client id; the client sees leads in the portal and gets one email per lead. Check: a canary form on the client staging site creates one tagged lead and one client email.
- Step 26: A go-live rule for client sites and one settled production-deploy rule.. Proposed piece: L10-client-site-go-live-authority (rule): the client's written approval and Phill's production yes are recorded before DNS cut-over, and the deploy job fails closed without both. Check: a cut-over attempt without both records is refused.
- Step 27: A post-launch smoke check, uptime monitor and robots gate per client site, and a rollback rule.. Proposed piece: L09-client-site-smoke-and-uptime (new): page, form-canary, robots and sitemap checks after cut-over, plus an uptime monitor with alerts. Check: the monitor reports up, and a planted robots 'Disallow: /' turns the gate red.
- Step 28: A handover pack: ownership of domain, content, data and code; logins by role; what care covers; how to leave.. Proposed piece: L08-handover-pack (new): an ownership statement approved by Phill, a login list, the care scope and exit and data-return steps, with a signed receipt. Check: a signed handover receipt is stored on the client record.
- Step 29: The K14 monthly report and the before and after scores promised on /grow.. Proposed piece: K14 report-as-code plus L11-before-after-scores: a monthly report with GA4, Search Console, speed and AI-visibility scores against the step 5 baseline, with missing sources shown as unavailable. Check: the report renders for a test client and a disconnected source shows 'unavailable', not zero.
- Step 30: Handling of the monthly fee, failed payments, cancellations and refunds.. Proposed piece: L08-renewals (build): handlers for invoice.payment_failed and customer.subscription.deleted that alert Phill and email the client, plus a refund rule in the terms. Check: a test-mode failed invoice produces one alert and one client email.

## Problems the critic found

- {"journey": "J1", "steps": [3, 4, 5, 7, 8, 9, 10, 11, 12, 13, 14, 16, 17, 18, 20, 21, 23, 24, 25, 26, 27, 28, 29, 30], "problem": "check is 'NONE' at a handover", "detail": "24 of 30 steps carry no check; the charter requires a check at every handover. Each step does name pieces that exist."}
- {"journey": "J2", "steps": [3, 4, 8, 9, 12, 13, 15, 17, 26, 28, 29, 30], "problem": "check is 'NONE' at a handover", "detail": "12 of 30 steps carry no check."}
- {"journey": "J3", "steps": [4, 5, 9, 11, 12, 13, 15, 16, 17, 18, 19, 22, 23, 26, 27], "problem": "check is 'NONE' at a handover", "detail": "15 of 30 steps carry no check, including every step after payment (12 to 19)."}
- {"journey": "J1", "steps": [1, 3, 4, 5, 8, 9, 25, 27, 28], "problem": "gap proposes a piece id that is not a register entry", "detail": "L06-public-front-door, L06-lead-capture-canary, L06-new-lead-alert, L06-first-reply-and-audit, L08-sow-website-template, L10-sow-approval-card, L08-client-leads-view, L09-client-site-smoke-and-uptime, L08-handover-pack. Written as missing_entries where no equivalent exists."}
- {"journey": "J2", "steps": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 24, 25, 27, 28, 29, 30], "problem": "gap proposes a piece id that is not a register entry", "detail": "29 ids (L01-update-rate-card, L04-client-claims-ledger, L06-update-*, L07-*, L08-update-*, L09-client-site-*, L10-*). Written as missing_entries where no equivalent exists."}
- {"journey": "J3", "steps": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30], "problem": "gaps carry no piece ids at all", "detail": "All 30 J3 gaps describe the proposed piece in prose ('L05 cards-strip component', 'Paid-order alert') with no id, so they cannot be traced to or from the register."}
- {"journey": "J1,J2", "steps": [4, 5, 3, 8, 12, 11, 13, 6, 1, 15], "problem": "proposed id duplicates an existing entry under a different name (id drift)", "detail": "L06-new-lead-alert vs L06-founder-new-lead-alert; L06-first-reply-and-audit vs L06-follow-up-email-to-lead and L06-free-audit-delivery; L09-new-request-alert vs L09-new-lead-alert; L08-client-access-checklist vs L08-client-access-grants; L08-esign-method vs L08-contract-signature; L08-update-terms-and-refund-rule vs L08-client-terms; L08-update-payment-link vs L08-deposit-payment-link; L08-update-brief-form vs L08-project-brief-capture; L06-update-offer-section vs L06-website-update-offer; L06-update-payment-notice vs L06-payment-receipt-and-founder-notice. Also L06-founder-new-lead-alert, L07-crm-new-lead-alert, L08-new-enquiry-alert and L09-new-lead-alert are four entries for one alert."}
- {"journey": "J1,J3", "steps": [1, 3, 28], "problem": "step status 'known' on a step whose own check text shows the path failing", "detail": "J1 step 1 is 'known' while its check records / answering 307 to the login and the sitemap omitting /grow; J3 steps 3 and 28 are 'known' for a redirect to the login. The step status vocabulary (known = state known, or known = works) is not defined in the journey files."}

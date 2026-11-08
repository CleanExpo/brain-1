---
type: wiki
updated: 2026-10-24
---

# Website OS customer journey J2: 2 An existing customer buys an update to their website (2026-10-24)

Part of [[website-os-piece-register-2026-10-24]]. Every handover is its own step with its own check. A step marked unknown has no piece or no check behind it yet; the purchase it belongs to is shown as coming, not sold, until it is known.

Counts: 30 steps; unknown 11; piece ids named that do not exist in the register: 0.

## Steps

### Step 1: Existing customer looks for how to buy a website update (customer; unknown)

- Pieces: L01-offer-website-update, L06-website-update-offer, L02-subpillar-managed-updates, L04-rule-advertise-only-shipped, L10-advertised-equals-shipped
- Check: curl -s https://unite-group.in/grow must contain a website-update offer with its price and scope, and the form's 'Interested in' list must include it (or show a 'coming' label until Phill prices it). Grounded 2026-10-24: /grow answered 200 and lists three packages (Local Growth, Website + Found, Lead Machine); 'website update', 'redesign', 'managed update' and 'coming' each occur 0 times; the 'Interested in' options are Not sure yet, Local Growth, Website + Found and Lead Machine — curl -s https://unite-group.in/grow (live 2026-10-24). Grounded 2026-10-24: /experience/managed-updates answered 307 to /auth/login — curl -s -D https://unite-group.in/experience/managed-updates (live 2026-10-24).
- Owner: Phill: define the update offer (what an update includes, fixed tiers, price and GST wording), because prices and what we sell are his decisions; until then the charter says the purchase is shown as coming, not sold
- Customer sees: No update offer anywhere. Grounded 2026-10-24: the bare domain https://unite-group.in/ answers 307 to /auth/login, so a customer who types the domain meets a login page — curl -s -D https://unite-group.in/ (live 2026-10-24). Grounded 2026-10-24: the nearest match on /grow is 'Website + Found' ($2,495 setup plus $497 a month, prices in AUD excluding GST), which lists '5-page website with chat and lead capture, hosting and care' but never says what an update or 'care' includes — https://unite-group.in/grow and apps/web/src/app/grow/packages.ts, GitHub CleanExpo/Unite-Group at 2bfd888ef (2026-10-23).
- Failure path: Fails today for every customer: they find no update offer, so they email, use the free-audit form, or leave, and nothing records the lost request. The charter rule applies: an unknown step means the purchase is shown as coming. Order of repair: Phill prices the offer, the agent adds it to /grow or labels it coming, the claims gate checks the words, Phill merges.

### Step 2: Customer sends the update request (handover: customer to us) (customer; partial)

- Pieces: L06-api-leads-route, L07-crm-lead-capture-api, L06-crm-leads-table, L01-contact-channel, L06-contact-mailbox, L07-inbound-business-email, L08-support-channel
- Check: A controlled test request that Phill approves (a production write, the same kind of founder step as FOUNDER-QUEUE F10) creates exactly one new crm_leads row with source 'website_form' (read-only count before and after), and a test email to contact@unite-group.in is seen by a named person within one business day. Not run in this pass: forms may not be submitted. Grounded 2026-10-24: the /grow form posts JSON to /api/leads and shows 'Thanks, we have your details.' on success — apps/web/src/app/grow/lead-form.tsx lines 12-58, GitHub CleanExpo/Unite-Group at 2bfd888ef (2026-10-23). Grounded 2026-10-24: the route inserts into crm_leads with the service-role client and answers 500 'Lead capture unavailable' when FOUNDER_USER_ID is missing — /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/website-os/leads-route-2bfd888ef.ts (2026-10-23). Grounded 2026-10-24: unite-group.in MX is '1 smtp.google.com.' — dig +short MX unite-group.in (live 2026-10-24).
- Owner: agent
- Customer sees: On the form: 'Thanks, we have your details. We will email you your free AI-visibility audit and the next steps.' This is wording for a new audit lead, not an update request, and the form has no existing-customer or update choice. Grounded 2026-10-24: thank-you text and form fields — apps/web/src/app/grow/lead-form.tsx lines 17-27 and 57-58, GitHub CleanExpo/Unite-Group at 2bfd888ef (2026-10-23). By email to contact@unite-group.in: no automatic reply (see step 5).
- Failure path: If /api/leads fails, the form shows the route's error text or 'Could not reach us. Check your connection and try again.' (lead-form.tsx lines 47-50). If it works, the request lands in crm_leads as a new lead, mixed with audit leads, with no update type. An email to contact@ depends on someone reading the Google mailbox, and its owner is not recorded (register L07-inbound-business-email partial, 2026-10-24).

### Step 3: A person is told the request arrived (handover: system to us) (system; unknown)

- Pieces: L06-founder-new-lead-alert, L07-crm-new-lead-alert, L09-new-lead-alert, L09-notify-alert-channel, L06-founder-leads-inbox
- Check: NONE
- Owner: agent
- Customer sees: Nothing; they wait with no reply. Grounded 2026-10-24: the leads route writes crm_leads, agent_actions and, only when a drip_campaign_id is sent, drip_enrollments; it sends no email, Slack or other alert — /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/website-os/leads-route-2bfd888ef.ts (2026-10-23). Grounded 2026-10-24: the register records SLACK_WEBHOOK_URL as missing and user_settings with 0 rows, so the shared alert channel has nowhere to send — /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/website-os/register/L09-operations.json, L09-notify-alert-channel (2026-10-24).
- Failure path: The request sits unseen in crm_leads until someone opens the CRM. The customer chases by email or gives up, and the first sign of failure is a lost customer. Push alerts need Phill to choose the channel and supply its credential (secrets); an in-app founder inbox needs no secret and can come first.

### Step 4: Request matched to the existing client and logged as an update job (agent; partial)

- Pieces: L08-client-record, L08-client-lifecycle-status, L08-support-triage, L06-lead-states-and-conversion, L08-delivery-tracker-linear
- Check: NONE
- Owner: agent
- Customer sees: Nothing yet. Grounded 2026-10-24: the register records nexus_clients with 3 rows that the app never reads, support_tickets with 0 rows and the support triage script as synthetic, so an existing customer's request cannot be linked to their record — /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/website-os/register/L08-client-management.json, L08-client-record and L08-support-triage (2026-10-24).
- Failure path: An existing customer is handled as a brand-new lead and may be sent the free-audit reply; their site history, approver and access details are looked up by hand or not at all, so requests are double-handled or dropped.

### Step 5: Acknowledgement with a reply time sent to the customer (handover: us to customer) (agent; unknown)

- Pieces: L06-follow-up-email-to-lead, L04-follow-up-email-copy, L07-sendgrid-email-sending, L07-email-domain-authentication, L08-client-email-identity, L08-support-channel
- Check: dig +short TXT unite-group.in must include one v=spf1 record and dig +short TXT _dmarc.unite-group.in must not be p=none; then a test acknowledgement to a controlled inbox must arrive with SPF and DKIM pass. Grounded 2026-10-24: unite-group.in publishes 0 v=spf1 records (its only TXT record is a google-site-verification) and DMARC is 'v=DMARC1; p=none;' — dig +short TXT unite-group.in and dig +short TXT _dmarc.unite-group.in (live 2026-10-24).
- Owner: agent
- Customer sees: No acknowledgement: the register finds no template, sender or owner for a follow-up email (/private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/website-os/register/L06-funnel.json, L06-follow-up-email-to-lead, 2026-10-24). A reply typed by hand from contact@ leaves a domain with no SPF record (dig above), which mail filters commonly treat as suspect (model knowledge, unverified).
- Failure path: The customer does not know whether we received the request. Repair: the agent writes the template, sender and reply-time promise; Phill adds the SPF and DKIM records, because DNS is an account action.

### Step 6: Customer gives the brief: pages, change wanted, content, deadline, approver (handover: customer to us) (customer; unknown)

- Pieces: L08-project-brief-capture, L08-client-portal, L03-client-site-design-kit
- Check: curl -s -o /dev/null -w '%{http_code}' https://unite-group.in/clients/<slug>/discovery must print 200 for the invited customer, and the saved brief must be readable afterwards. Grounded 2026-10-24: /clients/test-slug/discovery answered 307 to /auth/login?redirectTo=%2Fclients%2Ftest-slug%2Fdiscovery — curl -s -D https://unite-group.in/clients/test-slug/discovery (live 2026-10-24).
- Owner: agent
- Customer sees: If sent the discovery link, a login page they have no account for (Grounded 2026-10-24: 307 to /auth/login — curl -s -D https://unite-group.in/clients/test-slug/discovery (live 2026-10-24)). Otherwise an email thread with no fixed questions.
- Failure path: The brief arrives in pieces by email; missing content or an unnamed approver surfaces mid-build, causing rework and disputes about what was asked for.

### Step 7: Before snapshot of every page in scope (agent; partial)

- Pieces: L05-browser-check-real-page, L11-client-site-measurement-kit, L11-before-after-scores
- Check: bash /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/website-os/l05-measure.sh run against each customer URL in scope prints LCP, CLS, JS bytes, landmarks and console errors; that output and a full-page screenshot are stored with the date before any change. Grounded 2026-10-24: the script exists (1,124 bytes, 24/10/2026) but lives in a scratchpad that is cleared on restart, and the register records it was run by hand once, on our own pages only — ls /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/website-os and /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/website-os/register/L05-front-end.json, L05-browser-check-real-page (2026-10-24).
- Owner: agent
- Customer sees: Nothing at this step; the comparison is promised later. Grounded 2026-10-24: /grow promises 'Before and after speed and visibility scores' and 'Every month you see before and after screenshots and scores, not claims.' — curl -s https://unite-group.in/grow (live 2026-10-24).
- Failure path: With no stored before capture there is nothing to compare after release: the promised before-and-after cannot be produced, and a regression on the customer's page cannot be proven or confidently undone.

### Step 8: Customer grants access to the site, host and domain (handover: customer to us) (customer; unknown)

- Pieces: L08-client-access-grants, L10-client-account-access-custody, L09-client-site-hosting-pipeline
- Check: NONE
- Owner: Phill: rule how customer access is granted, held and removed (delegated user access in the customer's own accounts, never shared passwords, recorded by location only), because accounts and credentials are his
- Customer sees: No instructions on how to give access. Grounded 2026-10-24: the register finds no procedure, form or store for client access — /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/website-os/register/L08-client-management.json, L08-client-access-grants (2026-10-24). Grounded 2026-10-24: the website-update kit K8 lists 'domains' and 'hosting' only as inputs — /Users/phillmcgurk/.claude-worktrees/syn-1070/lib/kits/catalogue.ts line 575 (2026-10-23).
- Failure path: The customer emails a password, or the job stalls waiting for access. A password left in email or chat is an exposure with no record of who holds it and no step that removes it at close-out.

### Step 9: Scope and quote drafted from the brief (agent; partial)

- Pieces: L08-scope-and-quote-sow, L08-change-requests, L01-offer-website-update, L01-price-display-gst-rule, L04-price-gst-abn-wording
- Check: NONE
- Owner: agent
- Customer sees: Nothing yet. Grounded 2026-10-24: the sow-draft skill marks every fee '$<TBD>' for Phill and says 'NEVER invent dollar amounts' — /Users/phillmcgurk/.claude/skills/sow-draft/SKILL.md lines 38 and 59 (2026-07-13). Grounded 2026-10-24: the only change rate on record is CCW's: 2 to 8 hour changes by mini-SOW at $280 AUD an hour, GST exclusive — /Users/phillmcgurk/2nd Brain/2nd Brain/Wiki/ccw-sow-v1.2-client.md line 144 (2026-06-25).
- Failure path: No update template or rate card exists, so each quote is improvised. The register also records that the skill's output folder does not exist and the portal provisioner looks for a different file name, so a drafted SOW may not be found by the next step (/private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/website-os/register/L08-client-management.json, L08-scope-and-quote-sow, 2026-10-24).

### Step 10: Phill sets the price and approves the quote (handover: agent to Phill) (Phill; partial)

- Pieces: L10-founder-queue, L10-phill-only-steps-register, L10-legal-tax-and-merchant-authority, L01-offer-website-update
- Check: The price decision is recorded with a date before the quote leaves: a FOUNDER-QUEUE.md row moved to Resolved with Phill's decision text, or a dated approval line in the SOW with no '$<TBD>' left. Grounded 2026-10-24: FOUNDER-QUEUE.md holds open rows F1 to F7, P9 and F9 to F11 and no website-update price row — FOUNDER-QUEUE.md, GitHub CleanExpo/Unite-Group at 2bfd888ef (2026-10-23).
- Owner: Phill: set the update price (or approve a rate card once) and approve each quote, because prices are money decisions
- Customer sees: Waiting, with no status to look at. Grounded 2026-10-24: the client portal answers 307 to /auth/login — curl -s -D https://unite-group.in/clients/bulcs-holdings (live 2026-10-24).
- Failure path: The quote waits on Phill with no clock. Grounded 2026-10-24: FOUNDER-QUEUE.md says 'Latency here is the most expensive thing in the build', and F2, opened 2026-07-06, is still open — FOUNDER-QUEUE.md, GitHub CleanExpo/Unite-Group at 2bfd888ef (2026-10-23). A rate card decided once would remove this wait for small updates.

### Step 11: Quote and terms sent to the customer (handover: us to customer) (agent; partial)

- Pieces: L08-client-terms, L01-grow-contract-terms, L08-refunds, L08-provider-abn-gst, L01-company-abn-display, L01-gst-registration-unite-group-nexus, L01-legal-entity-site-seller, L04-price-gst-abn-wording, L08-client-email-identity
- Check: The quote names Unite-Group Nexus Pty Ltd, ABN 95 691 477 844 and GST registration, shows the price excluding and including GST, and links terms with a refund and cancellation rule; and the site does not contradict it: curl -s https://unite-group.in/grow | grep -c 'ABN pending' must print 0 and the terms page must mention refunds. Grounded 2026-10-24: 'ABN pending' appears 2 times in /grow (footer 'Unite-Group Nexus Pty Ltd · ABN pending') and the page says 'Prices in AUD, excluding GST.' — curl -s https://unite-group.in/grow (live 2026-10-24). Grounded 2026-10-24: /terms-of-service answered 200 with 0 mentions of 'refund' or 'cancel' — curl -s https://unite-group.in/terms-of-service (live 2026-10-24).
- Owner: Phill: approve the quote, the terms and the ABN wording before anything is sent, because price and legal terms are his
- Customer sees: A quote from the sow-draft template states ABN 95 691 477 844 (Grounded 2026-10-24: /Users/phillmcgurk/.claude/skills/sow-draft/SKILL.md line 25 (2026-07-13)) while our own site footer says 'ABN pending' (curl above), a mismatch a careful customer will notice. No refund or cancellation rule exists to show them.
- Failure path: Without terms the customer accepts an open-ended scope, and a dispute has no written rule to fall back on. If the quote email leaves from the unauthenticated domain it may not arrive (step 5).

### Step 12: Customer accepts and signs the scope (handover: customer to us) (customer; unknown)

- Pieces: L08-contract-signature, L10-client-approval-rights
- Check: NONE
- Owner: Phill: choose the signing method and countersign, because a contract binds the company
- Customer sees: No signing link or acceptance page. Grounded 2026-10-24: the register records no e-signature method — /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/website-os/register/L08-client-management.json, L08-contract-signature (2026-10-24). Grounded 2026-10-24: the CCW SOW makes counter-signed acceptance the trigger for billing — /Users/phillmcgurk/2nd Brain/2nd Brain/Wiki/ccw-sow-v1.2-client.md line 227 (2026-06-25).
- Failure path: Work starts on an email 'yes' or not at all. Without a signed scope, change requests and refunds have no agreed baseline.

### Step 13: Customer pays for the update (handover: customer to us, money) (customer; partial)

- Pieces: L08-deposit-payment-link, L07-stripe-grow-payment-links, L06-grow-pay-buttons, L10-legal-tax-and-merchant-authority, L10-founder-queue
- Check: NONE
- Owner: Phill: create the payment link or invoice for the approved amount in the Stripe account he uses for website work, because money and accounts are his
- Customer sees: No way to pay online today. Grounded 2026-10-24: /grow contains 0 buy.stripe.com links — curl -s https://unite-group.in/grow (live 2026-10-24). Grounded 2026-10-24: FOUNDER-QUEUE F7 'Stripe connection' is open (opened 2026-08-16) and 'Blocks paying customers directly' — FOUNDER-QUEUE.md, GitHub CleanExpo/Unite-Group at 2bfd888ef (2026-10-23). Grounded 2026-10-24: the stripe-milestone-invoice skill creates a deposit Payment Link only after Phill confirms and must not send the email automatically — /Users/phillmcgurk/.claude/skills/stripe-milestone-invoice/SKILL.md (2026-07-13).
- Failure path: The customer cannot pay, or pays by bank transfer that nothing matches to the job. The register also records that the skill's database back-fill writes a plan value the live check rejects, so even a paid deposit would fail to update the client record (/private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/website-os/register/L08-client-management.json, L08-deposit-payment-link, 2026-10-24).

### Step 14: Payment event reaches our system (handover: Stripe to system) (system; partial)

- Pieces: L07-stripe-webhook-ledger, L08-payment-to-onboarding-trigger
- Check: Read-only: select count(*), max(received_at) from stripe_events for the update's checkout or invoice event must show it within a minute of payment, and the update job must move to paid. Grounded 2026-10-24: POST /api/webhooks/stripe verifies the signature and stores each event in stripe_events, and its header says 'NO domain dispatch yet' — apps/web/src/app/api/webhooks/stripe/route.ts lines 1-7 and 41-48, GitHub CleanExpo/Unite-Group at 2bfd888ef (2026-10-23).
- Owner: agent
- Customer sees: Only what Stripe shows at checkout. Grounded 2026-10-24: the register records 23 live events from 15/05/2026 to 14/10/2026 and never a checkout.session event — /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/website-os/register/L07-back-end-connections.json, L07-stripe-webhook-ledger (2026-10-24).
- Failure path: The event is stored but nothing acts on it, so the job does not start and nobody is told. If STRIPE_WEBHOOK_SECRET is unset the route answers 503 'webhook not configured' (route.ts lines 19-23) and the payment is never recorded on our side.

### Step 15: Receipt to the customer and payment notice to Phill (handover: system to customer and Phill) (system; unknown)

- Pieces: L06-payment-receipt-and-founder-notice, L09-notify-alert-channel, L08-client-email-identity
- Check: NONE
- Owner: agent
- Customer sees: No message from us confirming the job has started. Whether Stripe itself emails a receipt depends on account settings nobody has read (/private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/website-os/register/L06-funnel.json, L06-payment-receipt-and-founder-notice, unknown, 2026-10-24).
- Failure path: Phill learns of a payment only by opening Stripe, and the customer gets no start date, so a paid job can sit idle.

### Step 16: Update job opened with a locked Done contract for this change (agent; partial)

- Pieces: L08-delivery-tracker-linear, L10-done-gate, L10-done-contract-website-build, L10-one-change-path, L11-register-read-and-write-back-rule
- Check: python3 ~/.claude/skills/done-harness/scripts/donectl.py status, run in the change's worktree, reports a locked contract whose criteria name the customer URLs, the approved change and the live check. Grounded 2026-10-24: donectl.py exists (73,832 bytes, 23/10/2026) — ls -la /Users/phillmcgurk/.claude/skills/done-harness/scripts/donectl.py (2026-10-23). Grounded 2026-10-24: the register finds no Done contract for a website build — /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/website-os/register/L10-governance.json, L10-done-contract-website-build (2026-10-24).
- Owner: agent
- Customer sees: Nothing. Grounded 2026-10-24: both progress channels are dead ends: the portal answers 307 to /auth/login — curl -s -D https://unite-group.in/clients/bulcs-holdings (live 2026-10-24); the register records the proof-video enqueue answering 501 — /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/website-os/register/L08-client-management.json, L08-progress-updates (2026-10-24).
- Failure path: Without a locked contract, done is whatever the builder says. The register records a fixed 14-day tracker target, and Linear automation waits on FOUNDER-QUEUE F5 (LINEAR_API_KEY to prod, open), so dates are not tied to the scope.

### Step 17: Change built on a branch in the customer's site source (agent; unknown)

- Pieces: L08-website-update-delivery, L09-client-site-hosting-pipeline, L08-website-delivery-handover, L03-client-site-design-kit, L03-approved-design-baseline
- Check: NONE
- Owner: agent
- Customer sees: Nothing. Grounded 2026-10-24: the website-update kit K8 covers only meta, headings, internal links and alt text, lists its live-site executor as missing ('Depends on the K7 deploy path') and its verifier as 'to-build' — /Users/phillmcgurk/.claude-worktrees/syn-1070/lib/kits/catalogue.ts lines 570-596 (2026-10-23). Grounded 2026-10-24: K7's repo writer is 'hardcoded to the Disaster Recovery repo', and its planned generalisation names only CleanExpo/CARSI and CleanExpo/RestoreAssist with hosting on DigitalOcean App Platform (founder 22/10/2026) — /Users/phillmcgurk/.claude-worktrees/syn-1070/lib/kits/catalogue.ts lines 527-545 (2026-10-23). The lines read do not extend this to an outside customer's site.
- Failure path: No path exists to change a customer's site: no repo access, no host, no CMS route. For a site on WordPress or a page builder there is no staging copy or backup step, so a change would be an edit to the live site with nothing to restore from (inference from the absent pieces). New pages, new offers and redesigns are outside even the planned K8 scope.

### Step 18: Automated checks run on the change (handover: branch to CI) (system; partial)

- Pieces: L09-monorepo-ci, L05-type-check, L05-lint, L05-vitest-unit-tests, L05-production-build, L05-e2e-playwright, L09-e2e-pre-merge-environment, L05-accessibility-checks
- Check: On the repository that holds the site, every required check passes on the exact head before merge. Grounded 2026-10-24: CleanExpo/Unite-Group main requires 10 contexts, including 'apps/web — lint, type-check, test, build', 'apps/web — Playwright E2E', 'gitleaks — secret scan (git commits)' and 'nexus/release-receipt', with strict false and enforce_admins true — gh api repos/CleanExpo/Unite-Group/branches/main/protection (live 2026-10-24). No customer-site repository exists to carry any check (step 17).
- Owner: agent
- Customer sees: Nothing.
- Failure path: On our own repository a red check blocks the merge, yet the register records Vercel building main READY at f967ab68d while CI was red, so a red commit can still produce a production deployment (/private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/website-os/register/L09-operations.json, L09-monorepo-ci, 2026-10-24). For a customer site nothing checks the change, and no automated accessibility check runs anywhere (L05-accessibility-checks partial).

### Step 19: Words and claims checked before anything is shown (claims, voice, Australian English, no emoji) (agent; partial)

- Pieces: L04-claim-verifier-gate, L04-claims-ledger, L01-claims-ledger, L04-voice-gate, L04-rule-australian-english, L04-rule-no-emoji, L10-claims-and-publish-gate
- Check: The claim-verifier skill returns a frozen Substantiation Ledger, not a cut-list and BLOCK, for every changed sentence on the customer's page. Grounded 2026-10-24: claim-verifier is a skill procedure ('Runnable cite-or-cut gate for FINISHED Nexus copy'), not a script in CI — /Users/phillmcgurk/.claude/skills/claim-verifier/SKILL.md lines 1-12 (2026-10-11). Grounded 2026-10-24: the register records verified-claims.json as empty — /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/website-os/register/L04-content.json, L04-claims-ledger (2026-10-24).
- Owner: agent
- Customer sees: Nothing, unless a claim slips through; then an unsupported claim appears on their own site under their name.
- Failure path: With no claims ledger for the customer's business, every claim is sourced by hand, and a missed one is an Australian Consumer Law exposure for the customer and for us. Grounded 2026-10-24: the kits name 'ACL s18/s29' for on-page claims — /Users/phillmcgurk/.claude-worktrees/syn-1070/lib/kits/catalogue.ts lines 550 and 599 (2026-10-23).

### Step 20: Preview of the change shared with the customer (handover: us to customer) (agent; partial)

- Pieces: L09-preview-deployments, L08-client-portal, L08-progress-updates
- Check: The customer opens a preview link without a Vercel or Unite-Group login and sees the change on a copy of their site. Grounded 2026-10-24: the live deployment URL answered 302 to https://vercel.com/sso-api — curl -s -D https://unite-group-1tgmwxx7y-unite-group.vercel.app/grow (live 2026-10-24). Grounded 2026-10-24: /clients/bulcs-holdings answered 307 to /auth/login — curl -s -D https://unite-group.in/clients/bulcs-holdings (live 2026-10-24).
- Owner: Phill: choose how customers may open a preview (an expiring share link or a public preview domain), because deployment protection and domains are console settings
- Customer sees: A Vercel sign-in page or our login page, never the preview (curl results above).
- Failure path: The customer cannot see the change before it goes live, so their first look is the live site. Screenshots by email are the only fallback, and they cannot be tied to the exact build.

### Step 21: Independent review at the exact commit (handover: builder to reviewer) (agent; partial)

- Pieces: L10-independent-review-lane, L09-release-receipt, L10-release-gate-hook, L10-release-receipt-status-context
- Check: Before merge, the PR head's nexus/release-receipt status is success and names a reviewer other than the builder. Grounded 2026-10-24: nexus/release-receipt is one of the 10 required contexts on CleanExpo/Unite-Group main — gh api repos/CleanExpo/Unite-Group/branches/main/protection (live 2026-10-24). Grounded 2026-10-24: the release gate requires a second reviewer with fresh context, never the implementing model — /Users/phillmcgurk/.claude/skills/pr-release-gate/SKILL.md line 56 (2026-10-16).
- Owner: agent
- Customer sees: Nothing.
- Failure path: The register records that the status context has no app binding, so any poster with status rights could satisfy it, and that reviewer sign-in was never probed (/private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/website-os/register/L09-operations.json, L09-release-receipt; L10-governance.json, L10-independent-review-lane, 2026-10-24). A customer-site repository would have no release gate at all.

### Step 22: Customer approves the exact build (handover: customer to us) (customer; partial)

- Pieces: L08-design-approval, L10-client-approval-rights, L03-approved-design-baseline
- Check: curl -s -o /dev/null -w '%{http_code}' https://unite-group.in/clients/<slug>/approvals/<token> prints 200, and an approval writes status, responded_at and signature_hash tied to the commit SHA being released. Grounded 2026-10-24: /clients/ccw/approvals/test-token answered 307 to /auth/login — curl -s -D https://unite-group.in/clients/ccw/approvals/test-token (live 2026-10-24).
- Owner: Phill: decide how a customer approves a build (the client-portal decision), because it changes what production serves; the agent then builds it with expiry and signature tests
- Customer sees: A login page instead of an approve button (curl above). Grounded 2026-10-24: the only written approval promise, in the CCW SOW, is Approve, Request changes or Reject at unite-group.in/clients/ccw/approvals/{token} within 5 business days, with silent acceptance after that — /Users/phillmcgurk/2nd Brain/2nd Brain/Wiki/ccw-sow-v1.2-client.md lines 125-129 (2026-06-25).
- Failure path: Approval falls back to an email 'looks good' that is not tied to a build. The register records that the only approval request ever issued (ccw-crm, 13/06/2026) expired unanswered on 27/06/2026 (/private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/website-os/register/L08-client-management.json, L08-design-approval, 2026-10-24). Copying silent acceptance into update terms would let work go live that the customer never saw (inference).

### Step 23: Merge of the approved change (handover: us to Phill) (Phill; partial)

- Pieces: L10-merge-authority, L10-github-branch-protection, L09-main-branch-protection, L10-release-gate-hook, L10-ug-autonomy-001-auto-merge
- Check: The merge happens only on a head with every required context green and a valid release receipt. Grounded 2026-10-24: main protection requires 10 contexts, requires no human review ('none'), has strict false and enforce_admins true — gh api repos/CleanExpo/Unite-Group/branches/main/protection (live 2026-10-24).
- Owner: Phill: merge, because the charter keeps merge with him ('Merge, production, spend, secrets and accounts stay with Phill', charter section 6, 24/10/2026)
- Customer sees: Nothing.
- Failure path: Merge authority is in conflict: the register records that 03/10/2026 texts pre-approve agent merges after green checks while the 24/10/2026 charter keeps merge with Phill, and GitHub requires no human approval (/private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/website-os/register/L10-governance.json, L10-merge-authority, 2026-10-24). For a customer-site repository no protection exists at all.

### Step 24: Production build after merge (handover: GitHub to the host) (system; partial)

- Pieces: L09-vercel-production-build-on-merge, L07-vercel-production-deployment, L09-env-validation-gates, L09-production-environment, L09-health-endpoint
- Check: The host shows a READY production build for the exact merge SHA, and the site's health URL reports that SHA. Grounded 2026-10-24: unite-group.in points at dpl_E6hvhkwNGADKgQ4fMfLzKTdT91NU and main on GitHub is 2bfd888ef3717546d0e0780c2463ef371e31b97c (committed 2026-10-23T04:32:51Z) — Vercel get_alias unite-group.in and gh api repos/CleanExpo/Unite-Group/commits/main (live 2026-10-24). Grounded 2026-10-24: /api/health answers 200 with status, timestamp, connections and integrations but no build SHA — curl -s https://unite-group.in/api/health (live 2026-10-24).
- Owner: agent
- Customer sees: Nothing yet, provided automatic domain assignment is still off. Grounded 2026-10-24: RELEASE-CANARY.md says autoAssignCustomDomains was set to false on 27/09/2026, so a merge builds but does not move the live domain — apps/web/docs/RELEASE-CANARY.md, GitHub CleanExpo/Unite-Group at 2bfd888ef (2026-10-23). The live setting value was not read in this pass.
- Failure path: A build can be READY while CI was red (step 18). Because the health URL does not report the SHA, nobody can prove from outside which commit is live. For a customer site no host or build path exists (step 17).

### Step 25: Phill promotes the approved build to live (handover: us to production) (Phill; partial)

- Pieces: L09-promote-to-production, L10-production-deploy-authority, L10-client-site-go-live-authority, L09-release-canary
- Check: Vercel get_alias for the live domain shows the previous deployment until the promote and the approved one after it, and the promote is recorded (who, when, SHA, customer approval). Grounded 2026-10-24: the unite-group.in alias was last updated 2026-10-23T04:48:47Z, to dpl_E6hvhkwNGADKgQ4fMfLzKTdT91NU — Vercel get_alias unite-group.in, team_KMZACI5rIltoCRhAtGCXlxUf (live 2026-10-24). Grounded 2026-10-24: RELEASE-CANARY.md: 'The domain moves only when someone promotes that deployment.' — apps/web/docs/RELEASE-CANARY.md, GitHub CleanExpo/Unite-Group at 2bfd888ef (2026-10-23).
- Owner: Phill: promote to production only after the customer's written approval of that build, because production is his
- Customer sees: Their live page changes at the moment of the promote, with no message from us (step 29).
- Failure path: No rule says when a customer site may go live (/private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/website-os/register/L10-governance.json, L10-client-site-go-live-authority, unknown, 2026-10-24), and the register records that who promoted on 23/10/2026 was not read, so there is no release record to audit a customer change against.

### Step 26: Live-page check against the before snapshot (agent; unknown)

- Pieces: L09-post-promote-smoke-check, L05-browser-check-real-page, L11-before-after-scores, L09-uptime-monitor
- Check: NONE
- Owner: agent
- Customer sees: If the change broke their page, they find out first. Grounded 2026-10-24: the register finds no post-promote smoke check and no uptime monitor — /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/website-os/register/L09-operations.json, L09-post-promote-smoke-check and L09-uptime-monitor (2026-10-24).
- Failure path: A broken page stays live until the customer, or one of their own customers, notices. With no before capture (step 7) and no after capture, 'the update worked' cannot be proven.

### Step 27: Roll back if the live check fails (handover: agent to Phill) (Phill; partial)

- Pieces: L09-rollback-path, L10-emergency-rollback-authority, L09-deploy-event-alerts, L09-supabase-daily-backups
- Check: Vercel list_deployments for the production target shows at least one READY deployment other than the live one with isRollbackCandidate true, and a timed rollback drill on a non-production alias has passed. Grounded 2026-10-24: the register records two READY rollback candidates (builds of f6a691f5c and a07f49a1c) and no drill — /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/website-os/register/L09-operations.json, L09-rollback-path (2026-10-24).
- Owner: Phill: roll back production, because a rollback changes production and no rule yet lets an agent do it unprompted
- Customer sees: The broken page until Phill acts, and no message from us.
- Failure path: No one is named for an emergency rollback (/private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/website-os/register/L10-governance.json, L10-emergency-rollback-authority, unknown, 2026-10-24). The register notes, as model knowledge, that a rollback moves only the domain and does not undo database changes. For a customer site there is no rollback path at all.

### Step 28: Search engines told about changed pages (handover: system to Google and Bing) (system; unknown)

- Pieces: L02-sitemap-xml, L02-indexnow, L07-indexnow, L07-google-search-console, L02-gsc-domain-property
- Check: NONE
- Owner: agent
- Customer sees: Search results keep showing the old page until crawlers return. Grounded 2026-10-24: our own sitemap lists only /, /privacy-policy and /terms-of-service, and / answers 307 to /auth/login — curl -s https://unite-group.in/sitemap.xml and curl -s -D https://unite-group.in/ (live 2026-10-24). Grounded 2026-10-24: the K8 kit describes its SEO enhancement engine as 'only sitemap and indexing run automatically' — /Users/phillmcgurk/.claude-worktrees/syn-1070/lib/kits/catalogue.ts line 580 (2026-10-23). lead: which sites that engine covers, and whether it pings IndexNow, was not checked.
- Failure path: New or changed pages wait for the next crawl, and a new page missing from the sitemap may not be found. The register finds IndexNow not built and the Search Console property not seen (L02-indexnow, L07-google-search-console, 2026-10-24).

### Step 29: Completion report with before-and-after proof (handover: us to customer) (agent; unknown)

- Pieces: L08-monthly-client-report, L11-before-after-scores, L08-client-email-identity, L08-progress-updates
- Check: NONE
- Owner: agent
- Customer sees: No report. Grounded 2026-10-24: /grow promises 'Every month you see before and after screenshots and scores, not claims.' — curl -s https://unite-group.in/grow (live 2026-10-24). Grounded 2026-10-24: the register finds nothing that produces before-and-after scores — /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/website-os/register/L11-growth-loop.json, L11-before-after-scores (2026-10-24).
- Failure path: The customer cannot tell what changed or whether it helped, and a promise on /grow is broken in front of a paying customer.

### Step 30: Close-out and write-back: access removed, status set, follow-up booked, lessons recorded (agent; partial)

- Pieces: L08-client-access-grants, L08-client-lifecycle-status, L08-renewals, L08-feedback-and-consent, L10-rights-and-consent, L11-outcome-note-per-task, L11-post-ship-outcome-14-day, L11-register-read-and-write-back-rule, L11-failure-becomes-rule
- Check: NONE
- Owner: agent
- Customer sees: Nothing closes the job. Grounded 2026-10-24: the vault rule is 'Write-back after every agent task: write or update exactly one Outcome note' — /Users/phillmcgurk/2nd Brain/2nd Brain/CLAUDE.md line 100 (2026-08-17). Grounded 2026-10-24: the register records the 14-day outcome check as not scheduled and no consent capture for feedback or testimonials — /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/website-os/register/L11-growth-loop.json, L11-post-ship-outcome-14-day; L08-client-management.json, L08-feedback-and-consent (2026-10-24).
- Failure path: Delegated access stays open after the job, the client status never moves, any balance invoice is forgotten (money stays with Phill), and the next update starts with no record of this one. Lessons never reach the register, so the same failure repeats.

## Gaps (no piece exists yet)

- Step 1: A defined website-update offer (what an update includes, fixed tiers, price, GST wording, terms) and a public place that shows it or marks it as coming.. Proposed piece: L06-update-offer-section: once Phill prices it, an update section on /grow and a 'Website update' choice in the form's 'Interested in' list, or a 'coming' label until then; check: curl /grow counts the offer text, watched failing first.
- Step 2: An intake for existing customers: the only form is the free-audit lead form, whose thank-you promises an audit and which has no update or existing-customer choice.. Proposed piece: L06-update-request-form: fields for site URL, pages, change wanted, deadline and approver, writing a typed update_request row linked to the client; check: a Phill-approved controlled submission creates one row and shows update-specific thank-you text.
- Step 3: Any alert when a request arrives.. Proposed piece: L09-new-request-alert: one alert per new lead or update request to the channel Phill names (credential recorded by location only), plus a founder inbox view; check: a controlled test raises the alert within 5 minutes, and the check fails when the channel is unset.
- Step 4: A link from an incoming request to the existing client record, and an update job type.. Proposed piece: L08-update-request-ticket: match the request email to nexus_clients and open an update job with states requested, quoted, signed, paid, building, approved, live, closed; check: a fixture request for a known client creates one linked job.
- Step 5: An acknowledgement message, its sender, the stated reply time, and SPF and DKIM for the sending domain.. Proposed piece: L08-update-acknowledgement-email: template, sender and reply-time promise, sent from an authenticated domain after Phill adds the SPF and DKIM records (a DNS account action); check: dig shows v=spf1 and a controlled inbox shows SPF and DKIM pass.
- Step 6: A brief form a customer can open without an account.. Proposed piece: L08-update-brief-form: a signed, expiring link to a form for pages, change wanted, content, deadline and approver; check: a test link returns 200, the saved brief is readable, and an expired link is refused.
- Step 7: A durable before capture for customer pages.. Proposed piece: L08-update-before-snapshot: the measure script committed to a repository, storing a dated screenshot, status code, HTML hash and speed scores per URL in scope; check: the job cannot move to building without a stored capture for every URL.
- Step 8: A procedure for granting, recording and removing customer access.. Proposed piece: L08-client-access-checklist: per host type (Vercel, DigitalOcean, WordPress, page builders, domain registrar), delegated user access in the customer's own account, recorded by location only and removed at close-out; written after Phill rules on custody.
- Step 9: An update SOW template, a rate card and a change rule.. Proposed piece: L08-update-sow-template: scope, exclusions, price lines from the approved rate card, acceptance by build approval, change rate and refund rule, with one SOW home shared with the portal provisioner; check: a draft with any '$<TBD>' left cannot be sent.
- Step 10: A recorded price decision before any quote leaves.. Proposed piece: L01-update-rate-card: fixed prices for small, medium and large updates (excluding and including GST) approved once by Phill and recorded with a date in FOUNDER-QUEUE Resolved; quotes outside the card go to Phill one by one.
- Step 11: Terms with a refund and cancellation rule, and an ABN shown the same way on the site and the quote.. Proposed piece: L08-update-terms-and-refund-rule: terms text Phill approves, linked from every quote, with the footer ABN fixed under L01-company-abn-display; check: curl counts 'ABN pending' at 0 and the terms page mentions refunds.
- Step 12: A signing method.. Proposed piece: L08-esign-method: one signing method Phill chooses, the signed copy stored by location, and the job set to signed; check: a test signature from a controlled inbox records signer, time and document hash.
- Step 13: A payment path for updates.. Proposed piece: L08-update-payment-link: Phill creates a Payment Link or invoice for the approved amount with metadata naming the client and job, linked from the job; check: Phill reads the Stripe dashboard and confirms amount and metadata.
- Step 14: A handler that acts on an update payment.. Proposed piece: L07-stripe-update-payment-handler: on a checkout.session.completed or invoice.paid event carrying update metadata, set the job to paid; tested with a signed fixture event and a red control with a bad signature.
- Step 15: A receipt to the customer and a payment notice to Phill.. Proposed piece: L06-update-payment-notice: on paid, a receipt with a start date to the customer and a one-line notice to Phill's alert channel; check: the fixture paid event produces both messages in a test transport.
- Step 16: A Done contract template for a website update.. Proposed piece: L10-done-contract-website-update: per-job criteria (URLs, approved change, before and after captures, live check output, customer approval bound to the SHA), locked before building starts.
- Step 17: Any path to change a customer's site: repository or CMS access, host, staging and backup. Even the planned K8 kit covers only meta, headings, internal links and alt text.. Proposed piece: L09-client-site-repo-and-ci for sites in git (branch, PR, checks, preview, host build), and L09-client-site-staging-and-backup for WordPress or page-builder sites (full backup and a staging copy before any edit, with a tested restore); both wait on Phill choosing where customer sites live.
- Step 18: Required checks on customer-site repositories.. Proposed piece: L09-client-site-required-checks: build, link check, accessibility check, claims check and secret scan as required statuses on every customer-site repository, each watched failing once.
- Step 19: A per-customer claims ledger and a scripted claims check.. Proposed piece: L04-client-claims-ledger: one substantiation file per customer, read by a scripted claim check in CI that fails on any unsourced claim, with a red control that plants one.
- Step 20: A preview link a customer can open.. Proposed piece: L09-client-preview-share-link: an expiring preview link per build that needs no Vercel or Unite-Group login, recorded on the job; Phill chooses the protection setting.
- Step 21: The release gate on customer-site repositories, and a receipt status that only one poster can set.. Proposed piece: L10-client-repo-release-gate: the same receipt rule installed on each customer-site repository, with the status bound to one app.
- Step 22: Customer approval tied to the exact build.. Proposed piece: L08-build-approval-binding-to-sha: the approval link names the commit SHA and preview URL; approving writes status, responded_at, signature_hash and SHA; a promote is refused when the build differs from the approved SHA.
- Step 24: A health URL that reports the live commit.. Proposed piece: L09-client-site-health-sha: every site, ours and customers', serves its build SHA at a health URL so 'live' can be proven from outside (the Synthex repository's own rule already defines live as /api/health reporting the merge SHA).
- Step 25: A go-live rule for customer sites and a record of each promote.. Proposed piece: L09-promote-ledger: one line per promote (who, when, SHA, customer approval id), plus Phill's go-live rule (customer approval first, then his production yes) recorded in L10-client-site-go-live-authority.
- Step 26: A post-release check of each changed page.. Proposed piece: Fill L09-post-promote-smoke-check: a committed script that, per URL in the job, checks 200, the approved text present and the health SHA equal to the approved SHA, and stores an after capture beside the before capture; red control with a planted wrong SHA.
- Step 27: A rollback rule and a tested rollback for customer sites.. Proposed piece: L09-client-site-rollback-drill: a timed rollback per host type on a non-production alias, plus Phill's rule on who may roll back when the live check fails (L10-emergency-rollback-authority).
- Step 28: Telling search engines about changed pages on a customer site.. Proposed piece: L07-client-site-index-ping: update the customer's sitemap, ping IndexNow and request indexing in the customer's Search Console after each release; check: the sitemap lists the changed URLs and the IndexNow call is accepted.
- Step 29: A completion report.. Proposed piece: L08-update-completion-report: changed URLs, before and after captures and scores, live check output, commit SHA and next steps, sent from the authenticated domain; check: a job cannot close without a sent report.
- Step 30: A close-out procedure.. Proposed piece: L08-update-closeout: revoke delegated access, set the client status, raise any balance invoice for Phill, ask for feedback with explicit consent before any testimonial use, write the Outcome note and register updates, and book the 14-day check.

## Problems the critic found

- {"journey": "J1", "steps": [3, 4, 5, 7, 8, 9, 10, 11, 12, 13, 14, 16, 17, 18, 20, 21, 23, 24, 25, 26, 27, 28, 29, 30], "problem": "check is 'NONE' at a handover", "detail": "24 of 30 steps carry no check; the charter requires a check at every handover. Each step does name pieces that exist."}
- {"journey": "J2", "steps": [3, 4, 8, 9, 12, 13, 15, 17, 26, 28, 29, 30], "problem": "check is 'NONE' at a handover", "detail": "12 of 30 steps carry no check."}
- {"journey": "J3", "steps": [4, 5, 9, 11, 12, 13, 15, 16, 17, 18, 19, 22, 23, 26, 27], "problem": "check is 'NONE' at a handover", "detail": "15 of 30 steps carry no check, including every step after payment (12 to 19)."}
- {"journey": "J1", "steps": [1, 3, 4, 5, 8, 9, 25, 27, 28], "problem": "gap proposes a piece id that is not a register entry", "detail": "L06-public-front-door, L06-lead-capture-canary, L06-new-lead-alert, L06-first-reply-and-audit, L08-sow-website-template, L10-sow-approval-card, L08-client-leads-view, L09-client-site-smoke-and-uptime, L08-handover-pack. Written as missing_entries where no equivalent exists."}
- {"journey": "J2", "steps": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 24, 25, 27, 28, 29, 30], "problem": "gap proposes a piece id that is not a register entry", "detail": "29 ids (L01-update-rate-card, L04-client-claims-ledger, L06-update-*, L07-*, L08-update-*, L09-client-site-*, L10-*). Written as missing_entries where no equivalent exists."}
- {"journey": "J3", "steps": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30], "problem": "gaps carry no piece ids at all", "detail": "All 30 J3 gaps describe the proposed piece in prose ('L05 cards-strip component', 'Paid-order alert') with no id, so they cannot be traced to or from the register."}
- {"journey": "J1,J2", "steps": [4, 5, 3, 8, 12, 11, 13, 6, 1, 15], "problem": "proposed id duplicates an existing entry under a different name (id drift)", "detail": "L06-new-lead-alert vs L06-founder-new-lead-alert; L06-first-reply-and-audit vs L06-follow-up-email-to-lead and L06-free-audit-delivery; L09-new-request-alert vs L09-new-lead-alert; L08-client-access-checklist vs L08-client-access-grants; L08-esign-method vs L08-contract-signature; L08-update-terms-and-refund-rule vs L08-client-terms; L08-update-payment-link vs L08-deposit-payment-link; L08-update-brief-form vs L08-project-brief-capture; L06-update-offer-section vs L06-website-update-offer; L06-update-payment-notice vs L06-payment-receipt-and-founder-notice. Also L06-founder-new-lead-alert, L07-crm-new-lead-alert, L08-new-enquiry-alert and L09-new-lead-alert are four entries for one alert."}
- {"journey": "J1,J3", "steps": [1, 3, 28], "problem": "step status 'known' on a step whose own check text shows the path failing", "detail": "J1 step 1 is 'known' while its check records / answering 307 to the login and the sitemap omitting /grow; J3 steps 3 and 28 are 'known' for a redirect to the login. The step status vocabulary (known = state known, or known = works) is not defined in the journey files."}

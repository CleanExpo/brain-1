---
type: wiki
updated: 2026-10-24
---

# Website OS Piece Register, layer 07: Back end connections (2026-10-24)

Part of [[website-os-piece-register-2026-10-24]] under the [[website-operating-system-charter-2026-10-24]] (the website module of [[nexus-os]]). Written by the register workflow on 2026-10-24 from the research pages and a read-only probe of the Unite-Group home (repo HEAD seen: 2bfd888ef3717546d0e0780c2463ef371e31b97c). Each piece carries the charter's seven fields. A blank field on a known or partial piece is a DEFECT line. An unknown piece on a customer path blocks any claim that the site is ready.

Counts: 39 pieces; known 6, partial 21, unknown 12; unknown on a customer path 7.

## Pieces

### L07-client-site-index-ping: After each client-site release: sitemap update, IndexNow ping and Search Console indexing request (HIGH, unknown, customer path)

- Lives at: Nowhere; K1 is unfinished for client domains
- Purpose: A changed client page should be found; nothing tells Google or Bing.
- State: Unknown on 24/10/2026. Nothing covers client sites. where_looked: register L07-indexnow (unknown, our site), L02-indexnow (unknown), J2 step 28 gap.
- Evidence:
  - Grounded 2026-10-24: J2 gap at step 28 says 'Telling search engines about changed pages on a customer site' and proposes L07-client-site-index-ping; no register entry carries that id — /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/website-os/journeys/J2-customer-buys-website-update.json gaps[step 28] and python3 -I cross-check of the 474 entry ids in /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/website-os/register/L01 to L11 (written 2026-10-24)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: Changed page stays stale in search for weeks
- Customer sees on failure: Pays for an update that search engines do not show.
- Fix or owner: Agent: finish K1 for client domains; Phill: which Google account manages client properties (accounts).
- Depends on: L07-indexnow, L07-google-search-console, L07-bing-webmaster-tools; depended by: L08-update-completion-report, L08-website-delivery-handover
- Note: added by the completeness critic

### L07-resend-email-sending: Resend as an outbound email provider (key location, sender, domain) (HIGH, unknown, customer path)

- Lives at: Unknown; L08 names Resend beside SendGrid; connections.md has no row
- Purpose: If any reply or welcome email goes through Resend, its sender and domain authentication decide whether the mail arrives.
- State: Unknown on 24/10/2026. No entry for Resend at all. where_looked: register L07 (only L07-sendgrid-email-sending, unknown), L08 unknowns 'Where the Resend and SendGrid keys live', L08-client-email-identity (partial); not looked: Resend account.
- Evidence:
  - Grounded 2026-10-24: L08 unknowns list holds 'Where the Resend and SendGrid keys live' with where_looked 'connections.md (no rows). No env files or key stores opened, by rule.' — /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/website-os/register/L08-client-management.json unknowns (written 2026-10-24)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: Emails sent from an unauthenticated domain are junked
- Customer sees on failure: Never receives the reply or the welcome email.
- Fix or owner: Phill: say whether Resend is in use and where its key lives (secrets, by location). Agent: record it and add DKIM to the DNS plan.
- Depends on: L06-sending-domain-auth, L07-vercel-production-env-store; depended by: L08-welcome-email, L06-follow-up-email-to-lead
- Note: added by the completeness critic

### L07-stripe-account-inventory: Inventory of Stripe accounts: which account each Payment Link lives in and which one the webhook secret belongs to (HIGH, unknown, customer path)

- Lives at: Stripe dashboards (Phill-held): CARSI Pty Ltd account (card links, settled) and whatever account posts the 23 stored events; STRIPE_WEBHOOK_SECRET in Vercel production
- Purpose: Without it nobody can say whether a card payment will ever reach /api/webhooks/stripe.
- State: Unknown on 24/10/2026. The register knows events arrive from 'at least one live Stripe account' and cannot name it. where_looked: register L07 unknowns 'Which Stripe account(s) send events to /api/webhooks/stripe', L07-stripe-webhook-ledger, L01-revenue-panel-attribution (lead); not looked: any Stripe dashboard.
- Evidence:
  - Grounded 2026-10-24: L07 unknowns list holds 'Which Stripe account(s) send events to /api/webhooks/stripe' with where_looked 'stripe_events aggregates (payloads not read); Vercel logs (one request in 24 hours)' — /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/website-os/register/L07-back-end-connections.json unknowns (written 2026-10-24)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: Card payments post to an account whose webhook is not registered; Webhook secret belongs to a different account than the links
- Customer sees on failure: Pays and we never learn of it.
- Fix or owner: Phill: list the accounts and read Developers, Webhooks in each (accounts, secrets by location only).
- Depends on: L01-card-checkout-merchant-carsi, L07-vercel-production-env-store; depended by: L07-stripe-checkout-completed-handler, L07-stripe-webhook-ledger, L11-stripe-card-sales-measurement
- Note: added by the completeness critic

### L07-stripe-checkout-completed-handler: Handler for checkout.session.completed and invoice.paid that creates an order or job record (HIGH, unknown, customer path)

- Lives at: apps/web/src/app/api/webhooks/stripe/route.ts (stores raw events only, 'NO domain dispatch yet'); no card_orders table
- Purpose: Turns money into a record and an alert; today a paid card order lands nowhere.
- State: Unknown on 24/10/2026. No handler exists for any purchase type. where_looked: register L07-stripe-webhook-ledger (partial), L07-stripe-payment-to-fulfilment-handover (unknown), L08-payment-to-onboarding-trigger (partial); J2 step 14 proposes L07-stripe-update-payment-handler and J3 step 14 the pitch's stripe-cards route; neither id is an entry.
- Evidence:
  - Grounded 2026-10-24: J2 gap at step 14 says 'A handler that acts on an update payment' and proposes L07-stripe-update-payment-handler; no register entry carries that id — /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/website-os/journeys/J2-customer-buys-website-update.json gaps[step 14] and python3 -I cross-check of the 474 entry ids in /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/website-os/register/L01 to L11 (written 2026-10-24)
  - Grounded 2026-10-24: register L07-stripe-webhook-ledger reads '0 of type checkout.session' and the route says 'NO domain dispatch yet' — /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/website-os/register/L07-back-end-connections.json entry L07-stripe-webhook-ledger (written 2026-10-24)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: Payment succeeds and no record is written; Replayed event creates two orders; Bad signature accepted
- Customer sees on failure: Pays and nothing happens.
- Fix or owner: Agent: build the handler with a signed fixture and a bad-signature red control; Phill: register the endpoint in the CARSI Stripe account and merge (account, production).
- Depends on: L07-stripe-webhook-ledger, L07-stripe-account-inventory, L07-supabase-production-database; depended by: L08-card-order-fulfilment, L08-payment-to-onboarding-trigger, L06-payment-receipt-and-founder-notice
- Note: added by the completeness critic

### L07-crm-lead-capture-api: Lead capture API into the CRM (POST /api/leads to crm_leads) (P0, partial, customer path)

- Lives at: apps/web/src/app/api/leads/route.ts; Supabase tables crm_leads, agent_actions, contacts, drip_enrollments; forms apps/web/src/app/grow/lead-form.tsx and apps/web/src/app/cards/order/enquiry-form.tsx
- Purpose: Turns a /grow audit request or a card enquiry into a CRM lead the business can act on.
- State: 24/10/2026: built and public, but crm_leads holds 0 rows and its statistics show no inserts; no /api/leads path in the 3-day log groups. Never proven end to end.
- Evidence:
  - Grounded 2026-10-24: crm_leads count is 0 and pg_stat n_tup_ins is 0, read as supabase_read_only_user (BYPASSRLS); control: stripe_events count 23 in the same query — Supabase MCP execute_sql on lksfwktwtmyznckodsau (live, 24/10/2026)
  - Grounded 2026-10-24: the route answers 500 'Lead capture unavailable' when FOUNDER_USER_ID is unset, then inserts into crm_leads with the service client — apps/web/src/app/api/leads/route.ts lines 12, 153-156 and 187 (2bfd888ef, committed 23/10/2026)
  - Grounded 2026-10-24: rows get source 'website_form' and the business_key inside additional_data; /grow sends unite-smb and /cards/order sends unite-cards — leads/route.ts lines 200-203, lead-form.tsx line 26, enquiry-form.tsx line 27 (2bfd888ef, committed 23/10/2026)
  - Grounded 2026-10-24: /api/leads is public (proxy.ts line 62) and the limiter is an in-memory sliding window, 30 requests a minute for /api/* — apps/web/src/lib/middleware/rate-limit.ts (2bfd888ef, committed 23/10/2026)
- Check: NONE. Proposed: one founder-approved test enquiry on /cards/order, then a read-only count of crm_leads where additional_data->>'business_key' = 'unite-cards'. (watched failing: no, so not yet a control)
- Failure modes: FOUNDER_USER_ID unset: 500 'Lead capture unavailable'; Supabase down or service key wrong: 500 'Failed to capture lead'; The in-memory limiter is per instance, so it does not stop a spread-out flood
- Customer sees on failure: An error after pressing submit, and the enquiry is lost.
- Fix or owner: Phill: approve and make one real test enquiry, because it writes to production. Agent: then confirm the row with a read-only count.
- Depends on: L07-supabase-production-database, L07-vercel-production-env-store, L07-vercel-production-deployment; depended by: L07-crm-new-lead-alert, L07-crm-drip-follow-up, Layer 6 forms on /grow and /cards/order

### L07-crm-new-lead-alert: New-enquiry alert to the business (P0, unknown, customer path)

- Lives at: Not built. The only readers of crm_leads are lib/command-centre/overnight-summary.ts (overnight digest cron) and the lib/crm executors.
- Purpose: Tells Phill within minutes that a customer enquired, so the reply happens while they are keen.
- State: 24/10/2026: no alert in the leads route; the overnight digest that reads crm_leads sits on a cron that is not running.
- Evidence:
  - Grounded 2026-10-24: a case-insensitive grep of the leads route for notify, telegram, slack, sendEmail, sendgrid, resend and webhook found nothing (exit 1); control: 18 lines match drip or crm_leads in the same file — git grep on the Mini (2bfd888ef, committed 23/10/2026)
  - Grounded 2026-10-24: non-test readers of crm_leads are the leads route, overnight-summary.ts (line 218), crm-auto-executor.ts and executors/lead-conversion.ts — git grep -l crm_leads apps/web/src (2bfd888ef, committed 23/10/2026)
  - Grounded 2026-10-24: the forms promise a reply: 'We will email you to talk through your card. Nothing has been charged.' and 'We will email you your free AI-visibility audit and the next steps.' — enquiry-form.tsx and lead-form.tsx line 58 (2bfd888ef, committed 23/10/2026)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: An enquiry sits unseen in crm_leads; With the digest cron off, even the next-morning summary never arrives
- Customer sees on failure: Silence after the form says 'We will email you', and no reply from the business.
- Fix or owner: Agent: add an alert on each new crm_leads row to a channel Phill names, by PR with a red control. Phill: name the channel and merge.
- Depends on: L07-crm-lead-capture-api, L07-vercel-cron-scheduler; depended by: Layer 8 client intake, Layer 6 follow-up

### L07-stripe-card-payment-links: Stripe Payment Links for living business cards ($249 and $449) (P0, partial, customer path)

- Lives at: apps/web/src/app/cards/order/order-view.tsx (STRIPE_PAYMENT_LINK_CARD_READY line 16, STRIPE_PAYMENT_LINK_CARD_CUSTOM line 23); links on buy.stripe.com; merchant CARSI Pty Ltd Stripe account (settled)
- Purpose: Takes payment for the two card tiers straight from /cards/order.
- State: 24/10/2026: both tiers show pay links on the live order page and the NOT ONLINE YET banner is gone; the links charge under CARSI Pty Ltd, which Phill has settled; no paid order is on record, so the payment path is unproven.
- Evidence:
  - Grounded 2026-10-24: live /cards/order HTML holds 4 buy.stripe.com matches and 0 'not online yet' (control: /cards holds 0 buy.stripe.com and 19 _next/static) — curl and grep -o (live, 24/10/2026 02:09 AEST)
  - Grounded 2026-10-24: a tier renders only while its variable holds an https buy.stripe.com link; otherwise the page shows NOT ONLINE YET — apps/web/src/app/cards/order/order-view.tsx lines 16, 23 and 73 (2bfd888ef, committed 23/10/2026)
  - Grounded 2026-10-24: the ground-truth page records both links opening live checkouts headed 'Pay CARSI Pty Ltd' at A$249.00 and A$449.00, confirmed as deliberate by Phill (settled 24/10/2026) — Wiki/unite-group-nexus-ground-truth-2026-10-23.md line 296 (24/10/2026)
  - Grounded 2026-10-24: the same page found no receipt, test payment or fulfilment record — Wiki/unite-group-nexus-ground-truth-2026-10-23.md line 61 (24/10/2026)
- Check: NONE. Proposed: one founder-made test purchase per tier, seen in the CARSI Pty Ltd Stripe dashboard with a receipt email. (watched failing: no, so not yet a control)
- Failure modes: A link is deactivated or its price changed in Stripe: the buyer lands on a Stripe error page; The variable is unset in Vercel: the tier disappears and the banner returns; Payment succeeds but nothing on our side learns of it (see L07-stripe-payment-to-fulfilment-handover)
- Customer sees on failure: A Stripe error page, a missing tier, or a paid order followed by silence.
- Fix or owner: Phill: the Stripe account, the links and any test payment, because they are money items. Agent: check after each deploy that both tiers render.
- Depends on: L07-vercel-production-env-store, CARSI Pty Ltd Stripe account; depended by: L07-stripe-payment-to-fulfilment-handover, Layer 6 card order funnel

### L07-stripe-payment-to-fulfilment-handover: Paid card order handover (payment to CRM record, alert and delivery start) (P0, unknown, customer path)

- Lives at: Not built in apps/web. Would join the CARSI Pty Ltd Stripe account's events, stripe_events, crm_leads and an alert.
- Purpose: After a buyer pays, records who bought which edition, tells Phill and starts delivery.
- State: 24/10/2026: no code acts on a payment; the webhook only stores events and has never received a checkout.session event.
- Evidence:
  - Grounded 2026-10-24: the webhook says "NO domain dispatch yet" and only stores events — apps/web/src/app/api/webhooks/stripe/route.ts lines 1-7 (2bfd888ef, committed 23/10/2026)
  - Grounded 2026-10-24: stripe_events holds 0 events of type checkout.session — Supabase MCP execute_sql (live, 24/10/2026)
  - lead: the Stripe links carry nothing that ties the chosen edition to the payment — Wiki/unite-group-nexus-ground-truth-2026-10-23.md line 61, which reports a sibling page it did not re-check (24/10/2026)
  - Grounded 2026-10-24: connections.md lists Stripe for Unite-Group (HEALTHY, key in ~/.hermes/.env), a separate internal-engine Stripe server (HEALTHY) and the claude.ai Stripe connector (NEEDS AUTH); no CARSI Stripe row — connections.md lines 15-17 (date not shown)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: A buyer pays and nobody knows until Phill opens Stripe; The chosen edition is lost; A refund or dispute goes unseen
- Customer sees on failure: They pay, then hear nothing: no proof, no delivery date.
- Fix or owner: Phill: choose how the card Stripe account notifies us and register the endpoint, because the account is his. Agent: build the handler, CRM write and alert by PR.
- Depends on: L07-stripe-card-payment-links, L07-stripe-webhook-ledger, L07-crm-new-lead-alert; depended by: Layer 8 delivery, Layer 6 thank-you and follow-up

### L07-stripe-webhook-ledger: Stripe webhook receiver (/api/webhooks/stripe into stripe_events) (P0, partial, customer path)

- Lives at: apps/web/src/app/api/webhooks/stripe/route.ts; table stripe_events; STRIPE_SECRET_KEY and STRIPE_WEBHOOK_SECRET in Vercel env
- Purpose: Records every signed Stripe event so payments can be acted on and audited.
- State: 24/10/2026: works for at least one live Stripe account: 23 live events from 15/05/2026 to 14/10/2026 and 0 processing errors. It only stores events; no checkout.session event has ever arrived.
- Evidence:
  - Grounded 2026-10-24: stripe_events holds 23 rows, all livemode, received 15/05/2026 00:58 UTC to 14/10/2026 23:01 UTC, 0 with a processing_error and 0 of type checkout.session — Supabase MCP execute_sql, aggregates only (live, 24/10/2026)
  - Grounded 2026-10-24: stored types are charge.succeeded, customer.subscription.created, .updated and .deleted, invoice.paid, invoice.payment_failed, payment_intent.succeeded and .payment_failed — Supabase MCP type counts (live, 24/10/2026 00:46 AEST)
  - Grounded 2026-10-24: the route verifies the signature, inserts into stripe_events and says "NO domain dispatch yet" — apps/web/src/app/api/webhooks/stripe/route.ts lines 1-7 and 33-58 (2bfd888ef, committed 23/10/2026)
  - Grounded 2026-10-24: /api/webhooks/stripe had 1 request in the last 24 hours and no row arrived after 14/10/2026; its response was not read (the log query timed out) — Vercel MCP get_runtime_logs group_by requestPath (live, 24/10/2026)
- Check: Read-only: select count(*), max(received_at) from stripe_events; plus the endpoint's delivery log in each Stripe dashboard (Phill). (watched failing: no, so not yet a control)
- Failure modes: Signing secret rotated: every event answers 400 invalid_signature; Supabase insert fails: 500 and Stripe retries; Events arrive but nothing acts on them (current design); The account that takes a payment has no endpoint pointing here
- Customer sees on failure: Nothing directly; the business misses or delays the follow-up on a payment.
- Fix or owner: Phill: register or confirm the endpoint in each Stripe dashboard, because the accounts are his. Agent: add event handlers by PR once the order flow is defined.
- Depends on: L07-supabase-production-database, L07-vercel-production-env-store, Stripe account(s) with an endpoint registered here (not identified); depended by: L07-stripe-payment-to-fulfilment-handover
- CONTESTED by the refuters on 2026-10-24: Grounded 2026-10-24: Re-ran the how_to_check ledger query with column aliases on Supabase project lksfwktwtmyznckodsau (project name "Unite-Group"). It returned total_events 23, last_received "2026-10-14 23:01:03.983247+00" (15/10/2026 Australian time), first_received "2026-05-15 00:58:09.175157+00" and checkout_session_events 0. This matches the claim's observed 23, 14/10/2026 (UTC), 0 — mcp__supabase__execute_sql: select count(*) as total_events, max(received_at) as last_received, min(received_at) as first_received, count(*) filter (where type like 'checkout.session%') as checkout_session_events from stripe_events; (24/10/2026)
Grounded 2026-10-24: Run exactly as written, the how_to_check query returned only [{"count":0,"max":"2026-10-14 23:01:03.983247+00"}]. Its two unaliased count columns collapse into one JSON key, so the total of 23 disappears and the check needs aliases — mcp__su

### L07-supabase-production-database: Supabase production database (Unite-Group) (P0, known, customer path)

- Lives at: Supabase project lksfwktwtmyznckodsau "Unite-Group", ap-southeast-2; clients under apps/web/src/lib/supabase/ (service.ts uses SUPABASE_SERVICE_ROLE_KEY)
- Purpose: Stores leads (crm_leads), contacts, drip campaigns, site keys, Stripe events and OAuth tokens for the site and the CRM.
- State: 24/10/2026: project ACTIVE_HEALTHY and the public health read returns ok. The deployment-to-project link rests on the repo's CLAUDE.md and table contents; the live bundle did not name the host.
- Evidence:
  - Grounded 2026-10-24: list_projects shows Unite-Group (lksfwktwtmyznckodsau), ap-southeast-2, status ACTIVE_HEALTHY, Postgres 17 — Supabase MCP list_projects (live, 24/10/2026)
  - Grounded 2026-10-24: the repo names lksfwktwtmyznckodsau as production and says it moves only through a merged, approved branch — CLAUDE.md lines 41-46 (2bfd888ef, committed 23/10/2026)
  - Grounded 2026-10-24: /api/health answered HTTP 200 with "connections":{"supabase":"ok"} — curl https://unite-group.in/api/health (live, 24/10/2026 02:14 AEST)
  - Grounded 2026-10-24: this project's stripe_events holds live events received up to 14/10/2026 23:01 UTC, consistent with the production webhook writing here (inference) — Supabase MCP execute_sql (live, 24/10/2026)
  - Grounded 2026-10-24: code reads NEXT_PUBLIC_SUPABASE_URL (34 times), NEXT_PUBLIC_SUPABASE_ANON_KEY (33) and SUPABASE_SERVICE_ROLE_KEY (18) — git grep -o over apps/web/src (2bfd888ef, committed 23/10/2026)
- Check: curl https://unite-group.in/api/health expects HTTP 200 and connections.supabase "ok" (a real anon read of the businesses table). (watched failing: no, so not yet a control)
- Failure modes: Project paused or over quota; Service-role key rotated without updating Vercel; A grant or RLS change makes the anon probe fail (the route then returns 503)
- Customer sees on failure: The enquiry form returns an error and the enquiry is lost; Stripe still charges but the event is not recorded.
- Fix or owner: Phill: any production write, migration, key rotation or plan change, because production and secrets are Phill-held. Agent: read-only diagnosis through logs and advisors.
- Depends on: L07-vercel-production-env-store, Supabase organisation account (Phill); depended by: L07-crm-lead-capture-api, L07-stripe-webhook-ledger, L07-crm-drip-follow-up, L07-credentials-vault, L07-site-chat-agent-anthropic

### L07-vercel-dns-and-domain: Domain unite-group.in and its DNS (P0, partial, customer path)

- Lives at: Vercel DNS (ns1 and ns2.vercel-dns.com); project domains unite-group.in and unite-group.vercel.app; registrar not identified
- Purpose: Sends browsers and email to the right services: the apex serves the site, www redirects to it, MX takes mail and TXT holds verification records.
- State: 24/10/2026: apex verified on the project; www answers 307 to the apex; nameservers are Vercel DNS; MX is smtp.google.com; one TXT record (google-site-verification). Registrar and renewal date not seen.
- Evidence:
  - Grounded 2026-10-24: project domains are unite-group.in (verified, added 25/07/2025) and unite-group.vercel.app (verified) — Vercel MCP list_project_domains (live, 24/10/2026)
  - Grounded 2026-10-24: NS answered "ns2.vercel-dns.com." and "ns1.vercel-dns.com."; MX answered "1 smtp.google.com." — dig +short NS and MX unite-group.in (live, 24/10/2026 02:09 AEST)
  - Grounded 2026-10-24: https://www.unite-group.in/ answered 307 with redirect to https://unite-group.in/ — curl -w http_code and redirect_url (live, 24/10/2026 02:09 AEST)
  - Grounded 2026-10-24: the apex has exactly 1 TXT record, a google-site-verification token (value not recorded) — dig +short TXT unite-group.in counted with wc -l (live, 24/10/2026 02:09 AEST)
- Check: dig +short NS, MX and TXT unite-group.in plus curl of https://www.unite-group.in/ (expect Vercel nameservers, smtp.google.com and a 307 to the apex). (watched failing: no, so not yet a control)
- Failure modes: The domain registration lapses (registrar and renewal date not seen); A record is edited or deleted in Vercel DNS; Nameservers are changed at the registrar
- Customer sees on failure: The browser cannot find the site or shows a certificate warning; email to @unite-group.in bounces.
- Fix or owner: Phill: registrar, DNS and Vercel domain settings, because they are account-held. Agents read and report only.
- Depends on: Domain registrar (not identified), Vercel team unite-group; depended by: L07-vercel-production-deployment, L07-inbound-business-email, L07-email-domain-authentication, L07-google-search-console, L07-bing-webmaster-tools

### L07-vercel-production-deployment: Vercel project and production deployment (unite-group) (P0, partial, customer path)

- Lives at: Vercel team unite-group (team_KMZACI5rIltoCRhAtGCXlxUf), project unite-group (prj_IfUuJNLjXTE8VXqEGwLAleIGhiA0), app apps/web, config apps/web/vercel.json
- Purpose: Hosts and serves unite-group.in: every public page, the lead form API, the Stripe webhook and the health routes run here.
- State: 24/10/2026: production deployment dpl_E6hvhkwNGADKgQ4fMfLzKTdT91NU is READY on commit 2bfd888ef (built 23/10/2026 14:32 AEST), the commit the Mini home clone holds on main; no runtime errors in the last 7 days.
- Evidence:
  - Grounded 2026-10-24: the latest production deployment dpl_E6hvhkwNGADKgQ4fMfLzKTdT91NU is READY on commit 2bfd888ef, created 23/10/2026 14:32 AEST by Vercel user zenithfresh25-1436 — Vercel MCP list_deployments, target production (live, 24/10/2026)
  - Grounded 2026-10-24: the Mini home clone is on branch main at 2bfd888ef3717546d0e0780c2463ef371e31b97c — ssh unite-mac-mini git rev-parse HEAD and git branch --show-current (2bfd888ef, committed 23/10/2026)
  - Grounded 2026-10-24: get_runtime_errors over 7 days answered "No runtime errors found in the selected time range." — Vercel MCP get_runtime_errors (live, 24/10/2026)
  - Grounded 2026-10-24: the previous production deployment dpl_4wmeaAd8NxixWXMtEwkvBP516VzW (commit f6a691f5c) is READY and marked as a rollback candidate — Vercel MCP list_deployments (live, 24/10/2026)
- Check: Vercel MCP list_deployments target=production shows READY on the expected commit, then curl https://unite-group.in/api/health returns HTTP 200. (watched failing: no, so not yet a control)
- Failure modes: A build fails and the older deployment keeps serving, so main and the live site drift apart unnoticed; A route runs past its time limit (vercel.json gives API routes 30 seconds by default and 60 to 300 for named routes); Production deploys are attributed to Vercel user zenithfresh25-1436, which connections.md lists under Parked; who can deploy if it is removed is unknown
- Customer sees on failure: The site is down (a Vercel error page) or shows an older version; forms and pay buttons may not respond.
- Fix or owner: Phill: merge, promote or roll back production, because production is Phill-held. Agent: read deployment state and logs and prepare the fix PR.
- Depends on: L07-vercel-dns-and-domain, L07-vercel-production-env-store, GitHub CleanExpo/Unite-Group main; depended by: L07-crm-lead-capture-api, L07-stripe-webhook-ledger, L07-stripe-card-payment-links, L07-public-health-endpoint, every public page
- CONTESTED by the refuters on 2026-10-24: Verdict: the Vercel half matches word for word, and the deployment is the live one. I could not reopen the Mini half: its ssh service did not answer any of eight read-only attempts. Under the lens rule that makes this refuted=true at 0.5. That means not confirmed. It does not mean contradicted.

Grounded 2026-10-24: Vercel reports deployment dpl_E6hvhkwNGADKgQ4fMfLzKTdT91NU (project prj_IfUuJNLjXTE8VXqEGwLAleIGhiA0, name "unite-group") with "state": "READY", "readyState": "READY", "target": "production", "githubCommitRef": "main", "githubCommitSha": "2bfd888ef3717546d0e0780c2463ef371e31b97c", "githubOrg": "CleanExpo", "githubRepo": "Unite-Group" — Vercel MCP get_deployment idOrUrl=dpl_E6hvhkwNGADKgQ4fMfLzKTdT91NU withGitRepoInfo=true (created 23/10/2026 14:32:56 AEST, ready 23/10/2026 14:34:32 AEST)

Grounded 2026-10-24: that deployment is the newest of the last ten production deployment

### L07-vercel-production-env-store: Website credential store (Vercel production environment variables) (P0, partial, customer path)

- Lives at: Vercel project unite-group, Production environment variables. Names recorded from code only; no value was read.
- Purpose: Holds every secret and setting the live site reads: Supabase, Stripe, SendGrid, Google, social apps, Anthropic, ElevenLabs, the cron secret and the payment link URLs.
- State: 24/10/2026: presence shows only where public routes expose it (Supabase works; Google, Xero, LinkedIn and YouTube configured; Meta and TikTok missing). Stripe, SendGrid, GSC and GA4 presence not observable without founder access.
- Evidence:
  - Grounded 2026-10-24: production start-up throws unless ANTHROPIC_API_KEY, VAULT_ENCRYPTION_KEY, SUPABASE_SERVICE_ROLE_KEY and CRON_SECRET are set — apps/web/src/instrumentation.ts lines 15-20 and 45-52 (2bfd888ef, committed 23/10/2026)
  - Grounded 2026-10-24: /api/health returned "integrations":{"google":true,"xero":true,"social":["linkedin","youtube"]} — curl https://unite-group.in/api/health (live, 24/10/2026 02:14 AEST)
  - Grounded 2026-10-24: connections.md lists the Vercel CLI under Parked on the zenithfresh25-1436 account and says to re-auth to the unite-group team first for any active Vercel work — ~/.claude/skills/library/connections.md lines 40-41 (08/07/2026)
- Check: Partial only: curl https://unite-group.in/api/health (google, xero and social booleans). No check covers Stripe, SendGrid, GSC_PROPERTY_ID or GA4_PROPERTY_ID presence. (watched failing: no, so not yet a control)
- Failure modes: A variable is missing or wrong and its feature degrades quietly (pay button gone, sends refused, chat dark); A secret is rotated at the provider but not in Vercel; Preview and production values differ
- Customer sees on failure: Depends on the variable: no pay button, the form error 'Lead capture unavailable', or no chat.
- Fix or owner: Phill: add, rotate or read production secrets, because secrets are founder-only. Agents record variable names and the store, never values.
- Depends on: Vercel team unite-group access (Phill); depended by: L07-supabase-production-database, L07-stripe-card-payment-links, L07-stripe-webhook-ledger, L07-sendgrid-email-sending, L07-google-oauth-client, L07-site-chat-agent-anthropic

### L07-crm-drip-follow-up: Follow-up email drip (consent-gated) (P1, partial, customer path)

- Lives at: apps/web/src/lib/campaigns/drip-processor.ts; /api/cron/drip-process (every 30 minutes); tables drip_campaigns, drip_steps, drip_enrollments; switch DRIP_LIVE_SEND_ENABLED
- Purpose: Sends the follow-up emails after an enquiry, only to people who gave marketing consent.
- State: 24/10/2026: dormant: drip_campaigns 0 rows, drip_enrollments 0 rows, the cron is not running, and live sends need DRIP_LIVE_SEND_ENABLED to be exactly 'true' (F10 open).
- Evidence:
  - Grounded 2026-10-24: drip_campaigns holds 0 rows and drip_enrollments 0 rows — Supabase MCP execute_sql on lksfwktwtmyznckodsau (live, 24/10/2026)
  - Grounded 2026-10-24: isDripLiveSendEnabled returns process.env.DRIP_LIVE_SEND_ENABLED === 'true' and live runs are refused otherwise — apps/web/src/lib/campaigns/drip-processor.ts lines 52-58 and 94-101 (2bfd888ef, committed 23/10/2026)
  - Grounded 2026-10-24: F10 has been open since 05/10/2026: name the controlled recipient address and approve one test drip campaign — FOUNDER-QUEUE.md line 56 (2bfd888ef, committed 23/10/2026)
- Check: NONE. Proposed: a dry run to a safe test address, then one live send to the F10 address and a read of the sent event. (watched failing: no, so not yet a control)
- Failure modes: No campaign exists, so enrolment is skipped; Cron off, so due steps never send; SendGrid key or sender not set, so the send throws
- Customer sees on failure: No follow-up email after the enquiry.
- Fix or owner: Phill: name the test address, approve one campaign and set DRIP_LIVE_SEND_ENABLED, because sends and production secrets are his (F10). Agent: build the campaign by PR and verify one send.
- Depends on: L07-crm-lead-capture-api, L07-vercel-cron-scheduler, L07-sendgrid-email-sending, L07-email-domain-authentication; depended by: Layer 6 follow-up, Layer 8 onboarding

### L07-csp-connection-allowlist: Content Security Policy allow-lists for outside hosts (P1, partial, customer path)

- Lives at: apps/web/src/proxy.ts lines 29-41 (script-src, connect-src, frame-src)
- Purpose: Decides which outside services a page may load or call from the browser; every new browser-side connection needs a line here.
- State: 24/10/2026: connect-src allows self, Supabase, api.anthropic.com, accounts.google.com and va.vercel-scripts.com; frame-src allows self and accounts.google.com only.
- Evidence:
  - Grounded 2026-10-24: connect-src is "'self' https://*.supabase.co wss://*.supabase.co https://api.anthropic.com https://accounts.google.com https://va.vercel-scripts.com" — apps/web/src/proxy.ts line 40 (2bfd888ef, committed 23/10/2026)
  - Grounded 2026-10-24: frame-src is "'self' https://accounts.google.com" — apps/web/src/proxy.ts line 41 (2bfd888ef, committed 23/10/2026)
  - Grounded 2026-10-24: live /grow, /cards and /cards/order HTML hold 0 googletagmanager, 0 gtag( and 0 nexus-agent strings (control: 19 _next/static on each page) — curl and grep -o (live, 24/10/2026 02:09 AEST)
- Check: NONE automated. Manual: load the page with the new tag and read the browser console for CSP violations. (watched failing: no, so not yet a control)
- Failure modes: GA4 beacons, a YouTube embed or a third-party widget are blocked silently (inference from the lists, not browser-tested); A widened list lets an unwanted host in
- Customer sees on failure: An empty frame or a missing widget; usually nothing visible.
- Fix or owner: Agent: widen the lists by PR for each approved connection. Phill: merge, because merge is Phill-held.
- Depends on: L07-vercel-production-deployment; depended by: L07-ga4-measurement, L07-youtube-channel, L07-site-chat-agent-anthropic, L07-vercel-web-analytics

### L07-email-domain-authentication: Email sender authentication for unite-group.in (SPF, DKIM, DMARC) (P1, known, customer path)

- Lives at: Vercel DNS for unite-group.in (apex TXT, _domainkey records, _dmarc TXT)
- Purpose: Lets mail sent as @unite-group.in reach inboxes instead of junk, and stops others sending as us.
- State: 24/10/2026: no SPF record; DMARC 'v=DMARC1; p=none;'; no DKIM at the selectors google, s1 and s2.
- Evidence:
  - Grounded 2026-10-24: the apex has 1 TXT record and 0 contain v=spf1 — dig +short TXT unite-group.in counted with wc -l and grep -c (live, 24/10/2026 02:09 AEST)
  - Grounded 2026-10-24: _dmarc.unite-group.in answered "v=DMARC1; p=none;" — dig +short TXT _dmarc.unite-group.in (live, 24/10/2026 02:09 AEST)
  - Grounded 2026-10-24: TXT and CNAME lookups at google._domainkey, s1._domainkey and s2._domainkey returned nothing (control: MX and _dmarc answered in the same run); other selectors not checked — dig (live, 24/10/2026 02:09 AEST)
- Check: dig +short TXT unite-group.in shows one v=spf1 record covering Google Workspace and the sending service, and the sender's DKIM selector resolves. (watched failing: yes)
- Failure modes: Follow-up and reply emails go to junk or are rejected; Others can send as @unite-group.in while DMARC is p=none
- Customer sees on failure: Our emails are missing or in the junk folder.
- Fix or owner: Phill: add SPF and DKIM records and then tighten DMARC, because DNS and the mail accounts are account-held. Agent: draft the exact records once the sending service is confirmed.
- Depends on: L07-vercel-dns-and-domain, L07-sendgrid-email-sending, L07-inbound-business-email; depended by: L07-crm-drip-follow-up, L07-sendgrid-email-sending

### L07-ga4-measurement: Google Analytics 4 and Tag Manager (P1, unknown, not on customer path)

- Lives at: Not on the site. Client apps/web/src/lib/integrations/google-analytics.ts (Data API v1beta); GA4_PROPERTY_ID in Vercel env (presence unknown)
- Purpose: Measures traffic sources and conversions beyond simple page views.
- State: 24/10/2026: no GA4 or Tag Manager code and no tag on the live pages; the client has no importer; CSP lists no Google collection host; whether a property exists is unknown.
- Evidence:
  - Grounded 2026-10-24: git grep -i for googletagmanager, gtag(, gtag/js, google-site-verification, msvalidate and @next/third-parties in apps/web/src, public and package.json returned nothing — git grep (2bfd888ef, committed 23/10/2026)
  - Grounded 2026-10-24: git grep for google-analytics in apps/web/src matched only the module and a label in health/connectors — git grep (2bfd888ef, committed 23/10/2026)
  - Grounded 2026-10-24: live /grow, /cards and /cards/order HTML hold 0 googletagmanager and 0 gtag( strings — curl and grep -o (live, 24/10/2026 02:09 AEST)
  - Grounded 2026-10-24: connect-src lists no Google Analytics host — apps/web/src/proxy.ts line 40 (2bfd888ef, committed 23/10/2026)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: No conversion data for the funnel; A tag added without widening CSP is blocked silently; Analytics consent wording missing (not checked)
- Customer sees on failure: Nothing.
- Fix or owner: Phill: create the GA4 property and web stream, because the console is his. Agent: add the tag and CSP hosts by PR.
- Depends on: L07-csp-connection-allowlist, L07-google-oauth-client; depended by: Layer 11 measurement, Layer 6 conversion tracking

### L07-google-oauth-client: Google OAuth client (founder consent for Gmail, Calendar and Drive) (P1, partial, not on customer path)

- Lives at: apps/web/src/app/api/auth/google/authorize/route.ts; lib/integrations/google-oauth.ts; GOOGLE_CLIENT_ID and GOOGLE_CLIENT_SECRET in Vercel env; Google Cloud consent screen (Phill)
- Purpose: Gives the back end Google access; it is also the path any Search Console or GA4 reading would use.
- State: 24/10/2026: configured in production; scopes are Gmail, Calendar, Drive read-only, openid, email and profile; no webmasters, analytics or business.manage scope; the guide keeps the app in Testing mode.
- Evidence:
  - Grounded 2026-10-24: SCOPES is gmail.readonly, gmail.modify, gmail.send, calendar.readonly, drive.readonly, openid, email, profile — apps/web/src/app/api/auth/google/authorize/route.ts lines 11-22 (2bfd888ef, committed 23/10/2026)
  - Grounded 2026-10-24: /api/health integrations show "google":true — curl https://unite-group.in/api/health (live, 24/10/2026 02:14 AEST)
  - Grounded 2026-10-24: the guide says to leave Publishing status on Testing — apps/web/docs/GOOGLE-OAUTH-SETUP.md lines 6 and 16-19 (2bfd888ef, committed 23/10/2026)
  - Grounded 2026-10-24: Google states a Testing-mode app 'is issued a refresh token expiring in 7 days' unless it asks only for name, email and profile scopes — https://developers.google.com/identity/protocols/oauth2 (page updated 16/10/2026)
- Check: NONE automated; /api/health shows config presence only. (watched failing: no, so not yet a control)
- Failure modes: Testing-mode refresh tokens expire after 7 days, so stored Google connections die quietly; Search Console and GA4 cannot be read with these scopes; Public /api/health/google echoes the first 20 characters of the client ID (an identifier, not a secret) — route.ts line 32
- Customer sees on failure: Nothing directly.
- Fix or owner: Phill: consent screen, publishing status and the consent click (F2), because the Google Cloud project is his. Agent: add webmasters.readonly and analytics.readonly scopes by PR.
- Depends on: L07-vercel-production-env-store, Google Cloud project (Phill); depended by: L07-google-search-console, L07-ga4-measurement, L07-youtube-channel, L07-credentials-vault

### L07-google-search-console: Google Search Console for unite-group.in (P1, unknown, not on customer path)

- Lives at: Search Console (Phill's Google login; property not seen); client apps/web/src/lib/integrations/google-search-console.ts; GSC_PROPERTY_ID in Vercel env (presence unknown)
- Purpose: Shows which searches find the site and which pages are indexed, and takes the sitemap.
- State: 24/10/2026: whether a property exists is unknown; DNS holds a google-site-verification record (purpose unknown); the client has no importer and the consent list lacks the webmasters scope.
- Evidence:
  - Grounded 2026-10-24: git grep for google-search-console in apps/web/src matched only the module and a service label in health/connectors; control: google-oauth is imported by 4 non-test files — git grep (2bfd888ef, committed 23/10/2026)
  - Grounded 2026-10-24: the client calls https://www.googleapis.com/webmasters/v3 — apps/web/src/lib/integrations/google-search-console.ts line 8 (2bfd888ef, committed 23/10/2026)
  - Grounded 2026-10-24: unite-group.in carries one google-site-verification TXT record (value not recorded) — dig +short TXT unite-group.in (live, 24/10/2026 02:09 AEST)
  - Grounded 2026-10-24: live sitemap.xml lists only https://unite-group.in/, /privacy-policy and /terms-of-service — curl https://unite-group.in/sitemap.xml (live, 24/10/2026 00:46 AEST)
- Check: NONE (the console is founder-held and no API path is wired). (watched failing: no, so not yet a control)
- Failure modes: No verified property, so no search data and no sitemap submission; The sitemap omits /grow, /cards and /cards/order, so the offer pages are not submitted
- Customer sees on failure: Nothing directly; fewer buyers find the site.
- Fix or owner: Phill: create or confirm the Search Console domain property and submit the sitemap, because the console is his. Agent: wire the idle client by PR after the scope is added.
- Depends on: L07-vercel-dns-and-domain, L07-google-oauth-client, L07-credentials-vault; depended by: L07-bing-webmaster-tools, Layer 2 search, Layer 11 measurement

### L07-inbound-business-email: Inbound email for @unite-group.in (Google MX) (P1, partial, customer path)

- Lives at: MX 1 smtp.google.com for unite-group.in; the privacy and terms pages publish an @unite-group.in contact address; mailbox owner not identified
- Purpose: Receives customer replies, privacy requests and any mail to the address shown on the site.
- State: 24/10/2026: MX points at Google; the legal pages show an @unite-group.in address; whether that mailbox exists and who reads it is unknown.
- Evidence:
  - Grounded 2026-10-24: MX for unite-group.in answered "1 smtp.google.com." — dig +short MX unite-group.in (live, 24/10/2026 02:09 AEST)
  - Grounded 2026-10-24: live /privacy-policy and /terms-of-service show email addresses only at @unite-group.in (local part not recorded); /grow, /cards and /cards/order show no mailto link — curl and grep (live, 24/10/2026 00:46 AEST)
- Check: NONE. Proposed: Phill sends a test email to the published address and confirms it lands in a mailbox someone reads. (watched failing: no, so not yet a control)
- Failure modes: The published address has no mailbox, so mail bounces; The mailbox exists but nobody reads it
- Customer sees on failure: A bounce message, or no reply.
- Fix or owner: Phill: confirm the published address has a mailbox and who reads it, because Google Workspace admin is account-held.
- Depends on: L07-vercel-dns-and-domain; depended by: L07-email-domain-authentication, Layer 8 support

### L07-public-health-endpoint: Public health route /api/health (P1, known, not on customer path)

- Lives at: apps/web/src/app/api/health/route.ts; public through PUBLIC_PATHS in apps/web/src/proxy.ts line 59
- Purpose: One unauthenticated call that proves the database read path works and shows which integrations have config.
- State: 24/10/2026: HTTP 200, status ok, supabase ok, google true, xero true, social linkedin and youtube; about 30 calls a day reach it from a caller not identified.
- Evidence:
  - Grounded 2026-10-24: HTTP 200 with {"status":"ok","timestamp":"2026-10-23T15:14:28.476Z","connections":{"supabase":"ok"},"integrations":{"google":true,"xero":true,"social":["linkedin","youtube"]}} — curl https://unite-group.in/api/health (live, 24/10/2026 02:14 AEST)
  - Grounded 2026-10-24: the route reads the businesses table with the anon client and returns 503 when the read errors; integration booleans do not affect the status — apps/web/src/app/api/health/route.ts lines 62-107 (2bfd888ef, committed 23/10/2026)
  - Grounded 2026-10-24: /api/health had 91 log entries in 3 days and 31 in 24 hours; the caller is not identified — Vercel MCP get_runtime_logs group_by requestPath (live, 24/10/2026)
- Check: curl -s -w '%{http_code}' https://unite-group.in/api/health expects 200 and supabase "ok". (watched failing: no, so not yet a control)
- Failure modes: Integration booleans read env presence only, so a revoked key still shows true; Nothing is alerted when it returns 503 (no drain or alert found)
- Customer sees on failure: Nothing directly; it is an operator check.
- Fix or owner: Agent: connect it to a scheduled watcher and an alert by PR. Phill: approve where alerts go and merge.
- Depends on: L07-supabase-production-database, L07-vercel-production-deployment; depended by: L07-vercel-logs-and-error-alerting, Layer 9 monitoring

### L07-sendgrid-email-sending: SendGrid outbound email (P1, unknown, customer path)

- Lives at: apps/web/src/lib/integrations/sendgrid.ts (@sendgrid/mail ^8.1.6); SENDGRID_API_KEY and SENDGRID_FROM_EMAIL in Vercel production env
- Purpose: Sends drip and campaign emails from the site's back end.
- State: 24/10/2026: code present; whether the key and sender are set in production, and which domain the sender uses, could not be observed. connections.md has no SendGrid row.
- Evidence:
  - Grounded 2026-10-24: sendgrid.ts throws '[SendGrid] SENDGRID_API_KEY not configured' when the key is missing — apps/web/src/lib/integrations/sendgrid.ts lines 7-8 (2bfd888ef, committed 23/10/2026)
  - Grounded 2026-10-24: the founder-only status route marks SendGrid configured when SENDGRID_API_KEY is set — apps/web/src/app/api/integrations/status/route.ts line 44 (2bfd888ef, committed 23/10/2026)
  - Grounded 2026-10-24: connections.md (87 lines) has 0 lines matching sendgrid; control: 4 lines match stripe — /usr/bin/grep -c -i on ~/.claude/skills/library/connections.md (date not shown)
- Check: NONE. Proposed: founder-session GET /api/integrations/status for sendgrid, then one test send to the F10 address. (watched failing: no, so not yet a control)
- Failure modes: Key missing or revoked: every send throws; Sender not verified in SendGrid: messages rejected; Sending domain lacks SPF and DKIM: messages land in spam
- Customer sees on failure: No email arrives, or it lands in junk.
- Fix or owner: Phill: confirm the SendGrid account, key and verified sender, because the account and secret are founder-held. Agent: add a connections.md row (store name only) and test once approved.
- Depends on: L07-vercel-production-env-store, L07-email-domain-authentication; depended by: L07-crm-drip-follow-up, email campaign sends (/api/email/campaigns)

### L07-site-chat-agent-anthropic: Public site chat agent (Anthropic) and site keys (P1, known, not on customer path)

- Lives at: apps/web/src/app/api/agent/route.ts; apps/web/public/widget/nexus-agent.js; apps/web/src/lib/site-agent/ (site-keys.ts, quota.ts, grounding.ts); table site_keys; ANTHROPIC_API_KEY in Vercel env
- Purpose: The 24/7 AI chat that /grow sells: answers questions on a page and captures the enquiry.
- State: 24/10/2026: site_keys holds 1 row and 0 are active, so no page can use the agent; no public page loads the widget; F9 open.
- Evidence:
  - Grounded 2026-10-24: site_keys holds 1 row and 0 with active true; the row was created 05/10/2026 — Supabase MCP execute_sql (live, 24/10/2026)
  - Grounded 2026-10-24: live /grow, /cards and /cards/order hold 0 nexus-agent strings (control: 19 _next/static on each) — curl and grep -o (live, 24/10/2026 02:09 AEST)
  - Grounded 2026-10-24: the agent route imports getAIClient (line 18), which requires ANTHROPIC_API_KEY 'for the metered server route' — apps/web/src/app/api/agent/route.ts and lib/ai/client.ts lines 13 and 21 (2bfd888ef, committed 23/10/2026)
  - Grounded 2026-10-24: resolved row F8 says the new Anthropic key added by Phill on 18/08/2026 has a US$20 hard limit and must be used LAST — FOUNDER-QUEUE.md line 63 (2bfd888ef, committed 23/10/2026)
- Check: Read-only: select count(*) from site_keys where active (expect 1 or more, with allowed_origins listing unite-group.in); then the widget answers a test question on a page. (watched failing: yes)
- Failure modes: No active site key: chat calls are refused (inference from validateSiteKey in the route); The public agent spends the US$20-capped Anthropic key that F8 says must be used last; at the cap the chat stops (how the route reports it was not checked); allowed_origins or CSP mismatch blocks the widget
- Customer sees on failure: No chat bubble, or a chat that does not answer.
- Fix or owner: Phill: mint the first production site key with allowed origins (F9) and confirm the AI spend cap, because both are production and money. Agent: embed the widget by PR.
- Depends on: L07-supabase-production-database, L07-vercel-production-env-store, L07-csp-connection-allowlist; depended by: /grow Local Growth chat promise, L07-site-agent-voice-elevenlabs

### L07-stripe-grow-payment-links: Stripe Payment Links for the /grow packages (P1, known, customer path)

- Lives at: apps/web/src/app/grow/packages.ts lines 28, 42 and 57 (STRIPE_PAYMENT_LINK_LOCAL_GROWTH, _WEBSITE_FOUND, _LEAD_MACHINE); paymentLinkFor lines 76-86
- Purpose: Would let a buyer pay for a website or growth package online.
- State: 24/10/2026: not set: the live /grow page has no buy.stripe.com link, so /grow is enquiry only (F7 open).
- Evidence:
  - Grounded 2026-10-24: live /grow HTML holds 0 buy.stripe.com matches (control: 4 on /cards/order in the same run) — curl and grep -o (live, 24/10/2026 02:09 AEST)
  - Grounded 2026-10-24: paymentLinkFor accepts only an https buy.stripe.com URL with no credentials — apps/web/src/app/grow/packages.ts lines 76-86 (2bfd888ef, committed 23/10/2026)
  - Grounded 2026-10-24: F7 'Stripe connection', opened 16/08/2026, is open with the note 'Blocks paying customers directly' — FOUNDER-QUEUE.md line 53 (2bfd888ef, committed 23/10/2026)
- Check: curl https://unite-group.in/grow and count buy.stripe.com (expect 3 once the links are set). (watched failing: yes)
- Failure modes: A link points at the wrong price or the wrong account; A variable holds a non-Stripe URL and the button silently disappears
- Customer sees on failure: No pay button; only the free audit form.
- Fix or owner: Phill: decide whether /grow takes online payment, create the links in the chosen Stripe account and set the three variables, because this is money and secrets.
- Depends on: L07-vercel-production-env-store, Stripe account chosen by Phill; depended by: Layer 6 /grow funnel, L07-stripe-payment-to-fulfilment-handover

### L07-vercel-cron-scheduler: Vercel cron jobs (31 scheduled routes) (P1, partial, customer path)

- Lives at: apps/web/vercel.json crons block; routes under apps/web/src/app/api/cron/; guarded by CRON_SECRET
- Purpose: Runs the timed back-end work: drip follow-up every 30 minutes, social publishing every 15 minutes, analytics sync, and the overnight digest that lists new leads.
- State: 24/10/2026: 31 crons configured; no /api/cron path appears in 3 days of production log groups, so none of the frequent jobs is running.
- Evidence:
  - Grounded 2026-10-24: vercel.json holds 31 cron paths, including /api/cron/drip-process every 30 minutes, /api/cron/social-publisher every 15 minutes and /api/cron/overnight-digest once a day (30 19) — apps/web/vercel.json (2bfd888ef, committed 23/10/2026)
  - Grounded 2026-10-24: 3-day runtime log groups by requestPath run down to paths with count 2 (/ 1114, /api/health 91) and hold no /api/cron path — Vercel MCP get_runtime_logs group_by requestPath since 3d (live, 24/10/2026)
  - lead: every cron on team unite-group stopped about 21:00 UTC on 04/09/2026, and on 03/10/2026 Phill chose to keep them off for now — memory/vercel-team-crons-stopped-2026-09-05.md (note modified 03/10/2026; Vercel setting not re-read)
- Check: Vercel MCP get_runtime_logs group_by requestPath since 24h shows /api/cron/drip-process about 48 times a day. (watched failing: yes)
- Failure modes: Crons switched off team-wide (lead: kept off by choice since 03/10/2026); CRON_SECRET mismatch makes the routes refuse the scheduler; A job runs past its maxDuration in vercel.json
- Customer sees on failure: No follow-up email after an enquiry; nothing visible on the page itself.
- Fix or owner: Phill: decide when crons come back on, because the team-wide switch is his (lead: kept off by choice since 03/10/2026). Agent: verify through the log groups after any change.
- Depends on: L07-vercel-production-deployment, L07-vercel-production-env-store; depended by: L07-crm-drip-follow-up, L07-crm-new-lead-alert, L07-meta-facebook-instagram, L07-linkedin-company-page

### L07-vercel-logs-and-error-alerting: Error logging and alerting for back-end failures (P1, partial, not on customer path)

- Lives at: apps/web/src/lib/error-reporting.ts (console only); Vercel runtime logs; Vercel log drains (none configured)
- Purpose: Tells someone when a connection or route breaks, so failures do not sit unseen.
- State: 24/10/2026: errors go to the console and Vercel logs only; the project has no log drains; no alert route found; 0 runtime errors in 7 days.
- Evidence:
  - Grounded 2026-10-24: error-reporting.ts says errors are logged to the console and surface in Vercel Logs and Observability "(no Sentry)" — apps/web/src/lib/error-reporting.ts lines 4-7 (2bfd888ef, committed 23/10/2026)
  - Grounded 2026-10-24: list_drains answered {"drains": []} — Vercel MCP list_drains (live, 24/10/2026)
  - Grounded 2026-10-24: get_runtime_errors found no runtime errors in 7 days — Vercel MCP get_runtime_errors (live, 24/10/2026)
- Check: NONE that alerts. Manual read only: Vercel MCP get_runtime_errors since 24h. (watched failing: no, so not yet a control)
- Failure modes: A connection fails and nobody is told until someone opens the logs; Logs age out before anyone looks (lead: Pro keeps 1 day of Observability data without Plus, Wiki/website-connections-socials-consoles-2026-10-23.md line 116)
- Customer sees on failure: Whatever the broken piece shows (a form error, a missing button); the business does not learn of it.
- Fix or owner: Agent: propose an alert path (a scheduled error check posting to an approved channel) by PR. Phill: approve the channel and any paid add-on, because both are account and money calls.
- Depends on: L07-vercel-production-deployment; depended by: every L07 connection

### L07-vercel-web-analytics: Vercel Web Analytics (the only analytics wired into the site) (P1, partial, not on customer path)

- Lives at: apps/web/src/app/layout.tsx lines 7 and 29 (Analytics from @vercel/analytics ^2.0.1); Vercel project setting Web Analytics
- Purpose: Counts page views and visitors so the funnel can be measured.
- State: 24/10/2026: not enabled on the project, so no page views are recorded; the script path falls through to the login redirect.
- Evidence:
  - Grounded 2026-10-24: count_pageviews answered 400 "web_analytics_not_enabled": "Web Analytics is not enabled for this project" — Vercel MCP count_pageviews for prj_IfUuJNLjXTE8VXqEGwLAleIGhiA0 (live, 24/10/2026)
  - Grounded 2026-10-24: https://unite-group.in/_vercel/insights/script.js answered 307 to https://unite-group.in/auth/login?redirectTo=%2F_vercel%2Finsights%2Fscript.js — curl (live, 24/10/2026 02:09 AEST)
  - Grounded 2026-10-24: layout.tsx imports Analytics from @vercel/analytics/react (line 7) and renders it (line 29) — apps/web/src/app/layout.tsx (2bfd888ef, committed 23/10/2026)
- Check: Vercel MCP count_pageviews for prj_IfUuJNLjXTE8VXqEGwLAleIGhiA0 returns a number, and curl of /_vercel/insights/script.js returns 200. (watched failing: yes)
- Failure modes: The setting is off on the project (current); While it is off, the script request falls through to proxy.ts and is sent to the login page (the speed-insights script answered 200 earlier on 24/10/2026)
- Customer sees on failure: Nothing visible; the business cannot see visits or where buyers drop off.
- Fix or owner: Phill: switch on Web Analytics for the project, because it is an account setting that may cost money. Agent: then confirm the script answers 200 and count_pageviews returns a number.
- Depends on: L07-vercel-production-deployment, L07-csp-connection-allowlist; depended by: Layer 11 measurement, Layer 6 funnel drop-off view
- CONTESTED by the refuters on 2026-10-24: Both checks named in how_to_check give the same result as the claim, word for word. Two later parts of the claim go further than any source supports.
Grounded 2026-10-24: the live Web Analytics script still redirects to the login page. The claim's own command returned "307 https://unite-group.in/auth/login?redirectTo=%2F_vercel%2Finsights%2Fscript.js", the same as the claim — curl -s -o /dev/null -w '%{http_code} %{redirect_url}' https://unite-group.in/_vercel/insights/script.js (date not shown)
Grounded 2026-10-24: the page-view count still fails with "Vercel API request failed (400: web_analytics_not_enabled). Web Analytics is not enabled for this project" — Vercel MCP count_pageviews, projectId prj_IfUuJNLjXTE8VXqEGwLAleIGhiA0 (date not shown)
Grounded 2026-10-24: unite-group.in belongs to that project ("projectId": "prj_IfUuJNLjXTE8VXqEGwLAleIGhiA0", "verified": true) — Vercel MCP ge

### L07-bing-webmaster-tools: Bing Webmaster Tools (P2, unknown, not on customer path)

- Lives at: Bing Webmaster (account not seen); no code in apps/web
- Purpose: Bing and Copilot index data, plus URL and sitemap submission.
- State: 24/10/2026: no Bing client, no BingSiteAuth.xml and no msvalidate tag; whether the site is registered is unknown.
- Evidence:
  - Grounded 2026-10-24: a whole-word grep for bing in apps/web finds only comments, a type field and archived migrations, no client — git grep -i -w bing (2bfd888ef, committed 23/10/2026)
  - Grounded 2026-10-24: apps/web/public holds no BingSiteAuth.xml and no verification file — git ls-tree HEAD apps/web/public/ (2bfd888ef, committed 23/10/2026)
  - lead: Bing can import sites from Search Console and verifies imported sites automatically — Wiki/website-connections-socials-consoles-2026-10-23.md line 43 (citing blogs.bing.com, 13/09/2019, updated 06/2025)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: Not registered: no Bing data and slower Bing and Copilot pickup
- Customer sees on failure: Nothing.
- Fix or owner: Phill: sign in to Bing Webmaster and import the site from Search Console, because the account is his.
- Depends on: L07-google-search-console; depended by: L07-indexnow, Layer 2 search

### L07-credentials-vault: Encrypted OAuth token store (credentials_vault, oauth_tokens, social_channels) (P2, partial, not on customer path)

- Lives at: Supabase tables credentials_vault, oauth_tokens and social_channels; encryption key VAULT_ENCRYPTION_KEY in Vercel env
- Purpose: Holds per-founder OAuth tokens for Google, mail, Xero and social accounts so the back end can act without asking again.
- State: 24/10/2026: credentials_vault google 9 rows (last updated 10/08/2026, none in the last 7 days), imap 2, xero 3 (last 06/10/2026); oauth_tokens 0 rows; social_channels 0 rows.
- Evidence:
  - Grounded 2026-10-24: credentials_vault rows by service: google 9 (latest update 10/08/2026, none in the last 7 days), imap 2, xero 3 (latest 06/10/2026) — Supabase MCP execute_sql, aggregates only (live, 24/10/2026 00:46 AEST)
  - Grounded 2026-10-24: oauth_tokens holds 0 rows and social_channels 0 rows — Supabase MCP execute_sql (live, 24/10/2026)
  - Grounded 2026-10-24: VAULT_ENCRYPTION_KEY is required at production start-up — apps/web/src/instrumentation.ts lines 15-20 (2bfd888ef, committed 23/10/2026)
- Check: Read-only aggregate by service with max(updated_at); a real token-refresh test per account was not run. (watched failing: no, so not yet a control)
- Failure modes: Google tokens issued more than 7 days ago in Testing mode are likely dead (inference, not tested); VAULT_ENCRYPTION_KEY rotated: stored tokens become unreadable
- Customer sees on failure: Nothing directly.
- Fix or owner: Phill: reconnect Google accounts and hold the vault key, because accounts and secrets are his. Agent: add a real token-liveness check by PR.
- Depends on: L07-supabase-production-database, L07-vercel-production-env-store, L07-google-oauth-client; depended by: L07-google-search-console, L07-ga4-measurement, L07-founder-connector-health-route

### L07-founder-connector-health-route: Founder connector health route /api/health/connectors (P2, partial, not on customer path)

- Lives at: apps/web/src/app/api/health/connectors/route.ts (needs a founder session)
- Purpose: Meant to show which CRM integrations are configured and connected.
- State: 24/10/2026 (code read; not called, it needs a founder login): presence checks only, and oauthConnected is a literal false for every OAuth connector, so it can never show a working connection.
- Evidence:
  - Grounded 2026-10-24: oauthConnected: false is a literal at lines 69, 81, 94, 105, 116, 128, 140, 153 and 166 (line 69: 'Would check credentials_vault in prod'); only GitHub does a real read, lines 190-204 — health/connectors/route.ts (2bfd888ef, committed 23/10/2026)
  - Grounded 2026-10-24: Search Console, GA4 and Meta count as configured only through envPresent('GSC_PROPERTY_ID'), envPresent('GA4_PROPERTY_ID') and envPresent('META_APP_ID') — same file lines 101, 112 and 123 (2bfd888ef, committed 23/10/2026)
- Check: NONE that proves a connection; this route is the would-be check and it cannot go green for any OAuth connector. (watched failing: no, so not yet a control)
- Failure modes: Reports 'not connected' forever, even after a real connection (a check that cannot pass); Checks META_APP_ID while the Meta connect route reads FACEBOOK_APP_ID
- Customer sees on failure: Nothing; the founder gets a wrong picture of which connections work.
- Fix or owner: Agent: replace the literals with real token or API reads, as the GitHub row already does, by PR with a red control. Phill: merge.
- Depends on: L07-credentials-vault, L07-vercel-production-env-store; depended by: L07-google-search-console, L07-ga4-measurement, L07-meta-facebook-instagram, L07-linkedin-company-page

### L07-google-business-profile: Google Business Profile for Unite Group (P2, unknown, not on customer path)

- Lives at: Google Business Profile (Phill's Google login; existence not seen); no code in apps/web
- Purpose: Local search presence and the honest source of reviews; /grow sells profile upkeep to customers.
- State: 24/10/2026: no profile link on the live pages, no Business Profile API code and no business.manage scope; whether a profile exists is unknown.
- Evidence:
  - Grounded 2026-10-24: git grep -i for business.manage, mybusiness and businessprofile in apps/web/src found no Business Profile API code — git grep (2bfd888ef, committed 23/10/2026)
  - Grounded 2026-10-24: live /grow, /cards and /cards/order hold no Business Profile, Maps or social profile links — curl and grep (live, 24/10/2026 00:46 AEST)
  - lead: API access needs a profile verified and active for 60 or more days with a website, and Google states no approval time — Wiki/website-connections-socials-consoles-2026-10-23.md lines 62 and 215 (Google page not opened by me)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: No profile: absent from local map results; API access stays at 0 QPM until Google approves it (lead)
- Customer sees on failure: Nothing on the site; the business is hard to find locally.
- Fix or owner: Phill: say whether a profile exists, then create or verify it and apply for API access, because the account is his.
- Depends on: Phill's Google account; depended by: Layer 2 local search, /grow Local Growth promise

### L07-indexnow: IndexNow ping on publish (P2, unknown, not on customer path)

- Lives at: Not built: no key file in apps/web/public and no ping code; only an includes_indexnow column in the generated database types
- Purpose: Tells Bing and the other IndexNow engines the moment a page changes.
- State: 24/10/2026: not built.
- Evidence:
  - Grounded 2026-10-24: git grep -i indexnow over the repo matches only includes_indexnow in apps/empire/types/supabase.ts and types/supabase.ts — git grep (2bfd888ef, committed 23/10/2026)
  - Grounded 2026-10-24: the top level of apps/web/public has no key .txt file (its text files are llms.txt and robots.txt) — git ls-tree HEAD apps/web/public/ (2bfd888ef, committed 23/10/2026)
  - Grounded 2026-10-24: IndexNow wants a UTF-8 key file at the site root and takes up to 10,000 URLs per POST — https://www.indexnow.org/documentation (date not shown)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: New or changed pages wait for a normal crawl
- Customer sees on failure: Nothing.
- Fix or owner: Agent: add the key file and a ping on deploy by PR. Phill: merge.
- Depends on: L07-vercel-production-deployment, L07-bing-webmaster-tools; depended by: Layer 2 search freshness

### L07-linkedin-company-page: LinkedIn connector (P2, partial, not on customer path)

- Lives at: apps/web/src/app/api/auth/linkedin/{authorize,callback}/route.ts; lib/integrations/social/publisher.ts line 95 and analytics.ts lines 191-221; LINKEDIN_CLIENT_ID and LINKEDIN_CLIENT_SECRET in Vercel env
- Purpose: Post as the company page and read page analytics.
- State: 24/10/2026: app credentials are present in production, so F6's 'LINKEDIN_* missing' is out of date; 0 channels connected; posting uses /v2/ugcPosts and analytics sends LinkedIn-Version 202401.
- Evidence:
  - Grounded 2026-10-24: /api/health/social reported LinkedIn configured and /api/health lists linkedin — curl (live, 24/10/2026 02:14 AEST)
  - Grounded 2026-10-24: F6 still says 'only FACEBOOK_APP_SECRET, LINKEDIN_*, TIKTOK_* are missing' — FOUNDER-QUEUE.md line 52 (2bfd888ef, committed 23/10/2026)
  - Grounded 2026-10-24: publisher.ts line 95 posts to 'https://api.linkedin.com/v2/ugcPosts' and analytics.ts line 196 sends 'LinkedIn-Version': '202401' — git grep on the Mini (2bfd888ef, committed 23/10/2026)
  - Grounded 2026-10-24: social_channels holds 0 rows — Supabase MCP execute_sql (live, 24/10/2026)
- Check: Connect once through /api/auth/linkedin/authorize, then confirm a social_channels row with is_connected true. (watched failing: no, so not yet a control)
- Failure modes: A deprecated version header is refused (lead: LinkedIn names 202401 as returning an error, Wiki/website-connections-socials-consoles-2026-10-23.md line 87); Community Management API tier not granted (lead: vetted product, Wiki/website-connections-socials-consoles-2026-10-23.md line 72)
- Customer sees on failure: Nothing on the site.
- Fix or owner: Phill: one connect click as page admin, because the account is his. Agent: correct the F6 wording and move calls to the versioned /rest API by PR.
- Depends on: L07-vercel-production-env-store; depended by: Layer 4 social proof, /grow Lead Machine posting promise

### L07-meta-facebook-instagram: Meta connector (Facebook Page and Instagram) (P2, partial, not on customer path)

- Lives at: apps/web/src/app/api/auth/meta/{authorize,callback}/route.ts; lib/integrations/social/{publisher,engagement,analytics}.ts; FACEBOOK_APP_ID and FACEBOOK_APP_SECRET in Vercel env
- Purpose: Connect, post to and read the business's Facebook Page and Instagram account.
- State: 24/10/2026: not configured in production; 0 social channels connected; code calls Graph v18.0 and v19.0, both past Meta's expiry dates; the connect link carries business=synthex (internal engine key).
- Evidence:
  - Grounded 2026-10-24: /api/health lists social ["linkedin","youtube"] with no meta, and /api/health/social reported META_APP_ID and META_APP_SECRET missing — curl (live, 24/10/2026 02:14 AEST)
  - Grounded 2026-10-24: non-test code calls graph.facebook.com v18.0 once, v19.0 eight times, v21.0 six times and v22.0 five times — git grep -o (2bfd888ef, committed 23/10/2026)
  - Grounded 2026-10-24: Meta lists v18.0 expiring 26/01/2026, v19.0 21/05/2026 and v22.0 20/05/2027 — https://developers.facebook.com/docs/graph-api/changelog/versions (date not shown)
  - Grounded 2026-10-24: social_channels holds 0 rows — Supabase MCP execute_sql (live, 24/10/2026)
- Check: curl https://unite-group.in/api/health and confirm meta in integrations.social, then a connected social_channels row. (watched failing: yes)
- Failure modes: App secrets missing (F6); Calls on expired versions are moved to an older usable version and may break (inference, not tested); Advanced Access for other people's accounts needs App Review and Business Verification (lead: Wiki/website-connections-socials-consoles-2026-10-23.md line 81)
- Customer sees on failure: No posts or social proof; nothing breaks on the site itself.
- Fix or owner: Phill: create or retrieve the Meta app secrets and set them in Vercel (F6), because secrets are his. Agent: move Graph calls to a current version by PR.
- Depends on: L07-vercel-production-env-store, L07-vercel-cron-scheduler; depended by: /grow Lead Machine posting promise, Layer 4 social proof

### L07-site-agent-voice-elevenlabs: Voice call-to-action (ElevenLabs agent) (P2, partial, not on customer path)

- Lives at: apps/web/src/app/api/agent/voice/signed-url/route.ts; ELEVENLABS_API_KEY and ELEVENLABS_SITE_AGENT_ID in Vercel env
- Purpose: Lets a visitor talk to the site agent by voice.
- State: 24/10/2026: dark: it needs an active site key (none) and ELEVENLABS_SITE_AGENT_ID, which F11 keeps unset until a durable mint cap ships.
- Evidence:
  - Grounded 2026-10-24: the route reads ELEVENLABS_API_KEY and ELEVENLABS_SITE_AGENT_ID (lines 142-143) and imports the site-key and quota checks — apps/web/src/app/api/agent/voice/signed-url/route.ts (2bfd888ef, committed 23/10/2026)
  - Grounded 2026-10-24: F11 is open: sign off @elevenlabs/react for apps/web, and set ELEVENLABS_SITE_AGENT_ID in production only after the durable daily mint cap ships — FOUNDER-QUEUE.md line 57 (2bfd888ef, committed 23/10/2026)
  - Grounded 2026-10-24: connections.md keeps ElevenLabs TTS credentials (ELEVENLABS_API_KEY, ELEVENLABS_VOICE_ID) in ~/.hermes/.env for video tools — ~/.claude/skills/library/connections.md line 54 (date not shown)
- Check: NONE (blocked by F9 and F11). (watched failing: no, so not yet a control)
- Failure modes: Agent ID unset: the route stays dark; No mint cap: voice spend is uncapped (the reason F11 waits)
- Customer sees on failure: No voice button.
- Fix or owner: Phill: sign off the new dependency and set the agent ID (F11), because secrets and spend are his.
- Depends on: L07-site-chat-agent-anthropic, L07-vercel-production-env-store; depended by: /grow chat and voice promise

### L07-social-health-route: Public social config route /api/health/social (P2, known, not on customer path)

- Lives at: apps/web/src/app/api/health/social/route.ts (public under /api/health)
- Purpose: Lists which social platforms have app credentials set.
- State: 24/10/2026: LinkedIn and Reddit configured; Meta missing META_APP_ID and META_APP_SECRET; TikTok missing both keys; YouTube missing YOUTUBE_API_KEY; overall partial.
- Evidence:
  - Grounded 2026-10-24: the route reported Meta not configured (META_APP_ID and META_APP_SECRET missing), LinkedIn configured, TikTok not configured (both keys missing), YouTube not configured (YOUTUBE_API_KEY missing), Reddit configured — curl (live, 24/10/2026 00:46 AEST)
  - Grounded 2026-10-24: the Meta connect callback reads FACEBOOK_APP_ID and FACEBOOK_APP_SECRET, not the META_* pair — apps/web/src/app/api/auth/meta/callback/route.ts lines 43-44 (2bfd888ef, committed 23/10/2026)
  - Grounded 2026-10-24: /api/health leaves reddit out because isPlatformConfigured also needs REDDIT_USERNAME and REDDIT_PASSWORD — apps/web/src/lib/integrations/social.ts lines 126 and 149-166 (2bfd888ef, committed 23/10/2026)
- Check: curl https://unite-group.in/api/health/social and compare it with the social list in /api/health. (watched failing: yes)
- Failure modes: Checks a different variable pair from the Meta connect route, so the two health routes can disagree; Presence only: an expired or revoked secret still reads as configured
- Customer sees on failure: Nothing; it is an operator check.
- Fix or owner: Agent: align the route with the variable names the connect routes read, by PR. Phill: merge.
- Depends on: L07-vercel-production-env-store; depended by: L07-meta-facebook-instagram, L07-linkedin-company-page, L07-tiktok, L07-youtube-channel

### L07-tiktok: TikTok connector (P2, partial, not on customer path)

- Lives at: apps/web/src/app/api/auth/tiktok/{authorize,callback}/route.ts; lib/integrations/social/publisher.ts line 117 and tiktok-upload.ts; TIKTOK_CLIENT_KEY and TIKTOK_CLIENT_SECRET in Vercel env
- Purpose: Post short videos to TikTok.
- State: 24/10/2026: not configured in production; the scope asks for video.publish while the code calls the drafts (inbox) upload endpoint.
- Evidence:
  - Grounded 2026-10-24: /api/health/social reported TIKTOK_CLIENT_KEY and TIKTOK_CLIENT_SECRET missing — curl (live, 24/10/2026 00:46 AEST)
  - Grounded 2026-10-24: scope 'user.info.basic,video.list,video.publish' (social.ts line 98) while publisher.ts line 117 calls open.tiktokapis.com/v2/post/publish/inbox/video/init/ — git grep (2bfd888ef, committed 23/10/2026)
  - lead: the drafts (inbox) upload needs the video.upload scope, and unaudited apps post privately only — Wiki/website-connections-socials-consoles-2026-10-23.md lines 74 and 92 (citing developers.tiktok.com, 04/08/2026)
- Check: curl https://unite-group.in/api/health/social shows TikTok configured true. (watched failing: yes)
- Failure modes: Secrets missing (F6); Scope and endpoint mismatch makes uploads fail (lead); Posts stay private until a TikTok audit (lead)
- Customer sees on failure: Nothing on the site.
- Fix or owner: Phill: set the TikTok app secrets and request the audit (F6), because secrets and accounts are his. Agent: fix the scope or endpoint by PR.
- Depends on: L07-vercel-production-env-store; depended by: /grow Lead Machine posting promise

### L07-x-and-pinterest: X (Twitter) and Pinterest (P2, partial, not on customer path)

- Lives at: No code in apps/web
- Purpose: Possible extra posting channels; X charges per post.
- State: 24/10/2026: not built and not required by any current offer.
- Evidence:
  - Grounded 2026-10-24: git grep -i for api.x.com, api.twitter.com and api.pinterest.com in apps/web/src returned nothing; control: api.linkedin.com found in 3 files — git grep (2bfd888ef, committed 23/10/2026)
  - lead: X is pay per use: a post costs $0.015 and a post with a link $0.200 — Wiki/website-connections-socials-consoles-2026-10-23.md lines 73 and 89 (vendor page not opened by me)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: Not applicable until built
- Customer sees on failure: Nothing.
- Fix or owner: Phill: decide whether these channels are wanted and approve any X spend, because spend is his.
- Depends on: none recorded; depended by: none recorded
- DEFECT: blank or invalid fields: depends_on/depended_by

### L07-youtube-channel: YouTube connector and video embeds (P2, partial, not on customer path)

- Lives at: apps/web/src/app/api/auth/youtube/{authorize,callback}/route.ts; lib/integrations/social/youtube-upload.ts; uses GOOGLE_CLIENT_ID with scopes youtube.upload and youtube.readonly
- Purpose: Upload and host short videos and embed them on pages.
- State: 24/10/2026: counts as configured through the Google client; YOUTUBE_API_KEY missing; no channel connected; CSP frame-src has no YouTube host, so embeds would be blocked.
- Evidence:
  - Grounded 2026-10-24: /api/health lists youtube while /api/health/social reported YouTube not configured with YOUTUBE_API_KEY missing — curl (live, 24/10/2026 00:46 AEST)
  - Grounded 2026-10-24: the YouTube platform reads GOOGLE_CLIENT_ID and GOOGLE_CLIENT_SECRET with youtube.upload and youtube.readonly scopes — apps/web/src/lib/integrations/social.ts lines 104-119 (2bfd888ef, committed 23/10/2026)
  - Grounded 2026-10-24: frame-src is "'self' https://accounts.google.com" only — apps/web/src/proxy.ts line 41 (2bfd888ef, committed 23/10/2026)
- Check: NONE. Proposed: a connected social_channels row for youtube and a test embed checked in the browser console. (watched failing: no, so not yet a control)
- Failure modes: The two health routes disagree on whether YouTube is configured; An embed is blocked by CSP; Testing-mode Google tokens expire after 7 days
- Customer sees on failure: An empty video frame if an embed is added without a CSP change.
- Fix or owner: Phill: connect the channel, because the account is his. Agent: change CSP frame-src by PR when a video is placed.
- Depends on: L07-google-oauth-client, L07-csp-connection-allowlist; depended by: Layer 4 films and video, /grow monthly video promise

## Pieces that should exist but were not found

- New-enquiry alert: Charter section 3: every connection needs a check that goes red and someone is told; a lead nobody sees is a lost sale. (looked: apps/web/src/app/api/leads/route.ts grep for notify, telegram, slack, sendEmail, sendgrid, resend and webhook (none; control 18 drip or crm_leads lines); all crm_leads readers in apps/web/src at 2bfd888ef)
- Paid card order handover (Stripe payment to CRM record and alert): A buyer who pays $249 or $449 must be recorded, told what happens next and delivered to. (looked: apps/web/src/app/api/webhooks/stripe/route.ts; stripe_events type counts (0 checkout.session); connections.md Stripe rows (lines 15-17 and 48; no CARSI row))
- Which Stripe account(s) send events to /api/webhooks/stripe: The 23 stored live events come from at least one account; connections.md lists separate Unite-Group and internal-engine accounts, and card payments run on CARSI Pty Ltd's account (settled). (looked: stripe_events aggregates (payloads not read); Vercel logs (one request in 24 hours, response not read); Stripe dashboards not opened (money systems))
- SendGrid key, verified sender and sending domain: Drip and campaign emails send through SendGrid; without a key and a verified sender nothing goes out. (looked: sendgrid.ts, integrations/status/route.ts, connections.md (0 sendgrid lines); no public route exposes SendGrid presence)
- Search Console property and who owns it: Charter layers 2 and 7 list Search Console; the sitemap must be submitted. (looked: repo grep (client idle, no scope); DNS TXT (one google-site-verification record, purpose unknown); the console is Phill-held)
- GA4 property and tag: Charter layer 7 lists GA4; Vercel Web Analytics is not enabled, so the site measures nothing today. (looked: repo grep for gtag, googletagmanager and @next/third-parties; live HTML of /grow, /cards and /cards/order; Vercel count_pageviews)
- Google Business Profile for Unite Group: Charter layers 2 and 7; /grow sells profile upkeep, so our own should exist. (looked: repo grep for business.manage, mybusiness and businessprofile; live pages for profile links)
- Bing Webmaster registration: Charter layers 2 and 7 list Bing. (looked: repo whole-word grep for bing; apps/web/public for BingSiteAuth.xml; no account access)
- IndexNow key file and ping: Charter layer 7 lists IndexNow. (looked: repo grep for indexnow; git ls-tree of apps/web/public)
- Domain registrar and renewal date for unite-group.in: A lapsed domain takes the whole site and its email down. (looked: Vercel list_project_domains (no registrar field read); DNS lookups; no WHOIS or registrar account checked)
- Mailbox behind the published @unite-group.in contact address: The privacy and terms pages publish it, so customer and privacy requests arrive there. (looked: live /privacy-policy and /terms-of-service; MX lookup; Workspace admin not accessible)
- Caller that polls /api/health about 30 times a day: If it is an uptime monitor, its alert route belongs in the register; if not, the site has no uptime alert. (looked: Vercel log groups by requestPath (counts only; the caller is not shown))
- Production presence of GSC_PROPERTY_ID, GA4_PROPERTY_ID, STRIPE_SECRET_KEY, STRIPE_WEBHOOK_SECRET and DRIP_LIVE_SEND_ENABLED: Each switches a back-end connection on; presence decides whether the feature can run. (looked: Only founder-session routes (/api/health/connectors, /api/integrations/status) report these; not called; the Vercel env list was not read)
- Composio managed connections for posting: connections.md names Composio the cross-environment default, and the research page recommends it for posting. (looked: connections.md lines 23 and 34 (claude.ai Composio connector NEEDS AUTH); no composio link attempted)
- Vercel plan tier and whether Observability Plus is on: Sets log retention and what Web Analytics would cost once switched on. (looked: connections research page lines 116, 222 and 230 (not probed there); lead: the cron memory note says billing showed normal Pro usage on 02/10/2026; Vercel billing not opened)

## Not looked at by this pass

- Vercel project settings: cron switch, Web Analytics switch, plan tier and the env variable list (founder-held; env listing avoided as an env dump)
- Stripe dashboards for the Unite-Group and CARSI Pty Ltd accounts, webhook endpoint registrations and Payment Link settings (money systems); the pay links were not opened
- Google Cloud consent screen, Search Console, GA4, Business Profile and Bing Webmaster consoles (Phill-held)
- SendGrid account, sender verification and sending domain
- Domain registrar, WHOIS and renewal date
- Google Workspace admin and the mailbox behind the published contact address
- Social app dashboards (Meta, LinkedIn, TikTok, YouTube) and Composio links
- stripe_events payloads, crm_leads rows and credentials_vault values (aggregates only; personal data and secrets not read)
- Outcome of the one /api/webhooks/stripe request in the last 24 hours (the log query timed out)
- Supabase API logs that would tie the live /api/health read to lksfwktwtmyznckodsau (query_logs refused by the local Supabase write gate)
- Founder-session routes /api/health/connectors and /api/integrations/status (need a founder login)
- Browser test of CSP effects on GA4, YouTube embeds or the chat widget
- Internal connections not on the website path: Xero, Linear, GitHub, Telegram, HeyGen, Cloudinary, WhatsApp, Plaud, RestoreAssist and internal-engine webhooks
- DataForSEO and other data sources for the free audit promised on /grow (funnel layer)
- donectl status and selftest were not run; nothing in this file is a Done claim

## Sources opened

- /Users/phillmcgurk/2nd Brain/2nd Brain/Wiki/website-operating-system-charter-2026-10-24.md
- /Users/phillmcgurk/2nd Brain/2nd Brain/Wiki/nexus-os.md
- /Users/phillmcgurk/2nd Brain/2nd Brain/Wiki/nexus-doctrine.md
- /Users/phillmcgurk/2nd Brain/2nd Brain/Wiki/customer-capability-inventory-2026-10-23.md
- /Users/phillmcgurk/2nd Brain/2nd Brain/Wiki/unite-group-nexus-ground-truth-2026-10-23.md (lines 54-64 and 296 re-read)
- /Users/phillmcgurk/2nd Brain/2nd Brain/Wiki/website-connections-socials-consoles-2026-10-23.md (read in full; lead lines re-read)
- /Users/phillmcgurk/.claude/skills/library/connections.md (87 lines; Stripe, Telegram, ElevenLabs, Parked and Composio rows re-read)
- /Users/phillmcgurk/.claude/projects/-Users-phillmcgurk/memory/vercel-team-crons-stopped-2026-09-05.md (lead only)
- Mini home clone at 2bfd888ef (git grep and git show only), API routes: apps/web/src/app/api/{auth/google/authorize,health,health/connectors,health/google,health/social,leads,webhooks/stripe,integrations/status}/route.ts
- Mini home clone at 2bfd888ef, more code: apps/web/src/app/api/{agent,agent/voice/signed-url,auth/meta/callback}/route.ts; app/cards/order/{order-view,enquiry-form}.tsx; app/grow/{packages.ts,lead-form.tsx}; app/layout.tsx
- Mini home clone at 2bfd888ef, libraries: apps/web/src/lib/integrations/{social,sendgrid,google-search-console,google-analytics}.ts, lib/integrations/social/{publisher,analytics}.ts, lib/campaigns/drip-processor.ts, lib/ai/client.ts
- Mini home clone at 2bfd888ef, other code: apps/web/src/lib/middleware/rate-limit.ts, lib/error-reporting.ts, instrumentation.ts, proxy.ts
- Mini home clone at 2bfd888ef, config and docs: apps/web/vercel.json, apps/web/package.json, apps/web/docs/GOOGLE-OAUTH-SETUP.md, CLAUDE.md, FOUNDER-QUEUE.md; git ls-tree of apps/web/public and the auth, social and site-agent folders
- Live GETs 24/10/2026 (00:46 to 02:14 AEST): https://unite-group.in/api/health, /api/health/social, /grow, /cards, /cards/order, /privacy-policy, /terms-of-service, /robots.txt, /sitemap.xml, /_vercel/insights/script.js, /_vercel/speed-insights/script.js, https://www.unite-group.in/
- DNS lookups 24/10/2026: dig NS, MX and TXT for unite-group.in; TXT _dmarc; TXT and CNAME at google, s1 and s2 _domainkey (em, em1 and url checked earlier)
- Vercel MCP 24/10/2026: list_deployments, list_project_domains, get_runtime_logs (group_by requestPath, 24h and 3d), get_runtime_errors (7d), count_pageviews, list_drains
- Supabase MCP 24/10/2026, read-only role on lksfwktwtmyznckodsau: list_projects; information_schema columns; aggregate counts on crm_leads, stripe_events, site_keys, drip tables, social_channels, oauth_tokens, credentials_vault
- https://developers.facebook.com/docs/graph-api/changelog/versions (WebFetch 24/10/2026)
- https://www.indexnow.org/documentation (WebFetch 24/10/2026)
- https://developers.google.com/identity/protocols/oauth2 (WebFetch 24/10/2026, page updated 16/10/2026)

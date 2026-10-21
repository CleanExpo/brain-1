---
title: "SL-12 — Email and SMS marketing"
type: service
service: "email-sms"
captured: "2026-10-22"
tags: [service-library, email-sms]
---

# SL-12 — Email and SMS marketing

Links: [[service-library]] · [[client-journey-map]] · related services [[sl-13-cro-landing-pages]] · [[sl-14-analytics-attribution]] · [[sl-08-content-marketing]] · [[sl-11-paid-media]] · [[sl-15-reputation-reviews]]

Email and SMS marketing means lifecycle and drip sequences, newsletters, and transactional-adjacent nudges sent to people who have agreed to hear from a group business. Examples are a CARSI course-interest sequence, RestoreAssist trial onboarding and conversion emails, and review requests and rebooking reminders for DR and CCW. It is the cheapest channel the group owns, because there is no media cost per message. It is also the most regulated: Australia's Spam Act puts the burden of proving consent on the sender, and Gmail and Yahoo now reject or junk bulk mail that is not authenticated. Candidate client metrics: RestoreAssist trial-to-paid conversion and trial sign-ups from nurtured leads; CARSI paid enrolments from course-interest sequences; repeat bookings and review volume for service businesses. Prior vault leads (Tier 3): [[omnisend-mcp-email-agent-nextnewthing-2026-10-22-ingest]], [[ai-sales-emails-kristen-jeffrey-zapier-nextnewthing-2026-10-22-ingest]]. Prior obligations map: [[sfc-v1-au-privacy-spam-acl-obligations-2026-10-22]].

## What good looks like
- **Consent first, with proof kept.** ACMA says "you must first have consent from the person who will receive them". That applies even when someone else sends the messages for you. "Under the Spam Act, it's up to you to prove that you have a person's consent", so every address needs a stored record of who consented, when and how — https://www.acma.gov.au/avoid-sending-spam [VERIFIED]
- **Express consent beats inferred consent, and a purchase alone is not consent.** Express consent is "best practice". Inferred consent needs an ongoing relationship and directly related marketing, and "does not cover sending messages after someone has just bought something". You cannot email someone to ask for consent, because that email is itself a marketing message — https://www.acma.gov.au/avoid-sending-spam [VERIFIED]
- **Identify the sender.** Each message must "accurately identify your name or business name", include correct contact details, and keep them correct for 30 days. When Synthex sends for CARSI, the message identifies CARSI as the authorising business — https://www.acma.gov.au/avoid-sending-spam [VERIFIED]
- **Unsubscribe works within the law's limits.** The unsubscribe must be honoured "within 5 working days", be free, keep working for 30 days, and not require a login or extra personal information — https://www.acma.gov.au/avoid-sending-spam [VERIFIED]
- **Bulk-sender authentication for Gmail.** Above 5,000 messages a day to Gmail, a sender must "Set up SPF and DKIM" and set up DMARC (a `p=none` policy is allowed). It must also keep the spam rate "below 0.30%", use TLS, and keep valid forward and reverse DNS. Treat these as the floor for every group domain whatever the volume — https://support.google.com/a/answer/81126 [VERIFIED]
- **One-click unsubscribe headers.** Gmail requires that "Marketing messages and subscribed messages must support one-click unsubscribe" using `List-Unsubscribe-Post: List-Unsubscribe=One-Click` together with `List-Unsubscribe`, plus a visible link in the body — https://support.google.com/a/answer/81126 [VERIFIED]
- **Yahoo is stricter on timing.** Yahoo asks bulk senders to "Publish a valid DMARC policy with at least p=none", "Honor unsubscribes within 2 days", and keep the spam rate below 0.3%. The design target is therefore 2 days, not ACMA's 5 working days — https://senders.yahooinc.com/best-practices/ [VERIFIED]
- **RFC 8058 is the standard behind one-click.** It defines "a method for signaling a one-click function for the List-Unsubscribe email header field". The POST target must also stop link-scanners from triggering accidental unsubscribes — https://www.rfc-editor.org/rfc/rfc8058.txt [VERIFIED]
- **DMARC aligns the visible From domain with SPF or DKIM.** RFC 7489 lets a domain "express domain-level policies and preferences for message validation, disposition, and reporting". Good means progressing from `p=none` with `rua` reports to `quarantine` once reports are clean — https://www.rfc-editor.org/rfc/rfc7489.txt [VERIFIED]
- **SMS branded sender IDs must be registered.** ACMA says "From 1 July 2026", texts sent with an organisation's name as the sender "will need to have the sender ID registered". This is already in force, and registration needs current ABR contact details for the ABN — https://www.acma.gov.au/sms-sender-id-register [VERIFIED]
- **SMS unsubscribe needs a reply path.** ACMA warns that alphanumeric SMS headers "are generally not capable of receiving return messages". A branded-sender SMS therefore needs another opt-out route, such as a link or a 1800 number — https://www.acma.gov.au/avoid-sending-spam [VERIFIED]
- **Monitor reputation through Gmail's own data.** Postmaster Tools reports spam rate and domain and IP information for mail sent to personal Gmail accounts. It is the source for the 0.3% threshold — https://support.google.com/a/answer/9981691 [VERIFIED]

## How Synthex produces it
1. **Inputs**: the consent source and list provenance from [[cj-04-access-connections]] (ESP or CRM export, with consent fields); the brand voice and approved facts; the lifecycle trigger (for example a RestoreAssist trial started, or a CARSI course page viewed and email captured).
2. **Sequence design**: the `email-specialist` skill (Synthex `.claude/skills/email-specialist/SKILL.md`) writes each sequence against its cadence map, frequency cap, quiet hours and cross-client boundary. Each sequence ends with an open, click or conversion target, a kill threshold and a sender-reputation guard. The `cro-specialist` names the friction the sequence must close.
3. **Copy**: `senior-copywriter` / `nexus-copywriter` writes the emails, and every claim is evidence-tagged. Images go only through the grounded image pipeline.
4. **Sending stack (existing code)**: packages `resend`, `@sendgrid/mail` and `nodemailer` are in `package.json`. Email modules live in `lib/email.ts`, `lib/email-service.ts` and `lib/email/*` (for example `thirty-day-checkin-email.ts` and `win-notification-email.ts`). Routes are `app/api/email` and `app/api/newsletter/unsubscribe/route.ts`. No `List-Unsubscribe` header was found in `lib/` or `app/` by grep on 22/10/2026, which is a likely gap that the coordinator should confirm.
5. **Domain readiness**: the DNS check confirms SPF, DKIM and DMARC alignment per brand sending domain, using a dedicated subdomain for marketing (for example `news.` or `mail.`).
6. **Review and send**: a human approves the first send of each sequence in the business's name. After that, the sequence runs on its triggers.

## Automation and agents
- **Unattended**: DNS and authentication checks, list hygiene (bounce and complaint suppression), trigger-based sequence execution once approved, A/B subject-line tests within the cadence cap, Postmaster and ESP reputation pulls, and unsubscribe processing (target under 48 hours). Cadence: reputation checks daily, sequence performance weekly.
- **Human required**: approving any new list source (bought or imported lists are never accepted without consent records); the first send of each new sequence; the SMS sender ID registration (it needs ABN and ABR authority); DNS changes on production domains; and any message making outcome or price claims.
- **Fail-closed rule**: missing consent provenance means the address is suppressed, not sent to.

## Tools and APIs
- **Resend** — developer email API (REST, SMTP relay, SDKs). The Free plan has a "Daily limit 100". Domain add-ons cost $20/mo, and dedicated IPs ($30/mo) are for senders over 3,000 emails a day on Scale. Prices are USD, checked 22/10/2026; paid tier totals were not extracted. Already a Synthex dependency — https://resend.com/pricing [VERIFIED]
- **Postmark** — transactional-first email with separate Message Streams for broadcast. The Free plan is "100 emails/month" with "No overages allowed". Paid tiers were not extracted (checked 22/10/2026) — https://postmarkapp.com/pricing [VERIFIED]
- **Twilio SendGrid** — email API and marketing campaigns, offering a "free trial—no credit card required". Plan prices were not extracted (checked 22/10/2026). Already a Synthex dependency (`@sendgrid/mail`) — https://sendgrid.com/en-us/pricing [VERIFIED]
- **Google Postmaster Tools** — free spam-rate and authentication dashboard for Gmail traffic. Needs DNS verification of the domain — https://support.google.com/a/answer/9981691 [VERIFIED]
- **ACMA SMS Sender ID Register** — mandatory registration for branded sender IDs from 1 July 2026. Needs an ABN with current ABR contacts — https://www.acma.gov.au/sms-sender-id-register [VERIFIED]
- **SMS gateway (for example Twilio, MessageMedia)** — not researched this run. Any AU SMS provider must support registered sender IDs and STOP handling — https://www.acma.gov.au/sms-sender-id-register [INFERENCE] (from the register's industry-rules note)

## Open-source candidates
- **knadh/listmonk** — self-hosted newsletter and mailing-list manager (Go plus Postgres) that sends through any SMTP or API relay. AGPL-3.0, 23,902 stars, last push 21/10/2026 — https://github.com/knadh/listmonk [VERIFIED]
- **mautic/mautic** — open-source marketing automation (campaigns, segments, lead scoring, drip sequences). GitHub reports NOASSERTION; the LICENSE file says "Mautic is released under the GPL v3". 10,822 stars, last push 21/10/2026 — https://github.com/mautic/mautic [UNCONFIRMED]

## What we have
- Welcome and drip crons, email queue, visibility-push emails; SendGrid service and Twilio SMS exist but nothing calls them; `EmailCampaign` model unused. [UNCONFIRMED]

Inventory of Synthex `3f399d12c` and Unite-Group `origin/main` `e4d92d8ff` (22/10/2026, read-only agent). "Wired" means a route or cron imports it, not that it works with live credentials.

## Gap
Email sends exist; missing is a Spam Act consent register, Gmail/Yahoo bulk-sender compliance checks (SPF, DKIM, DMARC, one-click unsubscribe) and wired SMS. [INFERENCE] (from What we have and this note's research)

## KPIs and tests
**KPIs**
- Delivered rate and hard-bounce rate, from the ESP. Weekly.
- Spam complaint rate, from Postmaster Tools and the ESP. Daily. Target under 0.1%, hard ceiling 0.3%.
- Click-to-conversion (trial, enrolment, booking) per sequence, from Analytics or PostHog. Weekly.
- Unsubscribe rate per send, and the median time to process an unsubscribe.
- For SMS: delivery rate and opt-out rate.

**Automated QA checks (pass/fail)**
1. **SPF.** Pass if the sending domain has exactly one SPF record that includes the ESP.
2. **DKIM.** Pass if the DKIM selector resolves and an ESP test message shows `dkim=pass`.
3. **DMARC.** Pass if a `_dmarc` TXT record exists with `p=` none, quarantine or reject and `rua=`, and a test message shows `dmarc=pass` with alignment. Source: Gmail and Yahoo.
4. **One-click headers.** Pass if every marketing message has both `List-Unsubscribe` (https) and `List-Unsubscribe-Post: List-Unsubscribe=One-Click`, and a POST to the URL unsubscribes without login. Source: RFC 8058 and Gmail.
5. **Sender identity.** Pass if the footer contains the legal business name or ABN and a contact address. Source: ACMA.
6. **Consent provenance.** Pass if 100% of recipients have a consent record (source, timestamp, method). Otherwise block the send. Source: ACMA burden of proof.
7. **Unsubscribe latency.** Pass if the test unsubscribe is suppressed within 48 hours (the Yahoo bar is 2 days; ACMA's is 5 working days).
8. **Spam rate.** Fail if the Postmaster spam rate is 0.3% or higher on any day; pause the sequence.
9. **SMS sender ID.** Pass if the branded sender ID appears in the ACMA register for the brand's ABN, or if SMS is sent from a number. SMS with an alphanumeric ID must carry a non-reply opt-out.

## Where it plugs into the journey
- [[cj-04-access-connections]] collects ESP access and consent exports.
- [[cj-05-analysis-initial-review]] runs the SPF, DKIM and DMARC and list-health scan.
- [[cj-08-creative-direction]] sets tone and sequence angles.
- [[cj-09-production]] writes sequences and templates.
- [[cj-10-quality-assurance]] runs the nine checks.
- [[cj-11-client-review-revisions]] covers first-send approval.
- [[cj-12-delivery-publishing]] turns triggers on.
- [[cj-13-reporting-retention]] reports conversion per sequence.
- The Spam Act also binds Nexus's own client nudges in [[cj-x2-client-portal-notifications]], meaning reminder emails and SMS to clients. Transactional notices are fine; promotional content needs consent.
- [[cj-x4-privacy-consent-cost]] owns the consent records.

## Compliance and risks
- **Spam Act 2003 (ACMA)**: consent, identify and unsubscribe. Buying lists does not transfer consent, and the sender remains liable. Address-harvesting software is banned.
- **Privacy Act APPs**: marketing use of personal information and the privacy policy disclosure ([[sfc-v1-au-privacy-spam-acl-obligations-2026-10-22]]).
- **ACL**: email claims are advertising, so misleading-claims and price-display rules apply (see [[sl-11-paid-media]] and [[sl-13-cro-landing-pages]]).
- **Cross-brand boundary**: an address consented to CARSI must not receive RestoreAssist marketing unless that consent covers it. The `email-specialist` skill enforces the cross-client boundary.
- **Deliverability risk**: one brand's complaints can damage a shared domain or IP, so use a separate sending subdomain per brand [INFERENCE].
- **Licence trap**: Listmonk is AGPL-3.0, which is fine for internal self-hosting. Modifying it and offering it as a network service to others triggers source-sharing.

## Sources
1. https://www.acma.gov.au/avoid-sending-spam
2. https://www.acma.gov.au/sms-sender-id-register
3. https://support.google.com/a/answer/81126
4. https://senders.yahooinc.com/best-practices/
5. https://www.rfc-editor.org/rfc/rfc8058.txt
6. https://www.rfc-editor.org/rfc/rfc7489.txt
7. https://support.google.com/a/answer/9981691
8. https://resend.com/pricing
9. https://postmarkapp.com/pricing
10. https://sendgrid.com/en-us/pricing
11. https://github.com/knadh/listmonk
12. https://github.com/mautic/mautic

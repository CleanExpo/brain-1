---
title: "CJ-03 — Sign-up and identity"
type: framework
stage: "03"
owner_system: "Nexus (Unite-Group)"
captured: "2026-10-22"
tags: [client-journey, framework]
---

# CJ-03 — Sign-up and identity

This stage turns an interested prospect into a known, verified client record in Nexus. It collects business name, ABN, current website, postal and service addresses, and the people we will deal with (decision-maker, day-to-day contact, billing contact), and it confirms that the person signing up is entitled to act for that business. The method is "infer first, then confirm": from a website URL and/or ABN we pre-fill almost everything, and the client only corrects or ticks. "Done" for the client means: they spent under five minutes, typed very little, can sign back in without a password, and see a single confirmed "This is your business" card. "Done" for Nexus means a client record with a validated ABN, an identity-confidence level, and a list of anything still unconfirmed. This builds on the existing website-redesign Stage A (intake/sign-up) and feeds Stage B (client profile and site scan); it does not replace them.

## What it looks like

1. **One field to start.** On the phone the client sees a single prompt: "What's your website, or your ABN?" (plus a voice button). Nothing else on screen.
2. **Magic link or passkey, not a password.** They enter an email (or mobile). Nexus sends a one-time link/code; on return, the phone offers "Save a passkey for next time" (Face ID / fingerprint). No password is ever created.
3. **Infer.** While they verify their email, Nexus looks up the ABN (or searches by business name scraped from the website), reads the site's footer/contact page/schema.org data, and drafts: legal name, trading name, ABN status and GST registration, state/postcode, phone, address, social links, logo.
4. **Confirm card.** The client sees one card: "Is this you? Acme Carpet Care Pty Ltd, ABN 12 345 678 901 (active, GST registered), Gold Coast QLD 4217, acmecarpet.com.au." Buttons: "Yes, that's us" / "Fix something". Each inferred field shows a small source label ("from ABN Lookup", "from your website").
5. **Fill only the gaps.** A short, one-question-per-screen flow asks only what could not be inferred or is low-confidence: service area, other addresses, extra contacts (name, role, email, mobile), preferred contact channel. Every step auto-saves; leaving and returning resumes where they stopped.
6. **Authority check.** "Are you the owner or authorised to sign up on behalf of this business?" plus a lightweight signal (see How to build it, step 6). If the email domain matches the website domain, this is mostly pre-satisfied.
7. **Consent and terms.** Plain-English privacy collection notice (Privacy Act 1988 APP 5) and the Nexus terms, with an explicit tick. Marketing-email consent is a separate, unticked opt-in (Spam Act 2003).
8. **Summary.** "You're set up. Next: connect your accounts" (hands to CJ-04). A copy of what they confirmed is emailed to them.

Service-agnostic: the identity part is identical for website, video, SEO, social and YouTube. Service-specific extras are deferred to later stages, except: website and SEO ask "which domain is the main one?"; YouTube asks for the channel URL; local SEO asks for every physical location (one per Google Business Profile).

## How to build it

**Components (Nexus side)**
- **Auth:** Supabase Auth magic link / email OTP, with WebAuthn passkeys added via SimpleWebAuthn (or better-auth's passkey plugin if Nexus is not on Supabase Auth). Supabase magic links are single-use, expire after 1 hour and are rate-limited to one request per 60 seconds by default; plan copy and resend UX around that.
- **Progressive form engine:** SurveyJS (MIT, JSON-defined multi-step forms) rendered inside the Nexus app, or a custom React flow. Avoid embedding a third-party hosted form for identity data unless Australian data residency and the processor contract are settled.
- **Inference service** (server-side job):
  - ABN Lookup web services (free, needs an emailed authentication GUID). JSON endpoints: `AbnDetails.aspx?abn=...&callback=...&guid=...` and `MatchingNames.aspx?name=...` (returns JSONP, so unwrap the callback). Returns entity name, status, GST, state and postcode, business names. Keep the GUID server-side only.
  - Website reader: fetch home, contact and about pages; extract schema.org `LocalBusiness`/`Organization`, footer ABN, phone, address, socials, logo. Reuse the Synthex site-scan crawler from Stage B where possible rather than building a second one.
  - LLM reconciler: merges ABN record + website facts into a draft profile with a per-field confidence and source. It may only propose; it never writes a "confirmed" flag.
- **Data written:** `client_account` (legal name, trading names, ABN, ACN if any, GST flag, ABN status, entity type), `client_site[]` (domains), `client_address[]` (type: postal/service/registered), `client_contact[]` (name, role, email, mobile, is_decision_maker, is_billing), `identity_check` (method, evidence, confidence, checked_at), `consent_record` (notice version, terms version, marketing opt-in, timestamp, IP).
- **Events out:** `client.signup_started`, `client.identity_inferred`, `client.identity_confirmed`, `client.identity_flagged`, `client.contacts_added`, `client.signup_completed` (triggers CJ-04 access requests and Stage B profile build).

**Identity confidence ladder (step 6)**
1. Email verified (magic link). Baseline.
2. Email domain matches the website domain or the domain of an ABN-linked business name. Medium.
3. Proves control of the domain or Google Business Profile (DNS TXT record, a file on the site, or later the CJ-04 Search Console/GBP grant). High. This falls out of CJ-04 for free, so do not force it at sign-up.
4. Name on the ABN record matches the person (sole traders) or the person is listed on the ASIC record (companies). Only when spend or legal sign-off depends on it; ASIC lookups cost money, so this is founder-gated.

**Failure states (must be visible, never silent)**
- ABN Lookup down or GUID invalid: show "We couldn't check the ABN register right now" and let the client type details; mark fields `unverified`, re-check by job later. Never present an empty lookup as "no ABN found".
- ABN cancelled or not matching the website: flag to operator queue (`client.identity_flagged`), still let the client continue.
- Website unreachable or blocks bots: fall back to ABN-only pre-fill.
- Magic link expired or opened on another device: offer a 6-digit code instead.
- Duplicate ABN already in Nexus: route to "join existing account" with owner approval rather than creating a second client.

**Which AI does what:** a small fast model extracts website facts; a reasoning model reconciles sources and writes confidence scores; the voice agent (see Voice angle) only reads back drafts and captures corrections. No model can set `confirmed=true`; only the client's tap or spoken "yes" recorded with a transcript can.

## Who already does it

- **Australian Business Register, ABN Lookup web services** — free government service built for exactly this use: listed uses include ABN validation and pre-fill on forms; registration returns an authentication GUID by email — https://abr.business.gov.au/Tools/WebServices [VERIFIED]
- **ABN Lookup JSON services** — JSON (JSONP) endpoints for ABN and name search that can run from a lightweight client or server call; copy the name-search-then-confirm pattern — https://abr.business.gov.au/json/ [VERIFIED]
- **Content Snare** — client-onboarding requests for text, files or choices with automatic reminders before and after a due date; the idea to copy is "the system chases, not the person", plus reusable per-service templates — https://www.contentsnare.com/ [VERIFIED]
- **Fillout** — form builder with logic and native integrations; worth copying its URL-parameter pre-fill for "infer first" links (prefill help page returned 404, so the pre-fill detail is from the vendor's general positioning) — https://www.fillout.com/ [VERIFIED]
- **Tally** — free-tier form builder with partial submissions (capture answers even if the client drops off); copy the "save every answer as typed" behaviour (page could not be fetched: rate-limited) — https://tally.so/help/partial-submissions [UNCONFIRMED]
- **Typeform** — the reference one-question-per-screen conversational form, with hidden fields for passing known data in; copy the pacing, not the hosted data custody — https://www.typeform.com/ [UNCONFIRMED]
- **Dubsado / HoneyBook** — service-business client portals that chain form, proposal, contract and invoice into one onboarding workflow; copy the "one link runs the whole sequence" idea, but payment and contract steps stay on the Nexus side — https://www.dubsado.com/ [UNCONFIRMED]
- **Moxo** — client-onboarding workflow portal with automated steps and approvals (solution page returned 404 in this run) — https://www.moxo.com/ [UNCONFIRMED]
- **Copilot (client portal, formerly Portal.io)** — white-label client portal with forms, contracts and messaging; copilot.com now resolves to an unrelated page, so the product URL could not be confirmed — https://www.copilot.com/ [UNCONFIRMED]
- **Checkbox (AU)** — documents an ABN Lookup integration inside a no-code workflow builder, showing the ABN-to-prefill pattern is common in AU tools — https://support.checkbox.ai/hc/en-us/articles/900003811086-Australian-Business-Number-ABN-Lookup [UNCONFIRMED]
- **Supabase Auth passwordless** — magic links and email OTP enabled by default; single-use links, 1-hour expiry, 60-second resend limit — https://supabase.com/docs/guides/auth/auth-email-passwordless [VERIFIED]

## Open-source candidates

- **surveyjs/survey-library** — JSON-driven multi-step form wizards for React; best fit for an in-app progressive form we fully own — MIT, 4,911 stars, last push 2026-10-21 — https://github.com/surveyjs/survey-library [VERIFIED]
- **MasterKale/SimpleWebAuthn** — TypeScript passkey (WebAuthn) libraries for the "save a passkey" step — MIT, 2,372 stars, last push 2026-10-11 — https://github.com/MasterKale/SimpleWebAuthn [VERIFIED]
- **better-auth/better-auth** — auth framework with a passkey plugin built on SimpleWebAuthn; alternative if Nexus is not on Supabase Auth — MIT, 30,409 stars, last push 2026-10-21 — https://github.com/better-auth/better-auth [VERIFIED]
- **supabase/auth** — the GoTrue-based auth server behind Supabase magic links/OTP — MIT, 2,584 stars, last push 2026-10-21 — https://github.com/supabase/auth [VERIFIED]
- **nextauthjs/next-auth (Auth.js)** — email magic-link and passkey providers for Next.js — ISC, 28,366 stars, last push 2026-07-22 — https://github.com/nextauthjs/next-auth [VERIFIED]
- **formbricks/formbricks** — open-source survey/form platform; RISK: core is AGPL-3.0 with an "ee" enterprise directory under a separate licence (only the JS/survey packages are MIT). Use the MIT survey packages or keep it as a separately hosted, unmodified service — NOASSERTION (AGPL-3.0 + EE), 13,133 stars, last push 2026-10-21 — https://github.com/formbricks/formbricks [VERIFIED]
- **JhumanJ/OpnForm** — Typeform/Tally-style form builder; RISK: AGPL-3.0 with an Enterprise directory under a separate licence — NOASSERTION (AGPL-3.0 + EE), 3,860 stars, last push 2026-10-21 — https://github.com/JhumanJ/OpnForm [VERIFIED]
- **heyform/heyform** — conversational form builder; RISK: AGPL-3.0 — AGPL-3.0, 9,047 stars, last push 2026-10-19 — https://github.com/heyform/heyform [VERIFIED]
- **baptistearno/typebot.io** — chat-style form/bot builder (good for a chat version of the flow); RISK: source-available Functional Source Licence (FSL-1.1, converts to Apache-2.0 later), not OSI open source; check the competing-use clause before hosting it for clients — FSL-1.1-Apache-2.0 (GitHub reports NOASSERTION), 10,570 stars, last push 2026-10-21 — https://github.com/baptistearno/typebot.io [VERIFIED]

## Community signals

- Searches aimed at Reddit for agency onboarding forms and "chasing clients for content" returned only vendor pages and review sites, no practitioner threads; treat vendor "71% less chasing" figures as marketing — https://www.getapp.com/communication-software/a/content-snare/ [UNCONFIRMED]
- Third-party ABN integrations repeatedly note the JSON endpoint returns JSONP that must be unwrapped, and that the GUID must be registered first — https://apify.com/ryanclinton/australia-abn-lookup [UNCONFIRMED]
- Content Snare itself says it may not suit you if you need payments or e-signatures in the same flow, which supports keeping those on the Nexus side as separate steps — https://contentsnare.com/marketing-client-content-collection/ [UNCONFIRMED]

## What we have
- U `app/api/leads`: public capture into `crm_leads` with drip enrolment, single founder tenant. [UNCONFIRMED]
- U `lib/crm/executors/lead-conversion.ts`: lead to contact; the SFC v1 spec says it must refuse unconfirmed identities first. [UNCONFIRMED]
- S `lib/tenancy/provision-client-org.ts`: creates a separate client organisation. [UNCONFIRMED]
- S onboarding pages and `lib/onboarding/journey.ts`: staged onboarding for logged-in users. [UNCONFIRMED]
- No ABN lookup at intake in either repo. Synthex calls the ABR name search only for authority research (`lib/authority/source-connectors/industry-registry.ts:82`). [VERIFIED]

Read from Synthex `3f399d12c` and Unite-Group `origin/main` `e4d92d8ff` on 22/10/2026 by a read-only inventory agent; lines marked [VERIFIED] were re-checked by the coordinator with grep, the rest are [UNCONFIRMED]. Full list: [[cj-gap-register]].

## Gap
Add ABN Lookup pre-fill and the identity-confirmation fix the SFC v1 spec already requires. Join U leads to S client-org provisioning through the SFC handoff, not a second sign-up. [INFERENCE] (from the What we have list above and this note's research)

## Voice angle

The client says, on their phone: "Hi, I want to sign up. My website is acmecarpet dot com dot au." The voice agent (candidates: OpenAI Realtime API, ElevenLabs Agents, Vapi or Retell for a phone number, LiveKit Agents as the open-source framework) calls the same inference service, then reads back only the confirm card: "I found Acme Carpet Care Pty Ltd, ABN ending 901, active and GST registered, in Gold Coast. Is that you?" Corrections are spoken ("the trading name is just Acme Carpet") and written as proposed edits. Contacts are captured conversationally ("Who else should we talk to?"). Two things cannot be completed by voice alone: (1) email verification, so the agent sends a magic link or 6-digit SMS/email code and the client reads the code back or taps the link; (2) accepting terms, so the agent texts a link to the one-screen terms page. The call transcript and recording consent are stored with the `consent_record`. ABNs and emails are confirmed by spelling back digit by digit, because speech-to-text errors on numbers are the main failure mode.

## Human checkpoint

- **Client (always):** confirms the identity card and accepts terms and the privacy notice. Legal and identity: cannot be automated; only the client can say "this is my business" and agree to terms.
- **Operator (exceptions only):** reviews `client.identity_flagged` cases (ABN cancelled, name mismatch, duplicate ABN, sign-up from a free-mail address for a company with its own domain). Could later be automated for clear-cut cases with a rule set and an audit log, but disputes and duplicate-account merges stay human because they touch who controls an account.
- **Founder:** decides any paid identity check (ASIC extracts, document verification vendors) and the terms text itself. Spend and legal: not automatable.
- **Nothing in this stage publishes or spends on the client's behalf**, so it can run fully automated for the happy path once the confirm card and consent are recorded.

## Sources

1. https://abr.business.gov.au/Tools/WebServices
2. https://abr.business.gov.au/json/
3. https://www.contentsnare.com/
4. https://www.fillout.com/
5. https://tally.so/help/partial-submissions
6. https://www.typeform.com/
7. https://www.dubsado.com/
8. https://www.moxo.com/
9. https://www.copilot.com/
10. https://support.checkbox.ai/hc/en-us/articles/900003811086-Australian-Business-Number-ABN-Lookup
11. https://supabase.com/docs/guides/auth/auth-email-passwordless
12. https://www.better-auth.com/docs/plugins/passkey
13. https://github.com/surveyjs/survey-library
14. https://github.com/MasterKale/SimpleWebAuthn
15. https://github.com/better-auth/better-auth
16. https://github.com/supabase/auth
17. https://github.com/nextauthjs/next-auth
18. https://github.com/formbricks/formbricks
19. https://github.com/JhumanJ/OpnForm
20. https://github.com/heyform/heyform
21. https://github.com/baptistearno/typebot.io
22. https://www.getapp.com/communication-software/a/content-snare/
23. https://apify.com/ryanclinton/australia-abn-lookup
24. https://contentsnare.com/marketing-client-content-collection/

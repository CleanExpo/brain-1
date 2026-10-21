---
title: "CJ-03 dossier — Sign-up and identity"
type: dossier
stage: "03"
owner_system: "Nexus (Unite-Group)"
captured: "2026-10-22"
tags: [client-journey, dossier]
---

# CJ-03 dossier — Sign-up and identity

Links: framework [[cj-03-signup-identity]] · hub [[client-journey-map]] · gaps [[cj-gap-register]]
This dossier pins down the exact ABN Lookup web-service contract (methods, GUID, JSONP, returned fields, test ABNs, terms), the infer-then-confirm pre-fill, how a client's confirmation becomes identity evidence that the SFC v1 §9.1 admission path can rely on, and the passwordless sign-in sequence (magic link or code first, passkey second). It resolves one tension explicitly: the framework says the client's tap confirms identity, while SFC v1 §9.1 says only the founder-session admission path writes `identity.{status, confirmedAt, confirmedBy, method, contactId}` by compare-and-swap. Here the client's tap is recorded as **evidence** in the immutable capture (`identity_evidence`) with `identity_status: "client_attested"`; the spec's conversion gate refuses anything not `confirmed`, so the founder's admission CAS remains the only writer of `identity.status = confirmed`. A client-driven path to `confirmed` is a W1 review item, not designed here. Prior research on ABR terms and sole-trader names: [[sfc-v1-abr-access-and-sole-trader-names-2026-10-22]]. Hand-off onward: [[cj-04-access-connections]].

## Requirements

Sign-in (passwordless):

- **R-03-01 (MUST)** Sign-up starts with one field ("Your website or ABN") pre-filled from the CJ-02 link when present, then an email (or mobile) for a one-time link and 6-digit code; no password is ever created. Observable: Supabase Auth user has no password; `auth.identities` provider `email`.
- **R-03-02 (MUST)** The emailed link lands on a Nexus confirmation page that completes sign-in only on an explicit tap (POST with `token_hash`), and the same email carries a 6-digit code as an alternative, so mail scanners and link previews cannot consume the login and a client on another device can still sign in. Observable: GET of the link does not create a session.
- **R-03-03 (MUST)** Resend is limited to once per 60 s per address (Supabase default) and the UI shows a countdown; expired or used links show "This link has expired. Enter the code or send a new one", never a blank page. Observable: UI text; HTTP 4xx code from verify.
- **R-03-04 (MUST)** Production uses custom SMTP (or the Send Email hook) because the built-in Supabase email provider is limited to 2 emails per hour; a startup check fails red if custom SMTP is not configured in production. Observable: health check `auth_email_provider=custom`.
- **R-03-05 (SHOULD)** After first sign-in, offer "Save a passkey for next time" (Supabase passkeys, currently experimental) only to a confirmed, non-anonymous user; skipping never blocks. Relying Party ID is set once to the Nexus registrable domain and recorded in the credentials register, because changing it invalidates all passkeys. Observable: passkey row; RP ID config snapshot.
- **R-03-06 (SHOULD)** Returning users get passkey autofill (conditional mediation) on the sign-in field, with code fallback. Observable: Playwright with virtual authenticator signs in without email.

Inference and pre-fill:

- **R-03-07 (MUST)** ABN input is validated locally with the ABR modulus-89 check before any network call; invalid → "That ABN doesn't look right (11 digits)"; no lookup spend. Observable: unit tests with ABR worked example 51 824 753 556 (valid) and a one-digit-altered copy (invalid).
- **R-03-08 (MUST)** ABN lookup is server-side only (GUID never sent to the browser) using `json/AbnDetails.aspx?abn=…&guid=…&callback=…` (or SOAP/HTTP-GET `SearchByABNv202001` with `includeHistoricalDetails=N`); the JSONP wrapper is stripped and the body parsed as JSON. Observable: no `guid=` in any client bundle or browser network log.
- **R-03-09 (MUST)** A lookup is trusted only when HTTP 200 **and** `Message == ""` **and** `Abn` equals the requested ABN. A non-empty `Message` (e.g. unregistered GUID) or empty `Abn` is `lookup_failed` with reason, shown as "We couldn't check the ABN register right now", never as "no ABN found" and never as empty pre-fill. Observable: `abn_lookup.status`.
- **R-03-10 (MUST)** Suppressed ABNs (only ABN, status and GST/charity concessions public) render "Details withheld on the public register, please type your business name"; fields become client-entered with `source: client`. Observable: test ABN 34 241 177 887 path.
- **R-03-11 (MUST)** Pre-fill uses `EntityName` (legal name for individuals, main name for non-individuals) and registered `BusinessName[]`; trading names are not used (ABR: not updated since 2012). Observable: mapping test.
- **R-03-12 (MUST)** Privacy class of `legal_business_name` is computed from `EntityTypeCode`/`EntityTypeName`: N (Nexus only) when the entity is an individual/sole trader or unknown, S otherwise, failing closed to N (spec §9.2, §11.1). Observable: catalogue test.
- **R-03-13 (MUST)** Business-name search (when the client types a name, or only a website is given) uses `MatchingNames.aspx` (or `ABRSearchByNameAdvancedSimpleProtocol2017` with active-only filter), shows at most 5 candidates with state/postcode and lets the client pick or "none of these". Observable: candidate list ≤ 5.
- **R-03-14 (MUST)** Website reader fetches home, contact and about pages respecting robots.txt, extracts JSON-LD Organization/LocalBusiness, footer ABN, phone, address and social links, and records each with `source: website` and URL. It reuses the Stage B crawler module rather than adding a third scanner (gap register duplicates list). Observable: one crawler import path.
- **R-03-15 (MUST)** A reconciler (deterministic rules first, small model only for fuzzy name matching) produces a draft profile with per-field `{value, source, confidence}`; it cannot set any `confirmed` flag. Observable: type-level: reconciler output type has no `confirmed` field.
- **R-03-16 (MUST)** Conflicts (website ABN ≠ entered ABN, ABN cancelled, state on ABR ≠ website address state) are shown to the client as a question and raise `client.identity_flagged` to the operator; the client can continue. Observable: event + UI.

Identity confirmation (SFC v1 §9.1):

- **R-03-17 (MUST)** The confirm card shows each inferred field with its source label and the ABR snapshot date; "Yes, that's us" writes `identity_evidence = {attestedBy: user_id, attestedAt, cardHash: sha256(displayed fields), abrSnapshotRef, method: "client_tap" | "client_voice", authority_answer}` into `crm_leads.additional_data.<captureKey>` at capture time, with `identity_status: "client_attested"`. Observable: row content; card hash matches the rendered fields.
- **R-03-18 (MUST)** Nothing in CJ-03 writes `identity.status = "confirmed"`; the spec conversion gate therefore refuses conversion until the founder-session admission CAS. Observable: `lead-conversion` refuses with `identity not confirmed` for a freshly signed-up lead.
- **R-03-19 (MUST)** Authority question "Are you the owner or authorised to sign up for this business?" is required; "No" stops sign-up with a message to have an authorised person sign up. Observable: `authority_answer` stored; no lead on "No".
- **R-03-20 (MUST)** Identity confidence level stored: L1 email verified; L2 email domain equals website domain or an ABN-linked domain; L3 domain/GBP control proven (arrives later from CJ-04 grants); L4 paid registry check (founder-gated, not built). Free-mail address for a company with its own domain is L1 plus a flag. Observable: `identity_check.level`.
- **R-03-21 (MUST)** Duplicate ABN or domain already linked to a client: the public flow never reveals that an account exists; it completes as normal and routes to the operator ("join existing account" needs the existing owner's approval). Observable: identical UI copy for new and duplicate ABNs; operator task created.
- **R-03-22 (MUST, human checkpoint)** Terms and the APP 5 collection notice are accepted by the client's own tick (versioned); marketing consent is a separate unticked box. Observable: two `consent_record` rows with `noticeVersion`.

Non-functional:

- **R-03-23 (SHOULD)** Median time from first field to "You're set up" ≤ 5 minutes; ABN lookup p95 ≤ 3 s with 5 s timeout. Observable: event timestamps.
- **R-03-24 (MUST)** Every step auto-saves; returning via a new magic link resumes at the last incomplete step. Observable: `signup_session.step`.
- **R-03-25 (MUST)** ABR data stored with its snapshot date and a per-ABN delete path, because the ABR may require deletion of withdrawn details. Observable: `abr_snapshot` table with delete-by-ABN function and test.
- **R-03-26 (MUST)** Voice sign-up (via CJ-02/X1 agent) reads back ABN digit by digit and cannot complete email verification or terms acceptance by voice; it sends the link/code. Observable: voice path ends with link sent.

## Acceptance tests

- **AT-03-01** (R-03-01, R-03-02) Given a new email, When the client requests sign-in and a scanner GETs the link, Then no session exists; When the client taps "Continue" on the landing page, Then a session exists and the user has no password.
- **AT-03-02** (R-03-02) Given a link opened on a desktop while the client is on a phone, When the client types the 6-digit code on the phone, Then the phone session is created.
- **AT-03-03** (R-03-03) Given a request 20 s after the last, When "Resend" is pressed, Then the button is disabled with a countdown and no email is sent.
- **AT-03-04** (R-03-04) Given production config with built-in email provider, When the health check runs, Then it reports `auth_email_provider=builtin` as a failure (watched red before trusting green).
- **AT-03-05** (R-03-07) Given ABN `51824753556`, When validated, Then valid; Given `51824753557`, Then "That ABN doesn't look right" and zero ABR calls in the HTTP log.
- **AT-03-06** (R-03-08, R-03-09) Given the GUID env var is set to an unregistered GUID, When ABN 51 824 753 556 is looked up, Then ABR returns HTTP 200 with `Message: "The GUID entered is not recognised as a Registered Party"` and Nexus shows "We couldn't check the ABN register right now", `abn_lookup.status=failed`, and the form fields stay empty and editable (not shown as "no ABN found").
- **AT-03-07** (R-03-09) Given the GUID env var is unset, When a lookup is attempted, Then `status=not_provisioned` (503 `FEATURE_NOT_PROVISIONED` from the internal route) and the client can type details.
- **AT-03-08** (R-03-10) Given suppressed test ABN 34 241 177 887, When looked up, Then the card shows ABN and status only and asks the client to type the business name; `legal_business_name.source=client`.
- **AT-03-09** (R-03-16) Given ABR test ABN 53 772 093 958 (multiple ABN status history), When looked up and the current status is cancelled, Then the card says the ABN is not active, `client.identity_flagged` fires, and sign-up can continue.
- **AT-03-10** (R-03-11) Given ABR test ABN 97 047 258 128 (many name types), When pre-filled, Then only `EntityName` and current `BusinessName[]` appear; no trading name is offered.
- **AT-03-11** (R-03-12) Given an ABN whose `EntityTypeName` is the individual/sole-trader type, When the catalogue computes class, Then `legal_business_name` is N; Given an unknown entity type, Then N.
- **AT-03-12** (R-03-13) Given the name "Fixture Plumbing", When name search returns 12 matches, Then 5 are shown with state/postcode plus "None of these".
- **AT-03-13** (R-03-14, R-03-16) Given fixture site with footer ABN different from the typed ABN, When reconciled, Then the card asks "Your website shows a different ABN. Which is right?" and an operator flag exists.
- **AT-03-14** (R-03-15, R-03-17) Given the client taps "Yes, that's us", When the row is read, Then `identity_evidence.cardHash` equals sha256 of the rendered fields, `identity_status="client_attested"`, and no `identity.status` exists.
- **AT-03-15** (R-03-18) Given that lead, When `lead-conversion` runs, Then it refuses with `lead_conversion: identity not confirmed`; When the founder admission CAS sets `identity.status=confirmed`, Then conversion proceeds.
- **AT-03-16** (R-03-19) Given the authority answer "No", When submitted, Then no `crm_leads` row is created and the screen explains who should sign up.
- **AT-03-17** (R-03-21) Given an ABN already linked to a client, When a second person signs up with it, Then the public screens are identical to a new sign-up and an operator task "possible duplicate" exists.
- **AT-03-18** (R-03-22) Given terms ticked and marketing unticked, When completed, Then two consent records exist with values true/false and the current notice versions.
- **AT-03-19** (R-03-05, R-03-06) Given a signed-in confirmed user in Playwright with a virtual authenticator, When "Save a passkey" is accepted, Then a passkey is stored; When the user later focuses the sign-in field, Then autofill offers the passkey and sign-in succeeds without email.
- **AT-03-20** (R-03-24) Given a client who leaves at the contacts step, When they return via a new code, Then the flow resumes at contacts with earlier answers intact.
- **AT-03-21** (R-03-25) Given an ABR withdrawal notice for a test ABN, When the delete function runs, Then all stored ABR snapshot fields for that ABN are removed and the lead keeps only client-entered values.
- **AT-03-22** (R-03-26) Given a voice sign-up, When the caller says the ABN, Then the agent reads it back in digit groups and on "yes" sends the code by SMS/email rather than completing sign-up.

## Data contract

**Fields** (SFC v1 §9.2 names where they exist)

| Name | Type | Req | Source | PII |
|---|---|---|---|---|
| `contact_name` | text | yes (sign_up) | client | yes |
| `email` | text | yes (sign_up) | client, verified by OTP | yes |
| `phone` | E.164 | admission | client | yes |
| `website_url` | text | yes (sign_up) | client / CJ-02 | no |
| `abn` | 11 digits | admission | client, ABR-checked | no (sole trader: linked to a person) |
| `abr_entity_type` | `EntityTypeCode` + `EntityTypeName` | admission | ABR | no |
| `legal_business_name` | text | admission | ABR `EntityName` | N/S per R-03-12 |
| `trading_name` | text | initial_review | registered `BusinessName[]` or client | S only when registered |
| `abr_snapshot` | {Abn, AbnStatus, AbnStatusEffectiveFrom, Acn, AddressState, AddressPostcode, AddressDate, BusinessName[], EntityName, EntityTypeCode, EntityTypeName, Gst, Message, fetched_at, method} | admission | ABR | as above |
| `street_address`, `service_area` | text | initial_review | inferred then client | street: yes |
| `client_contact[]` | {name, role, email, mobile, is_decision_maker, is_billing} | no | client | yes |
| `identity_status` | enum `client_attested` (CJ-03 only) | yes | client tap | no |
| `identity_evidence` | {attestedBy, attestedAt, cardHash, abrSnapshotRef, method, authority_answer} | yes | client | yes |
| `identity_check` | {level L1–L4, signals[], flags[], checked_at} | yes | rules | no |
| `consent_service_terms`, `consent_marketing` | {purpose, value, capturedAt, noticeVersion, source} | terms: yes | client tick | yes |
| `referral_channel` | text incl. "an AI tool" | no | client | no |
| `signup_session` | {id, step, conversation_id?, started_at} | yes | server | no |

**Events**

| Event | Payload | Producer | Consumer |
|---|---|---|---|
| `signup.link_issued` (in) | lead_id, conversation_id | CJ-02 | pre-fill |
| `client.signup_started` | signup_session_id, entry (link/direct/voice) | UI | analytics |
| `client.identity_inferred` | lead_id, fields with source/confidence (no values in event) | reconciler | UI |
| `client.identity_flagged` | lead_id, flag codes | reconciler | operator queue |
| `client.identity_attested` | lead_id, cardHash, level | confirm card | founder admission panel |
| `client.contacts_added` | lead_id, count | UI | CRM |
| `client.signup_completed` | lead_id, captureKey | UI | CJ-04 access requests, Stage B |

**State transitions owned:** `signup_session: started → email_verified → inferred → attested → contacts → consented → completed` (any → `abandoned` after 30 days idle). On `completed` the Request exists and SFC `fulfilment.state` is `requested` (spec §9.1). The transition `requested → identity_confirmed` is **not** owned here; it is the founder admission CAS. `identity_status` values this stage may write: `client_attested` only.

**Idempotency:** lead/Request `submission_id` = `signup:<signup_session_id>` (one Request per session; spec `external_ref` later derives from it); ABR lookups cached by `abn` for 24 h (`abr:<abn>:<date>`); events `client:<event>:<lead_id>`.

## Vendor and API specifics

- **ABN Lookup web services, access** — free of charge; register by reading the limitations and user guide and accepting the web services agreement; the ABR emails an authentication GUID needed for every call; listed uses include ABN validation and pre-fill on forms; WSDL for document and RPC styles; "limited JSON support" for ABN and name search; no rate limit or SLA stated on the page (version 9.9.7) — https://abr.business.gov.au/Tools/WebServices [VERIFIED]
- **ABN Lookup JSON (JSONP) endpoints** — `AbnDetails.aspx?abn=…&callback=…&guid=…`, `AcnDetails.aspx?acn=…&callback=…&guid=…`, `MatchingNames.aspx?name=…&maxResults=…&callback=…&guid=…`. Fields used by the ABR's own sample script: `Abn, AbnStatus, AbnStatusEffectiveFrom, Acn, AddressDate, AddressPostcode, AddressState, BusinessName[], EntityName, EntityTypeCode, EntityTypeName, Gst, Message`; name search returns `Names[]{Abn, Name, Score}` plus `Message`. Without a `callback` parameter the body is still wrapped as `callback(...)` (observed by direct probe 22/10/2026), so always strip the wrapper — https://abr.business.gov.au/json/ [VERIFIED]
- **ABN Lookup SOAP/HTTP-GET methods** — Search by ABN: `SearchByABNv202001` (latest; adds Approved Worker Entitlement Fund), `v201408` (DGR item, ACNC), `v201205` (first with registered business names), `v200709`, `v200506`, `ABRSearchByABN`; Search by ASIC: `SearchByASICv201408` latest; name search: `ABRSearchByNameAdvancedSimpleProtocol2017` (HTTP-GET, adds active/cancelled filter; default 200 rows). Request elements: search string, include-historical `Y`/`N`, authentication GUID. Exception texts: "Search text is not a valid ABN or ACN", "No records found", "The GUID entered is not recognised as a Registered Party". A direct probe on 22/10/2026 with an all-zero GUID returned HTTP 200 with empty fields and that exception text in `Message` — a failed read that looks like an empty success unless `Message` is checked — https://abr.business.gov.au/Documentation/WebServiceMethods [VERIFIED]
- **ABN Lookup response rules and test ABNs** — all attributes except ABN and status are optional (suppressed ABNs show only ABN, status, GST and charity concessions); individuals have a Legal Name, non-individuals a Main Name; trading names not updated since 2012, avoid them; name search returns ABN, status, matching name, score, state and postcode. Published test ABNs: suppressed 34 241 177 887, replaced 30 613 501 612, re-issued 40 348 075 953, multiple addresses 33 531 321 789, multiple GST status 76 093 555 992, multiple ABN status 53 772 093 958, many name types 97 047 258 128 — https://abr.business.gov.au/Documentation/WebServiceResponse [VERIFIED]
- **ABN format** — 11 digits, two leading check digits by modulus 89 (subtract 1 from first digit, weight 10,1,3,5,7,9,11,13,15,17,19, sum, remainder 0 = valid; worked example 51 824 753 556) — https://abr.business.gov.au/Help/AbnFormat [VERIFIED]
- **ABN Lookup method catalogue (ASMX)** — also lists `SearchByPostcode`, `SearchByABNStatus`, `SearchByRegistrationEvent`, `SearchByUpdateEvent` and `ActivityReport` (search counts for a period), useful for monitoring our own usage — https://abr.business.gov.au/abrxmlsearch/AbrXmlSearch.asmx [VERIFIED]
- **ABN Lookup web services agreement (terms)** — may provide relevant extracts to third parties at own risk; must not imply Commonwealth endorsement; must delete withdrawn details on notice. No commercial-use, rate or attribution clause found (see [[sfc-v1-abr-access-and-sole-trader-names-2026-10-22]]) — https://abr.business.gov.au/Tools/WebServicesAgreement [VERIFIED]
- **Sole-trader entity type label** — exact `EntityTypeCode`/`EntityTypeName` strings for individuals were not confirmed from the schema in this run (schema ZIP not opened); test against a live response before relying on a string match, and fail closed to class N — https://abr.business.gov.au/Documentation/WebServiceResponse [UNCONFIRMED]
- **Supabase Auth passwordless** — magic link and email OTP use the same method; by default one request per 60 s and expiry after 1 hour; OTP expiry configurable, more than one day strongly discouraged — https://supabase.com/docs/guides/auth/auth-email-passwordless [VERIFIED]
- **Supabase Auth rate limits** — built-in email provider: 2 emails per hour per project, configurable only with custom SMTP or the Send Email hook — https://supabase.com/docs/guides/auth/rate-limits [VERIFIED]
- **Supabase passkeys** — WebAuthn options → ceremony → verify; discoverable credentials so sign-in needs no username; registration requires an existing, confirmed, non-anonymous user; RP ID change invalidates existing passkeys; up to 5 origins; client API currently experimental (`experimental: { passkey: true }`, `auth.registerPasskey()`) — https://supabase.com/docs/guides/auth/passkeys [VERIFIED]
- **NIST SP 800-63B-4** — email shall not be used for out-of-band authentication; confirmation codes that validate an email address are not authentication. Implication: the magic link proves control of an address (identity signal L1), and the passkey is the stronger authenticator for later sign-ins — https://pages.nist.gov/800-63-4/sp800-63b.html [VERIFIED]
- **passkeys.dev bootstrapping** — sign-in field with `autocomplete="username webauthn"` and `navigator.credentials.get({mediation: "conditional"})` for passkey autofill — https://passkeys.dev/docs/use-cases/bootstrapping/ [VERIFIED]

## Competitor teardowns

- **Stripe Connect hosted onboarding** — (1) platform creates the account server-side and prefills what it knows; (2) sends the user to a Stripe-hosted form that renders dynamically by country, business type and capabilities; (3) Account Links expire after a few minutes or once visited, and are invalidated when messaging apps preview them, so the platform must handle a `refresh_url` that mints a new link; (4) `account_update` links collect only new requirements later; (5) `account.updated` webhook signals completion. Copy: prefill server-side then let the user confirm, plus "collect only what is newly required". Avoid: links that a preview bot can burn; our R-03-02 tap-to-consume page fixes exactly the failure Stripe documents — https://docs.stripe.com/connect/hosted-onboarding [VERIFIED]
- **Typeform URL parameters (formerly hidden fields)** — (1) known data is passed in the form URL; (2) the form uses it to personalise and track source; free feature. Copy: carrying CJ-02's confirmed answers into the sign-up so nothing is re-asked. Avoid: putting personal data in URL query strings (it leaks into logs and analytics); we pass only an opaque single-use token and fetch the data server-side — https://www.typeform.com/help/a/using-hidden-fields-360052676612/ [VERIFIED]
- **Content Snare** — (1) agency creates a request (text, files, choices) from a template; (2) client fills it in a branded portal; (3) automatic reminders chase missing items; (4) approval/rejection per item. Copy: the system chases, per-field approve/reject for anything the client supplies after sign-up (contacts, addresses). Avoid: putting identity or terms inside a third-party hosted form; those stay in Nexus — https://www.contentsnare.com/ [VERIFIED]
- **Checkbox (AU workflow builder) ABN Lookup integration** — documents an ABN Lookup step inside no-code workflows, showing ABN-to-prefill is a common AU pattern; help page not reopened in this run — https://support.checkbox.ai/hc/en-us/articles/900003811086-Australian-Business-Number-ABN-Lookup [UNCONFIRMED]

## Reference implementation

- **supabase/auth** — MIT, 2,584 stars, last push 21/10/2026. Passkeys in `internal/api/passkey_registration.go` (`PasskeyRegistrationOptions`, `PasskeyRegistrationVerify`), `passkey_authentication.go`, `passkey_manage.go`, models `internal/models/webauthn_credential.go` and migration `migrations/20260302000000_add_passkeys.up.sql`. Verdict: adopt (it is the server Nexus already runs if on Supabase Auth); pin the client opt-in because the API is experimental — https://github.com/supabase/auth and https://github.com/supabase/auth/blob/master/internal/api/passkey_registration.go [VERIFIED]
- **MasterKale/SimpleWebAuthn** — MIT, 2,372 stars, last push 11/10/2026. `packages/server/src/registration/generateRegistrationOptions.ts`, `verifyRegistrationResponse.ts`, `authentication/generateAuthenticationOptions.ts`, `verifyAuthenticationResponse.ts`. Verdict: study only while Supabase passkeys work; adopt as fallback if Supabase's experimental API is withdrawn — https://github.com/MasterKale/SimpleWebAuthn and https://github.com/MasterKale/SimpleWebAuthn/blob/master/packages/server/src/registration/verifyRegistrationResponse.ts [VERIFIED]
- **arthurdejong/python-stdnum** — LGPL-2.1, 605 stars, last push 15/08/2026. `stdnum/au/abn.py` (`calc_check_digits` with weights 3..19 and `% 89`, `validate`, `format`). Verdict: study only (LGPL, Python); reimplement the 10-line check in TypeScript from the ABR's own algorithm page and use this file as a test oracle — https://github.com/arthurdejong/python-stdnum and https://github.com/arthurdejong/python-stdnum/blob/master/stdnum/au/abn.py [VERIFIED]

## Failure modes

| Failure | Detection | What the client sees | Recovery | Owner |
|---|---|---|---|---|
| ABR GUID invalid/unregistered | `Message` non-empty with GUID text | "We couldn't check the ABN register right now"; editable fields | alert operator; re-check job | operator |
| ABR GUID unset | env check | same message | 503 internally; provision GUID (founder credential) | founder |
| ABR timeout/5xx | timeout 5 s | same message | retry job; fields `unverified` | system |
| JSONP not stripped / parse error | parse exception | same message | fix parser; alert | system |
| Suppressed ABN | only ABN/status | "Details withheld, please type" | client-entered fields | client |
| ABN cancelled / mismatch with website | reconciler | question on card | operator flag | operator |
| Magic link burned by scanner | GET without POST | (no effect) | tap-to-consume page | system |
| Link expired/other device | verify 4xx | "Enter the code or send a new one" | code path | client |
| Email not arriving (built-in provider cap) | send errors / health check | "We've had trouble sending. Try SMS" | custom SMTP | operator |
| Passkey RP ID changed | sign-in failures spike | "Sign in with a code" | re-enrol passkeys | founder |
| Duplicate ABN | lookup in founder-scoped CRM | normal completion (no disclosure) | operator merge with owner approval | operator |
| Reconciler proposes wrong legal name | client edits on card | client fixes | edit logged as evidence | client |
| ABR withdrawal notice | email to GUID contact | none | delete-by-ABN job | operator |
| Client says not authorised | authority answer | explanation screen | none | client |

## KPIs

| Metric | Definition | Target | Where measured |
|---|---|---|---|
| Sign-up completion | `client.signup_completed` ÷ `client.signup_started` | ≥ 70 % (assumed) | events |
| Median time to complete | first field → completed | ≤ 5 min | events |
| Pre-fill acceptance | attested cards with zero edits ÷ attested | ≥ 60 % (assumed) | `identity_evidence` vs draft |
| ABR lookup failure rate | failed ÷ lookups | < 2 % (alert) | `abn_lookup.status` |
| Flag rate | `client.identity_flagged` ÷ completed | tracked | events |
| Passkey adoption | users with passkey ÷ active users | ≥ 30 % at 90 days (assumed) | auth tables |
| Email delivery to sign-in | code/link used ÷ sent | ≥ 90 % (assumed) | auth logs |
| Time to founder admission | attested → identity confirmed | ≤ 1 business day (assumed) | SFC events |
| Client metric link | for CARSI/RestoreAssist, the same infer-then-confirm sign-up is the candidate pattern for paid enrolments / trial sign-ups; measure their sign-up completion rate before and after | candidate only, not decided | client analytics |

## Australian legal specifics

- **Privacy Act 1988 / APPs:** APP 5 collection notice before collecting contact and business details; APP 3 collect only what is reasonably necessary (hence one field first and ask only gaps); APP 11 security; APP 8 if any processor is offshore — https://www.oaic.gov.au/privacy/australian-privacy-principles/australian-privacy-principles-quick-reference [VERIFIED]. A sole trader's ABR legal name is their personal name and is personal information (see [[sfc-v1-abr-access-and-sole-trader-names-2026-10-22]]).
- **ABN Lookup web services agreement:** deletion on withdrawal notice; no implied government endorsement in UI copy (the source label says "from the public ABN register", not "verified by the government") — https://abr.business.gov.au/Tools/WebServicesAgreement [VERIFIED].
- **Spam Act 2003:** marketing opt-in separate and unticked; transactional sign-in emails are not marketing but must not carry promotions — https://www.acma.gov.au/avoid-sending-spam [VERIFIED].
- **Electronic Transactions Act 1999 / contract formation:** accepting terms by tick is standard but the terms text and its versioning need **counsel** sign-off [UNCONFIRMED] (not researched in this run).
- **Australian Consumer Law:** unfair contract terms rules apply to standard-form small-business contracts; **counsel** to review Nexus terms [UNCONFIRMED] (ACCC pages 403).
- **Paid identity checks (ASIC extracts, document verification):** founder decision on cost and on whether the Identity Verification Services framework applies [UNCONFIRMED].

## Test pack

- **ABR:** a registered GUID in a server-only secret for staging (founder credential; register via the ABR form, cost nil); an intentionally unregistered all-zero GUID for AT-03-06; a recorded-response mock server returning JSONP for the ABR's published test ABNs (34 241 177 887, 30 613 501 612, 40 348 075 953, 33 531 321 789, 76 093 555 992, 53 772 093 958, 97 047 258 128) plus a timeout mode; live smoke only against those published test ABNs.
- **Fixture websites:** `fixture-good` (JSON-LD LocalBusiness with matching ABN), `fixture-abn-mismatch` (footer ABN differs), `fixture-blocked` (robots disallow), `fixture-noabn`.
- **Auth:** Supabase staging project with custom SMTP to a Mailpit sink; passkeys enabled with RP ID set to the staging domain; Playwright with Chrome virtual authenticator for AT-03-19.
- **Seeded CRM:** one existing client linked to a fixture ABN for the duplicate test; one CJ-02 conversation with a confirmed qualification and issued token.
- **Synthetic personas (fictional):** "Kylie Testpersona" (company with own domain, email on that domain → L2); "Raj Examplename" (sole trader, free-mail address → L1 + flag, legal name class N); "Morgan Fakeowner" (answers "No" to authority); "Alex Duplicate" (enters an ABN already in CRM).
- **Voice:** recorded fictional call reading an ABN in groups for AT-03-22.
- **Needs a human:** founder admission CAS (AT-03-15), terms and notice approval, operator handling of flags and duplicates, registering the ABR GUID.

## Sources

1. https://abr.business.gov.au/Tools/WebServices
2. https://abr.business.gov.au/json/
3. https://abr.business.gov.au/Documentation/WebServiceMethods
4. https://abr.business.gov.au/Documentation/WebServiceResponse
5. https://abr.business.gov.au/Help/AbnFormat
6. https://abr.business.gov.au/abrxmlsearch/AbrXmlSearch.asmx
7. https://abr.business.gov.au/Tools/WebServicesAgreement
8. https://supabase.com/docs/guides/auth/auth-email-passwordless
9. https://supabase.com/docs/guides/auth/rate-limits
10. https://supabase.com/docs/guides/auth/passkeys
11. https://pages.nist.gov/800-63-4/sp800-63b.html
12. https://passkeys.dev/docs/use-cases/bootstrapping/
13. https://docs.stripe.com/connect/hosted-onboarding
14. https://www.typeform.com/help/a/using-hidden-fields-360052676612/
15. https://www.contentsnare.com/
16. https://support.checkbox.ai/hc/en-us/articles/900003811086-Australian-Business-Number-ABN-Lookup
17. https://www.oaic.gov.au/privacy/australian-privacy-principles/australian-privacy-principles-quick-reference
18. https://www.acma.gov.au/avoid-sending-spam
19. https://github.com/supabase/auth
20. https://github.com/supabase/auth/blob/master/internal/api/passkey_registration.go
21. https://github.com/MasterKale/SimpleWebAuthn
22. https://github.com/MasterKale/SimpleWebAuthn/blob/master/packages/server/src/registration/verifyRegistrationResponse.ts
23. https://github.com/arthurdejong/python-stdnum
24. https://github.com/arthurdejong/python-stdnum/blob/master/stdnum/au/abn.py

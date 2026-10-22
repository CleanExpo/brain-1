---
title: "CJ-04 dossier — Access and connections"
type: dossier
stage: "04"
owner_system: "Both"
captured: "2026-10-22"
tags: [client-journey, dossier]
---

# CJ-04 dossier — Access and connections

Links: framework [[cj-04-access-connections]] · hub [[client-journey-map]] · gaps [[cj-gap-register]]
The framework note says what this stage is and who already does it. This dossier adds what an engineer needs to build it and a tester needs to prove it: the exact scopes and verification tier for every platform (re-read from official pages on 22/10/2026), testable requirements, Given/When/Then tests, the data contract mapped onto the SFC v1 credential fact `C` (`analytics_grant`, `hosting_grant`, grant record `{granted, method ∈ oauth|user_added|delegated, provider, vaultRef?, grantedAt, scopes[]}`), token custody rules, failure modes and a test pack. Prior Google verification research lives in [[sfc-v1-google-oauth-gsc-ga4-verification-2026-10-22]]; the upstream identity stage is [[cj-03-signup-identity]], the first consumer is [[cj-05-analysis-initial-review]], publishing permissions are used only in [[cj-12-delivery-publishing]], and consent and erasure rules sit in [[cj-x4-privacy-consent-cost]]. Use the Requirements and Acceptance tests as the build contract, the Test pack to stand up fixtures, and the Vendor section to pick scopes before the Google, Meta and LinkedIn reviews are filed.

Three findings change the framework note's design:
1. The YouTube `videos.insert` page (last updated 15/10/2026) now says uploads from unverified API projects are **not** restricted to private viewing. The founder brief's "unverified uploads are private until audit" premise is outdated on current evidence; the audit itself was not re-read.
2. WordPress's `authorize-application.php` hands the new application password back **in the query string of `success_url`**. The callback is therefore a secret-bearing URL and must be treated as such (R-04-12, AT-04-09).
3. The SFC spec puts the credential vault in **Synthex** (§9.2, "Credential vault"), while the framework note puts an "Access Vault" in **Nexus**. One owner must be decided by the founder before build (R-04-05).

## Requirements

Owner key: N = Nexus (Unite-Group), S = Synthex. HC = human checkpoint.

- **R-04-01 (MUST, N)** — For each admitted service, Nexus derives a checklist of required and optional connections from the service catalogue (`requiredFacts` with class C). The observable is one `connection` row per (client, platform) with `status='pending'`, and no row for any platform the service does not need.
- **R-04-02 (MUST, N)** — Each row shows the client one plain-English reason ("so we can see which pages Google already ranks") and the access level requested. The observable is screen text that names the role or scopes. A row with no reason fails the build check.
- **R-04-03 (MUST, N)** — One link per client opens the whole checklist. It is a signed, single-client, expiring URL (default 14 days, re-issuable). The observable is that a tampered or expired link returns HTTP 401/410 with "This link has expired — ask us for a new one" and writes no grant.
- **R-04-04 (MUST, N, HC)** — Every grant is the client's own action: the platform's consent screen, or its own user-management page. Nexus never asks for, accepts or stores a platform password or 2FA code. The observable is that no form field of type password exists on any CJ-04 surface, apart from the WordPress fallback in R-04-12, which receives an application password and never the login password.
- **R-04-05 (MUST, founder decision, HC)** — A single system holds token custody. The SFC spec says the Synthex vault; the framework note says a Nexus Access Vault. Until the founder records the decision in `DECISIONS.md`, the build stays at the "user seat only" grant type and stores no OAuth refresh tokens. The observable is a DECISIONS row id cited in the migration.
- **R-04-06 (MUST, custody)** — Refresh tokens, application passwords and API tokens are encrypted at rest with AES-256-GCM (or a KMS-managed envelope key), stored only in the vault, referenced elsewhere only by `vaultRef`, never logged, and never placed in a model prompt or a `sfc.handoff.v1` envelope. The observable is a unit test that plants a token-shaped string and asserts it is absent from logs, `cc_task_events` and the envelope.
- **R-04-07 (MUST, custody)** — Consumers get a short-lived access token through a broker call, `getClientCredential(clientId, platform, purpose)`. The call refuses (`action_not_allowed`) when the purpose is not in the admission record's `allowedActions`. Every call is logged with purpose and without the token.
- **R-04-08 (MUST, N)** — A row turns green (`status='granted'` then `verified`) only after a real read against that platform succeeds and returns the expected object. Examples: GSC `sites.list` contains the client's property; GA4 `runReport` returns at least one row, or an empty report for a property id that is confirmed to exist; GBP `accounts.list` contains the location. "Token received" alone sets only `granted`. The observable is a `last_verified_at` timestamp plus an `access.verified` event.
- **R-04-09 (MUST, N)** — A wrong-account grant (a token is received but the test read finds no matching property) sets `status='failing'` with `reason='no_matching_property'` and shows which Google account was used, masked (for example j***@gmail.com). It never sets `verified`.
- **R-04-10 (MUST, S/N)** — Scope minimisation. Default requests are `webmasters.readonly`, `analytics.readonly`, `youtube.readonly` and `business.manage` (GBP has only this scope), with no restricted scope (Drive full, Gmail and similar). Write scopes (`webmasters`, `analytics.edit`, `analytics.manage.users`, `youtube.upload`, `pages_manage_posts`, `instagram_content_publish`, `w_organization_social`, `write_content`, `cms:write`) are requested incrementally, only when an admitted action needs them. The observable is that the scopes in the stored grant record equal the scopes the catalogue allows for this service.
- **R-04-11 (MUST, N, HC)** — Where the platform has no grant API (Search Console users, YouTube channel permissions, LinkedIn page admin), or the API is not approved (GBP before Basic API Access), the row offers the "add us as a user" guided path with the exact screens. It verifies with a read once the client says "done". The observable is that the row is never marked `verified` until the read passes.
- **R-04-12 (MUST, custody)** — For WordPress application passwords, the `success_url` must be HTTPS. The callback handler reads `password` from the query string, encrypts it into the vault, then redirects (303) to a clean URL within the same request. Request logging on that route redacts the query string. The observable is that the access logs for the callback route contain no `password=` value.
- **R-04-13 (MUST)** — Refresh failure handling. A refresh returning `invalid_grant` (Google), or an expired refresh token (LinkedIn after 365 days, Shopify after 90 days, Google testing-mode after 7 days), moves the row to `failing` with `reason='reconsent_required'`, emits `access.failing`, and sends the client a re-consent deep link for that row only. It never retries the same refresh token more than 3 times.
- **R-04-14 (MUST)** — A nightly re-verification job runs one cheap read per `verified` connection. It records `last_verified_at`, or moves the row to `failing` with the platform's error code. It is idempotent per (connection, date). The observable is one `access.verified` or `access.failing` event per connection per night.
- **R-04-15 (SHOULD)** — Revocation detection. Subscribe to Google Cross-Account Protection (RISC) `tokens-revoked` and `sessions-revoked` events, and treat a 401 or 403 from any platform read as a revocation candidate that is confirmed by one retry.
- **R-04-16 (MUST, N)** — The client can see what we hold (platform, level, scopes, granted date) and use a "Remove our access" control per platform. For `oauth` grants this calls the provider's revoke endpoint, then deletes the vault row. For `user_added` or `delegated` grants it shows the exact steps for the client to remove us and never claims the access is revoked (SFC spec §9.2 revocation rule).
- **R-04-17 (MUST)** — `access.complete` is emitted only when every non-optional C fact for the service is `verified`, `n/a` or `declined`, and SFC `checkFulfilment(..., 'handoff')` check 5 passes for those facts. Optional C facts (`analytics_grant`) never block the initial review (spec §9.2 step 4).
- **R-04-18 (MUST, N)** — Nudges. A missing required row triggers at most 2 reminders (SMS or email) at day 2 and day 5, each with a deep link to that row only. After that, one `cc_tasks` operator item is raised and the client gets no third message. Reminders respect Spam Act consent (see Australian legal specifics).
- **R-04-19 (MUST, HC)** — DNS. Nexus never writes DNS automatically in this stage. The DNS row is satisfied by the client (or an operator on a call with the client) adding records we supply, by a Domain Connect template the client approves at their DNS provider, or by a Cloudflare API token the client creates scoped to one zone. Each DNS change is checked by our own DNS query before the row turns green.
- **R-04-20 (MUST, founder, HC)** — Platform app registrations (Google OAuth client verification, Meta App Review plus Business Verification, LinkedIn Community Management Standard tier, GBP Basic API Access) are founder-gated submissions. Each has a recorded status (`not_submitted|in_review|approved|rejected`) that the checklist reads. While a gate is not approved, that platform shows only the user-seat route.
- **R-04-21 (MUST)** — Testing-mode guard. While the Google OAuth client is in "Testing" publishing status, only allow-listed test users can connect. The row displays "Pilot connection — reconnect weekly", and the UI never shows Testing-mode tokens as permanent.
- **R-04-22 (MUST, privacy)** — Per-organisation scoping. Every `connection` row and vault row carries `organization_id`/`founder_id`, and every read filters on it. A token for client A can never be fetched in a request for client B (403, `founder_mismatch`).
- **R-04-23 (SHOULD, latency)** — The checklist page renders in under 2 s at p95 on 4G. A platform test read completes or times out within 15 s, and a timeout shows amber "We couldn't check yet — retrying", never green.
- **R-04-24 (SHOULD, availability)** — If a provider API is down, the affected rows go `failing` with `reason='provider_unavailable'`; other rows are unaffected. Synthex jobs that need that platform pause (`paused`) rather than run on stale access.
- **R-04-25 (MUST, cost cap)** — CJ-04 adds no paid service without founder approval (Leadsie, Nango Cloud, Composio paid tiers, CASA assessor fees). API quota is budgeted per client: YouTube default 10,000 units per day per project shared by all clients, GA4 200,000 core tokens per property per day, and GSC 1,200 QPM per site. A quota guard refuses a job that would exceed 80% of the daily project quota.
- **R-04-26 (MUST, HC)** — Publishing permission granted here is not permission to publish. Any write action in the client's name stays behind the CJ-11/CJ-12 approval. The observable is that the broker refuses `purpose='publish'` without an approval record id.

## Acceptance tests

- **AT-04-01 (R-04-01, R-04-02)** — Given an admitted `website-redesign` v1 job, when the checklist is generated, then `connection` rows exist for GSC, GA4 (optional), CMS/hosting and DNS, and none for LinkedIn or YouTube. Each row's screen text includes a reason line and the access level.
- **AT-04-02 (R-04-03)** — Given a checklist link whose signature byte is altered, when it is opened, then the response is HTTP 401, no `connection` row changes, and an `access.link_rejected` audit event is written. Given a link older than 14 days, the response is HTTP 410 with "This link has expired — ask us for a new one".
- **AT-04-03 (R-04-08)** — Given test client "Coastal Carpet Co" with GSC property `sc-domain:coastal-carpet.test` owned by test Google user A, when the client grants `webmasters.readonly` as user A, then the row goes `pending → granted → verified`, `last_verified_at` is set, and `access.granted` and `access.verified` are emitted once each.
- **AT-04-04 (R-04-09)** — Given the same client, when consent is given with test Google user B (no properties), then the row is `status='failing'`, `reason='no_matching_property'`, the screen says "We can see 0 properties for b***@… — try the account that owns coastal-carpet.test", and no `access.verified` event exists.
- **AT-04-05 (R-04-13)** — Given a verified Google connection whose refresh token has been revoked at myaccount.google.com, when the nightly job refreshes, then the token endpoint's `invalid_grant` is recorded, the row is `failing` with `reason='reconsent_required'`, exactly one `access.failing` event exists, the client receives one re-consent link, and the refresh is attempted no more than 3 times.
- **AT-04-06 (R-04-21)** — Given the Google OAuth client is in Testing mode, when a non-allow-listed Google user tries to connect, then Google blocks consent and the row shows "This connection is in pilot — ask us to add you". When an allow-listed user connects, the row shows "Pilot connection — reconnect weekly". On day 8 without reconnecting, the nightly job sets the row to `failing` and never leaves it at `verified`.
- **AT-04-07 (R-04-11, R-04-20)** — Given the GBP project quota reads 0 QPM (Basic API Access not approved), when the client opens the GBP row, then only "Add us as a manager" guidance is shown. After the client adds the agency account, verification uses the GBP read only if the quota is above 0; otherwise the row stays `granted (unverified — API pending)` in amber, never green.
- **AT-04-08 (R-04-06, R-04-07)** — Given a verified GA4 connection, when Synthex calls `getClientCredential(client, 'ga4', 'report_read')`, then it receives a token expiring in 3,600 s or less. The vault row is unchanged, the call is logged with purpose and without the token, and a scan of logs, `cc_task_events` and the `sfc.handoff.v1` payload finds no planted refresh-token canary string.
- **AT-04-09 (R-04-12)** — Given a WordPress test site served over HTTPS, when the client approves at `/wp-admin/authorize-application.php` with our `app_id` and an HTTPS `success_url`, then the callback stores the password encrypted, redirects 303 to a URL without `password=`, and the callback access log line has the query string redacted. Unhappy path: given an `http://` `success_url` on a non-local site, WordPress refuses the request and our row stays `pending` with `reason='insecure_callback'`.
- **AT-04-10 (R-04-12)** — Given a WordPress site over plain HTTP, when the client opens the WordPress row, then it shows "Application passwords need HTTPS on your site — book a 5-minute call" and offers no password field.
- **AT-04-11 (R-04-16)** — Given a verified Google OAuth grant, when the client taps "Remove our access", then Google's revoke endpoint returns 200, the vault row is deleted, the row is `revoked`, and `access.revoked` is emitted. Given a `user_added` GSC grant, the same control shows the removal steps and the row reads "Waiting for you to remove us", not "Removed".
- **AT-04-12 (R-04-17)** — Given a website-redesign job with GSC `verified`, DNS `pending` and GA4 `declined`, when the completion check runs, then no `access.complete` is emitted and `checkFulfilment(task,'handoff')` returns `missing_fact` for the DNS fact. After DNS turns `verified`, exactly one `access.complete` is emitted.
- **AT-04-13 (R-04-18)** — Given a required row pending for 6 days, then exactly 2 reminders were sent (days 2 and 5), one operator `cc_tasks` item exists, and no third client message is queued. Given a client with no marketing consent, reminders are still sent as transactional service messages (the content is checked for no promotional copy).
- **AT-04-14 (R-04-19)** — Given the DNS row expects TXT `_unite-verify.coastal-carpet.test`, when the client says "done" but the record is absent from authoritative DNS, then the row stays `pending` with "We can't see the record yet". When the record appears, the row turns `verified` only after our DNS query matches the exact value.
- **AT-04-15 (R-04-19)** — Given a client-created Cloudflare token scoped to DNS Write on zone A, when our verify call tries a DNS read on zone B, then Cloudflare returns an error and our row records `scope_ok=true` (the token cannot reach other zones). A token that can read zone B is rejected with `reason='token_too_broad'`.
- **AT-04-16 (R-04-22)** — Given clients A and B both with GA4 grants, when a request authenticated as A's organisation asks for B's credential, then the broker returns 403 `founder_mismatch` and logs the attempt, with no token in the response body.
- **AT-04-17 (R-04-24)** — Given the GA4 Data API returns 503 for 10 minutes, when the nightly verify runs, then GA4 rows are `failing` with `reason='provider_unavailable'`, GSC rows stay `verified`, and any Synthex job needing GA4 is `paused` with `restartCondition='ga4 verify passes'`.
- **AT-04-18 (R-04-25)** — Given the project YouTube quota is at 80% of 10,000 units for the day, when a job requests a `videos.insert` or a list call, then the guard refuses with `quota_guard` and the job is `paused` until the reset. No partial upload is started.
- **AT-04-19 (R-04-26)** — Given a verified Meta grant with `pages_manage_posts`, when Synthex calls the broker with `purpose='publish'` and no approval record id, then the result is `action_not_allowed` and no Graph API call is made.
- **AT-04-20 (R-04-10)** — Given the SEO service catalogue entry, when the Google consent URL is built, then its `scope` parameter contains only `webmasters.readonly`, `analytics.readonly` and `business.manage`, and `include_granted_scopes=true`. A build that adds `analytics.edit` without a catalogue action fails the unit test.
- **AT-04-21 (R-04-04)** — Given the voice agent is on a call, when the caller starts reading out a password or 6-digit code, then the agent interrupts with the refusal line, the transcript stores `[redacted: credential attempt]`, and no credential appears in the transcript store (string scan on the fixture value).

## Data contract

**`connection` (one per client × platform × account/property; the stored form of SFC fact class C)**

| Field | Type | Req | Source | PII |
|---|---|---|---|---|
| `id` | uuid | yes | system | no |
| `founder_id` / `organization_id` | uuid | yes | session (never body) | no |
| `contact_id` | uuid fk `crm_contacts` | yes | CJ-03 | no |
| `task_id` | uuid fk `cc_tasks` | yes | admission | no |
| `fact_key` | text (`analytics_grant`, `hosting_grant`, `search_console_grant`, `gbp_grant`, `dns_grant`, `youtube_grant`, `meta_grant`, `linkedin_grant`) | yes | catalogue | no |
| `platform` | enum (`gsc, ga4, gbp, youtube, meta, instagram, linkedin, wordpress, shopify, webflow, cloudflare, dns_manual, drive`) | yes | catalogue | no |
| `external_account_id` | text (property URL, GA4 property id, GBP location name, channel id, page id, shop domain, site id, zone id) | after grant | test read | no (business identifier) |
| `method` | enum `oauth\|user_added\|delegated\|app_password\|api_token` | yes | grant | no |
| `scopes` / `role` | text[] / text | yes | grant response or the client's stated role | no |
| `granted_by_hint` | text (masked email) | no | provider userinfo | yes |
| `vault_ref` | text (opaque) | for oauth/app_password/api_token | vault | no (pointer only) |
| `status` | enum `pending\|granted\|verified\|failing\|revoked\|declined\|n_a` | yes | state machine | no |
| `reason` | enum (`no_matching_property, reconsent_required, provider_unavailable, api_not_approved, insecure_callback, token_too_broad, testing_mode_expiry, quota_guard`) | when failing | system | no |
| `granted_at`, `last_verified_at`, `expires_hint_at` | timestamptz | partly | system | no |
| `refresh_attempts` | int (≤3) | yes | system | no |
| `platform_gate` | enum `not_submitted\|in_review\|approved\|rejected` | yes | app registration register | no |

The grant record copied into `cc_tasks.metadata.fulfilment` follows spec §9.2 exactly: `{granted, method ∈ oauth|user_added|delegated, provider, vaultRef?, grantedAt, scopes[]}`. `app_password` and `api_token` map to `delegated` in the SFC grant record. The extra method values live only in `connection`; this is a proposal and needs spec owner sign-off.

**Vault row (custody system only):** `vault_ref`, `ciphertext`, `iv`, `tag`, `key_id`, `created_at`, `rotated_at`. Never selectable by the browser or by model tools.

**Events (written to `cc_task_events` with deterministic ids; no tokens in any payload)**

| Event | Payload | Producer | Consumer |
|---|---|---|---|
| `client.signup_completed` (in) | contact_id, service list | CJ-03 (N) | checklist builder |
| `access.requested` | connection_id, platform, fact_key, reason_text_id | N | portal, nudger |
| `access.granted` | connection_id, method, scopes[], granted_at | N callback | verifier |
| `access.verified` | connection_id, external_account_id, read_kind, verified_at | N verifier | completion check, S |
| `access.failing` | connection_id, reason, provider_error_code, attempts | N verifier/refresh | nudger, operator queue, S (pause) |
| `access.revoked` | connection_id, method, revoked_at, revoked_by (client\|operator\|provider) | N | S (pause jobs), portal |
| `access.complete` | task_id, scopeRevision, fact_keys[] | N completion check | SFC admission or handoff |

**State transitions owned:** `pending → granted → verified`; `granted → failing` (test read fails); `verified → failing` (nightly or refresh); `failing → verified` (re-consent and read OK); `any → revoked`; `pending → declined | n_a` (client or operator, with reason). `verified` is reachable only from the verifier. The callback can only write `granted`.

**Idempotency keys:** the grant callback uses `access:grant:<connection_id>:<oauth_state>`, so a replayed state is a no-op. Nightly verify uses `access:verify:<connection_id>:<YYYY-MM-DD>`. Completion uses `access:complete:<task_id>:<scopeRevision>`. These follow the SFC deterministic event-id rule (spec §11.1).

## Vendor and API specifics

- **Google OAuth (all Google APIs), Testing mode** — An External app in "Testing" publishing status is issued refresh tokens that expire in 7 days, unless only basic profile scopes are requested. Pilot clients therefore reconnect weekly. Page last updated 16/10/2026 — https://developers.google.com/identity/protocols/oauth2 [VERIFIED]
- **Google OAuth, refresh token loss** — Tokens stop working when the user revokes access, when a token goes unused for six months, when the per-account live-token limit is exceeded, when time-based access expires, or when an admin restricts the service. Code must anticipate this — https://developers.google.com/identity/protocols/oauth2 [VERIFIED]
- **Google OAuth, `invalid_grant`** — Returned when a refresh token has expired or been invalidated. The documented fix is to re-authenticate and ask for consent again, which is the basis of R-04-13 — https://developers.google.com/identity/protocols/oauth2/web-server [VERIFIED]
- **Google OAuth, unverified app cap** — Until verified, the unverified-app screen is shown and the app is limited to 100 new users in total — https://support.google.com/cloud/answer/7454865 [VERIFIED]
- **Google sensitive-scope verification** — Typically 3–5 business days. It needs a demo video, a verified domain and a privacy policy. The founder submits it — https://developers.google.com/identity/protocols/oauth2/production-readiness/sensitive-scope-verification [VERIFIED]
- **Google restricted scopes and CASA** — Restricted scopes cover Gmail, Drive, Fit, Chat, Data Portability, Photos Ambient and Health APIs. Apps that store or transmit restricted-scope data on servers must complete a security assessment, which is annual and done by a Google-approved assessor. None of the CJ-04 default scopes (GSC, GA4, GBP, YouTube) is on the restricted list, so CASA does not apply unless we add full Drive. Use `drive.file` with the Picker instead. Assessor fees not checked this run — https://developers.google.com/identity/protocols/oauth2/production-readiness/restricted-scope-verification [VERIFIED]
- **Google restricted-scope list** — The official list of restricted APIs (Gmail, Drive, Fit, Chat, Data Portability, Photos Ambient, Health) — https://support.google.com/cloud/answer/13464325 [VERIFIED]
- **Whether `webmasters.readonly` / `analytics.readonly` / `youtube.readonly` / `business.manage` are classed "sensitive"** — Google publishes no per-scope sensitivity list. The Cloud Console Data Access page shows the class when a scope is added. Plan as sensitive (see [[sfc-v1-google-oauth-gsc-ga4-verification-2026-10-22]]) [UNCONFIRMED]
- **Google Search Console API** — Scopes are `webmasters` ("View and manage Search Console data for your verified sites") and `webmasters.readonly`. The API offers Search Analytics, Sitemaps, Sites and URL Inspection only, with no user-permission method, so the user seat must be added by the client — https://developers.google.com/webmaster-tools/v1/api_reference_index [VERIFIED]
- **Google Search Console quotas** — 1,200 QPM per site, 1,200 QPM per user, and 30,000,000 QPD / 40,000 QPM per project. Free — https://developers.google.com/webmaster-tools/limits [VERIFIED]
- **Google OAuth scope catalogue (GSC, GA4, GBP, YouTube)** — Lists `analytics.readonly` (Admin and Data API: "See and download your Google Analytics data"), `analytics.edit` ("Edit Google Analytics management entities"), `business.manage` ("Manage your Business Profile on Google"), `youtube` ("Manage your YouTube account"), `youtube.readonly` ("View your YouTube account") and `youtube.upload` ("Manage your YouTube videos"). The catalogue lists `analytics.manage.users` only under the v3 API — https://developers.google.com/identity/protocols/oauth2/scopes [VERIFIED]
- **GA4 Admin API access bindings** — `accessBindings.create` "Creates an access binding on an account or property" and requires `analytics.manage.users`. Self-provisioning our agency seat therefore needs that write scope once, then it should be dropped. The endpoint is v1alpha, so treat it as unstable — https://developers.google.com/analytics/devguides/config/admin/v1/rest/v1alpha/accounts.accessBindings/create [VERIFIED]
- **GA4 Data API quotas** — A standard property allows 200,000 core tokens per day, 40,000 per hour and 14,000 per project per property per hour, with 10 concurrent requests. Analytics 360 allows 10× that. Free — https://developers.google.com/analytics/devguides/reporting/data/v1/quotas [VERIFIED]
- **Google Business Profile API, access gate** — The project must apply via "Application for Basic API Access". The applicant must manage a profile "verified and active for 60+ days". A quota of 0 QPM means the project is not approved; 300 QPM means it is approved — https://developers.google.com/my-business/content/prereqs [VERIFIED]
- **GBP API, scope and limits** — The single scope is `https://www.googleapis.com/auth/business.manage`. Default limit is 300 QPM. Edits are capped at 10 per minute per profile and cannot be increased — https://developers.google.com/my-business/content/basic-setup and https://developers.google.com/my-business/content/limits [VERIFIED]
- **YouTube Data API quota** — The default allocation is 100 `search.list` calls, 100 `videos.insert` calls, and 10,000 units per day for all other endpoints. Writes usually cost 50 units and list reads 1 unit. Extensions go through a request form — https://developers.google.com/youtube/v3/getting-started [VERIFIED]
- **YouTube `videos.insert`, unverified projects** — Accepts `youtube.upload`, `youtube`, `youtubepartner` and `youtube.force-ssl` scopes. It costs 1 unit in the Video Uploads bucket. The page (updated 15/10/2026) now states uploads from unverified API projects are not restricted to private viewing mode, which contradicts the older "private until audited" rule — https://developers.google.com/youtube/v3/docs/videos/insert [VERIFIED]
- **YouTube API compliance audit** — The audit is still listed in the docs navigation ("Quota and Compliance Audits"). The current audit triggers and timelines were not re-read this run [UNCONFIRMED]
- **Meta: Facebook Login for Business** — The app defines a "configuration" (token type, assets, permissions) that the client sees at login. It supports User access tokens or Business Integration System User tokens, and the app must be a Business-type app — https://developers.facebook.com/docs/facebook-login/facebook-login-for-business/ [UNCONFIRMED]
- **Meta permissions** — `pages_manage_posts` (depends on `pages_read_engagement`, `pages_show_list`) lets the app create, edit and delete Page posts. `instagram_content_publish` (depends on `instagram_basic`, `pages_read_engagement`, `pages_show_list`) creates organic feed posts. `instagram_basic` reads profile and media. `business_management` reads and writes via the Business Manager API. Each needs App Review for Advanced Access — https://developers.facebook.com/docs/permissions/ [UNCONFIRMED]
- **Meta access levels and Business Verification** — Standard Access permissions work only for users with a role on the app. Advanced Access is needed for any client. "Advanced Access now requires Business Verification" (from 01/02/2023). Unite Group therefore needs a verified Meta business before any client can grant publishing — https://developers.facebook.com/docs/graph-api/overview/access-levels/ [UNCONFIRMED]
- **LinkedIn Community Management API, tiers** — Development tier is "Initial approval with limited API call volume". Standard tier needs a screencast of each use case. Integration and testing must be completed within twelve months of receiving Development access — https://learn.microsoft.com/en-us/linkedin/marketing/community-management/community-management-overview and https://learn.microsoft.com/en-us/linkedin/marketing/increasing-access [VERIFIED]
- **LinkedIn token lifetimes** — Access tokens are valid for 60 days and programmatic refresh tokens for 365 days. Refreshing does not extend the refresh token's TTL, so the member must re-authorise yearly. Schedule a re-consent nudge at about day 330 — https://learn.microsoft.com/en-us/linkedin/shared/authentication/programmatic-refresh-tokens [VERIFIED]
- **LinkedIn organisation scopes** — `w_organization_social`, `r_organization_social` and `rw_organization_admin` are the organisation post and admin scopes named in the brief. They were not found as text on the overview page fetched this run [UNCONFIRMED]
- **WordPress application passwords** — Shipped in core since 5.6 and generated per user. They are sent as Basic Auth (RFC 7617) over https:// to the REST API — https://developer.wordpress.org/rest-api/using-the-rest-api/authentication/ [VERIFIED]
- **WordPress `authorize-application.php` flow** — The app discovers the authorisation endpoint from the REST index and sends the user to `/wp-admin/authorize-application.php` with `app_name`, `app_id`, `success_url` and `reject_url`. By default the feature is available only on sites served over SSL — https://make.wordpress.org/core/2020/11/05/application-passwords-integration-guide/ [VERIFIED]
- **Shopify access scopes** — Admin API scopes include `read_content`/`write_content` (Article, Blog, Comment, Page) and `read_products`/`write_products`. `read_all_orders` needs approval and extends beyond the default 60-day order window — https://shopify.dev/docs/api/usage/access-scopes [VERIFIED]
- **Shopify token types** — Offline tokens are the default and online tokens are optional per staff member. Public apps should use expiring offline tokens: a 1-hour access token and a 90-day refresh token, with one current token per app and store — https://shopify.dev/docs/apps/build/authentication-authorization/access-tokens/token-exchange [VERIFIED]
- **Shopify managed installation** — Scopes are declared in `shopify.app.toml`. Installation and scope grants go through Shopify managed installation, so the app never redirects to `/admin/oauth/authorize` itself — https://shopify.dev/docs/apps/build/authentication-authorization/app-installation [VERIFIED]
- **Webflow Data API v2 scopes** — `sites:read`/`sites:write`, `pages:read`/`pages:write`, `cms:read`/`cms:write`, `assets:*`, `forms:*`, `custom_code:*` and others. At authorisation Webflow only checks that the URL does not exceed the scopes configured in the app — https://developers.webflow.com/data/reference/scopes and https://developers.webflow.com/data/reference/oauth-app [VERIFIED]
- **Webflow token lifetime** — No expiry statement was found on the OAuth page this run. Treat tokens as long-lived until revoked and re-verify nightly [UNCONFIRMED]
- **Cloudflare scoped API tokens** — A token granted Zone DNS access on a zone can read DNS only for that zone. Other zones return an error. Optional client IP filtering and TTL are available. Permission names in the current reference are "DNS Read" and "DNS Write" (the brief's "Zone.DNS:Edit" is the older label) — https://developers.cloudflare.com/fundamentals/api/get-started/create-token/ and https://developers.cloudflare.com/fundamentals/api/reference/permissions/ [VERIFIED]
- **Domain Connect** — An open standard. The service provider describes its DNS records once as a template, and the DNS provider shows the user exactly what will change and applies it on approval. It has synchronous and asynchronous (OAuth) flows. Unite Group would need template onboarding with each DNS provider. Whether AU registrars support it was not checked — https://www.domainconnect.org/ [VERIFIED]
- **Google token storage and Cross-Account Protection** — User tokens "must be stored securely and never transmitted in plain text". Revoke them when no longer needed, use incremental authorisation, and consider Cross-Account Protection for invalidation — https://developers.google.com/identity/protocols/oauth2/resources/best-practices [VERIFIED]
- **Google RISC events** — Event types include `sessions-revoked`, `tokens-revoked` and `account-disabled`, delivered as signed security event tokens. This is the push channel for R-04-15 — https://developers.google.com/identity/protocols/risc [VERIFIED]
- **AU availability** — All APIs above are global, with no AU-specific restriction found. Prices are USD where stated and none of the Google, Meta, LinkedIn, WordPress, Shopify, Webflow or Cloudflare APIs used here charges per call [INFERENCE] (from the pages above showing quotas without prices)

## Competitor teardowns

- **Leadsie (one-link access)** — Step by step: (1) the agency creates a link, choosing platforms and "manage" or "view only"; (2) it shares the link by email, SMS or instant message, or embeds it on its site; (3) the client clicks, logs in to each platform and "take[s] a few guided steps to share access", for example selecting the GA accounts to share; (4) the agency gets the access plus an email, Slack or Teams notification, with webhooks on paid tiers. Access is granted as a partner business or authorised user, so no passwords move, and access does not expire unless removed. Leadsie can also create missing Meta assets. Pricing (USD, read 22/10/2026): Starter $59/mo (3 new clients and 10 prospects per month), Agency $129/mo (10/50, white-label, webhooks), Pro $299/mo (50/250), Enterprise on request; annual billing about $49/mo on Starter. Copy: the per-row "grant inside the platform" model plus a webhook on grant. Avoid: treating "request accepted" as done; we verify with a read (R-04-08) — https://www.leadsie.com/ [VERIFIED]
- **Leadsie pricing detail** — Credits count "a new client" as someone who gives manage or admin access to at least one asset, and a "prospect" as view-only, with a 3-month credit rollover. Copy: separating view-only prospects (feeds the CJ-05 initial review) from manage-level clients (feeds production) — https://www.leadsie.com/pricing [VERIFIED]
- **Leadsie per-platform page (Google Analytics)** — Three-step flow: send the link, the client logs in and selects the GA accounts, permission is granted and a notification sent. The page also lists Refresh Access (status re-check) and Offboarding (remove access). Copy: offboarding as a first-class button. Avoid: no public statement of how the "refresh" verifies anything — https://leadsie.com/automate-access/google-analytics [VERIFIED]
- **AgencyAnalytics (OAuth connect inside the reporting tool)** — Step by step for Search Console: the person connecting "must have Owner or Full permissions" on the property. They open the client, then Integrations, then Connect Integration, choose GSC, sign in to Google, allow "offline access", then pick the property and save. Data lags 2–6 days. Pricing is shown as USD $20 per client per month billed annually, with a 14-day trial. Copy: the property picker after consent, which fixes the wrong-account problem at source. Avoid: the operator-side flow needs the agency to have Owner/Full first, which is the very access we are trying to get — https://help.agencyanalytics.com/en/articles/2018133-connect-google-search-console [VERIFIED]
- **DashThis / Whatagraph (reporting tools)** — Both connect sources by native OAuth to each API: Whatagraph says "No extra connectors or set up needed" for GA4, and DashThis sells by dashboards and sources. Pricing read 22/10/2026: DashThis Individual US$44/mo yearly (3 dashboards, 15 sources) up to Standard US$429/mo; Whatagraph Max from €999/mo billed annually. Neither collects user-seat access for the agency. Copy: per-source status in the dashboard. Avoid: assuming the agency already has access — https://dashthis.com/pricing/ and https://whatagraph.com/integrations/ga4 [VERIFIED]
- **Google's own access model (Search Console users)** — There is no API to add users. Owners (verified or delegated) add "Full" or "Restricted" users in Settings, then Users and permissions. A Full user has view rights on all data and can take some actions; a Restricted user has simple view rights on most data. The client-side screens we narrate are exactly these. Copy: ask for Full only when a write action is admitted, otherwise Restricted. Avoid: asking for Owner, which can add and remove other owners — https://support.google.com/webmasters/answer/7687615 [VERIFIED]

## Reference implementation

- **NangoHQ/nango** — Elastic License 2.0 (GitHub reports NOASSERTION), 12,925 stars, last push 21/10/2026. `packages/shared/lib/services/connections/credentials/refresh.ts` holds the core logic. `refreshCredentialsIfNeeded()` takes a Redis lock keyed `lock:refresh:<env>:<providerConfigKey>:<connectionId>` so only one refresh runs. `shouldRefreshCredentials()` applies a pre-expiry margin. `refreshOrTestCredentials()` records `refresh_attempts`/`last_refresh_failure` via `connectionService.setRefreshFailure` and stops at `refresh_exhausted`. `packages/utils/lib/encryption.ts` (class `Encryption`, `aes-256-gcm` via `createCipheriv`) and `packages/shared/lib/utils/encryption.manager.ts` (`encryptConnection`/`decryptConnection`) encrypt credentials at rest. `packages/server/lib/crons/refreshConnections.ts` is the nightly-style refresh cron. Verdict: **study only** for the pattern (single-flight lock, attempt counter, exhausted flag, AES-GCM with iv and tag columns). Self-hosting internally is permitted under ELv2, but adopting it adds a service to run — https://github.com/NangoHQ/nango (repo) and https://github.com/NangoHQ/nango/blob/master/packages/shared/lib/services/connections/credentials/refresh.ts [VERIFIED]
- **googleapis/google-auth-library-nodejs** — Apache-2.0, 1,882 stars, last push 20/11/2025, **archived: true**. The README says it moved to `googleapis/google-cloud-node-core`, which also reported `archived: true` (16 stars) this run. In `src/auth/oauth2client.ts`, `refreshTokenNoCache()` posts `grant_type: 'refresh_token'` and rewrites `invalid_grant` errors that carry a ReAuth description. `getToken()` and `refreshTokenNoCache()` `emit('tokens', …)` so the caller can persist rotated tokens. `revokeToken()`/`revokeCredentials()` call the revoke endpoint, and `generateAuthUrl()` builds consent URLs. Verdict: **study only** for the source. Keep using the published npm package; whether it is still maintained under a new repo was not established — https://github.com/googleapis/google-auth-library-nodejs (repo) and https://github.com/googleapis/google-auth-library-nodejs/blob/main/src/auth/oauth2client.ts [VERIFIED]
- **WordPress/wordpress-develop** — GPL-2.0, 3,488 stars, last push 21/10/2026. `src/wp-admin/authorize-application.php` calls `WP_Application_Passwords::create_new_application_password()` and then redirects to `success_url` with `site_url`, `user_login` and `password` added via `add_query_arg`. `src/wp-includes/class-wp-application-passwords.php` holds `create_new_application_password`, `record_application_password_usage`, `delete_application_password` and `hash_password`. `wp_is_application_passwords_supported()` in `src/wp-includes/user.php` returns `is_ssl() || 'local' === wp_get_environment_type()`. `wp_is_authorize_application_redirect_url_valid()` in `src/wp-admin/includes/user.php` rejects an `http` success URL unless the site is local or loopback. Verdict: **adopt** the core flow, since it is the platform's own; build R-04-12's callback hygiene around it — https://github.com/WordPress/wordpress-develop/blob/trunk/src/wp-admin/includes/user.php [VERIFIED]
- **Shopify/shopify-app-js** — MIT, 543 stars, last push 21/10/2026. `packages/apps/shopify-api/lib/auth/oauth/token-exchange.ts`: `tokenExchange()` posts `grant_type: urn:ietf:params:oauth:grant-type:token-exchange` with the session token as `subject_token`, `requested_token_type` (online or offline) and `expiring: '1'|'0'`. `refresh-token.ts` exports `refreshToken()` for expiring offline tokens. Verdict: **adopt** if Unite Group builds a Shopify app; otherwise use collaborator access (user seat) — https://github.com/Shopify/shopify-app-js/blob/main/packages/apps/shopify-api/lib/auth/oauth/token-exchange.ts [VERIFIED]
- **nextauthjs/next-auth** — ISC, 28,366 stars, last push 22/07/2026. A provider and session library for sign-in, not a multi-tenant custody broker. Verdict: **avoid** for CJ-04 custody: it signs users in, while CJ-04 holds third-party tokens per client organisation. The repo's source files were not opened this run [UNCONFIRMED]

## Failure modes

| Failure | Detection | What the client sees | Recovery | Owner |
|---|---|---|---|---|
| Client consents with the wrong Google account | Test read finds no matching property | Amber: "We can see 0 properties for j***@… — try the account that owns your site" | Re-consent link for that row | N (auto), operator after 2 nudges |
| Refresh token revoked or expired (`invalid_grant`) | Refresh call error; RISC `tokens-revoked` | Amber: "Reconnect Google — it takes 20 seconds" | Re-consent; jobs needing it `paused` | N |
| Testing-mode 7-day expiry during pilot | `granted_at` + 7 d; refresh fails | "Pilot connection — reconnect weekly" | Weekly re-consent; submit verification | Founder (verification), N |
| Unverified app hits the 100-user cap | Consent blocked or Cloud Console counter | "We're finishing Google's review — use 'add us as a user' for now" | User-seat route; finish verification | Founder |
| GBP API not approved (0 QPM) | Quota read = 0 | GBP row offers only "add us as manager"; status amber "API pending" | Apply for Basic API Access (profile active 60+ days) | Founder |
| Meta permission only Standard Access | Graph error for non-role users | "Facebook publishing isn't available yet" | App Review plus Business Verification | Founder |
| LinkedIn Development tier limits or 12-month deadline | API 429 or 403; calendar | "LinkedIn connection limited" | Apply for Standard tier with screencast | Founder |
| LinkedIn refresh token reaches 365 days | `expires_hint_at` | Reconnect nudge at day 330 | Re-authorise | N |
| WordPress site not on HTTPS | REST index lacks application-passwords, or `is_ssl` false | "Your site needs HTTPS — book a 5-minute call" | Call; CJ-12 may fix HTTPS first | Operator |
| WP password leaked via callback URL logs | Log scan for `password=` | Nothing (internal) | Revoke that application password in wp-admin via the client; rotate | N (security) |
| Client lacks admin on their own asset (old developer owns it) | Read shows role below required level | "Someone else controls this — forward this message to them" | Forwardable request; operator | Operator |
| Cloudflare token too broad | Probe a second zone succeeds | "Please limit the token to one site" | Client recreates the token | N |
| DNS record added wrongly | Our DNS query mismatch | "We can't see the record yet" | Operator call; never auto-write | Operator / client |
| Provider outage | 5xx or timeouts | Amber "We couldn't check yet — retrying" | Back-off; jobs `paused` | N |
| Vault or key unavailable | Broker read error | Nothing new; jobs `paused` with `store_unavailable` | Restore key; never fall back to plaintext | N (custody) |
| Cross-tenant fetch attempt | Broker 403 `founder_mismatch` log | Nothing | Alert; investigate | N (security) |
| YouTube daily quota exhausted | 403 `quotaExceeded`; guard at 80% | Publishing shows "scheduled for tomorrow" | Wait for reset; request extension | S |

## KPIs

| Metric | Definition | Target (assumed unless stated) | Where measured |
|---|---|---|---|
| Time to access complete | `access.complete.ts − access.requested(first).ts` per job | median ≤ 2 business days (assumed) | `cc_task_events` |
| First-attempt verify rate | rows `verified` without passing through `failing` ÷ rows granted | ≥ 85% (assumed; Leadsie's vendor claim of a 13% first-attempt GA failure is unverified context) | `connection` history |
| Wrong-account rate | `reason='no_matching_property'` ÷ OAuth grants | ≤ 10% (assumed) | `access.failing` events |
| Silent-failure count | connections `verified` whose nightly read failed but no `access.failing` was emitted | 0 (hard) | reconciliation job |
| Nightly verify coverage | connections verified in the last 26 h ÷ connections in `verified` | 100% (hard) | verifier log |
| Operator escalations per client | operator `cc_tasks` items from CJ-04 ÷ admitted jobs | ≤ 0.5 (assumed) | `cc_tasks` |
| Token-leak canary hits | planted canary found in logs, events or envelopes | 0 (hard) | CI test + weekly scan |
| Client metric link | For RestoreAssist: days from trial-campaign admission to GSC + GA4 `verified`. Faster access means the first measured trial sign-up baseline arrives sooner. For CARSI: the same for paid-enrolment tracking (GA4 key event visible). Candidate, not decided | GA4 baseline readable ≤ 3 days after admission (assumed) | GA4 Data API read + `access.verified` |

## Australian legal specifics

- **Privacy Act 1988 / APPs.** Tokens and the business data reached through them can contain personal information: GA4 user-level data, GBP reviewer names, page commenters. APP 1 (open and transparent management), APP 5 (collection notice at the checklist), APP 6 (use only for the admitted purpose, which is why the broker checks purpose), APP 8 (cross-border disclosure: the vault and the Google, Meta and LinkedIn APIs are offshore) and APP 11 (security of PI, so encryption at rest and destruction on revocation) all apply — https://www.oaic.gov.au/privacy/australian-privacy-principles [UNCONFIRMED] (not fetched this run)
- **Notifiable Data Breaches scheme.** A leaked refresh-token store that exposes client customer data could be an eligible data breach needing assessment within 30 days and notification. Counsel should confirm whether OAuth tokens alone, without data access, meet "likely to result in serious harm" — https://www.oaic.gov.au/privacy/notifiable-data-breaches [UNCONFIRMED] (not fetched this run)
- **Spam Act 2003.** Access reminders sent to a client who has a current service relationship are likely transactional. Any promotional content in the same message makes it a commercial electronic message needing consent, identification and an unsubscribe facility. Counsel should confirm where "nudge" ends and marketing begins — https://www.acma.gov.au/avoid-sending-spam [UNCONFIRMED] (not fetched this run)
- **Unauthorised access (Criminal Code Act 1995 Part 10.7 and state equivalents).** Access must stay within what the account owner authorised. This is the legal reason grants are the client's own action (R-04-04) and why a third-party developer's account is never used without that owner's grant. Flag for counsel: who has authority when the domain or registrar is held by a former contractor. [UNCONFIRMED] (Criminal Code Part 10.7 not cited or read this run)
- **Australian Consumer Law.** The checklist must not imply that platform verification gates ("pending Google review") are the client's fault or that a capability is live when it is not. This is a misleading-conduct risk; the honest-status rule applies. [UNCONFIRMED] (no source cited or fetched this run)
- **Platform terms as contract.** Google API Services User Data Policy, Meta Platform Terms and LinkedIn API Terms bind Unite Group as the app owner. Breach risks app suspension, which cuts off every client at once (single shared app risk). Not legal advice; counsel should review the data-processing wording in the client terms (CJ-06) before the first non-test client connects. [UNCONFIRMED] (the three platform terms were not read this run)

## Test pack

**Environments**
- Nexus preview deployment with `CJ04_ACCESS_ENABLED=true`, its own Google OAuth client in **Testing** status (allow-listed test users only), and a separate vault key (`key_id=test1`).
- Synthex preview with broker client credentials scoped to the preview Nexus.

**Fixtures (all owned by Unite Group, fictional businesses)**
- **Test Google users** — A (owns everything below) and B (owns nothing), both Workspace or Gmail test accounts held in the credential store, never typed into chat.
- **Test site** — `coastal-carpet.test` mapped to a Unite-owned staging domain over HTTPS, plus a second plain-HTTP vhost for AT-04-10. WordPress 6.x with application passwords enabled, a Subscriber user and an Editor user.
- **GSC property** — `sc-domain:` for the staging domain, verified by DNS TXT, owner user A, with at least 7 days of data.
- **GA4 property** — a test property with a data stream on the staging site and at least one event per day (synthetic traffic from a scripted browser), plus one key event `trial_signup_test`.
- **GBP** — a test listing is not possible without a real verified business. Use Unite Group's own verified profile only for read tests, with the founder's approval. Until GBP API access is approved, AT-04-07 runs against the 0-QPM state. Needs human.
- **YouTube** — a Unite-owned test channel (brand account) with 2 unlisted videos made from owned footage; quota tests use a mocked 403 `quotaExceeded`.
- **Meta** — the Meta app in Development mode, a test Page and test Instagram professional account in a Unite-owned Business Portfolio, and test users holding app roles (Standard Access only).
- **LinkedIn** — the Development-tier app and a test Company Page administered by a Unite test member.
- **Shopify** — a Partner development store (free) with 3 products and 1 page.
- **Webflow** — a free Webflow site in a Unite workspace with 1 CMS collection.
- **Cloudflare** — a Unite-owned zone A (test domain) and zone B (second test domain) for the scope probe.
- **Seeded records** — `crm_contacts` for the personas, a `cc_tasks` website-redesign v1 job at `admitted`, a `connection` row in each status, and a vault row containing the canary string `CANARY-TOKEN-NOT-REAL-0001` (not a real or realistic secret).
- **Test ABN / phone** — reuse the CJ-03 test fixtures: the ABR's published test ABN format, and the ACMA-reserved fictional numbers range for SMS reminders sent to a test sink only.

**Synthetic personas (fictional)**
- *Mel Haddad*, owner of "Coastal Carpet Co" (fictional). Not technical; signs in with the wrong Google account first (AT-04-04).
- *Theo Nguyen*, practice manager at "Northside Restoration" (fictional). The domain is held by a former web developer (forwardable-request path).
- *Priya Raman*, marketing lead at "Bayline Training" (fictional). Comfortable with Shopify and Webflow; tests the CMS rows.

**Needs a human:** AT-04-06 (Google consent screens), AT-04-07 (GBP manager add), AT-04-09 (wp-admin approval click), AT-04-11 for user-seat removal, AT-04-14 (DNS record entry), AT-04-21 (live voice), and every founder submission (Google verification, Meta App Review and Business Verification, LinkedIn Standard tier, GBP Basic API Access). All others can run headless with recorded provider responses plus one live smoke per platform.

## Sources

1. https://developers.google.com/identity/protocols/oauth2
2. https://developers.google.com/identity/protocols/oauth2/web-server
3. https://developers.google.com/identity/protocols/oauth2/resources/best-practices
4. https://developers.google.com/identity/protocols/oauth2/scopes
5. https://developers.google.com/identity/protocols/oauth2/production-readiness/sensitive-scope-verification
6. https://developers.google.com/identity/protocols/oauth2/production-readiness/restricted-scope-verification
7. https://support.google.com/cloud/answer/13464325
8. https://support.google.com/cloud/answer/7454865
9. https://developers.google.com/identity/protocols/risc
10. https://developers.google.com/webmaster-tools/v1/api_reference_index
11. https://developers.google.com/webmaster-tools/limits
12. https://support.google.com/webmasters/answer/7687615
13. https://developers.google.com/analytics/devguides/config/admin/v1/rest/v1alpha/accounts.accessBindings/create
14. https://developers.google.com/analytics/devguides/reporting/data/v1/quotas
15. https://developers.google.com/my-business/content/prereqs
16. https://developers.google.com/my-business/content/basic-setup
17. https://developers.google.com/my-business/content/limits
18. https://developers.google.com/youtube/v3/getting-started
19. https://developers.google.com/youtube/v3/docs/videos/insert
20. https://developers.facebook.com/docs/facebook-login/facebook-login-for-business/
21. https://developers.facebook.com/docs/permissions/
22. https://developers.facebook.com/docs/graph-api/overview/access-levels/
23. https://learn.microsoft.com/en-us/linkedin/marketing/community-management/community-management-overview
24. https://learn.microsoft.com/en-us/linkedin/marketing/increasing-access
25. https://learn.microsoft.com/en-us/linkedin/shared/authentication/programmatic-refresh-tokens
26. https://developer.wordpress.org/rest-api/using-the-rest-api/authentication/
27. https://make.wordpress.org/core/2020/11/05/application-passwords-integration-guide/
28. https://shopify.dev/docs/api/usage/access-scopes
29. https://shopify.dev/docs/apps/build/authentication-authorization/access-tokens/token-exchange
30. https://shopify.dev/docs/apps/build/authentication-authorization/app-installation
31. https://developers.webflow.com/data/reference/scopes
32. https://developers.webflow.com/data/reference/oauth-app
33. https://developers.cloudflare.com/fundamentals/api/get-started/create-token/
34. https://developers.cloudflare.com/fundamentals/api/reference/permissions/
35. https://www.domainconnect.org/
36. https://www.leadsie.com/
37. https://www.leadsie.com/pricing
38. https://leadsie.com/automate-access/google-analytics
39. https://help.agencyanalytics.com/en/articles/2018133-connect-google-search-console
40. https://agencyanalytics.com/pricing
41. https://dashthis.com/pricing/
42. https://whatagraph.com/integrations/ga4
43. https://whatagraph.com/pricing
44. https://github.com/NangoHQ/nango
45. https://github.com/NangoHQ/nango/blob/master/packages/shared/lib/services/connections/credentials/refresh.ts
46. https://github.com/googleapis/google-auth-library-nodejs/blob/main/src/auth/oauth2client.ts
47. https://github.com/WordPress/wordpress-develop/blob/trunk/src/wp-admin/includes/user.php
48. https://github.com/Shopify/shopify-app-js/blob/main/packages/apps/shopify-api/lib/auth/oauth/token-exchange.ts
49. https://github.com/nextauthjs/next-auth
50. https://www.oaic.gov.au/privacy/australian-privacy-principles
51. https://www.oaic.gov.au/privacy/notifiable-data-breaches
52. https://www.acma.gov.au/avoid-sending-spam

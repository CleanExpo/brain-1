---
title: "CJ-X2 dossier — Client portal and notifications"
type: dossier
stage: "X2"
owner_system: "Nexus (Unite-Group)"
captured: "2026-10-22"
tags: [client-journey, dossier]
---

# CJ-X2 dossier — Client portal and notifications

Links: framework [[cj-x2-client-portal-notifications]] · hub [[client-journey-map]] · gaps [[cj-gap-register]]

The framework note describes the thin Nexus portal (status, approve, upload, review links) and the notification channels. This dossier adds what an engineer and a tester need: the portal's screens with a role-by-screen permission matrix, magic-link sign-in with step-up confirmation for binding decisions (because NIST's current guidance says email must not be the out-of-band factor), notification routing rules with an orchestration choice between Novu and Knock, the ACMA SMS Sender ID Register rules that took effect on 01/07/2026, WhatsApp template and per-message pricing rules (with the 01/10/2026 change to utility messages), iOS web push limits, and the Spam Act line between service (transactional) and commercial messages. It plugs into SFC v1 ([[sfc-v1-website-redesign/spec|SFC v1 spec]] §9.1): the portal renders `fulfilment.state`, and client decisions become `cc_task_events` that the founder-session routes and `checkFulfilment` consume — the portal never writes `scope`, `allowedActions` or `verified` directly. Consent and suppression come from the CJ-X4 register ([[cj-x4-privacy-consent-cost]]: `consent_records`, `consent_current`, `send.blocked_no_consent`); approvals originate in [[cj-11-client-review-revisions]] and [[cj-06-proposal-scope-agreement]]; voice only queues decisions into this portal ([[cj-x1-voice-conversational-layer]]); reports arrive here from [[cj-13-reporting-retention]]. Use: build to the Requirements and Data contract; test with the Acceptance tests and Test pack; re-read dated vendor facts before relying on them.

## Requirements

**[HUMAN]** marks a human checkpoint. (assumed) marks a starting value, not a decision.

1. **R-X2-01 (MUST) Screens.** The portal MUST have: Home (each job's stage from `fulfilment.state` in plain words, what is waiting on whom, next date DD/MM/YYYY); Job detail (timeline from `cc_task_events`, deliverables, review links); Approvals inbox (pending decisions with exact text, account, date/time, cost); Uploads (photos/files with rights confirmation); Reports (CJ-13); Messages (thread per job); Team (users and roles); Notification settings (per channel, per category); Account (contact details, ABN, billing link to Nexus billing). Observable: each route renders for a seeded org.
2. **R-X2-02 (MUST) Roles and permissions.** Roles: `client_admin`, `client_approver`, `client_viewer` (client side); `operator`, `founder` (Unite Group). Matrix: view all screens — all client roles; approve publish/spend/terms — `client_admin`, `client_approver`; upload — admin, approver; manage team and contact details — `client_admin` only, plus operator confirmation; notification settings — each user for themselves. Observable: server-side check returns 403 `{code:'role_forbidden'}` on violation (UI hiding alone is not a control).
3. **R-X2-03 (MUST) Org scoping.** Every query MUST be scoped by `org_id` with RLS; IDs in URLs are never trusted. Observable: user of org A requesting org B's job gets 404 and an audit row.
4. **R-X2-04 (MUST) Magic-link sign-in.** Email magic link (Supabase `signInWithOtp` with `shouldCreateUser: false` so only invited users can sign in; PKCE `token_hash` to `/auth/confirm`); link and code expire in at most 1 hour (Supabase default) — target 15 minutes (assumed); single use; one request per 60 s per user. Observable: second use of the same link returns "This link has already been used — send a new one".
5. **R-X2-05 (MUST) No account enumeration.** The sign-in form MUST show the same message whether or not the email exists. Observable: identical response body and timing band for known and unknown emails.
6. **R-X2-06 (MUST) Step-up for binding decisions.** Approving publish in the client's name, spend, scope change, accepting terms, and changing team or contact details MUST require a fresh confirmation in addition to the magic-link session: a 6-digit SMS code to the verified mobile, or re-authentication within the last 5 minutes (assumed). Rationale: NIST SP 800-63B-4 says email shall not be used for out-of-band authentication. Observable: `approval.granted` carries `step_up_method` and `step_up_at`.
7. **R-X2-07 (MUST) [HUMAN] Approvals never by silence.** No approval is inferred from timeout or non-response; a pending approval stays pending and escalates (reminder at 48 h, operator call at 5 days, assumed). Observable: no `approval.granted` without an `actor_user_id`.
8. **R-X2-08 (MUST) Approval record content.** Each approval stores the exact displayed text, content hash, account/page/post, scheduled time with zone, cost (AUD, GST shown), the approver, step-up method, IP and user agent. Observable: `approval.display_sha256` equals the hash of what the review screen rendered.
9. **R-X2-09 (MUST) [HUMAN] Asset rights.** Each upload MUST capture "I own or have rights to use this" from the uploader, and photos are used only for that client (real-images rule); operator spot-check before first published use. Observable: upload without the tick is rejected.
10. **R-X2-10 (MUST) Notification routing.** Each event maps to a category with a default channel order: `action_required` (approval, access needed) → in-app + email + SMS after 24 h unread; `status` (stage changed, draft ready) → in-app + email digest daily; `report` → email + in-app; `security` (sign-in link, new user added) → email (and SMS for contact-detail changes); `marketing` (offers) → only with consent. Users may turn off categories except `security` and `action_required` email. Observable: routing table versioned; AT-X2-09.
11. **R-X2-11 (MUST) Single orchestration point.** All client notifications MUST go through one service (Novu self-hosted MIT core, Novu Cloud, or Knock) with per-subscriber preferences, digesting and idempotent triggers; no feature sends email/SMS directly. Observable: static check finds no direct provider SDK calls outside the notification module.
12. **R-X2-12 (MUST) Data residency choice.** Recipient data in the notification service MUST be in a region approved in CJ-X4 `processors`; Novu Cloud offers AU only on Enterprise, so the default is self-hosted Novu core in an AU region or an approved overseas processor. Observable: `processors` row for the chosen service with country.
13. **R-X2-13 (MUST) [HUMAN] SMS sender ID.** Client notifications by SMS MUST be sent under Unite Group's own registered sender ID (registered via an approved telco, ABR contact details current, identity via myID) or from a dedicated AU mobile/virtual number; never under a client's sender ID unless Unite Group is approved as an "entity associate" and the client has consented in the register. Founder performs registration. Observable: SMS provider config shows the registered ID; AT-X2-12.
14. **R-X2-14 (MUST) SMS opt-out path.** Because alphanumeric sender IDs generally cannot receive replies, any commercial SMS MUST include a working unsubscribe that needs no login (short link or 1800 number); service SMS includes a "manage notifications" link. Observable: lint rejects commercial SMS template without unsubscribe link.
15. **R-X2-15 (MUST) WhatsApp templates.** Business-initiated WhatsApp messages outside a 24-hour customer service window MUST use an `APPROVED` template in the correct category (utility for job updates and approvals; authentication for codes; marketing only with consent); the sender handles `PAUSED`/`DISABLED` template status by falling back to email/SMS. Observable: template status cached and checked before send; AT-X2-14.
16. **R-X2-16 (MUST) WhatsApp cost awareness.** Per-message charges (delivered templates; utility messages inside the window are charged from 01/10/2026) MUST be metered into CJ-X4 `spend_reservations`; default channel for routine status is in-app/email, WhatsApp only for `action_required` when the client has chosen it. Observable: `cost.settled` per WhatsApp send.
17. **R-X2-17 (MUST) Web push on iOS.** Push MUST be offered only inside the installed Home Screen web app (iOS/iPadOS 16.4+), with the permission prompt triggered by a user tap, and every push MUST display a notification (no silent push) to avoid Safari revoking permission. Observable: service worker `push` handler always calls `showNotification`; AT-X2-16.
18. **R-X2-18 (MUST) Push is never the only channel.** `action_required` and `security` notifications always also go by email (push delivery is not guaranteed). Observable: routing table.
19. **R-X2-19 (MUST) Spam Act classification.** Each template MUST be classified `service` (factual: status, approval request, report, security) or `commercial` (any offer or promotion of goods/services); `commercial` sends require `consent_current` for that channel and purpose, sender identification (legal name or name plus ABN) and unsubscribe honoured within 5 working days; mixed templates are treated as commercial. Observable: send without consent records `send.blocked_no_consent`.
20. **R-X2-20 (MUST) [HUMAN] Template approval.** The founder approves the template library and its classification once (with legal advice), and any edit that adds promotional content re-enters review. Observable: template `approved_by`, `approved_at`, `classification`; edits reset approval.
21. **R-X2-21 (MUST) Delivery truth.** A notification is `delivered` only on provider delivery receipt (email delivered/bounced webhook, SMS DLR, WhatsApp `delivered`/`read` status); `accepted` by the API is not delivery; failures surface to the operator and switch channel. Observable: `notify.failed` triggers fallback within 15 min (assumed).
22. **R-X2-22 (MUST) Idempotent and rate-limited.** One event produces at most one notification per (recipient, channel, category) via an idempotency key; per-user caps (for example 3 SMS a day, assumed) and quiet hours 21:00–08:00 client local time except `security`. Observable: replayed event sends nothing new.
23. **R-X2-23 (SHOULD) Realtime status.** Portal job status SHOULD update live via Supabase Realtime on `cc_task_events`, with polling fallback. Observable: stage change appears within 5 s without refresh.
24. **R-X2-24 (MUST) Accessibility and performance.** WCAG 2.2 AA for portal screens; Home LCP under 2.5 s on 4G mobile (assumed); usable at 360 px width. Observable: axe and Lighthouse runs attached to release.
25. **R-X2-25 (MUST) Session security.** Sessions expire after 30 days idle (assumed) and on contact-detail change; sign-out everywhere available; new-device sign-in sends a `security` email. Observable: AT-X2-06.

## Acceptance tests

- **AT-X2-01** (R-X2-01) Given org A with a job at `draft_ready`, When `client_viewer` opens Home, Then it reads "Your website draft is ready for review — waiting on you" with the next date in DD/MM/YYYY.
- **AT-X2-02** (R-X2-02) Given `client_viewer`, When it POSTs an approval, Then HTTP 403 `{code:'role_forbidden'}` and no `approval.granted` event.
- **AT-X2-03** (R-X2-03) Given a user of org A, When it requests `/jobs/<org B job id>`, Then 404, no data in the body, and an audit row `cross_org_attempt`.
- **AT-X2-04** (R-X2-04) Given a magic link already used once, When opened again, Then "This link has already been used — send a new one" and no session; Given a link older than the expiry, Then "This link has expired".
- **AT-X2-05** (R-X2-04, R-X2-05) Given an uninvited email address, When sign-in is requested, Then the response is the same as for a known user and no user row is created.
- **AT-X2-06** (R-X2-25) Given a client admin changes their mobile number, Then all sessions end, a `security` email goes to the old and new contact, and the change waits for operator confirmation.
- **AT-X2-07** (R-X2-06, R-X2-08) Given `client_approver` signed in by magic link 2 hours ago, When they tap "Approve and publish Friday 9 am", Then an SMS code is required; after entry, `approval.granted` stores `step_up_method='sms_code'`, the display hash and the scheduled time with zone.
- **AT-X2-08** (R-X2-07) Given an approval pending for 6 days with no response, Then no approval exists, a reminder was sent at 48 h, and an operator call task exists.
- **AT-X2-09** (R-X2-10, R-X2-22) Given a `status` event at 22:30 client time, Then no SMS is sent, the item appears in-app immediately and in the next morning's email digest.
- **AT-X2-10** (R-X2-11) Given the codebase, When the guard test runs, Then any direct email/SMS SDK import outside the notification module fails CI.
- **AT-X2-11** (R-X2-12) Given the chosen notification service, Then a `processors` row with country exists and the staging deployment's region matches it.
- **AT-X2-12** (R-X2-13) Given an SMS template configured with a client's brand as sender ID and no entity-associate approval, When sent, Then the send is refused with `sender_id_not_authorised`.
- **AT-X2-13** (R-X2-14, R-X2-19) Given a commercial SMS template without an unsubscribe link, When saved, Then lint fails; Given a commercial send to a contact with no marketing consent, Then `send.blocked_no_consent` and nothing is sent.
- **AT-X2-14** (R-X2-15) Given the WhatsApp utility template status is `PAUSED`, When an approval request is due, Then it goes by email and SMS instead and the operator sees "WhatsApp template paused".
- **AT-X2-15** (R-X2-16) Given a WhatsApp utility message sent inside an open service window on 22/10/2026, Then a cost row is recorded (not zero), reflecting the 01/10/2026 change.
- **AT-X2-16** (R-X2-17) Given iPhone Safari (not installed), When the user opens settings, Then the push toggle explains "Add to Home Screen to get notifications" and no permission prompt appears; Given the installed web app, When the user taps "Turn on notifications", Then the prompt appears.
- **AT-X2-17** (R-X2-17) Given a push payload, When the service worker receives it, Then a visible notification is always shown (test asserts `showNotification` called for every push).
- **AT-X2-18** (R-X2-21) Given an email bounce webhook for an `action_required` message, Then the record is `failed`, an SMS goes within 15 min, and the operator queue shows the bounced address.
- **AT-X2-19** (R-X2-22) Given the same `approval.requested` event delivered twice by the queue, Then exactly one email and one in-app item exist.
- **AT-X2-20** (R-X2-09) Given an upload without the rights tick, Then HTTP 422 `{code:'rights_not_confirmed'}`.
- **AT-X2-21** (R-X2-23) Given an operator moves the job to `verified`, Then the client's open Home tab shows the new stage within 5 s.

## Data contract

| Field | Type | Req | Source | PII |
|---|---|---|---|---|
| `portal_user` {id, org_id, contact_id, role, email, mobile_e164, mobile_verified_at, status} | row | yes | invite by operator / client_admin | yes |
| `portal_session` {user_id, created_at, last_seen_at, device_hash, auth_method} | row | yes | Supabase Auth | yes (device) |
| `approval` {id, org_id, task_id, kind ∈ publish, spend, scope_change, terms, team_change, display_text, display_sha256, target{account, page_or_post, scheduled_at_tz}, cost_aud_inc_gst, requested_via ∈ portal, voice, email, status ∈ pending, granted, declined, expired, actor_user_id, step_up_method, step_up_at, ip, user_agent} | row | yes | Nexus | yes (ip, ua) |
| `upload` {id, org_id, task_id, storage_key, sha256, rights_confirmed_by, rights_confirmed_at} | row | yes | portal | yes (photos may show people) |
| `notification_template` {key, version, category, classification ∈ service, commercial, channels[], approved_by, approved_at, whatsapp_template_name, whatsapp_category, whatsapp_status} | row | yes | founder-approved library | no |
| `notification` {id, idempotency_key, org_id, user_id, template_key, channel, status ∈ queued, accepted, delivered, failed, suppressed, provider_message_id, reason, cost_aud} | row | yes | orchestrator | yes |
| `notification_preference` {user_id, category, channel, enabled} | row | yes | user | no |
| `push_subscription` {user_id, endpoint, keys_ref, platform, created_at, revoked_at} | row | no | browser | yes |
| `sender_identity` {channel, sender_id_or_number, registered_via_telco, register_status, owner ∈ unite_group, client, entity_associate_approved} | row | yes for SMS | founder | no |

**Events in.** From SFC/Nexus: `client.action_requested` {task_id, kind} (CJ-06/11/12 and `voice.action.queued` from CJ-X1); `fulfilment.state.changed` {task_id, from, to}; `report.sent` (CJ-13); `consent.granted`/`consent.withdrawn`/`unsubscribe.received` (CJ-X4). **Events out** (producer Nexus portal/notifications): `approval.requested`, `approval.granted` {approval_id, task_id, display_sha256, step_up_method}, `approval.declined`; `upload.received` {upload_id, sha256}; `notify.requested`, `notify.delivered`, `notify.failed` {reason}, `notify.suppressed` {reason ∈ preference, quiet_hours, cap, no_consent}; `send.blocked_no_consent`; `security.signin_new_device`. Consumers: SFC admission/verification routes read `approval.granted` and re-check it inside `checkFulfilment`; the portal itself never moves `fulfilment.state`.

**State this layer owns.** `approval.status`: `pending` → `granted` | `declined` | `expired` (expiry only cancels the request; it never grants). `notification.status`: `queued` → `accepted` → `delivered` | `failed`; or `suppressed`.

**Idempotency keys.** Notification: `sha256(event_id|user_id|channel|template_key)`. Approval: `task_id#kind#display_sha256`. Upload: `org_id#sha256`.

## Vendor and API specifics

Dated 22/10/2026; USD unless stated.

- **Supabase Auth — passwordless email** — `signInWithOtp` sends a magic link by default; `shouldCreateUser: false` blocks sign-up; links/codes expire after 1 hour by default (over one day strongly discouraged); default one request per 60 s per user; PKCE via `token_hash` to `/auth/confirm` then `verifyOtp`; `{{ .Token }}` in the template gives a 6-digit code alternative — https://supabase.com/docs/guides/auth/auth-email-passwordless [VERIFIED]
- **NIST SP 800-63B-4** — "Email SHALL NOT be used for out-of-band authentication"; out-of-band secrets valid 10 minutes and single use. Basis for R-X2-06 step-up — https://pages.nist.gov/800-63-4/sp800-63b.html [VERIFIED]
- **Novu (Cloud pricing)** — Free 10,000 workflow runs/month (24 h activity feed); Pro from USD 30/month (30,000+ runs, USD 1.20 per 1,000 over); Team from 250/month (250,000+, 90-day feed); Enterprise custom, adds AU, SG, UK, JP, KR regions and self-host support; Free/Pro/Team in US and EU only — https://novu.co/pricing [VERIFIED]
- **Knock** — Developer free up to 10,000 messages; Starter USD 250/month with 50,000 messages then 0.005 per message; in-app feeds unlimited on all plans; log retention 30 days (90 on Enterprise); data residency not stated on the page — https://knock.app/pricing [VERIFIED]
- **ACMA SMS Sender ID Register — rule** — from 01/07/2026 branded sender IDs must be registered via a telco or message provider; unregistered IDs show as "Unverified" and are grouped with other unverified (including scam) messages; sending from a phone number needs no registration — https://www.acma.gov.au/sending-text-messages-your-business-or-organisation-name [VERIFIED]
- **ACMA — registering with an ABN** — contact each telco you send through (must be a participating or certified telco), show the sender ID matches your identity, pass organisation/identity/authority checks run by ACMA with identity verified via myID; ABR authorised contact or service-of-notice email must be current; page updated 04/09/2026. No ACMA fee is stated on the page — https://www.acma.gov.au/register-sender-id-if-you-have-abn [VERIFIED]
- **ACMA — sending for another organisation** — an "entity associate" (explicitly including a marketing agency) may send under a client's sender ID from 01/07/2026 only if approved to participate, the ID is registered, and the owner consents through the register; the telco submits both applications — https://www.acma.gov.au/sending-texts-another-organisation [VERIFIED]
- **WhatsApp Business Platform pricing** — per-message pricing since 01/07/2025, charged per delivered template by category (marketing, utility, authentication) and recipient country code; service (non-template) replies get 1,000 free per number per month; utility messages inside an open 24-hour customer service window were free from 01/07/2025 but are charged at the regular rate from 01/10/2026; free-entry-point window up to 7 days after a Click-to-WhatsApp ad; volume tiers for utility/authentication only; 16 billing currencies (AUD not named in the fetched summary) (read once this run; Meta blocks scripted re-fetch, so not independently re-checkable) — https://developers.facebook.com/docs/whatsapp/pricing [UNCONFIRMED]
- **WhatsApp message templates** — must be `APPROVED` to send; review up to 24 hours; templates are the only way to message outside an open service window; 250 templates per account (unverified portfolio) or up to 6,000 (verified with approved display name); 100 creations per hour; templates can be paused or disabled for negative feedback or low read rates (read once this run; Meta blocks scripted re-fetch, so not independently re-checkable) — https://developers.facebook.com/docs/whatsapp/business-management-api/message-templates [UNCONFIRMED]
- **WhatsApp Australia rates** — a third-party guide lists Australia (in "Rest of Asia Pacific") at USD 0.0732 per marketing and 0.0113 per utility or authentication template from 01/04/2026; Meta's own rate card row was not read — https://chatmaxima.com/blog/whatsapp-business-api-pricing-2026-complete-guide/ [UNCONFIRMED]
- **WebKit — Web Push for Home Screen web apps (16/02/2023)** — iOS/iPadOS 16.4+; only for web apps added to the Home Screen with manifest `display` standalone or fullscreen; permission only in response to direct user interaction; Badging API supported; integrates with Focus — https://webkit.org/blog/13878/web-push-for-web-apps-on-ios-and-ipados/ [VERIFIED]
- **OneSignal — iOS web push** — a Safari tab cannot request permission; on iOS 26+ the add-to-Home-Screen sheet opens web apps by default but the user must keep that option on; Safari revokes permission if a push arrives and nothing is displayed; "Don't Allow" is not re-prompted until the icon is removed and re-added; HTTPS and same-origin icon required — https://documentation.onesignal.com/docs/en/web-push-for-ios [VERIFIED]

## Competitor teardowns

- **Assembly (formerly Copilot)** — Firm invites a client, the client lands in a branded portal ("client experience") with messaging and team inbox, billing and payments, and apps; custom domain from Professional; plans by active contacts: Free (5 contacts), Starter USD 29/month annual or 49 monthly (50 contacts), higher tiers up to unlimited; payment fees apply when collecting through Assembly. Sign-in method not stated on the pricing page. Copy: pricing by active client contacts and a portal that is the client's single home. Avoid: taking payments inside the portal product — under FD-8 payment stays in Nexus billing and Synthex never touches it — https://assembly.com/pricing [VERIFIED]
- **ManyRequests** — Client submits a request through a form, follows it in a branded portal on the agency's domain, and comments directly on design or video proofs (website proofing "coming soon"); Core USD 59 monthly / 39 annual, Pro 99 / 79 (custom email notifications, Slack alerts, removal of "Powered by ManyRequests"), Enterprise from 1,000 with a branded mobile app. Copy: comment-on-the-asset proofing so revision requests are precise (feeds CJ-11). Avoid: notification customisation locked to a higher tier — our routing table is ours from day one — https://www.manyrequests.com/pricing [VERIFIED]
- **Wayfront (formerly SPP)** — Client orders a productised service, sees order status through production pipelines in a white-label portal, and raises helpdesk tickets in the same place; Base USD 129 monthly / 99 annual (5 seats), Pro 299 / 249 (10 seats, template editor, Slack notifications), Integration API add-on 300/month; email, push and PWA notifications listed. Copy: every message attached to its order, never floating in email. Avoid: seat-based pricing that punishes a two-person team adding contractors — https://wayfront.com/pricing [VERIFIED]

## Reference implementation

- **supabase/auth** — MIT, 2,584 stars, last push 21/10/2026, default branch `master`. `internal/api/magic_link.go` `MagicLink()` validates the email (`validateEmail`), checks whether the user exists or is unconfirmed (`isNewUser`) and sends the link; sibling files `internal/api/otp.go` and `internal/api/verify.go` exist for OTP sign-in and token verification (not opened in this run). File: https://github.com/supabase/auth/blob/master/internal/api/magic_link.go. Verdict: adopt (already the estate's auth provider); configure, do not fork — https://github.com/supabase/auth [VERIFIED]
- **novuhq/novu** — dual licence (`LICENSE-MIT` for the core, `LICENSE-ENTERPRISE` for `enterprise/` packages such as `enterprise/packages/auth` and `billing`; GitHub reports NOASSERTION), 40,181 stars, last push 21/10/2026, default branch `next`. `apps/worker/src/app/workflow/usecases/send-message/send-message.usecase.ts` `execute()` runs `evaluateFilters()` → `evaluateStepCondition()` and `evaluateChannelPreference()` and skips the step when the subscriber's channel preference is off; channel senders are `send-message-email.usecase.ts`, `send-message-sms.usecase.ts`, `send-message-push.usecase.ts`, `send-message-in-app.usecase.ts`, `send-message-chat.usecase.ts`; digesting is in `send-message/digest/digest.usecase.ts`. File: https://github.com/novuhq/novu/blob/next/apps/worker/src/app/workflow/usecases/send-message/send-message.usecase.ts. Verdict: adopt the MIT core self-hosted in an AU region (or study its preference/digest model if Knock is chosen); do not use `enterprise/` code — https://github.com/novuhq/novu [VERIFIED]
- **web-push-libs/web-push** — GitHub shows NOASSERTION (the framework note reports an MPL-2.0 LICENSE file; not re-read here), 3,565 stars, last push 19/10/2026, default branch `master`. `src/web-push-lib.js` `generateRequestDetails()` sets `TTL` (default four weeks, `DEFAULT_TTL = 2419200`), `Urgency` and `Topic` headers and signs with VAPID (`src/vapid-helper.js`). Set a short TTL for `action_required` pushes (for example 24 h) so stale prompts are not delivered days later. File: https://github.com/web-push-libs/web-push/blob/master/src/web-push-lib.js. Verdict: adopt if web push is sent directly; Novu's push provider can wrap it — https://github.com/web-push-libs/web-push [VERIFIED]

## Failure modes

| Failure | Detection | What the client sees | Recovery | Owner |
|---|---|---|---|---|
| Magic link caught by email security scanner (pre-click consumes it) | link used within seconds of send from a non-browser UA | "Link already used" | Use PKCE `token_hash` with a confirm page button, or the 6-digit code | Engineer |
| Email not received | no `delivered` webhook in 10 min | "Didn't get it? Send a code by SMS" | SMS code fallback (verified mobile only) | Automatic |
| SMS shows "Unverified" | carrier/DLR or test-phone check after a sender change | Message grouped with possible scams | Register sender ID via telco; use phone number meanwhile | Founder |
| Sending under client's ID without approval | config check at send | Nothing (refused) | Use Unite Group ID; or apply as entity associate | Founder |
| WhatsApp template paused/disabled | template status webhook / pre-send check | Message arrives by email/SMS instead | Rewrite template; resubmit | Operator |
| WhatsApp cost surprise | cost rows vs budget | Nothing | Shift routine updates to email/in-app | Founder |
| iOS push permission revoked | push endpoint 410 / subscription gone | No pushes | Email continues; prompt to re-enable in app | Automatic |
| Duplicate notifications from queue retry | idempotency key collision count | Nothing (deduplicated) | — | Automatic |
| Commercial content in a service template | classification lint; founder review | Nothing (blocked) | Split into a consented commercial message | Founder |
| Approval granted by wrong person | role check; step-up | 403 | Admin assigns approver role | Client admin |
| Cross-org data exposure | RLS tests; audit `cross_org_attempt` | Nothing (404) | Incident process (NDB assessment within 30 days) | Founder |
| Realtime channel drops | client heartbeat | Stage updates on refresh instead | Polling fallback | Automatic |

## KPIs

| Metric | Definition | Target | Where measured |
|---|---|---|---|
| Approval turnaround | median `approval.requested` → `granted`/`declined` | under 24 h (assumed) | `approval` |
| Approvals with step-up | binding approvals with `step_up_method` ÷ binding approvals | 100% | `approval` |
| Silent approvals | approvals without `actor_user_id` | 0 | `approval` |
| Delivery rate | `delivered` ÷ (`delivered` + `failed`) per channel | email ≥ 98%, SMS ≥ 97% (assumed) | `notification` |
| Action-required reach | `action_required` items opened in portal within 48 h | at least 85% (assumed) | portal events |
| Sign-in success | magic-link requests that end in a session within 15 min | at least 90% (assumed) | auth logs |
| Unsubscribe honoured | commercial unsubscribes applied within 5 working days | 100% (aim: immediate) | `consent_records` |
| WhatsApp cost per client-month | AUD | under AUD 5 (assumed) | `cost_aud` |
| Client metric link | for RestoreAssist (trial sign-ups) or CARSI (paid enrolments) candidate jobs: days from `approval.requested` to `granted` for launch deliverables, since every day of delay postpones the deliverable that is meant to move the metric | median under 2 days (assumed; metric not decided) | `approval` + CJ-12 `delivery.verified` |

## Australian legal specifics

Not legal advice; counsel items flagged.

- **Spam Act 2003 (ACMA).** Commercial electronic messages (email, SMS, MMS, instant messages including WhatsApp) need consent, sender identification (legal name or name plus ABN, accurate for 30 days) and a functional unsubscribe honoured within 5 working days with no login required; alphanumeric SMS headers generally cannot take replies — https://www.acma.gov.au/avoid-sending-spam. A message is commercial if any purpose is promotional (s 6); the "designated commercial electronic message" exemption covers messages of no more than factual information plus authoriser name, logo and contact details (Sch 1 cl 2, read from a 2016 compilation: https://www.legislation.gov.au/C2004A01214/2016-03-10/2016-03-10/text/original/epub/OEBPS/document_1/document_1.html). Job status, approval requests, security messages and reports are designed as factual service messages; ACMA enforcement findings on "mostly factual with a marketing purpose" (CBA, Ticketek) were seen only in search results — counsel to confirm the template library once. [UNCONFIRMED] (ACMA page timed out on 22/10/2026; the Act was read from a 2016 compilation, not the current one)
- **SMS Sender ID Register (Telecommunications (SMS Sender ID Register) industry rules, ACMA).** Mandatory use of registered branded IDs from 01/07/2026; an agency sending under a client's ID is an entity associate needing approval and the owner's consent — https://www.acma.gov.au/sms-sender-id-register [UNCONFIRMED] (ACMA page timed out on 22/10/2026).
- **Privacy Act 1988 / APPs.** Portal users' contact data, IPs, device data, uploads (which may show people), and notification logs are personal information; APP 5 notice at sign-up; APP 8 for overseas notification/email/SMS processors (Novu/Knock US/EU regions, Meta); APP 11 security and retention; notifiable data breach assessment within 30 days. See [[sfc-v1-au-privacy-spam-acl-obligations-2026-10-22]] and [[cj-x4-privacy-consent-cost]]. [UNCONFIRMED] (no source fetched this run; the OAIC breach page read on 22/10/2026 does not state the 30 days)
- **Electronic Transactions Act 1999 (Cth) and state equivalents.** Approvals and term acceptance in the portal rely on electronic communications and identification; the step-up record supports the identification method. Counsel to confirm for terms acceptance (shared with CJ-06). [UNCONFIRMED] (AG guidance page timed out on 22/10/2026; see [[cj-06-proposal-scope-agreement-dossier]])
- **ACL.** Approval screens must show the exact deliverable, date and price inc GST so the client is not misled about what they approved. [UNCONFIRMED] (no source cited or fetched this run)

## Test pack

- **Environments.** Nexus staging with Supabase Auth (separate project) and a Mailpit/test inbox for magic links; notification service in staging (Novu self-hosted container or Novu/Knock free tier with synthetic data only); SMS provider test credentials or a staging account sending only to staff test phones; WhatsApp Business test number from Meta's developer sandbox; HTTPS staging domain for web push.
- **Devices.** iPhone on iOS 18 and iOS 26 (installed and not-installed web app), Android Chrome, desktop Safari and Chrome.
- **Seeded records.** Org A and org B; users with each role; jobs at `admitted`, `draft_ready`, `verified`; one pending approval aged 6 days; notification templates (service and commercial, one deliberately mixed); `consent_records` (granted, withdrawn, none); `sender_identity` rows for Unite Group ID (registered) and a client ID (not approved); a WhatsApp template in `PAUSED` state (mocked status).
- **Test ABN.** Unite Group's own ABN for sender registration (founder action); fictional ABN-format values only in fixtures, clearly marked fake.
- **Test phone numbers.** Staff-owned test mobiles; provider "magic" test numbers for failure simulation where the provider documents them.
- **Synthetic personas (fictional).** "Mia Tran" (`client_admin`, Harbourside Carpet Co, Brisbane); "Tom Okafor" (`client_approver`, same org); "Lena Brooks" (`client_viewer`, same org); "Priya Raman" (`client_admin`, Southern Cross Training Academy, Perth — quiet-hours time zone test); "Dev Shah" (operator).
- **Needs a human.** Sender ID registration and myID verification (founder); WhatsApp business verification and display-name approval (founder); template library approval (founder with counsel); iOS device tests AT-X2-16/17 on physical phones; AT-X2-06 operator confirmation.

## Sources

1. https://supabase.com/docs/guides/auth/auth-email-passwordless
2. https://pages.nist.gov/800-63-4/sp800-63b.html
3. https://novu.co/pricing
4. https://knock.app/pricing
5. https://www.acma.gov.au/sms-sender-id-register
6. https://www.acma.gov.au/sending-text-messages-your-business-or-organisation-name
7. https://www.acma.gov.au/register-sender-id-if-you-have-abn
8. https://www.acma.gov.au/sending-texts-another-organisation
9. https://www.acma.gov.au/avoid-sending-spam
10. https://www.legislation.gov.au/C2004A01214/2016-03-10/2016-03-10/text/original/epub/OEBPS/document_1/document_1.html
11. https://developers.facebook.com/docs/whatsapp/pricing
12. https://developers.facebook.com/docs/whatsapp/business-management-api/message-templates
13. https://chatmaxima.com/blog/whatsapp-business-api-pricing-2026-complete-guide/
14. https://webkit.org/blog/13878/web-push-for-web-apps-on-ios-and-ipados/
15. https://documentation.onesignal.com/docs/en/web-push-for-ios
16. https://assembly.com/pricing
17. https://www.manyrequests.com/pricing
18. https://wayfront.com/pricing
19. https://github.com/supabase/auth
20. https://github.com/novuhq/novu
21. https://github.com/web-push-libs/web-push
22. https://github.com/supabase/auth/blob/master/internal/api/magic_link.go
23. https://github.com/novuhq/novu/blob/next/apps/worker/src/app/workflow/usecases/send-message/send-message.usecase.ts
24. https://github.com/web-push-libs/web-push/blob/master/src/web-push-lib.js

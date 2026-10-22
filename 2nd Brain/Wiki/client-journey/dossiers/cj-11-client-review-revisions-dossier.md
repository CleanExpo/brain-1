---
title: "CJ-11 dossier — Client review and revisions"
type: dossier
stage: "11"
owner_system: "Both"
captured: "2026-10-22"
tags: [client-journey, dossier]
---

# CJ-11 dossier — Client review and revisions

Links: framework [[cj-11-client-review-revisions]] · hub [[client-journey-map]] · gaps [[cj-gap-register]]
This dossier turns the framework note into something an engineer can build and a tester can prove. It pins the stage onto SFC v1 (`2nd Brain/Specs/sfc-v1-website-redesign/spec.md` §9.1): client review happens while `fulfilment.state = draft_ready`; revision tasks are child `cc_tasks` rows; the revision allowance is part of the frozen scope in `cc_tasks.metadata.fulfilment.scope`; and the client approval is a signed, hash-bound record that the `verification` checkpoint re-reads before CJ-12 ([[cj-12-delivery-publishing]]) may start. The only new storage is the review comment and its anchor, modelled on the W3C Web Annotation Data Model. It adds dated vendor and API facts (Frame.io V4 comments, shares and webhooks; Filestage; Marker.io; Ziflow), named open-source source files, and the Australian legal points that shape the allowance clause and the approval record. Use the Requirements and Acceptance tests as the build checklist and the Test pack to stand up fixtures. Upstream: scope and allowance come from [[cj-06-proposal-scope-agreement]]; the internal quality gate before the client sees anything is [[cj-10-quality-assurance]]; voice capture is shared with [[cj-x1-voice-conversational-layer]]; the review link lives in the portal from [[cj-x2-client-portal-notifications]]; retention and consent rules come from [[cj-x4-privacy-consent-cost]].

**What already exists (read-only grep of Synthex `3f399d12c`, 22/10/2026).** [VERIFIED] (by grep in this run)
- `prisma/schema.prisma` model `ContentShare` (about line 1785): `accessLink` (unique token), hashed `password`, `expiresAt`, `maxViews`, `viewCount`, `permission` (`view`/`comment`/`edit`/`admin`), `canDownload`. A usable shape for a review link.
- `prisma/schema.prisma` model `ApprovalRequest` (about line 1903): `status` already includes `revision_requested`; `dueDate`; `slaReminderSentAt`. `ApprovalComment` and `ContentComment` (threaded, `isResolved`) exist.
- `app/api/cron/approval-sla-reminder/route.ts`: daily reminder for overdue approvals, de-duplicated by `slaReminderSentAt`. Reusable reminder pattern.
- `app/api/content/share/route.ts:122` `generateAccessLink()` returns `randomBytes(32).toString('base64url')`; `:340` builds a share URL of `/shared/<accessLink>`. No `app/shared` directory and no `page.tsx` under any `*shared*` path exists in `app/` (searched `find app -path '*shared*' -name page.tsx`). The public share URL therefore resolves to nothing today. Do not reuse it until a route exists and is tested.
- `app/api/shares`, `app/api/approvals`, `app/api/comments` all authenticate with `getUserIdFromRequestOrCookies`, so every current approval surface is staff-only, matching the gap register row for CJ-11.
- House precedent for allowances: [[ccw-sow-v1.2-client]] says "Request changes" opens one revision round per asset at no extra charge, with later rounds billed at the change-request rate. Market precedent of one or two rounds: [[sfc-v1-au-agency-redesign-pricing-onboarding-2026-10-22]].

## Requirements

Human checkpoints are marked **[HUMAN]**.

- **R-11-01 (MUST)** When Synthex returns `sfc.return.v1` with `outcome: draft_ready` and at least one `artifacts[]` entry carrying `sha256`, Nexus creates one `review_session` per artifact version and records a `cc_task_events` row `review.session_opened` with `{externalRef, scopeRevision, round, artifactRef, artifactSha256}`.
- **R-11-02 (MUST)** The client receives one notification (email or SMS, per CJ-X2 preference) containing a review link. The link token is at least 256 bits of randomness, stored only as a hash, bound to the verified `contactId` and the `review_session`, and expires after a configured window (default 7 days). An expired link returns HTTP 410 with the text "This review link has expired" and a re-send button; never the draft.
- **R-11-03 (MUST)** The review page needs no password or account. Before showing the draft it confirms possession of the verified contact by a one-time code to that contact on first open per device; the confirmation event is recorded.
- **R-11-04 (MUST)** Video and image previews shown on the review page carry a visible watermark ("Draft for review: not for publication", client name, version number). Downloads are disabled on review links by default.
- **R-11-05 (MUST)** Every comment stores a W3C Web Annotation-shaped target: video `FragmentSelector` with a Media Fragments `t=` value (seconds to millisecond precision plus frame number at the asset frame rate); web page `CssSelector` plus viewport size plus an `SvgSelector` or x/y in 0..1; document `TextQuoteSelector` plus `TextPositionSelector`; image `FragmentSelector` `xywh=` or `SvgSelector`. A screenshot of the anchored area is stored with each web and image comment.
- **R-11-06 (MUST)** Every comment is bound to the exact `artifactSha256` it was made on. A comment on an older version is shown as "made on version N" and is never silently re-anchored.
- **R-11-07 (MUST)** Voice feedback is captured in the browser, the original audio is retained as the evidence record, and a transcript is attached. If transcription fails or confidence is below the threshold, the comment is stored with `transcript_status = failed` and the client sees "I didn't catch that, can you type it?".
- **R-11-08 (MUST)** Each comment is classified into exactly one of `change`, `question`, `conflict`, `new_request`, `praise`, `duplicate`, and the plain-English restatement is shown to the client inline. Classification is a suggestion until the client confirms the round.
- **R-11-09 (MUST)** On "I'm done with this round", Nexus shows a summary card (counts per class, round N of M) and, only after the client confirms, emits `review.round_submitted` with idempotency key `externalRef#scopeRevision#round` and increments `revision_allowance.used` by exactly one.
- **R-11-10 (MUST)** Each confirmed `change` becomes one child `cc_tasks` row with `external_ref = "sfc:<service>:<submission_id>:rev:<round>:<n>"`, linked to its comment ID, carrying target, instruction, acceptance check and estimated effort. No child task is ever created for `praise`, `duplicate` or `new_request`.
- **R-11-11 (MUST)** The allowance (`rounds_granted`, and optionally `hours_granted`) is read only from the accepted scope revision in `cc_tasks.metadata.fulfilment.scope`. Workers can never write it (SFC v1 separation of duties).
- **R-11-12 (MUST) [HUMAN]** When the allowance is exhausted, or a comment is classed `new_request`, no Synthex work is created. Nexus emits `review.new_request_quoted` with a draft quote; an operator (founder for any price not on the fixed list) signs it off before the client sees it; work starts only after the client accepts a new scope revision (CJ-06 path). Silent extra work and silent extra charges are both forbidden.
- **R-11-13 (MUST) [HUMAN]** Conflicting comments from two approvers are routed to the client's named primary approver with both comments shown side by side. The system never picks a winner.
- **R-11-14 (MUST) [HUMAN]** Before any version reaches the client, the CJ-10 QA gate and the operator taste check have passed and are recorded on the version. A version without that record cannot open a review session.
- **R-11-15 (MUST)** Any comment asking for a different photo becomes a task to choose from the client's owned reference library. If no owned photo fits, the task is BLOCKED with "Please send us a photo of X" and no image is generated.
- **R-11-16 (MUST)** The review page for version N+1 offers side-by-side or before/after compare with version N, and a checklist of each prior comment with status `done`, `declined (reason)`, `quoted` or `needs your answer`.
- **R-11-17 (MUST) [HUMAN]** Approval is an explicit tap on a screen that states the version number, the artifact short hash, the date (DD/MM/YYYY) and what happens next. Silence, a deadline passing, a voice "yes" or an email reply never counts as approval.
- **R-11-18 (MUST)** The approval record is signed with the existing delivery HMAC pattern and a new payload type `client_approval:v1` over `{externalRef, scopeRevision, round, artifactRef, artifactSha256, approverContactId, method, approvedAt, ip, userAgent, linkTokenHash}`. It is immutable; a correction is a new record.
- **R-11-19 (MUST)** Approval of a hash that is not the latest `draft_ready` artifact is refused with HTTP 409 and the text "A newer version is ready. Please review version N first."
- **R-11-20 (MUST)** The `verification` checkpoint (`checkFulfilment(taskId, 'verification')`) fails with `code: 'stale_approval'` unless a valid `client_approval:v1` exists whose `artifactSha256` equals the current artifact's recomputed hash.
- **R-11-21 (SHOULD)** Reminders: if a round is open with no client activity for 3 business days, send one reminder; again at 7 days; then flag to the operator. Reminders never change state. Reuse the `approval-sla-reminder` cron pattern.
- **R-11-22 (SHOULD)** Inline AI acknowledgement of a typed comment appears within 5 seconds at p95; a voice comment within 15 seconds at p95 for notes under 60 seconds.
- **R-11-23 (MUST)** Per-round model and transcription spend is capped (default A$5 per round, configurable). Reaching the cap pauses automatic classification for that round with reason `cost_cap` visible to the operator; comments are still stored.
- **R-11-24 (MUST)** The public review route is rate-limited per token and per IP (default 60 requests per minute) and returns 404 for any unknown or tampered token without revealing whether a session exists.
- **R-11-25 (MUST)** Audio, transcripts and screenshots are stored in a private bucket with signed URLs, retained for the job's retention period set in CJ-X4, and included in any access or deletion request.
- **R-11-26 (SHOULD)** Review page availability target 99.5% monthly; if the preview build for a new version fails, the client sees "Version N is delayed, we will message you when it is ready", never a broken link.
- **R-11-27 (MUST)** Every comment ends the round as `actioned`, `declined (reason)`, `quoted`, or `answered`. Approval is blocked while any comment from the current round has no end state.

## Acceptance tests

- **AT-11-01** (R-11-01, R-11-02) Given a seeded job in `draft_ready` with one artifact hash H1, when Synthex posts a signed `sfc.return.v1`, then exactly one `review_session` row exists for H1, one `review.session_opened` event exists, and the test inbox receives one message with a link.
- **AT-11-02** (R-11-02) Given a review link created 8 days ago, when the client opens it, then HTTP 410 is returned, the page text includes "This review link has expired", and no draft bytes are served.
- **AT-11-03** (R-11-24) Given a token with one character changed, when it is requested, then HTTP 404 is returned and the response body is identical to that for a random token.
- **AT-11-04** (R-11-03) Given a first open on a new device, when the client enters a wrong one-time code three times, then the session is locked for 15 minutes, a `review.access_denied` event is recorded, and no draft is shown.
- **AT-11-05** (R-11-04) Given a video review, when the page loads, then the rendered frame shows the watermark text and the media response has no download link; a direct GET of the original file path without a signed URL returns 403.
- **AT-11-06** (R-11-05, R-11-06) Given the client pauses the test video at 00:00:12.480 and taps the frame, when the comment is saved, then the stored target has `FragmentSelector` value `t=12.48`, a frame number equal to floor(12.48 times fps), x/y within 0..1, and `artifactSha256 = H1`.
- **AT-11-07** (R-11-05) Given a website preview, when the client pins a comment on the header phone number, then the stored target has a `CssSelector`, viewport width and height, and a screenshot file whose sha256 is recorded.
- **AT-11-08** (R-11-07) Given the STT fixture is set to fail, when a voice note is submitted, then the audio file exists in the private bucket, `transcript_status = failed`, and the client sees "I didn't catch that, can you type it?". No task is created from that comment.
- **AT-11-09** (R-11-08, R-11-09, R-11-10) Given 3 change comments, 1 praise and 1 duplicate, when the client confirms the round, then `review.round_submitted` is emitted once, `revision_allowance.used` goes from 0 to 1, and exactly 3 child `cc_tasks` rows exist, each linked to its comment.
- **AT-11-10** (R-11-09) Given the same round confirmation is sent twice (double tap or retry), then still one event, one allowance increment and 3 child tasks.
- **AT-11-11** (R-11-12) Given `rounds_granted = 2` and `used = 2`, when the client submits a change, then no child `cc_tasks` row is created, `review.new_request_quoted` is emitted, the client sees "This is beyond your included revisions. We will send you a quote." and the quote stays in `draft` until an operator signs it.
- **AT-11-12** (R-11-12) Given a comment "can we add a booking system?" in round 1, then it is classed `new_request`, no child task exists, and the allowance counter does not move because of it.
- **AT-11-13** (R-11-13) Given approvers A (primary) and B comment "make it green" and "keep it blue" on the same element, then both are classed `conflict`, a `review.clarification_needed` is sent to A only, and neither instruction becomes a task until A chooses.
- **AT-11-14** (R-11-14) Given a version with no CJ-10 QA pass record, when Synthex reports it `draft_ready`, then no review session opens and an operator alert `review.blocked_no_qa` is recorded.
- **AT-11-15** (R-11-15) Given a comment "use a nicer photo of the van" and no owned van photo in the reference library, then the child task status is `blocked`, the client sees a request to upload a photo, and the image service log shows no generation call.
- **AT-11-16** (R-11-17, R-11-18) Given version 2 with hash H2 is current, when the client taps Approve, then one `client_approval:v1` record exists with `artifactSha256 = H2`, a valid HMAC, `method = tap`, and the confirmation screen shows the version number, short hash and DD/MM/YYYY date.
- **AT-11-17** (R-11-19) Given the client has the version 1 page open and version 2 has since been returned, when they tap Approve on version 1, then HTTP 409 is returned and the screen reads "A newer version is ready. Please review version N first."; no approval record exists for H1.
- **AT-11-18** (R-11-20) Given an approval for H2 and the stored artifact payload is then altered so its recomputed hash differs from H2, when `checkFulfilment(task, 'verification')` runs, then it returns `{ok:false, code:'stale_approval'}` and records a failure event.
- **AT-11-19** (R-11-17) Given a review open past its due date with no client action, when the reminder cron runs three times, then exactly the scheduled reminders are sent, `fulfilment.state` is still `draft_ready`, and no approval record exists.
- **AT-11-20** (R-11-23) Given the round spend cap is set to A$0.01, when a second comment is classified, then classification pauses with reason `cost_cap`, the comment is stored, and the operator view shows "Classification paused: round cost cap reached".
- **AT-11-21** (R-11-26) Given the preview build for version 3 fails, then the client receives "Version 3 is delayed" and the old review link still shows version 2 with Approve enabled only for H2.
- **AT-11-22** (R-11-27) Given one comment in the current round has no end state, when the client taps Approve, then approval is refused with the text "1 request still needs an answer" and no record is written.
- **AT-11-23** (R-11-25) Given a deletion request for the test persona, when it is processed, then audio, transcripts and screenshots for that contact return 404 from storage and the approval record keeps only hashes and IDs.

## Data contract

**Reused SFC v1 storage.** Job: `cc_tasks` row (`external_ref = "sfc:<service>:<submission_id>"`). Allowance: `cc_tasks.metadata.fulfilment.scope.revisions = {rounds_granted, hours_granted?, change_request_rate_ref}` (scope revision + sha256; worker cannot write). Revision tasks: child `cc_tasks` rows. Round, allowance and approval events: `cc_task_events`. Artifacts: `fulfilment.artifacts[] {ref, sha256, requirementId, revision}`.

**New storage (the one schema addition): `review_comment`** (plus a thin `review_session`)

| Field | Type | Req | Source | PII |
|---|---|---|---|---|
| id | uuid | Y | Nexus | N |
| review_session_id | uuid | Y | Nexus | N |
| external_ref | text | Y | job | N |
| round | int | Y | session | N |
| artifact_ref | text | Y | `sfc.return.v1` | N |
| artifact_sha256 | text(64) | Y | `sfc.return.v1` | N |
| author_contact_id | uuid | Y | verified link | Y |
| target | jsonb (W3C `target` with `source`, `selector[]`, `state` TimeState) | Y | review page | N |
| body_text | text | N | client | Y (may contain PI) |
| audio_ref | text (private bucket key) | N | client | Y |
| audio_sha256 | text | N | Nexus | N |
| transcript | text | N | STT | Y |
| transcript_status | enum ok/failed/low_confidence | N | STT | N |
| screenshot_ref, screenshot_sha256 | text | N | review page | possibly |
| motivation | W3C motivation: `commenting`, `editing`, `assessing`, `questioning` | Y | classifier | N |
| class | enum change/question/conflict/new_request/praise/duplicate | Y | classifier, client-confirmed | N |
| restatement | text | Y | classifier | N |
| end_state | enum actioned/declined/quoted/answered/open | Y | operator/worker | N |
| decline_reason | text | N | operator | N |
| child_task_external_ref | text | N | Nexus | N |
| created_at | timestamptz | Y | Nexus | N |

`review_session`: `id, external_ref, scope_revision, round, artifact_ref, artifact_sha256, contact_id, link_token_hash, expires_at, opened_at, submitted_at, status (open/submitted/superseded/approved/expired)`.

**Approval record** `client_approval:v1` (signed, stored as `cc_task_events` payload): `{externalRef, scopeRevision, round, artifactRef, artifactSha256, approverContactId, method: 'tap', approvedAt (UTC ISO), ip, userAgent, linkTokenHash, commentsClosed: n, signature}`. PII: contact ID, IP, user agent.

**Events**

| Event | Producer → consumer | Payload |
|---|---|---|
| `deliverable.version_ready` (= `sfc.return.v1` with `outcome: draft_ready`) | Synthex → Nexus | externalRef, scopeRevision, contextRevision, artifacts[] {ref, sha256}, executorRunId, signature |
| `review.session_opened` | Nexus → Nexus log | externalRef, round, artifactSha256 |
| `review.comment_added` | Nexus → classifier | commentId, class (suggested) |
| `review.clarification_needed` | Nexus → client / primary approver | commentId(s), question |
| `review.round_submitted` | Nexus → Synthex (via `sfc.handoff.v1` revision brief) | externalRef, scopeRevision, round, childTaskRefs[], idempotency key `externalRef#scopeRevision#round` |
| `review.new_request_quoted` | Nexus → operator, then client | externalRef, commentIds[], draftQuote {lines, AUD ex GST}, status draft/signed/sent |
| `review.allowance_exhausted` | Nexus → operator | externalRef, rounds_granted, used |
| `deliverable.approved` | Nexus → Synthex and CJ-12 | approval record minus contact ID, idempotency key `externalRef#artifactSha256` |

**State transitions owned here.** `fulfilment.state` stays `draft_ready` throughout review (no new state). Round loop: `draft_ready` → (round submitted) → `handed_off` for the revision → `draft_ready` with the new artifact. Approval is the precondition for `draft_ready` → `verified`, enforced by the `verification` checkpoint. Side states use SFC v1 records: `paused` (cost cap, allowance exhausted awaiting quote), `stale` (approval hash mismatch).

**Idempotency.** Round submit `externalRef#scopeRevision#round`; approval `externalRef#artifactSha256`; comment `review_session_id#client_generated_uuid`.

## Vendor and API specifics

- **Frame.io V4 REST API (Adobe), comments** — `POST https://api.frame.io/v4/accounts/{account_id}/files/{file_id}/comments`, bearer token auth, 100 calls per minute per account user; body `data.text` (required), `timestamp`, `duration` in frames (requires timestamp), `anchor` x/y in 0..1, `annotation` (stringified drawing JSON), `page` (PDF only), `text_review_annotation` (highlight/insert/remove/replace), `completed`; checked 22/10/2026. This is the field set our `review_comment.target` must be able to round-trip — https://next.developer.frame.io/platform/v4/api-reference/comments/create.md [VERIFIED]
- **Frame.io V4 REST API, shares** — `POST /v4/accounts/{account_id}/projects/{project_id}/shares`, 10 calls per minute per account user; fields `access` (`public` or `secure`), `expiration`, `passphrase` (auto-generated if required and omitted), `downloading_enabled`; checked 22/10/2026. Mirrors R-11-02 and R-11-04 — https://next.developer.frame.io/platform/v4/api-reference/shares/create.md [VERIFIED]
- **Frame.io V4 webhooks** — events `comment.created`, `comment.updated`, `comment.deleted`, `comment.completed`; scoped to a workspace; signing secret returned only in the create response; requests carry `X-Frameio-Signature` (v0 HMAC) and the guide gives a `verify_signature` with a timestamp check against replay; legacy webhooks are disabled on V4 migration. Pattern to copy for `sfc.return.v1` signing — https://next.developer.frame.io/platform/v4/docs/guides/webhooks.md [VERIFIED]
- **Frame.io V4 auth** — whether V4 tokens are issued through Adobe IMS / Adobe Developer Console OAuth was not confirmed on the pages fetched; the auth overview exists at the guides path. Confirm before any integration — https://next.developer.frame.io/platform/v4/docs/guides/authentication/overview.md [UNCONFIRMED]
- **Frame.io pricing (as at 22/10/2026, USD)** — Free $0 (2 GB, up to 2 members); Pro $15 per member per month plus tax (up to 5 members) with share-link expiry, passphrase and download controls and one static watermark template; Team $25 per member per month; Enterprise custom with forensic watermarking on the Prime package; annual billing about 13% off. Shows share security is a paid-tier feature — https://frame.io/pricing [VERIFIED]
- **Filestage pricing (as at 22/10/2026, USD)** — Free (1 active project, 5 new files a month, 2 reviewer groups); Starter $199 per month; Business $329 per month (3 reviewer groups, 50 Review Agent credits); Enterprise custom; yearly gives 2 months free; guest reviewers need no account; due dates and automated reminders on Starter and up; statuses "In review", "Needs changes", "Approved" — https://filestage.io/pricing/ [VERIFIED]
- **Marker.io pricing (as at 22/10/2026, USD)** — Starter $39 per month billed annually (3 users, 10 projects, 10 guests, Linear among basic integrations); Team $149 per month billed annually (15 users, Jira, session replay); Business custom; reporters unlimited and account-free on every plan. Strike-through monthly figures ($59, $199) not labelled clearly; re-check before quoting — https://marker.io/pricing [VERIFIED]
- **Marker.io console logs** — opt-in setting "Record JavaScript console logs"; captures console trace/debug/info/warn/error/log plus uncaught errors and rejected promises; developers see a link to the logs as they were at the moment of the report (linked, not attached, in the tracker). Useful for the website variant so the agent sees what broke — https://help.marker.io/en/articles/1669763-console-logs [VERIFIED]
- **Ziflow pricing (as at 22/10/2026, USD)** — Free (2 users, 1 workflow stage, 60 days of proof access); Standard $199 per month billed annually (2 stages, 3-month audit trail); Pro $329 per month (3 stages, 1-year audit trail, custom decision names and reasons); Enterprise unlimited stages, lifetime audit trail, MFA for guest reviewers; unlimited guest reviewers on all plans. Audit-trail length is a priced feature: ours must be permanent — https://www.ziflow.com/pricing [VERIFIED]
- **W3C Web Annotation Data Model (Recommendation, 23/02/2017)** — Annotation links bodies to targets; selectors `FragmentSelector` (incl. Media Fragments `t=` for time and `xywh=` for regions), `CssSelector`, `XPathSelector`, `TextQuoteSelector`, `TextPositionSelector`, `SvgSelector`; `TimeState` pins the version the target was seen at; motivations include `commenting`, `editing`, `assessing`. Adopt as the `review_comment.target` contract — https://www.w3.org/TR/annotation-model/ [VERIFIED]
- **Speech-to-text for voice notes** — self-hosted Whisper keeps audio in our custody (no per-minute fee, compute cost only); hosted STT pricing and AU data residency were not checked in this run, so the A$5 round cap in R-11-23 is an assumption — https://github.com/openai/whisper [INFERENCE] (from the Whisper repo being MIT and self-hostable; cost figure not sourced)

## Competitor teardowns

- **Frame.io (Adobe)** — The editor uploads a version and creates a share with `access`, `expiration`, `passphrase` and `downloading_enabled`; the reviewer opens the link (passphrase if secure), plays the video, pauses and types; the comment is stored with a frame-based `timestamp`, optional `duration`, an x/y `anchor` and drawn `annotation`; comments can be marked `completed`; every comment change fires a signed `comment.*` webhook so tooling downstream can turn comments into tasks. Pricing from $15 per member per month (Pro) for secure shares. Copy: the comment field set (timestamp + duration in frames + 0..1 anchor + drawing) and the signed webhook with replay protection. Avoid: putting share security and watermarking behind paid tiers; for us every client link is secure by default — https://next.developer.frame.io/platform/v4/api-reference/comments/create.md [VERIFIED]
- **Filestage** — The agency uploads a file into a project, assigns reviewer groups per stage (for example internal, then client), sets a due date; reviewers open without an account, comment, and set a status ("Needs changes" or "Approved"); automated reminders go out as the due date nears; selected comments can be copied from one reviewer group to the next to filter noise; Business adds AI "Review Agent" credits. $199 to $329 per month. Copy: staged reviewer groups so internal QA and the taste check happen before the client group sees a version, and copying only curated comments forward. Avoid: due-date pressure that implies deemed approval; our reminders never change state — https://filestage.io/pricing/ [VERIFIED]
- **Marker.io** — A widget (JS snippet or browser extension) sits on the site; the reporter, with no account, clicks the widget, annotates a screenshot and types; the report carries environment data, optional session replay, console logs and network requests, and goes straight into Jira or Linear (two-way on higher tiers). From $39 per month billed annually. Copy: one-tap capture that auto-attaches the technical context (URL, viewport, console errors) so the client never has to describe their browser. Avoid: routing client feedback straight into a dev tracker; ours must pass the classification and allowance step first so out-of-scope requests are quoted, not built — https://marker.io/ [VERIFIED]
- **Ziflow** — Proofs run through automated workflow stages, sequential or parallel; reviewers give a decision ("Approved" or "Changes Required", custom names and reasons on Pro); a stage can advance on one reviewer's decision; the audit trail length depends on plan (60 days free, 3 months Standard, 1 year Pro, lifetime Enterprise); guest reviewers unlimited, MFA for guests only on Enterprise. From $199 per month billed annually. Copy: decision reasons recorded alongside "Changes Required", which maps to our `declined (reason)` end state. Avoid: "one reviewer's decision advances the stage" when multiple client stakeholders exist; we route conflicts to the named primary approver instead — https://www.ziflow.com/pricing [VERIFIED]
- **Pastel** — Guest review of live websites through a shared link with a pause-comments toggle between rounds, per the framework note's earlier run; the pricing page returned 404 in this run, so plan details are not confirmed. Copy (if confirmed): pausing comments as the mechanical end of a round — https://usepastel.com/ [UNCONFIRMED]

## Reference implementation

- **hypothesis/client** — licence NOASSERTION per GitHub API (LICENSE file is BSD-style; check before adopting), 738 stars, last push 19/10/2026. `src/annotator/anchoring/html.ts` exports `anchor(root, selectors)`, which takes W3C selectors (`TextPositionSelector`, `TextQuoteSelector`, `RangeSelector`, `MediaTimeSelector`), falls back across range, position and quote selectors and asserts the stored quote still matches the anchored text; the sibling `match-quote.ts` handles quote matching when the page text has changed. This is exactly the "comment anchor lost" recovery in R-11-06. Verdict: study only (port the anchor-fallback order and fuzzy quote match for document and page comments); blob path https://github.com/hypothesis/client/blob/main/src/annotator/anchoring/html.ts — https://github.com/hypothesis/client [VERIFIED]
- **annotorious/annotorious** — BSD-3-Clause, 870 stars, last push 20/10/2026. `packages/annotorious/src/model/w3c/W3CImageFormatAdapter.ts` exports `W3CImageFormat` with `parseW3CImageAnnotation` and `serializeW3CImageAnnotation`, accepting `SvgSelector` or `FragmentSelector` targets; `packages/annotorious-core/src/model/W3CAnnotation.ts` holds the core W3C types. Gives image and video-frame pin and box comments that serialise straight into our `target` jsonb. Verdict: adopt for image and frame annotation; blob path https://github.com/annotorious/annotorious/blob/main/packages/annotorious/src/model/w3c/W3CImageFormatAdapter.ts — https://github.com/annotorious/annotorious [VERIFIED]
- **spchuang/videojs-markers** — MIT, 456 stars, last push 24/12/2020 (stale). `src/videojs.markers.js`: `registerVideoJsMarkersPlugin(options)`, `addMarkers(newMarkers)` sorts markers by `markerTip.time`, `getPosition(marker)` returns time divided by `player.duration()` as a percentage of the progress bar, `onMarkerClick` callback. This is the timecoded-comment marker strip on the video player. Verdict: study only; reimplement the ~200 lines on current video.js rather than depend on an unmaintained plugin; blob path https://github.com/spchuang/videojs-markers/blob/master/src/videojs.markers.js — https://github.com/spchuang/videojs-markers [VERIFIED]
- **videojs/video.js** — licence NOASSERTION per GitHub API (framework note read the LICENSE as Apache 2.0), 39,999 stars, last push 21/10/2026; repo now describes itself as Video.js v10. Host player for the review page; frame-accurate seeking needs the asset frame rate stored with the artifact, since the browser reports seconds, not frames. Verdict: adopt as the player — https://github.com/videojs/video.js [VERIFIED]
- **openai/whisper** — MIT, 111,015 stars, last push 31/08/2026. Self-hosted speech recognition for voice-note feedback so audio does not leave our custody. Verdict: adopt for STT, or use as the benchmark against any hosted STT — https://github.com/openai/whisper [VERIFIED]

## Failure modes

| Failure | Detection | What the client sees | Recovery | Owner |
|---|---|---|---|---|
| Review link expired or forwarded to someone else | token expiry; one-time code to verified contact fails | "This review link has expired" (410) or code prompt | re-send to verified contact | Nexus |
| Tampered or guessed token | hash lookup miss; rate limiter | generic 404 | none needed; alert on spikes | Nexus |
| STT fails or low confidence | `transcript_status` | "I didn't catch that, can you type it?" | keep audio; client types; operator can transcribe | Nexus |
| Anchor lost after page change | selector fails to resolve on new version | comment shown with its original screenshot and "made on version N" | operator re-anchors or marks answered | Synthex operator |
| Misclassification (change marked praise) | client edits restatement before confirming; operator review of round | client corrects inline | reclassify before round submit | Nexus |
| Allowance exhausted | `used >= rounds_granted` | "beyond your included revisions, quote coming" | operator-signed quote; new scope revision | Operator / founder |
| Conflicting stakeholders | two comments on same target with opposite instructions | primary approver asked to choose | no task until chosen | Client primary approver |
| Preview build fails | `sfc.return.v1 outcome: failed` | "Version N is delayed" | retry build; old version stays reviewable | Synthex |
| Approval on stale version | hash mismatch at approve | 409 "A newer version is ready" | client reviews latest | Nexus |
| Approval record tampered or artifact changed after approval | `verification` checkpoint recompute | nothing (internal); delivery blocked | new review round on the real artifact | Nexus |
| Cost cap reached | per-round spend counter | nothing; operator sees pause | operator raises cap or classifies manually | Operator |
| Photo request with no owned photo | reference library returns none | "Please send us a photo of X" | client uploads; task unblocks | Operator |
| Public share URL dead (existing Synthex `/shared/` gap) | smoke test GET returns 404 | broken link (today) | do not reuse until a route exists and has a test | Synthex |

## KPIs

| Metric | Definition | Target (assumed unless stated) | Where measured |
|---|---|---|---|
| Rounds to approval | median confirmed rounds per artifact before `client_approval:v1` | at most 1.5 | `cc_task_events` |
| Time to first feedback | link sent to first comment | median under 48 h | `review_session.opened_at`, first comment |
| Time to approval | first `draft_ready` to approval | median under 5 business days | events |
| In-allowance rate | share of jobs approved without a change-request quote | at least 85% | `review.new_request_quoted` count |
| Quote conversion | quotes from `new_request` accepted as new scope revisions | tracked, no target yet | CJ-06 scope revisions |
| Classification accuracy | share of AI classes the client or operator did not change | at least 90% | comment edit log |
| Silent-failure count | approvals or tasks created without a matching record or event | 0 (hard) | nightly reconciliation |
| Client metric link | for CARSI course pages and RestoreAssist landing pages, days from first `draft_ready` to publish (CJ-12); each day saved brings forward paid enrolments or trial sign-ups measured in CJ-13 | candidate, not decided | events plus CJ-13 reporting |

## Australian legal specifics

Not legal advice. Items marked counsel need a lawyer before go-live.

- **Unfair contract terms (ACL, Competition and Consumer Act 2010 Sch 2, Part 2-3).** From 9 November 2023 using or relying on an unfair term in a standard form consumer or small business contract is prohibited and carries penalties; the business maximum is the greatest of $50 million, three times the benefit, or 30% of adjusted turnover for the breach period (individuals $2.5 million); small business coverage extends to parties with fewer than 100 employees or under $10 million turnover. Sources: ACCC media release (search result; the ACCC pages returned 403 to this run) https://www.accc.gov.au/media-release/businesses-urged-to-remove-unfair-contract-terms-ahead-of-law-changes and secondary summary https://www.nortonrosefulbright.com/en-it/knowledge/publications/8c26352b/wider-reach-and-new-penalties-for-breach-of-the-unfair-contract-terms-regime. Design implications: the revision clause must be fixed and transparent (number of rounds, what counts as a round, the change-request rate); terms that let us vary scope or price unilaterally, or that deem approval by silence, are the kind of term the regime targets. **Counsel:** review the CJ-06 revision and change-request clause and confirm our client contracts are standard form. [UNCONFIRMED] (ACCC returned 403; figures are from a search result and a secondary summary)
- **ACL consumer guarantees.** Services must be rendered with due care and skill and be fit for any disclosed purpose; a revision cap cannot exclude that. A defect we introduced is a fix, not a revision round. Build rule: operator can mark a comment `defect` (counts as `change`, does not consume allowance). **Counsel:** confirm wording. [UNCONFIRMED] (no source cited or fetched this run)
- **Electronic Transactions Act 1999 (Cth) s10.** The Attorney-General's Department guidance says a valid electronic signature uses a method that identifies the signer and indicates their intention, is as reliable as appropriate in the circumstances (or proven accurate), and is used with the other party's consent — https://www.ag.gov.au/legal-system/electronic-signatures-documents-and-transactions/electronic-signatures. Mapping: identify = verified-contact link plus one-time code; intention = explicit "Approve version N (hash)" screen; reliability = HMAC-signed record with timestamp, IP, user agent and artifact hash; consent = electronic-dealings consent captured at CJ-06. The Act text page (https://www.legislation.gov.au/C2004A00553/latest/text) returned only its table of contents to this run. The Cth Act covers Commonwealth laws; each state has a mirror Act for state laws. **Counsel:** whether an approval of creative work needs to be a "signature" at all, or is simply contractual acceptance evidence. [UNCONFIRMED] (the AG guidance page timed out on 22/10/2026; [[cj-06-proposal-scope-agreement-dossier]] holds an earlier verified read of it)
- **Privacy Act 1988 and APPs.** Voice notes, transcripts, screenshots of client pages and IP addresses are personal information. The OAIC says small businesses with turnover of $3 million or less are generally exempt, with listed exceptions (for example, businesses trading in personal information or contracted to the Commonwealth) — https://www.oaic.gov.au/privacy/privacy-guidance-for-organisations-and-government-agencies/organisations/small-business ; APP overview https://www.oaic.gov.au/privacy/australian-privacy-principles. Build to APP standard regardless: collection notice on the review page before recording (APP 5), use only for the revision (APP 6), secure private storage (APP 11), access and deletion (APP 12, 13). **Counsel:** whether Unite Group is covered or should opt in. [VERIFIED] (the $3 million exemption and its two exceptions, OAIC small-business page read 22/10/2026; the APP-by-number build rules are our design)
- **State surveillance and listening device laws.** A voice note the client records and sends us is not an interception. A recorded feedback phone call is: the states differ (for example, NSW requires consent of all principal parties subject to limited exceptions; Queensland allows a party to record). The NSW and Queensland Act pages returned 403 or empty content to this run, so these points are not confirmed here. Build rule: any recorded call opens with an announcement and a recorded consent event, otherwise the call is not recorded. **Counsel:** confirm per state. [UNCONFIRMED] (NSW and Queensland Act pages not read)
- **Spam Act 2003.** Review-ready and reminder messages are transactional messages about a service the client bought, but include sender identification and keep marketing content out of them. [UNCONFIRMED] (no source cited; the ACMA spam page timed out on 22/10/2026)

## Test pack

- **Test job fixtures.** Three seeded `cc_tasks` jobs in `draft_ready`: website (Vercel preview of a test site with a header phone number element), video (30-second 25 fps MP4 owned test clip with known sha256), document (two-page PDF). Each has scope revision with `rounds_granted = 2`.
- **Second artifact versions.** For each fixture, a version 2 file and preview with a different known hash, and a version 3 that fails to build (to drive AT-11-21).
- **Reference library fixture.** A test client with owned photos for "shopfront" but none for "van" (AT-11-15).
- **STT fixtures.** One clean 20-second voice note (AU accent, scripted), one silent file, and a forced-failure switch on the STT adapter.
- **Classifier fixtures.** A golden set of 40 labelled comments across the six classes, including two conflicting pairs and three out-of-scope requests, for the accuracy KPI.
- **Messaging.** Test inbox and test SMS number (provider test mode or sandbox), never a real client contact.
- **Clock control.** Ability to set link creation time and reminder cron "now" for AT-11-02 and AT-11-19.
- **Signing key.** Test-only HMAC key in the test environment; a tamper helper that edits a stored artifact payload (AT-11-18).
- **Cost meter.** Configurable round cap (AT-11-20).
- **Synthetic personas (fictional).** "Jordan Pike", owner of fictional "Pike Carpet Care" (primary approver, prefers voice notes on phone); "Sam Ortiz", fictional marketing contractor for the same business (second approver, used for conflicts); "Lee Tran", fictional office manager who forwards the link (used for AT-11-04). Test ABN: use the ABR's published test or dummy ABN from the CJ-03 fixtures, never a real business.
- **Needs a human.** Taste check before release (R-11-14), operator sign-off of a quote (AT-11-11), the primary approver choice (AT-11-13), and a final phone-sized walkthrough of the review page by Phill or Rana before the stage is called Done.

## Sources

1. https://next.developer.frame.io/platform/v4/api-reference/comments/create.md
2. https://next.developer.frame.io/platform/v4/api-reference/shares/create.md
3. https://next.developer.frame.io/platform/v4/docs/guides/webhooks.md
4. https://next.developer.frame.io/platform/v4/docs/guides/authentication/overview.md (not fetched)
5. https://next.developer.frame.io/platform/v4/llms.txt
6. https://frame.io/pricing
7. https://filestage.io/pricing/
8. https://marker.io/pricing
9. https://marker.io/
10. https://help.marker.io/en/articles/1669763-console-logs
11. https://www.ziflow.com/pricing
12. https://usepastel.com/ (pricing page 404)
13. https://www.w3.org/TR/annotation-model/
14. https://github.com/hypothesis/client
15. https://github.com/annotorious/annotorious
16. https://github.com/spchuang/videojs-markers
17. https://github.com/videojs/video.js
18. https://github.com/openai/whisper
19. https://www.ag.gov.au/legal-system/electronic-signatures-documents-and-transactions/electronic-signatures
20. https://www.legislation.gov.au/C2004A00553/latest/text (table of contents only)
21. https://www.accc.gov.au/media-release/businesses-urged-to-remove-unfair-contract-terms-ahead-of-law-changes (403 at fetch; facts from search result)
22. https://www.nortonrosefulbright.com/en-it/knowledge/publications/8c26352b/wider-reach-and-new-penalties-for-breach-of-the-unfair-contract-terms-regime (search result only)
23. https://www.oaic.gov.au/privacy/privacy-guidance-for-organisations-and-government-agencies/organisations/small-business
24. https://www.oaic.gov.au/privacy/australian-privacy-principles

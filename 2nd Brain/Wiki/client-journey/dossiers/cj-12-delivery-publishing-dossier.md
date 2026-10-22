---
title: "CJ-12 dossier — Delivery and publishing"
type: dossier
stage: "12"
owner_system: "Both"
captured: "2026-10-22"
tags: [client-journey, dossier]
---

# CJ-12 dossier — Delivery and publishing

Links: framework [[cj-12-delivery-publishing]] · hub [[client-journey-map]] · gaps [[cj-gap-register]]
This dossier turns the CJ-12 framework into build and test material. It adds numbered requirements and Given/When/Then acceptance tests for the four delivery lanes (website deploy and DNS cut-over with a 301 redirect map; CMS publish into WordPress; YouTube and social publishing in the client's name; file hand-back), a data contract that plugs into SFC v1 (`cc_tasks`, `fulfilment.state`, `checkFulfilment(taskId, 'delivery')`, `sfc.return.v1`), and vendor limits re-read from the vendors' own pages on 22/10/2026. Two findings change the framework's assumptions: Google's current `videos.insert` page says uploads from unverified API projects are not restricted to private (the "locked to private since 28/07/2020" rule is no longer on the page), and the existing Synthex YouTube service defaults to `public` when no visibility is passed. Upstream: [[cj-11-client-review-revisions]] (approval record), [[cj-04-access-connections]] (destination OAuth). Downstream: [[cj-13-reporting-retention]] starts on `delivery.verified`. Cross-cutting: [[cj-x3-orchestration-exceptions]], [[cj-x4-privacy-consent-cost]]. Prior platform research: [[social-media-researcher-platform-stack-2026-05-19]]. Use: engineers build each publisher adapter against the Data contract; testers run the Acceptance tests with the Test pack fixtures; anything tagged [UNCONFIRMED] must be re-checked before it is relied on.

## Requirements

Human checkpoints are marked **[HUMAN]**.

- **R-12-01 (MUST)** Every delivery starts from a CJ-11 approval record whose `scope.revision` and content hash match the artefact to be delivered; `checkFulfilment(taskId, 'delivery')` re-reads both from the database and refuses on mismatch. Observable: refusal event `delivery.failed` with `reason=stale_revision`.
- **R-12-02 (MUST) [HUMAN]** The first publish in the client's name on each destination requires the client's explicit confirmation of the delivery plan (destination, payload, time, visibility). Observable: a `delivery_plan.confirmedBy`, `confirmedAt` and `confirmationMethod` recorded before any publish call.
- **R-12-03 (MUST) [HUMAN]** Later automated publishing on a destination is allowed only under a standing, written, revocable consent per destination and content type; revoking it stops all queued items for that destination within one scheduler tick. Observable: queued items move to `paused` with `reason=consent_revoked`.
- **R-12-04 (MUST)** Uploads to YouTube are sent with an explicit `status.privacyStatus` of `private` or `unlisted` (or `private` plus `status.publishAt`); the adapter never omits the field, because the API default is public. Observable: request body captured in `delivery_attempt.request` always contains `privacyStatus`.
- **R-12-05 (MUST)** TikTok posts query creator info first and send only a `privacy_level` returned in that response; while the Unite Group TikTok client is unaudited, the plan shows the client "private only (TikTok audit pending)". Observable: `delivery_plan.visibility=SELF_ONLY` and the plain-English note on the plan screen.
- **R-12-06 (MUST)** WordPress publishes create posts with `status=draft` or `status=future` plus a date; `publish` is sent only after the [HUMAN] confirmation in R-12-02. Media is uploaded to `/wp/v2/media` first and referenced by ID. Auth uses an Application Password created by the client in their own WordPress user, stored in the secret store, never in Synthex source or logs.
- **R-12-07 (MUST)** Website deploys on Vercel go: create deployment, poll until `READY` or `ERROR`, run the independent live check against the deployment URL, then promote to production; rollback promotes the previous production deployment ID recorded before promotion. Observable: `delivery_attempt` rows for create, ready, promote; `delivery_plan.rollbackTarget` set before promote.
- **R-12-08 (MUST)** Before a DNS cut-over on a Cloudflare zone, the before-state of every record to be changed is stored, and DNS-only records to be changed are lowered to 60 seconds (non-Enterprise minimum) at least one old-TTL period before the cut-over; proxied records are left at Auto (300 s, not editable). Observable: `dns_snapshot` with record IDs, contents and TTLs, and the lowering timestamp.
- **R-12-09 (MUST) [HUMAN]** Registrar and nameserver changes are never automated; Synthex produces an instruction sheet for the client's IT person, and an operator watches the cut-over window with rollback ready.
- **R-12-10 (MUST)** A redirect map (old URL, new URL) is generated for every website migration from the old sitemap, CMS export and server logs, and validated before cut-over: every old URL returns 301 or 308 in a single hop to a target that returns 200; no chains, no loops, no redirect to the home page for unrelated content. Observable: `redirect_map_report` with counts and zero failures.
- **R-12-11 (MUST)** Redirects stay in place for at least one year (Google's site-move guidance; stricter than the 180-day Change of Address minimum). The hand-over pack records the redirect end date and the domain renewal date.
- **R-12-12 (SHOULD) [HUMAN]** For a domain-to-domain move, the hand-over pack tells the client (property owner) to run the Search Console Change of Address tool after redirects are live; it is not used for http to https, www to non-www or path-only moves.
- **R-12-13 (MUST)** Only an independent verifier, not the publisher, writes `delivery_receipt` and emits `delivery.verified`: the live URL serves the expected build ID or content hash, the YouTube video ID exists with the planned privacy, the post ID or permalink resolves, and the file-share link opens as an anonymous user. A 200 from a publish call is never "delivered".
- **R-12-14 (MUST)** Multi-destination deliveries show per-destination status; partial success is shown as partial, never a single green tick.
- **R-12-15 (MUST)** Expired tokens or revoked scopes pause the item and ask the client to reconnect; the adapter never falls back to an operator's or Unite Group's own account.
- **R-12-16 (MUST)** Quota and rate limits are budgeted per platform before scheduling: YouTube `videos.insert` 100 calls/day per Google Cloud project (own bucket), other YouTube calls from 10,000 units/day; Instagram 100 API-published posts per account per 24 h; Cloudflare 1,200 requests per 5 minutes per user. When a budget is exhausted the item is rescheduled and the client is told the new time.
- **R-12-17 (MUST)** Instagram media are served from a publicly reachable URL at publish time; the container `status_code` is polled until `FINISHED` before `media_publish`; `ERROR` or `EXPIRED` becomes `delivery.failed` with the platform message mapped to plain English.
- **R-12-18 (MUST)** LinkedIn company-page posts send the `Linkedin-Version` (YYYYMM) and `X-Restli-Protocol-Version: 2.0.0` headers, use `w_organization_social`, and check at connect time that the authorising member holds an admin or content-admin role on the page. The pinned version is reviewed before it is 12 months old.
- **R-12-19 (MUST)** File hand-back is a share in the client's own Drive/Dropbox (ownership transferred where the platform allows) plus a signed, expiring zip URL; the hand-over pack lists every file, its source (owned photo ID or production file), and licence terms for any third-party asset (fonts, music).
- **R-12-20 (MUST)** Synthex never holds client passwords. Access is by OAuth token, Application Password or scoped API token granted from the client's own account and revocable by them; the hand-over pack lists every credential Synthex holds and how the client revokes it.
- **R-12-21 (MUST)** Only media approved in CJ-11 (from owned photos via `lib/services/ai/image-generation.ts`) is delivered; aggregator or scheduler AI image features stay off.
- **R-12-22 (SHOULD)** Receipt latency: the client sees a receipt or a plain failure within 10 minutes of the scheduled time for social/CMS and within 30 minutes for a website cut-over (assumed targets).
- **R-12-23 (SHOULD)** A spoken or tapped "stop" cancels every not-yet-published item for that job within 60 seconds and is confirmed by text; already-public items are not deleted without [HUMAN] operator action (deletion is irreversible and visible).
- **R-12-24 (MUST)** Every publish call is idempotent on `externalRef#scopeRevision#destination#itemId`; a retry after a timeout first reads back whether the item exists (video ID, post ID, deployment ID) before creating another.
- **R-12-25 (MUST)** Cost cap: no delivery step may start a new paid plan or metered spend (aggregator, extra Vercel usage, quota purchase) without [HUMAN] founder approval; the default path uses the client's own hosting and the free API allowances.
- **R-12-26 (MUST)** Privacy: delivery logs store request IDs, status and redacted errors only; no client tokens, passwords or end-customer personal information in `delivery_attempt`, and a courier postal address is held only on the courier task.

## Acceptance tests

- **AT-12-01 (R-12-01)** Given an approval for `scope.revision=3`, When the artefact on the job is revision 4, Then no publish call is made and `cc_task_events` gets `delivery.failed` with `reason=stale_revision`; the client screen says "This version was not the one you approved."
- **AT-12-02 (R-12-02)** Given a first-ever post to a test Facebook Page with no `confirmedAt`, When the scheduled time passes, Then the item stays `awaiting_client_confirmation`, zero Graph API publish requests are logged, and the portal shows "Waiting for you to confirm".
- **AT-12-03 (R-12-03)** Given standing consent for recurring social posts and three queued posts, When the client revokes consent, Then all three move to `paused` (`reason=consent_revoked`) before the next scheduler tick and none publishes.
- **AT-12-04 (R-12-04)** Given a YouTube delivery item with no visibility set, When the adapter builds the request, Then the request body contains `privacyStatus: "private"` (or the plan's `unlisted`), never omitted and never `public`; a unit test with visibility unset fails if the body says `public`.
- **AT-12-05 (R-12-04, R-12-13)** Given an unlisted upload to the test channel, When the verifier calls `videos.list` on the returned ID, Then `status.privacyStatus=unlisted` is recorded in `delivery_receipt`; if the ID is not found the receipt is not written and the client sees "Upload not confirmed".
- **AT-12-06 (R-12-05)** Given the test TikTok account and an unaudited client, When creator info returns only `SELF_ONLY`, Then the post is sent with `privacy_level=SELF_ONLY`, and a plan asking for `PUBLIC_TO_EVERYONE` is blocked before the call with the message "TikTok audit pending: private only".
- **AT-12-07 (R-12-06)** Given the test WordPress site and an Application Password, When a post is delivered before confirmation, Then `GET /wp/v2/posts/{id}` shows `status=draft` (or `future` with the planned date), and media ID is set as `featured_media`.
- **AT-12-08 (R-12-06, R-12-15)** Given a revoked Application Password, When delivery runs, Then the call returns 401, the item is `paused` with `reason=reconnect_required`, and no other credential is tried.
- **AT-12-09 (R-12-07)** Given a test Vercel project, When the new deployment reaches `READY` and the live check passes, Then the deployment is promoted and `delivery_plan.rollbackTarget` holds the prior production deployment ID.
- **AT-12-10 (R-12-07, R-12-13)** Given a deployment that reaches `READY` but the live check fails (seeded broken contact form), When the verifier runs, Then promotion does not happen (or rollback promotes `rollbackTarget`), `delivery.rolled_back` is emitted, and the client sees "We kept your old site live while we fix an issue".
- **AT-12-11 (R-12-08)** Given a test Cloudflare zone with an A record at TTL 3600 (DNS-only), When cut-over is scheduled, Then a `dns_snapshot` row exists and the record TTL reads 60 at least 3600 s before cut-over; a proxied record is left at Auto.
- **AT-12-12 (R-12-08, R-12-14)** Given the new site fails its live check after the DNS change, When rollback runs, Then the record content equals the snapshot value and a DNS query against the zone's Cloudflare nameserver returns the old target.
- **AT-12-13 (R-12-10)** Given a seeded map of 50 old URLs including one chain (A to B to C), one loop and one 404 target, When validation runs, Then the report shows 47 pass and 3 named failures, and cut-over is blocked until zero failures.
- **AT-12-14 (R-12-10, R-12-11)** Given a validated map, When each old URL is requested after cut-over, Then each returns 301 or 308 with a `Location` that itself returns 200, in one hop; the hand-over pack shows a redirect end date at least 12 months out.
- **AT-12-15 (R-12-13, R-12-14)** Given one video and three posts where the Instagram post fails, When the job finishes, Then the portal shows three "Posted" badges with links and one "Instagram rejected the video" row, and `fulfilment.state` is not `delivered`.
- **AT-12-16 (R-12-16)** Given the test Google Cloud project has used 100 `videos.insert` calls today, When a further upload is due, Then it is rescheduled after midnight Pacific Time and the client sees the new AEDT time; no call is made that returns `quotaExceeded`.
- **AT-12-17 (R-12-17)** Given an Instagram container whose media URL is not publicly reachable, When status is polled, Then `ERROR` is recorded, `media_publish` is not called, and the client message is plain English.
- **AT-12-18 (R-12-18)** Given a LinkedIn member who is not an admin of the test page, When they connect, Then the connection is refused with "You need admin or content admin rights on this LinkedIn page" and no token is stored.
- **AT-12-19 (R-12-19, R-12-20)** Given a completed job, When the hand-over pack is generated, Then it lists every file with source and licence, the share link opens in a logged-out browser, the zip URL expires at the stated time, and the credentials table names every token Synthex holds with a revoke step.
- **AT-12-20 (R-12-21)** Given a delivery item whose media has no owned-reference lineage, When the planner builds the plan, Then the item is `BLOCKED` with "No approved owned-photo media" and nothing is uploaded.
- **AT-12-21 (R-12-23)** Given two scheduled posts and one already public, When the client says "stop", Then both scheduled posts are cancelled within 60 s, the public one remains, and an operator task "Client asked to take down live post" is created.
- **AT-12-22 (R-12-24)** Given a YouTube upload that timed out after the bytes were sent, When the retry runs, Then it first looks for the video by the idempotency key in the description tag or upload session, and the channel has exactly one copy.
- **AT-12-23 (R-12-26)** Given any failed delivery, When `delivery_attempt` is inspected, Then it contains no token, password or `Authorization` header value (a secret-pattern scan of the rows returns zero hits; the scan is first proven red on a planted fake value).

## Data contract

**Fields** (new rows live as `cc_task_events` on the job's `cc_tasks` row unless noted; names follow the framework note).

| Field | Type | Required | Source | PII |
|---|---|---|---|---|
| `delivery_plan.id` | uuid | yes | planner | no |
| `delivery_plan.externalRef` | string `sfc:{service}:{submission_id}` | yes | `cc_tasks.external_ref` | no |
| `delivery_plan.scopeRevision` / `contentSha256` | int / string | yes | CJ-11 approval record | no |
| `delivery_plan.items[]` | {destination, itemId, payloadRef, scheduledAt (ISO, shown DD/MM/YYYY AEST/AEDT), visibility, rollbackStep} | yes | planner | no |
| `delivery_plan.confirmedBy` / `confirmedAt` / `confirmationMethod` | string / datetime / enum(tap, voice_then_link) | yes for first publish per destination | Nexus portal | yes (identity) |
| `delivery_plan.rollbackTarget` | string (prior deployment ID, DNS snapshot ID, or n/a) | yes for website | publisher before change | no |
| `destination_connection` | {destination, accountId, scopes[], expiresAt, grantedBy, grantedAt, secretRef} | yes | CJ-04 OAuth | yes (grantedBy) |
| `standing_consent` | {destination, contentType, grantedBy, grantedAt, revokedAt} | no | Nexus portal | yes |
| `delivery_attempt` | {itemId, attemptNo, requestId, endpoint, httpStatus, platformError (redacted), startedAt, endedAt} | yes | publisher | no |
| `delivery_receipt` | {itemId, observedUrlOrId, observedVisibility, buildIdOrHash, screenshotRef, checkedAt, checkedFrom} | yes | verifier only | no |
| `dns_snapshot` | {zoneId, records[{id, type, name, content, ttl, proxied}], takenAt, ttlLoweredAt} | yes for DNS | publisher | no |
| `redirect_map_report` | {total, pass, failures[{oldUrl, reason}], validatedAt} | yes for migrations | verifier | no |
| `handover_pack` | {files[{name, source, licence}], credentialsHeld[], renewalDates, redirectEndDate, dnsBefore, dnsAfter} | yes | Nexus generator | no |
| `courier_job.address` | string | only if a drive is posted | client | yes, held on the courier task only |

**Events.** In: `deliverable.approved` (CJ-11, producer Nexus, consumer Synthex planner; payload `externalRef`, `scopeRevision`, `contentSha256`, `artifacts[]`). Out (producer Synthex, consumer Nexus via signed `sfc.return.v1` with `outcome` and `artifacts[]`): `delivery.scheduled` {itemIds, scheduledAt}; `delivery.published` {itemId, platformId} (publisher; not a completion signal); `delivery.verified` {itemId, receiptId} (verifier only); `delivery.failed` {itemId, reason, clientMessage}; `delivery.rolled_back` {itemId, rollbackTarget}; `handover.sent` {packId} (Nexus). Nexus starts CJ-13 on `delivery.verified` for all items.

**State transitions owned** (`fulfilment.state`; `cc_tasks.status` derived, never `running`): `approved → delivery_planned → awaiting_client_confirmation → scheduled → publishing → published_unverified → delivered`; side exits `paused` (consent revoked, reconnect required, quota), `failed`, `rolled_back`, `partially_delivered`. Only the verifier path, after `checkFulfilment(taskId, 'delivery')`, can write `delivered`.

**Idempotency key:** `externalRef#scopeRevision#destination#itemId`; retries read back the platform object before creating.

**Existing Synthex code to reuse or fix** (read at `3f399d12c`, 22/10/2026): `lib/publish/publishQueue.ts` (`dispatchToPlatform`, `processPublishQueue`), `lib/publish/safetyChecks.ts` (`resolveOrgAutoPublishGate`, `runSafetyChecks`), `lib/publish/postPublishClaim.ts` (`claimQueueItemForPublish`, `reclaimStalePublishingQueueItems`), adapters in `lib/publish/platformAdapters/` (facebook, instagram, linkedin, threads, tiktok, twitter, youtube), services in `lib/social/` and `lib/video/youtube-uploader.ts`. Defect against R-12-04: `lib/social/youtube-service.ts:757` sets `privacyStatus = 'public'` unless visibility is `private` or `connections`. LinkedIn version pinned at `lib/social/linkedin-service.ts:240` (`202606`). No WordPress, Vercel-to-client, Cloudflare DNS or file hand-back publisher found in the paths grepped (`lib`, `app`).

## Vendor and API specifics

- **Vercel REST: create deployment** — `POST /v13/deployments`, bearer token; states move QUEUED, INITIALIZING, BUILDING then READY or ERROR; redeploy by passing an existing `deploymentId`. Read 22/10/2026 (page last_updated 21/10/2026) — https://vercel.com/docs/rest-api/deployments/create-a-new-deployment.md [VERIFIED]
- **Vercel REST: promote** — `POST /v10/projects/{projectId}/promote/{deploymentId}` points production traffic at a deployment and does not rebuild it; use after the live check on the deployment URL — https://vercel.com/docs/rest-api/projects/point-production-traffic-to-a-given-deployment.md [VERIFIED]
- **Vercel REST: rollback** — `POST /v1/projects/{projectId}/rollback/{deploymentId}` restores a previous production deployment by ID — https://vercel.com/docs/rest-api/projects/point-production-traffic-to-a-previous-production-deployment-by-id.md [VERIFIED]
- **Vercel REST: add domain** — `POST /v10/projects/{idOrName}/domains`; returns `verified=false` with a verification challenge when the domain is not yet verified, 400 if already on the project — https://vercel.com/docs/rest-api/projects/add-a-domain-to-a-project.md [VERIFIED]
- **Vercel Instant Rollback limits** — Hobby can roll back only to the immediately previous deployment; Pro/Enterprise to any eligible deployment; rolled-back config and env vars may be stale — https://vercel.com/docs/instant-rollback [VERIFIED]
- **Vercel plan limits** — 100 deployments created per day on Hobby, 6,000 on Pro (22/10/2026) — https://vercel.com/docs/limits [VERIFIED]
- **Cloudflare API rate limit** — 1,200 requests per five minutes per user, cumulative across dashboard, API key and token; 200 requests/second per IP (22/10/2026) — https://developers.cloudflare.com/fundamentals/api/reference/limits/ [VERIFIED]
- **Cloudflare DNS TTL** — proxied records fixed at Auto (300 s); DNS-only records 60 s minimum (30 s Enterprise) to 1 day; so "lower TTL before cut-over" only applies to DNS-only records — https://developers.cloudflare.com/dns/manage-dns-records/reference/ttl/ [VERIFIED]
- **Google Search Central: site move with URL changes** — prefer 301/308, avoid redirect chains (Googlebot follows up to 10 hops but redirect straight to the final URL), keep redirects generally at least 1 year — https://developers.google.com/search/docs/crawling-indexing/site-move-with-url-changes [VERIFIED]
- **Google Search Console Change of Address tool** — use after moving and redirecting a domain; not for http to https, www/non-www or in-site path moves; maintain redirects at least 180 days — https://support.google.com/webmasters/answer/9370220?hl=en [VERIFIED]
- **Google Search Central: redirects** — permanent server-side redirects (301/308) recommended when a URL changes in results — https://developers.google.com/search/docs/crawling-indexing/301-redirects [VERIFIED]
- **WordPress REST posts** — `status` is one of publish, future, draft, pending, private; free, self-hosted or client's host — https://developer.wordpress.org/rest-api/reference/posts/ [VERIFIED]
- **WordPress REST media** — create a media item via `/wp/v2/media`, then reference its ID from the post — https://developer.wordpress.org/rest-api/reference/media/ [VERIFIED]
- **WordPress authentication** — Application Passwords since WordPress 5.6, generated by the client on their own Edit User page, sent with Basic Auth over https only — https://developer.wordpress.org/rest-api/using-the-rest-api/authentication/ [VERIFIED]
- **YouTube Data API videos.insert** — resumable upload, max 256 GB, quota cost 1 unit in the separate Video Uploads bucket (100 calls/day); page states videos uploaded from unverified API projects are not restricted to private viewing mode; privacy defaults to public if omitted. Read 22/10/2026; the older 28/07/2020 private-lock rule is not on the current page — https://developers.google.com/youtube/v3/docs/videos/insert [VERIFIED]
- **YouTube quota and compliance audits** — default allocation 100 `search.list`, 100 `videos.insert` and 10,000 units/day for all other endpoints; more needs the audit and quota extension — https://developers.google.com/youtube/v3/guides/quota_and_compliance_audits [VERIFIED]
- **YouTube quota costs** — `thumbnails.set` 50 units, `captions.insert` 400 units, `videos.list` 1; quotas reset at midnight Pacific Time — https://developers.google.com/youtube/v3/determine_quota_cost [VERIFIED]
- **Meta Instagram Content Publishing** — 100 API-published posts per account per 24-hour moving period (carousel counts as one); media must be on a publicly accessible server; container `status_code` EXPIRED, ERROR, FINISHED, IN_PROGRESS; Advanced Access needed for other people's accounts. Page updated 20/10/2026 — https://developers.facebook.com/docs/instagram-platform/content-publishing/ [UNCONFIRMED]
- **Meta app review for Facebook Pages publishing** — `pages_manage_posts` and Advanced Access need Meta App Review and business verification by Unite Group (founder checkpoint); not fetched this run — https://developers.facebook.com/docs/pages-api/posts [UNCONFIRMED]
- **TikTok Content Posting API (Direct Post)** — `privacy_level` must be one of the creator's `privacy_level_options` (PUBLIC_TO_EVERYONE, MUTUAL_FOLLOW_FRIENDS, FOLLOWER_OF_CREATOR, SELF_ONLY); all content from unaudited clients is restricted to private viewing until audit — https://developers.tiktok.com/doc/content-posting-api-reference-direct-post [VERIFIED]
- **TikTok Content Posting get-started** — needs `video.publish` scope; same unaudited-private rule — https://developers.tiktok.com/doc/content-posting-api-get-started [VERIFIED]
- **LinkedIn Posts API** — every call needs `Linkedin-Version: YYYYMM` and `X-Restli-Protocol-Version: 2.0.0`; `w_organization_social` restricted to members with page roles such as ADMIN; 403 ACCESS_DENIED when the role or scope is missing — https://learn.microsoft.com/en-us/linkedin/marketing/community-management/shares/posts-api [VERIFIED]
- **LinkedIn versioning** — monthly versions, each supported for at least one year, so the pinned version needs a yearly bump — https://learn.microsoft.com/en-us/linkedin/marketing/versioning [VERIFIED]
- **LinkedIn Community Management API access** — company-page posting needs approved Community Management API access for the Unite Group app (application and vetting by LinkedIn); not fetched this run — https://learn.microsoft.com/en-us/linkedin/marketing/community-management/community-management-overview [UNCONFIRMED]

## Competitor teardowns

- **Buffer (publishing)** — The user connects channels, writes a post per channel, picks a slot in a queue, and Buffer publishes at that time; Team plan adds access levels and content approval workflows; a public API key comes with request limits. Pricing read 22/10/2026: Essentials $5/month per channel, Team $10/month per channel (billed yearly, currency as shown to an AU request, assumed USD). Copy: approval workflow as a gate between draft and queue. Avoid: per-channel pricing scaling with every client account — https://buffer.com/pricing [VERIFIED]
- **Hootsuite (publishing)** — Multi-network scheduler and inbox for teams; plans priced per plan tier, not per channel. Read 22/10/2026: Standard $99, Professional $199, Advanced $399 per month (currency not stated in the text read; assumed USD). Copy: one dashboard showing every network's post status. Avoid: price floor far above what a two-person agency needs for a handful of clients — https://www.hootsuite.com/plans [VERIFIED]
- **Later (publishing)** — Visual calendar scheduling grouped into "social sets" (one profile per network); Growth tier sells "faster approvals". Read 22/10/2026: Starter USD 18.75/month and Growth USD 37.50/month billed yearly, extra social sets USD 11.25/month; built-in AI credits on every plan (must stay off under the real-images rule). Copy: the social set as the unit (one client = one set). Avoid: bundled AI content tools that could inject non-owned imagery — https://later.com/pricing/ [VERIFIED]
- **Sprout Social (publishing)** — Per-seat team platform with publishing, inbox and reporting; read 22/10/2026 the page showed 79 per seat/month (lower figure; yearly billing implied by the page layout) and 99 per seat/month billed monthly for its entry tier. Copy: per-post approval and audit trail of who published. Avoid: per-seat pricing for operators — https://sproutsocial.com/pricing/ [VERIFIED]
- **Vercel vs Netlify (deploy)** — Both deploy from Git or API with instant rollback and preview URLs. Read 22/10/2026: Vercel Pro $20/month with $20 usage credit; Netlify Free $0, Personal $9/month, Pro $20/month with credit-based usage. Copy: preview URL as the thing the client approves in CJ-11, then promote the same build (no rebuild). Avoid: putting the client's site on a Unite Group team account they cannot take over; the site should live in the client's own hosting account — https://vercel.com/pricing and https://www.netlify.com/pricing/ [VERIFIED]

## Reference implementation

- **gitroomhq/postiz-app** — AGPL-3.0, 37,537 stars, last push 21/10/2026, not archived. Base class `SocialAbstract` with typed failures `RefreshToken`, `Disconnect`, `PublishedWithError`, `BadBody`, `NotEnoughScopes` in `libraries/nestjs-libraries/src/integrations/social.abstract.ts`; one provider per network. Verdict: study only (AGPL network clause) — https://github.com/gitroomhq/postiz-app [VERIFIED]
- **postiz YouTube provider** — `youtube.provider.ts`: `postPending` starts a resumable session (`uploadType=resumable`), `probeUploadSession` resumes after transient Google errors, `checkPostStatus` and `finalizePost` read back; `privacyStatus` comes from post settings. Copy the probe-before-retry pattern for R-12-24. Study only — https://github.com/gitroomhq/postiz-app/blob/main/libraries/nestjs-libraries/src/integrations/social/youtube.provider.ts [VERIFIED]
- **postiz TikTok provider** — `tiktok.provider.ts` maps `privacy_level_option_mismatch` to a readable error, but defaults `privacy_level` to `PUBLIC_TO_EVERYONE` (line 576) and notes that UPLOAD mode silently discards privacy and other settings (line 30). Avoid both behaviours (R-12-05) — https://github.com/gitroomhq/postiz-app/blob/main/libraries/nestjs-libraries/src/integrations/social/tiktok.provider.ts [VERIFIED]
- **postiz WordPress provider** — `wordpress.provider.ts`: `authenticate` checks `/wp-json/wp/v2/users/me` with Basic auth (Application Password) through an SSRF-safe dispatcher; `post` uploads to `/wp/v2/media` then creates the post, with `status` defaulting to `publish` when unset (line 361). Copy SSRF guard and media-first order; avoid the publish default (R-12-06) — https://github.com/gitroomhq/postiz-app/blob/main/libraries/nestjs-libraries/src/integrations/social/wordpress.provider.ts [VERIFIED]
- **porjo/youtubeuploader** — Apache-2.0, 889 stars, last push 07/08/2026. `run.go` `Run` calls `service.Videos.Insert` with snippet, status, localizations and recordingDetails, then `Thumbnails.Set` and `Captions.Insert`, and rate-limits via a limiter transport. Verdict: adopt as a pattern reference (licence permits reuse with notice) — https://github.com/porjo/youtubeuploader/blob/master/run.go [VERIFIED]
- **WP-API/node-wpapi** — MIT, 1,677 stars, last push 16/07/2026; isomorphic JS client for the WordPress REST API. Files not opened this run; verdict: study only (a thin `fetch` adapter may be simpler) — https://github.com/WP-API/node-wpapi [VERIFIED]
- **cloudflare/cloudflare-typescript** — Apache-2.0, 821 stars, last push 03/10/2026; official TypeScript client for the Cloudflare API, candidate for the DNS snapshot and record update calls. Files not opened this run; verdict: adopt candidate pending a read of its DNS records module — https://github.com/cloudflare/cloudflare-typescript [VERIFIED]

## Failure modes

| Failure | Detection | What the client sees | Recovery | Owner |
|---|---|---|---|---|
| YouTube upload goes public before checkpoint (adapter default `public`, `lib/social/youtube-service.ts:757`) | AT-12-04 unit test; verifier compares observed vs planned privacy | Nothing public; if it happened: "Your video was briefly public; it is now unlisted" | Set privacy explicitly; verifier flips to planned value and alerts | Synthex builder; operator |
| TikTok app still unaudited | creator info lacks public options; `privacy_level_option_mismatch` | "Private only until TikTok approves our app" | Post SELF_ONLY or hold; founder applies for audit | Founder |
| Token expired or scope revoked | 401/403 from platform; daily connection health check | "Please reconnect your LinkedIn page" | Pause item; reconnect link; never use another account | Client |
| Quota exhausted (YouTube 100 inserts, IG 100 posts/24 h, Cloudflare 1,200/5 min) | budget counter before call; `quotaExceeded` or 429 | "Moved to 7:00am tomorrow because of a YouTube daily limit" | Reschedule; request quota extension (founder) | Synthex; founder |
| Instagram container ERROR or EXPIRED | status poll | "Instagram rejected the video: too long. We're fixing it." | Transcode once then human | Synthex; operator |
| Deploy READY but live check fails | verifier against deployment URL | "We kept your old site live while we fix an issue" | Do not promote, or roll back to `rollbackTarget` | Synthex (auto) |
| DNS propagation slow or wrong record | verifier queries authoritative and public resolvers | "Your new site is going live; some visitors still see the old one for up to an hour" | Keep old origin running; roll back from `dns_snapshot` if checks fail | Operator |
| Redirect chain, loop or 404 target | `redirect_map_report` before and after cut-over | Nothing before cut-over (blocked); after: "Fixing 3 old links" | Fix map; re-validate; redeploy | Synthex |
| Partial multi-network success | per-item receipts | Per-network badges, one plain failure row | Retry the failed item only | Synthex |
| Duplicate publish after timeout | idempotency key read-back; two IDs for one item | "We removed a duplicate post" (only if one went out) | Read back before retry; operator deletes duplicate | Operator |
| WordPress post published instead of draft (default `publish`) | verifier reads `status` | Post visible early | Set status explicitly; revert to draft | Synthex |
| Client password requested or stored | secret-pattern scan; code review | Never asked for a password | Remove; rotate; switch to OAuth/App Password | Founder |

## KPIs

| Metric | Definition | Target (state if assumed) | Where measured |
|---|---|---|---|
| Verified delivery rate | items with `delivery.verified` / items scheduled, per week | at least 98% (assumed) | `cc_task_events` |
| False "live" | items shown live without a `delivery_receipt` | 0 (hard) | Nexus portal vs receipts audit |
| Time to receipt | scheduled time to `delivery.verified` | p95 under 10 min social/CMS, 30 min website (assumed) | event timestamps |
| Redirect integrity | old URLs passing single-hop 301/308 to 200 | 100% before cut-over | `redirect_map_report` |
| Organic traffic retained after migration | Search Console clicks 28 days after vs 28 days before | at least 90% (assumed) | client's Search Console (CJ-13) |
| Unplanned visibility | uploads observed with a privacy wider than planned | 0 (hard) | verifier |
| Client metric: CARSI paid enrolments / RestoreAssist trial sign-ups attributed to delivered items | conversions with UTM or landing page matching a `delivery_receipt` URL, 30 days | baseline first; candidate only, not decided | client analytics via CJ-13 |
| Reconnect latency | token failure to client reconnect | median under 24 h (assumed) | `destination_connection` |

## Australian legal specifics

Not legal advice; items marked "counsel" need a lawyer.

- **Privacy Act 1988 / APPs** — delivery touches personal information in connected-account identities, courier addresses and any end-customer data on a migrated website (forms, mailing lists). APP 11 (security) applies to stored tokens and hand-over zips; APP 6 limits use to the job. https://www.oaic.gov.au/privacy/australian-privacy-principles [UNCONFIRMED] (the OAIC overview read on 22/10/2026 does not describe APP 6 or APP 11 individually)
- **Notifiable Data Breaches** — a leaked client token or hand-over bundle containing personal information may be an eligible data breach; the response plan should name who assesses within 30 days. https://www.oaic.gov.au/privacy/notifiable-data-breaches [UNCONFIRMED] (the page read on 22/10/2026 does not state the 30 days)
- **Spam Act 2003** — publishing posts is not email, but any CJ-12 step that sends commercial email or SMS for the client (launch announcements) needs consent, sender identification and unsubscribe. https://www.acma.gov.au/spam [UNCONFIRMED] (ACMA page timed out on 22/10/2026)
- **Australian Consumer Law** — services must be delivered with due care and skill and fit for purpose; a migration that loses traffic through broken redirects is the kind of failure to evidence against. ACCC consumer guarantees page was not reachable this run (HTTP 403). Counsel: limitation clauses in the service terms. [UNCONFIRMED] (ACCC page not reached)
- **Copyright Act 1968** — the hand-over pack must state who owns deliverables and pass on licences for fonts, music and stock (none used under the real-images rule) and the client's own photos. Counsel: assignment versus licence wording. https://www.ag.gov.au/rights-and-protections/copyright [UNCONFIRMED] (AG page timed out on 22/10/2026)
- **Acting in the client's name** — publishing on the client's pages relies on the client's authority; record the written consent (R-12-02, R-12-03). Platform terms (YouTube, Meta, TikTok, LinkedIn) also bind Unite Group as the developer; audits and app reviews are founder decisions. [UNCONFIRMED] (platform terms not read this run)

## Test pack

- **Test website (old)**: a WordPress site on a staging host with about 50 published URLs, including seeded chain, loop and 404 cases, a sitemap, and a contact form. Needs an Application Password for a test user. Used by AT-12-07, 08, 13, 14.
- **Test website (new)**: a Vercel project on a free Hobby test team with two deployments (good, and one with a deliberately broken form) and a test domain. Used by AT-12-09, 10.
- **Test Cloudflare zone**: a spare domain on a free plan with one DNS-only A record (TTL 3600) and one proxied CNAME; a scoped API token for that zone only. Used by AT-12-11, 12.
- **Test YouTube channel**: a brand channel owned by a Unite Group test Google account, linked to a test Google Cloud project with its own quota. Every upload unlisted or private. Used by AT-12-04, 05, 16, 22. Human: first OAuth grant.
- **Test social accounts**: a test Facebook Page plus Instagram professional account, a LinkedIn test company page with one admin and one non-admin member, and a TikTok sandbox or test account. Used by AT-12-02, 06, 15, 17, 18. Human: OAuth grants and Meta/LinkedIn/TikTok developer-app setup (founder).
- **Test file share**: a Google Drive test folder and a logged-out browser profile. Used by AT-12-19.
- **Seeded records**: a `cc_tasks` job with approval at revision 3 and an artefact at revision 4 (AT-12-01); a job with standing consent and three queued posts (AT-12-03); a media item without owned-reference lineage (AT-12-20); a planted fake secret string for the scan (AT-12-23).
- **Synthetic personas (fictional)**: "Harbourside Carpet Care" (sole trader, Wollongong, owner "Jo Tester", a fictional ABN that is expected to fail ABR lookup, phone 0491 570 006 believed to be in ACMA's reserved fictional range: confirm before use) needing a WordPress migration; "Coastal Restoration Co" (company, fictional) needing YouTube plus three social posts; "Northside Training Academy" (fictional) needing a Vercel site cut-over and file hand-back.
- **Tests needing a human**: AT-12-02 (client confirms), AT-12-12 (operator watches the cut-over), AT-12-18 (member roles set up), AT-12-21 (operator take-down task), any first OAuth grant.

## Sources

1. https://vercel.com/docs/rest-api/deployments/create-a-new-deployment.md
2. https://vercel.com/docs/rest-api/projects/point-production-traffic-to-a-given-deployment.md
3. https://vercel.com/docs/rest-api/projects/point-production-traffic-to-a-previous-production-deployment-by-id.md
4. https://vercel.com/docs/rest-api/projects/add-a-domain-to-a-project.md
5. https://vercel.com/docs/instant-rollback
6. https://vercel.com/docs/limits
7. https://developers.cloudflare.com/fundamentals/api/reference/limits/
8. https://developers.cloudflare.com/dns/manage-dns-records/reference/ttl/
9. https://developers.google.com/search/docs/crawling-indexing/site-move-with-url-changes
10. https://support.google.com/webmasters/answer/9370220?hl=en
11. https://developers.google.com/search/docs/crawling-indexing/301-redirects
12. https://developer.wordpress.org/rest-api/reference/posts/
13. https://developer.wordpress.org/rest-api/reference/media/
14. https://developer.wordpress.org/rest-api/using-the-rest-api/authentication/
15. https://developers.google.com/youtube/v3/docs/videos/insert
16. https://developers.google.com/youtube/v3/guides/quota_and_compliance_audits
17. https://developers.google.com/youtube/v3/determine_quota_cost
18. https://developers.facebook.com/docs/instagram-platform/content-publishing/
19. https://developers.facebook.com/docs/pages-api/posts (not fetched)
20. https://developers.tiktok.com/doc/content-posting-api-reference-direct-post
21. https://developers.tiktok.com/doc/content-posting-api-get-started
22. https://learn.microsoft.com/en-us/linkedin/marketing/community-management/shares/posts-api
23. https://learn.microsoft.com/en-us/linkedin/marketing/versioning
24. https://learn.microsoft.com/en-us/linkedin/marketing/community-management/community-management-overview (not fetched)
25. https://buffer.com/pricing
26. https://www.hootsuite.com/plans
27. https://later.com/pricing/
28. https://sproutsocial.com/pricing/
29. https://vercel.com/pricing
30. https://www.netlify.com/pricing/
31. https://github.com/gitroomhq/postiz-app
32. https://github.com/gitroomhq/postiz-app/blob/main/libraries/nestjs-libraries/src/integrations/social/youtube.provider.ts
33. https://github.com/gitroomhq/postiz-app/blob/main/libraries/nestjs-libraries/src/integrations/social/tiktok.provider.ts
34. https://github.com/gitroomhq/postiz-app/blob/main/libraries/nestjs-libraries/src/integrations/social/wordpress.provider.ts
35. https://github.com/porjo/youtubeuploader/blob/master/run.go
36. https://github.com/WP-API/node-wpapi
37. https://github.com/cloudflare/cloudflare-typescript
38. https://www.oaic.gov.au/privacy/australian-privacy-principles
39. https://www.oaic.gov.au/privacy/notifiable-data-breaches
40. https://www.acma.gov.au/spam
41. https://www.ag.gov.au/rights-and-protections/copyright

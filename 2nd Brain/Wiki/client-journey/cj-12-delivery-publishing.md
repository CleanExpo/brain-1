---
title: "CJ-12 — Delivery and publishing"
type: framework
stage: "12"
owner_system: "Both"
captured: "2026-10-22"
tags: [client-journey, framework]
---

# CJ-12 — Delivery and publishing

This stage puts the approved work where the client wants it and proves it arrived. Destinations: a website deployed on the client's domain (Vercel or other hosting, DNS cut-over, or a publish into their WordPress, Shopify or Webflow), a video on their YouTube channel, posts on their social accounts, or files handed back (Google Drive or Dropbox share, a download bundle, or a physical drive by courier). Synthex executes the delivery; Nexus records what was delivered, where, when, under whose authority, and shows the client the receipt. Done means: the exact approved version (from CJ-11) is live or received at the destination, a post-delivery check has observed it there (the live URL serves the new build, the YouTube video ID exists with the agreed visibility, the post ID exists, the share link opens), and the client has a hand-over pack. A deploy call returning 200 is not done; an observed live result is. For website redesign this is the second half of Stage E (hand-over) and feeds Stage F (answer-engine-ready).

## What it looks like

1. Before any production work, during onboarding, the client connects destinations once in Nexus: "Connect your YouTube", "Connect Facebook and Instagram", "Connect LinkedIn page", "Give us access to your domain's DNS" (or "we'll send instructions to your IT person"). Each is an OAuth button on the phone; Nexus shows which are connected and which are missing.
2. After approval in CJ-11, the client gets: "Approved. Your new website goes live Thursday 24/10/2026 at 7pm AEDT (quiet time). Tap to change the time." For social and YouTube: "3 posts and 1 video scheduled. See the calendar."
3. At the scheduled time Synthex publishes. The client gets a receipt within minutes: "Your site is live at yourbusiness.com.au. Checked from Sydney at 7:04pm: new homepage showing, contact form works, SSL valid." With links and screenshots.
4. YouTube: "Your video is up as Unlisted for you to check. Tap to make it Public now, or it goes public on Friday 25/10/2026 at 9am." Thumbnail, title, description, chapters and captions are shown.
5. Social: each post shows a "Posted" badge with a link to the live post, or a plain failure ("Instagram rejected the video: too long. We're fixing it.").
6. Files: a single "Your files" page with a Drive/Dropbox share in the client's own account (ownership transferred where possible), a zip download, and an optional "send me a hard drive" request, which creates a courier job.
7. Hand-over pack (one page plus PDF): what was delivered, where it lives, logins the client owns, how to roll back, renewal dates (domain, hosting), and who to contact. Website: DNS records before and after.
8. If anything fails, the client sees it in plain words and the next step. Nothing shows "live" until it has been checked.

## How to build it

Components (Synthex unless noted):
- Destination registry (Nexus): per-client connected accounts with OAuth tokens held in a secret store, token expiry, scopes granted, and the identity that granted them. Health check per destination daily ("token valid, can still post").
- Delivery planner: from the approval record, builds a delivery plan (destination, payload, schedule, visibility, rollback step). The plan is shown to the client for confirmation when it publishes in their name.
- Publishers, one adapter per destination:
  - Website on Vercel: create deployment via REST (`POST /v13/deployments`), wait for READY, assign domain, then verify. Rollback = re-point to the previous deployment ID.
  - Website on client CMS: WordPress REST `POST /wp/v2/posts` (status `draft`, `future` or `publish`), Webflow site publish (rate limited to one publish per minute), Shopify Admin API for themes/pages.
  - DNS cut-over: Cloudflare API record create/update with lowered TTL in advance; for other registrars, a generated instruction sheet for the client's IT person. Record the before-state for rollback.
  - YouTube: Data API `videos.insert` (resumable upload) as unlisted or scheduled (`status.publishAt`), then thumbnails, captions, playlist. Track quota per Google Cloud project.
  - Social: either direct APIs (Instagram container then publish; LinkedIn Posts API for company pages; TikTok Content Posting API) or one aggregator (Ayrshare, Zernio, Upload-Post) for breadth.
  - Files: rclone to Drive/Dropbox/S3; Drive permissions API to share; a signed expiring download URL for the zip; courier job via a carrier API or a manual task for a physical drive.
- Verifier: independent of the publisher. Fetches the live URL and compares build ID or content hash; reads back the YouTube video and post IDs; opens the share link as an anonymous user. Only the verifier can mark `delivered`.
- Hand-over pack generator (Nexus): assembles the receipt, DNS before/after, ownership notes and renewal dates.

Data written: `delivery_plan`, `delivery_attempt` (destination, request ID, response, error), `delivery_receipt` (observed URL/ID, evidence screenshot, checked-at), `destination_connection` (scopes, expiry, granted-by).

Events: in `deliverable.approved` (from CJ-11). Out `delivery.scheduled`, `delivery.published`, `delivery.verified`, `delivery.failed`, `delivery.rolled_back`, `handover.sent` (Nexus starts CJ-13 on `delivery.verified`).

Which AI does what: a model writes platform metadata (YouTube title/description/chapters/tags, per-network captions and hashtags) from the approved brief, flagged for review; a model reads platform error responses and maps them to a fix or a plain-English client message; a vision model compares the live screenshot with the approved version.

Platform constraints that shape the build (from the vendors' docs):
- YouTube: default quota 10,000 units per day plus a separate allowance of 100 `videos.insert` calls a day; more needs Google's audit and quota extension form. The current `videos.insert` page says uploads from unverified projects are no longer restricted to private, while several third-party blogs still describe a "locked to private" rule for projects created after 28/07/2020; test with one real unlisted upload before relying on either.
- Instagram: professional account required; 100 API-published posts per rolling 24 hours; media must be on a publicly reachable URL at fetch time.
- TikTok: all content posted by unaudited apps is restricted to private viewing until the app passes TikTok's audit.
- LinkedIn: posting as a company page needs `w_organization_social` and the authorising member must hold an admin or content-admin role on that page.
- Webflow: one successful publish per minute per site.

Real-images rule: aggregators and schedulers (Postiz, Publer, Ayrshare and others) offer built-in AI image generation; those features must stay off. Only media approved in CJ-11 (from owned photos) is delivered.

Failure states: token expired or scope revoked (pause, ask the client to reconnect, never fall back to an operator's personal account); quota exhausted (reschedule, tell the client the new time); platform rejects media (auto-transcode once, then human); DNS propagation slow (keep old site live, keep checking); deploy READY but live check fails (auto-rollback to previous deployment, alert operator); partial multi-network success (per-network status, never a single green tick).

## Who already does it

- **Vercel REST API** — create a deployment from git or uploaded files and poll its state QUEUED to READY or ERROR; copy the explicit state machine and redeploy-by-ID rollback — https://vercel.com/docs/rest-api/reference/endpoints/deployments/create-a-new-deployment [VERIFIED]
- **Cloudflare DNS API** — create and update DNS records by API, choose proxied or DNS-only, set TTL; copy lowering TTL ahead of cut-over and storing the before-state — https://developers.cloudflare.com/dns/manage-dns-records/how-to/create-dns-records/ [VERIFIED]
- **YouTube Data API quota and audits** — 10,000 units/day default plus separate upload allowance; extra quota only after an audit; copy budgeting uploads per day per Google project and applying for the audit early — https://developers.google.com/youtube/v3/guides/quota_and_compliance_audits [VERIFIED]
- **YouTube videos.insert** — upload endpoint; current page states unverified projects are not restricted to private (contradicts older third-party guidance) — https://developers.google.com/youtube/v3/docs/videos/insert [VERIFIED]
- **Instagram content publishing (Meta)** — two-step container then publish, 100 posts per 24h, status polling (IN_PROGRESS, FINISHED, ERROR, EXPIRED); copy container status polling as the verifier step — https://developers.facebook.com/docs/instagram-platform/content-publishing/ [UNCONFIRMED]
- **TikTok Content Posting API** — creator-info query, then init and upload, then status fetch; unaudited apps post privately; copy querying the creator's allowed privacy options before each post — https://developers.tiktok.com/doc/content-posting-api-get-started [VERIFIED]
- **LinkedIn Posts API** — organic company-page posts with images, video and documents; role-gated scopes; copy checking the authoriser's page role at connect time — https://learn.microsoft.com/en-us/linkedin/marketing/community-management/shares/posts-api [VERIFIED]
- **Ayrshare** — one API for 14+ networks with per-customer profile keys, token refresh and a white-label linking page, plus an MCP server; copy the per-client profile key model so tokens are isolated per client — https://www.ayrshare.com/ [VERIFIED]
- **Zernio (getlate.dev now redirects here)** — developer REST API and hosted MCP for 16 social platforms, priced per connected account; copy per-account pricing as a cost model to compare against direct APIs — https://zernio.com/ [UNCONFIRMED]
- **Upload-Post** — one API to post video and media to 22 platforms, with per-platform transcoding; copy auto-reformatting per network — https://www.upload-post.com/ [UNCONFIRMED]
- **Buffer API** — current developer API aimed at agents and automation, some features marked experimental — https://developers.buffer.com/ [VERIFIED]
- **Webflow Data API site publish** — publish a whole site or one page to chosen domains, one publish per minute — https://developers.webflow.com/data/reference/sites/publish [VERIFIED]
- **WordPress REST API** — create posts with status draft, future, publish, pending or private; copy publishing as `future` with a date so the client can still cancel — https://developer.wordpress.org/rest-api/reference/posts/ [VERIFIED]
- **Google Drive API sharing** — share files and folders by creating permissions (reader, commenter, writer, owner) with optional expiry; copy expiring reader links for bundles — https://developers.google.com/workspace/drive/api/guides/manage-sharing [VERIFIED]
- **Publer** — social scheduling with client workspaces and approvals; site could not be fetched (redirect loop) — https://publer.com/ [UNCONFIRMED]

## Open-source candidates

- **gitroomhq/postiz-app** — self-hosted social scheduler with public API, webhooks and MCP for agents; 30+ channels per its site — AGPL-3.0 (risk: network use of a modified copy obliges source release; earlier versions were Apache-2.0, so the licence has changed), 37,536 stars, last push 2026-10-21 — https://github.com/gitroomhq/postiz-app [VERIFIED]
- **inovector/mixpost** — self-hosted Buffer alternative (Laravel) to schedule and publish — MIT for this repo (paid Pro editions exist), 3,845 stars, last push 2026-03-16 (slower activity) — https://github.com/inovector/mixpost [VERIFIED]
- **rclone/rclone** — copy/sync deliverables to Google Drive, Dropbox, S3, OneDrive and more from one CLI — MIT, 60,459 stars, last push 2026-10-20 — https://github.com/rclone/rclone [VERIFIED]
- **porjo/youtubeuploader** — scripted YouTube uploads with metadata, a small reference for the upload adapter — Apache-2.0, 889 stars, last push 2026-08-07 — https://github.com/porjo/youtubeuploader [VERIFIED]
- **tokland/youtube-upload** — older command-line YouTube uploader — no licence file (all rights reserved by default: do not reuse code), 2,191 stars, last push 2024-04-25 — https://github.com/tokland/youtube-upload [VERIFIED]
- **cloudflare/cloudflare-typescript** — official TypeScript client for the Cloudflare API, for DNS cut-over automation — Apache-2.0, 821 stars, last push 2026-10-03 — https://github.com/cloudflare/cloudflare-typescript [VERIFIED]
- **Postiz project site** — confirms the AGPL-3.0 licence and that self-hosting means handling each social network's developer app approvals yourself — https://postiz.com/ [VERIFIED]

## Community signals

- On the Postiz Show HN thread a commenter noted X/Twitter was not supported at the time, and install docs still used the old Gitroom name; platform coverage changes fast, so check per network — https://news.ycombinator.com/item?id=41402138 [VERIFIED]
- HN commenters on self-hosting Postiz report it needs around 2 GB RAM and many services to maintain — https://news.ycombinator.com/item?id=42769275 [UNCONFIRMED]
- Third-party developer guides still state that uploads from unaudited YouTube API projects are locked to private and that quota and the private lock are separate systems; conflicts with the current Google page, so test before relying on it — https://www.upload-post.com/youtube-api/ [UNCONFIRMED]
- Reddit and Stack Overflow could not be searched in this run (blocked to the research agent); practitioner experience of YouTube and TikTok audits is missing.

## What we have

- S publish queue with safety checks and a `publish-scheduled` cron; S YouTube uploader called from the video pipeline. [UNCONFIRMED]
- U social publisher (Facebook, Instagram, LinkedIn, TikTok, YouTube) with a cron; a duplicate U YouTube uploader is unused. [UNCONFIRMED]
- No website deploy to the client's hosting and no file hand-back in either repo; Synthex's only `api.vercel.com` use is in GBP OAuth refresh. [VERIFIED]

Read from Synthex `3f399d12c` and Unite-Group `origin/main` `e4d92d8ff` on 22/10/2026 by a read-only inventory agent; lines marked [VERIFIED] were re-checked by the coordinator with grep, the rest are [UNCONFIRMED]. Full list: [[cj-gap-register]].

## Gap

Social and YouTube publishing exist (twice, once per repo). Missing: website deploy to the client's hosting, DNS cut-over, and file hand-back. [INFERENCE] (from the What we have list above and this note's research)

## Voice angle

- "Put it live." The client says to the Nexus voice agent (Vapi, Retell AI or ElevenLabs Agents over Twilio, or the Nexus app's in-app voice): "Can the new site go live tonight?" The agent reads back the delivery plan ("Your new site will replace the current one at 7pm. Your three Facebook posts go out Monday, Wednesday, Friday at 8am.") and sends a confirm link. Publishing happens only after the tap.
- "Where is it?" "Is my video up yet?" The agent answers from `delivery_receipt` only (observed state), never from the schedule: "It's on YouTube as Unlisted since 4:12pm; it goes Public tomorrow at 9."
- "Send me the files." The agent texts the Drive link or asks for a postal address for a physical drive, then confirms the courier tracking number.
- "Stop!" A spoken cancel or "take it down" is accepted immediately for scheduled items (cancel is safe), then confirmed by text.

## Human checkpoint

- **Connecting accounts: client.** OAuth to YouTube, Meta, LinkedIn, TikTok, domain registrar and DNS must be granted by the account owner. Identity and authority; cannot be automated by us.
- **First publish in the client's name on each destination: client confirms the plan.** Publishing to their domain, channel or page is acting in their name. Later automation guard: a standing, written, revocable consent per destination and content type (for example "recurring social posts from the approved calendar") recorded in Nexus, with every post still gated on CJ-11 approval.
- **DNS cut-over and domain changes: operator** watches the cut-over window with rollback ready; registrar ownership stays with the client. Could be automated for Cloudflare-hosted zones with the stored before-state and an automatic rollback on failed live checks, but not for registrar or nameserver changes.
- **YouTube and TikTok API audits, Meta app review: founder.** These are Unite Group's developer identities and compliance attestations with Google, TikTok and Meta.
- **Choosing an aggregator or paid API plan: founder.** New direct cost; per-account pricing grows with clients.
- **Physical drive by courier: operator.** Handling, encryption and the client's postal address (personal information under the Privacy Act 1988).
- **Rollback after a bad live check: automatic for Vercel deployments; operator for CMS, DNS and social deletions.** Deleting a public post is irreversible and visible.
- Safe to automate now: scheduling within an approved plan, uploading as unlisted/private/draft, transcoding, verification checks, receipts and hand-over pack generation, file sharing to the client's verified email.

## Sources

1. https://vercel.com/docs/rest-api/reference/endpoints/deployments/create-a-new-deployment
2. https://developers.cloudflare.com/dns/manage-dns-records/how-to/create-dns-records/
3. https://developers.google.com/youtube/v3/guides/quota_and_compliance_audits
4. https://developers.google.com/youtube/v3/docs/videos/insert
5. https://developers.facebook.com/docs/instagram-platform/content-publishing/
6. https://developers.tiktok.com/doc/content-posting-api-get-started
7. https://learn.microsoft.com/en-us/linkedin/marketing/community-management/shares/posts-api
8. https://www.ayrshare.com/
9. https://zernio.com/ (getlate.dev redirects here)
10. https://www.upload-post.com/
11. https://developers.buffer.com/
12. https://developers.webflow.com/data/reference/sites/publish
13. https://developer.wordpress.org/rest-api/reference/posts/
14. https://developers.google.com/workspace/drive/api/guides/manage-sharing
15. https://publer.com/ (not reachable: redirect loop)
16. https://postiz.com/
17. https://github.com/gitroomhq/postiz-app
18. https://github.com/inovector/mixpost
19. https://github.com/rclone/rclone
20. https://github.com/porjo/youtubeuploader
21. https://github.com/tokland/youtube-upload
22. https://github.com/cloudflare/cloudflare-typescript
23. https://news.ycombinator.com/item?id=41402138
24. https://news.ycombinator.com/item?id=42769275
25. https://www.upload-post.com/youtube-api/

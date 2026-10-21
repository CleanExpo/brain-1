---
title: "SL-09 — Social media"
type: service
service: "social-media"
captured: "2026-10-22"
tags: [service-library, social-media]
---

# SL-09 — Social media

Links: [[service-library]] · [[client-journey-map]] · related services [[sl-08-content-marketing]] · [[sl-10-video-youtube-seo]] · [[sl-11-paid-media]] · [[sl-15-reputation-reviews]] · [[sl-14-analytics-attribution]]
Social media covers organic publishing and community management on Facebook, Instagram, Threads, LinkedIn, TikTok, X, Pinterest and YouTube for each group business. That means native posts built to each platform's published ranking signals, published through official APIs within their audit rules, comment and message handling, correct AI labels, and correct paid-partnership disclosure. It matters because these platforms are where restoration trades, carpet cleaners and course prospects look for proof of work. Their rules (AI labels, API audits, automation limits) are where an unattended agent can most easily get an account restricted. Candidate client metric: CARSI paid enrolments and RestoreAssist trial sign-ups attributed to social UTMs; enquiries, calls and bookings from profile links for DR, NRPG and CCW.
Prior leads (Tier 3, not proof): [[social-media-researcher-platform-stack-2026-05-19]] (refresh official docs every session), [[content-automation-blotato-higgsfield-zubair-2026-07-08b-ingest]] (brand-voice file driving per-platform formatting).

## What good looks like
- Meta ranks by predicted value per person: it considers "thousands of “signals”" and orders posts by a "relevance score". Near-duplicate posts are measurable: one listed signal is "The percentage of identical content between this post and other posts". Post native, not identical copies — https://transparency.meta.com/features/ranking-and-content/ [UNCONFIRMED]
- Instagram Reels are ranked on saves, shares and comments, and reposted or watermarked clips are pushed down: Instagram makes less visible "reels that have already been posted on Instagram" and "low-resolution or watermarked reels". Export clean, original masters per platform — https://about.instagram.com/blog/announcements/instagram-ranking-explained [UNCONFIRMED]
- Realistic AI video or audio on Meta must carry the AI label: Meta will "require people to use this disclosure and label tool" for photorealistic video or realistic-sounding audio and "may apply penalties if they fail to do so" — https://about.fb.com/news/2024/02/labeling-ai-generated-images-on-facebook-instagram-and-threads/ [VERIFIED]
- TikTok requires labels on realistic AI content and reads C2PA: "We also require creators to label all AI-generated content that contains realistic images, audio and video". TikTok may auto-label content with Content Credentials — https://www.tiktok.com/support/faq_detail?id=7636670084747893268 [UNCONFIRMED]
- LinkedIn bans undisclosed synthetic media and engagement pods: "Do not share synthetic or manipulated media that depicts a person saying something they did not say" without disclosure, and "Don't do things to artificially increase engagement with your content" — https://www.linkedin.com/legal/professional-community-policies [VERIFIED]
- X automation must not duplicate: "You may not post duplicative or substantially similar posts on one account or over multiple accounts you operate". Automated posting about trending topics is banned, and scripting the website risks "permanent suspension" — https://help.x.com/en/rules-and-policies/x-automation [VERIFIED]
- Pinterest creative is vertical 2:3 with clear branding: "We recommend using a 2:3 aspect ratio, or 1000 x 1500 pixels". Logo or brand name "clearly visible", and Pin titles where "The first 40 are most likely to show" — https://business.pinterest.com/creative-best-practices/ [VERIFIED]
- YouTube sponsored content must use the paid promotion setting: creators "have to let YouTube know by selecting the paid promotion button", which adds a disclosure label — https://support.google.com/youtube/answer/154235 [VERIFIED]
- Australian law applies to every post, paid or organic, including influencer posts: ACL rules cover "social media posts that a business offers incentives to influencers to make" — https://www.accc.gov.au/business/advertising-and-promotions/social-media-promotions [UNCONFIRMED]
- The business owns its comment section: "Businesses are also responsible for comments and posts that others make on their social media pages which are false or likely to mislead". Publish house rules, block repeat offenders, and remove rather than reply where the post misleads — https://www.accc.gov.au/business/advertising-and-promotions/social-media-promotions [UNCONFIRMED]
- Influencer content must be real experience: the ACCC example of a paid influencer who "has never actually been to the resort" is "likely to be false, misleading or deceptive" — https://www.accc.gov.au/business/advertising-and-promotions/social-media-promotions [UNCONFIRMED]
- Sponsored posts must be clearly marked as ads: AANA Code 2.7 "Advertising shall be clearly distinguishable as such", applied by Ad Standards to influencer posts — https://aana.com.au/code-of-ethics/ [VERIFIED]

## How Synthex produces it
1. **Inputs:** platform connections from [[cj-04-access-connections]] (OAuth through `app/api/auth/oauth/[platform]/route.ts`, providers in `lib/oauth/providers/`), brand-voice file and approved facts from [[cj-08-creative-direction]], source pieces from [[sl-08-content-marketing]] and [[sl-10-video-youtube-seo]].
2. **Platform research:** `algorithm-knowledge-base` and the `social-media-researcher` lens; refresh official docs every session, never from memory.
3. **Adapt per platform:** `platform-content-adaptor` produces native cuts; `shortform-instagram`, `shortform-tiktok`, `shortform-linkedin`, `shortform-facebook` and `shortform-youtube-shorts` hold format rules; `lib/video/social-derivation.ts` derives video cuts; `platform-content-optimiser` scores each cut.
4. **Visuals:** only `generateImage()` / `generate_video` (real-images-only). Each asset records whether it is realistic AI-altered, which drives the platform AI label.
5. **Calendar and gates:** `lib/calendar/*` schedules; `lib/publish/safetyChecks.ts` (live mode, approved slot, campaign authority manifest, token validity, cold start) must pass; `lib/marketing-agency/publish-gate.ts` blocks unapproved claims.
6. **Publish:** `lib/publish/publishQueue.ts` with adapters in `lib/publish/platformAdapters/` (facebook, instagram, threads, linkedin, tiktok, twitter, youtube); Meta Graph version pinned in `lib/social/meta-graph-version.ts`.
7. **Community management:** `lib/social/mention-fetcher.ts` pulls comments and mentions. An agent classifies them (question, complaint, spam, misleading claim) and drafts replies from approved facts. Humans approve anything about prices, complaints or claims.
8. **Measure:** platform insights through `lib/queue/workers/analytics-worker.ts`, plus UTMs into [[sl-14-analytics-attribution]].

## Automation and agents
- **Unattended:** research refresh, per-platform adaptation, scoring, scheduling within approved slots, spam and abuse filtering, comment triage, reply drafting, metric pulls, AI-label and partnership flag setting from asset metadata.
- **Human required:** first approval of each campaign and any claim (ACL); publishing in the business's name until a calendar is approved in live mode; replies to complaints, pricing or safety questions; all influencer or creator deals (contracts, payment, disclosure briefing); API app audits and reviews (a founder-held developer account).
- **Cadence:** posting per the agreed calendar; comment triage at least daily, with a 24-hour human service level for escalations; platform-rule refresh weekly and before every new platform launch.

## Tools and APIs
- **Instagram Graph API (content publishing)** — feed, reels, carousels (up to 20 items) and stories; scopes `instagram_business_content_publish` or `instagram_content_publish`; "limited to 100 API-published posts within a 24-hour moving period"; "JPEG is the only image format supported"; shopping tags and filters not supported; free — https://developers.facebook.com/docs/instagram-platform/content-publishing [UNCONFIRMED]
- **TikTok Content Posting API** — direct post or draft upload; "All content posted by unaudited clients will be restricted to private viewing mode" until an audit passes; 6 requests per minute per user token; `post_info.is_aigc` applies the AI-generated label; `brand_content_toggle` / `brand_organic_toggle` handle commercial disclosure; free — https://developers.tiktok.com/doc/content-posting-api-get-started and https://developers.tiktok.com/doc/content-posting-api-reference-direct-post [VERIFIED]
- **LinkedIn Posts API (Community Management API)** — organisation posts need `w_organization_social` and an ADMINISTRATOR or CONTENT_ADMIN page role; `Linkedin-Version` header required; Marketing version 202511 sunsets 16/11/2026 — https://learn.microsoft.com/en-us/linkedin/marketing/community-management/shares/posts-api [VERIFIED]
- **LinkedIn Community Management API access** — "Vetted Product with development and standard tiers"; Development tier is 500 requests per app and 100 per member; Standard needs a screencast per use case; `r_member_social` is closed — https://learn.microsoft.com/en-us/linkedin/marketing/community-management/community-management-overview [VERIFIED]
- **Pinterest API v5** — "all Pins and Boards created with Trial access are only visible to their creator as Sandbox entities"; Standard access needs a video of the OAuth flow — https://developers.pinterest.com/docs/key-concepts/access-tiers/ [VERIFIED]
- **X API v2** — automated posting governed by the automation rules above; paid tiers (current price not checked this run) — https://help.x.com/en/rules-and-policies/x-automation [UNCONFIRMED]
- **Meta Branded Content tool / paid partnership label** — required for paid creator posts on Facebook and Instagram; the help page could not be fetched this run — https://www.facebook.com/business/help/788160621327601 [UNCONFIRMED]

## Open-source candidates
- **gitroomhq/postiz-app** — self-hosted multi-platform scheduler; a reference for adapter coverage and approval flow — AGPL-3.0 (network copyleft, so reference only, do not embed), 37,537 stars, pushed 21/10/2026 — https://github.com/gitroomhq/postiz-app [VERIFIED]
- **inovector/mixpost** — self-hosted social scheduling (Laravel) — MIT, 3,845 stars, pushed 16/03/2026 — https://github.com/inovector/mixpost [VERIFIED]

## What we have
- `lib/social` posting for Twitter/X, LinkedIn, Facebook, Instagram, Threads, TikTok, Pinterest, Reddit and YouTube, with the `publish-scheduled` cron; post-metric ingest and follower snapshots. Unite-Group has a second publisher. [UNCONFIRMED]

Inventory of Synthex `3f399d12c` and Unite-Group `origin/main` `e4d92d8ff` (22/10/2026, read-only agent). "Wired" means a route or cron imports it, not that it works with live credentials.

## Gap
Posting exists twice (both repos); pick one publisher and add per-platform AI-content labelling. [INFERENCE] (from What we have and this note's research)

## KPIs and tests
**KPIs**
- Enquiries, trial sign-ups and enrolments from social UTMs — GA4 / [[sl-14-analytics-attribution]], monthly.
- Saves + shares + comments per 1,000 reach, per platform — platform insights APIs, weekly.
- Reels/TikTok average watch time and completion — platform insights, weekly.
- Median first response to comments and messages; share of escalations closed within 24 hours — Synthex mention log, weekly.
- Publish success rate (queued vs live) and API errors — publish queue, daily.

**Automated QA tests ([[cj-10-quality-assurance]])**
- AI-label test: any asset whose provenance says realistic AI generation or alteration must have the platform flag set (TikTok `is_aigc=true`, YouTube `containsSyntheticMedia=true`, Meta AI label), or the post is blocked.
- Partnership test: any post with a commercial relationship carries the platform paid-partnership toggle and a clear "ad" or "paid partnership" disclosure — pass/fail.
- Duplicate test: no two posts in a 14-day window are identical across the group's X accounts or the same account (X automation rules); Instagram/TikTok masters have no third-party watermark.
- Format test: per-platform spec (Pinterest 2:3, Reels/TikTok 9:16, Instagram JPEG, carousel 20 items or fewer).
- Claims test: zero unsourced claims (campaign authority manifest).
- Rate test: scheduled Instagram API posts per account stay well under 100 per 24 hours; TikTok calls stay under 6 per minute per token.
- Audit-state test: before going live on TikTok or Pinterest, confirm the app is audited or on Standard access, or the post will be private or sandbox-only. A private post must report "not live", never success.

## Where it plugs into the journey
- [[cj-04-access-connections]] connects each platform account and checks scopes and page roles.
- [[cj-05-analysis-initial-review]] audits current profiles, cadence and engagement.
- [[cj-08-creative-direction]] locks voice and owned photo sets.
- [[cj-09-production]] adapts and schedules.
- [[cj-10-quality-assurance]] runs the AI-label, partnership, duplicate, format and claims tests.
- [[cj-11-client-review-revisions]] approves the calendar and sensitive replies.
- [[cj-12-delivery-publishing]] publishes through the official APIs.
- [[cj-13-reporting-retention]] reports engagement and attributed conversions.
- [[cj-x2-client-portal-notifications]] routes escalated comments to a human.
- [[cj-x4-privacy-consent-cost]] covers tokens, personal data in messages and API spend.

## Compliance and risks
- **Code finding (22/10/2026, [INFERENCE] from reading `lib/social/tiktok-service.ts` lines 575–581 and `lib/video/youtube-uploader.ts` line 183):** the TikTok `post_info` sends no `is_aigc` or `brand_content_toggle`, and the YouTube upload `status` sends no `containsSyntheticMedia`. AI labelling and paid-partnership disclosure are therefore not enforced in code on those two adapters. The search covered those files only.
- **ACL:** posts, paid posts, influencer posts and third-party comments on the business's pages are all in scope — https://www.accc.gov.au/business/advertising-and-promotions/social-media-promotions
- **AANA Code 2.7 and Ad Standards:** undisclosed influencer posts with a commercial link have been upheld as breaches — https://aana.com.au/code-of-ethics/
- **Platform penalties:** missing AI labels (Meta, TikTok, YouTube), duplicate automation (X), fake engagement (LinkedIn) and misleading thumbnails (YouTube spam policy) — https://support.google.com/youtube/answer/2801973
- **Spam Act:** direct messages sent at scale count as commercial electronic messages; see [[sl-12-email-sms]] for consent.
- **Real-images-only:** realistic AI edits of real staff or customers need consent and a label; never generate a person saying what they did not say.
- **Licence:** Postiz is AGPL-3.0; embedding it in Synthex would carry network copyleft obligations.

## Sources
1. https://transparency.meta.com/features/ranking-and-content/
2. https://about.instagram.com/blog/announcements/instagram-ranking-explained
3. https://about.fb.com/news/2024/02/labeling-ai-generated-images-on-facebook-instagram-and-threads/
4. https://about.fb.com/news/2024/04/metas-approach-to-labeling-ai-generated-content-and-manipulated-media/
5. https://www.tiktok.com/support/faq_detail?id=7636670084747893268
6. https://www.linkedin.com/legal/professional-community-policies
7. https://help.x.com/en/rules-and-policies/x-automation
8. https://business.pinterest.com/creative-best-practices/
9. https://support.google.com/youtube/answer/154235
10. https://support.google.com/youtube/answer/2801973
11. https://www.accc.gov.au/business/advertising-and-promotions/social-media-promotions
12. https://aana.com.au/code-of-ethics/
13. https://developers.facebook.com/docs/instagram-platform/content-publishing
14. https://developers.tiktok.com/doc/content-posting-api-get-started
15. https://developers.tiktok.com/doc/content-posting-api-reference-direct-post
16. https://learn.microsoft.com/en-us/linkedin/marketing/community-management/shares/posts-api
17. https://learn.microsoft.com/en-us/linkedin/marketing/community-management/community-management-overview
18. https://developers.pinterest.com/docs/key-concepts/access-tiers/
19. https://www.facebook.com/business/help/788160621327601
20. https://github.com/gitroomhq/postiz-app
21. https://github.com/inovector/mixpost

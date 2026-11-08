---
type: wiki
updated: 2026-10-24
---

# Website connections: socials, consoles, Bing and indexing (research, 23/10/2026)

Research for the new public Unite-Group website (Next.js 16 and Supabase on Vercel, `apps/web` in CleanExpo/Unite-Group). It answers one question: what can the site be wired to on day one, what needs a founder click or a platform review, and what does the estate already hold. Nothing was changed in any repository, no connector was linked and no money was spent.

## What this means for the Unite-Group landing page

1. Day one needs no app review and, as far as the sources show, no new spend: Search Console, Bing Webmaster (imported from Search Console), IndexNow, GA4 beside the Vercel Analytics already installed, and honest Open Graph, canonical and Organization structured data.
2. The estate already holds code for Search Console, GA4, Meta, LinkedIn, TikTok and YouTube, but the files read show none of it switched on: the Search Console and GA4 clients have no importer, the Google consent list has no `webmasters` or `analytics` scope (so F2's one click would not switch them on as the code stands), and F6 says the social app secrets are missing. No production system was probed.
3. The public SEO surface still describes a private CRM (root metadata, `robots.txt`, `sitemap.xml`, `llms.txt`), so it needs rewriting before any console is told about the site. The CSP also lists no Google collection or YouTube hosts (inferred from the directive lists, not browser-tested), so both need work before the tags go on.
4. Posting to social is the slow lane: Meta, LinkedIn, TikTok and Pinterest gate posting for other people's accounts behind reviews whose length they do not state (Pinterest says only that requests are "reviewed regularly" and asks for "a few days" before following up), and X is pay-per-use where a post with a link costs $0.200 against $0.015 for plain text.
5. Recommendation: wire the read side (consoles and analytics) directly now; for posting, try Composio's $0 Hobby connections first (the estate default), keep the built connectors as the fallback, and buy no posting aggregator until both are shown to fail.

## How to read this page

- Each `Grounded <date>:` line is a fact opened in a primary source on that date, with the source's own date in brackets. "no date shown" means the page carries none. Lines labelled `Grounded 2026-10-24` were added or corrected in a next-day verification pass that re-opened the sources: the first draft (23/10) was written after a context reset from a lossy summary, and that pass re-checked or removed what the summary could not support. The frontmatter date stays 2026-10-23 as briefed.
- UNVERIFIED means no primary source was opened for it today. "Model knowledge, unverified" means it comes from memory.
- Prices are as printed on each vendor page. Most pages do not name a currency, so treat "$" as an unconfirmed currency (probably USD, model knowledge, unverified).
- Estate facts were read in the read-only repo copy `/Users/phillmcgurk/.claude-worktrees/Unite-Group-nexus-brand` on branch `feat/nexus-brand-assets`, ref `a3e576e6ebe56af39e0aeb3e1073bccdc23eaa63`. The ref was read from the git ref file with a file read (no git command run) and re-read on 24/10 from `/Users/phillmcgurk/Unite-Group/.git/refs/heads/feat/nexus-brand-assets`; the worktree's `HEAD` file (`/Users/phillmcgurk/Unite-Group/.git/worktrees/Unite-Group-nexus-brand/HEAD`) names that branch. Whether the working tree had uncommitted changes was not checked, so a file on disk may differ from that ref.
- The Exa lane returned a 401 error in this session although `connections.md` lists Exa as HEALTHY (`/Users/phillmcgurk/.claude/skills/library/connections.md:19`). All web evidence here came from WebSearch and WebFetch.

## 1. Search and analytics consoles

| Platform | What it gives the site | API status and cost, 2026 | In the estate, and the gap |
|---|---|---|---|
| Google Search Console API | Queries, clicks, impressions and position by page; URL Inspection (is this URL indexed); sitemap status (sitemap calls: model knowledge, unverified) | No fee shown on the limits page (model knowledge: free). OAuth user consent; service account UNVERIFIED. Search Analytics 1,200 QPM per site and per user, 30,000,000 QPD per project; URL Inspection 2,000 QPD and 600 QPM per site | Client `google-search-console.ts` (v3 API; list sites plus search-analytics reports) with no importer. Consent has no `webmasters` scope. `GSC_PROPERTY_ID` is only checked by the health route |
| Bing Webmaster Tools and API | Bing index and search data; URL and sitemap submission; AI Performance report | Portal free and API key from the portal (both model knowledge, unverified). Bing's 2019 post says up to 10,000 URLs a day with 500 URLs per batch, and a note added in 11/2025 recommends IndexNow as the primary method; today's quota UNVERIFIED. AI Performance is a public preview announced 10/02/2026 and the post mentions no API | Nothing in code. Composio has a Bing Webmaster Tools toolkit (13 tools, count read on 23/10) |
| IndexNow | Tells Bing, Yandex, Naver, Seznam, Yep and Amazon the moment a URL changes. Google is not listed among the endpoints | Free (model knowledge, unverified). Key file at the site root; up to 10,000 URLs per POST; no guarantee of indexing | Nothing. Needs a key file in `public/` and a ping on publish |
| GA4 Data and Admin APIs | Traffic, channels, landing pages, conversions (Data); create properties and data streams in code (Admin) | No fee shown (model knowledge: free). Data API per standard property: 200,000 core tokens a day, 40,000 an hour, 10 concurrent. OAuth or service account | Client `google-analytics.ts` with no importer. Consent has no `analytics.readonly`. No GA4 tag on the site. `GA4_PROPERTY_ID` is only checked by the health route |
| Google Indexing API | Nothing for a landing page | Only for JobPosting pages and BroadcastEvent inside VideoObject | Not applicable. Do not build it |

Grounded 2026-10-23: Search Console API limits are Search Analytics 1,200 QPM per site and per user, 40,000 QPM and 30,000,000 QPD per project, and URL Inspection 2000 QPD and 600 QPM per site — https://developers.google.com/webmaster-tools/limits (2025-08-28)
Grounded 2026-10-23: the estate's Search Console and GA4 clients have no importer; a grep of `apps/web/src` (`*.ts`, `*.tsx`) for `integrations/google-search-console`, `integrations/google-analytics` and `./google-search-console|./google-analytics` returned nothing outside the modules, and the same style of grep did find the importers of `google-oauth` (positive control) — `apps/web/src/lib/integrations/google-search-console.ts`, `apps/web/src/lib/integrations/google-analytics.ts` (read 2026-10-23, ref a3e576e6)
Grounded 2026-10-23: the Google consent route lists gmail.readonly, gmail.modify, gmail.send, calendar.readonly and drive.readonly; a grep for `googleapis.com/auth` in that file matched only those five lines, so there is no webmasters, analytics, business.manage or tagmanager scope — `apps/web/src/app/api/auth/google/authorize/route.ts:11-19` (read 2026-10-23, ref a3e576e6)
Grounded 2026-10-24: unchanged at origin/main 2bfd888ef (the Mini home clone): the SCOPES list is gmail.readonly, gmail.modify, gmail.send, calendar.readonly, drive.readonly, openid, email, profile; and a grep of `apps/web/src` for `searchconsole|webmasters|analyticsdata|GA4_PROPERTY_ID|GSC_PROPERTY_ID` matches only `lib/integrations/google-search-console.ts`, `lib/integrations/google-analytics.ts` and `app/api/health/connectors/route.ts`, so the two clients still have no importer — ssh read of /Volumes/Mini Mini 2T Storage/code/Unite-Group
Grounded 2026-10-23: `GSC_PROPERTY_ID` and `GA4_PROPERTY_ID` appear in the codebase only as env-presence checks in the health route — `apps/web/src/app/api/health/connectors/route.ts:101-114` (read 2026-10-23, ref a3e576e6)
Grounded 2026-10-24: the Bing post whose title says "up to 10,000 URLs per day" was published 31/01/2019 and carries a note, added in November 2025, that recommends IndexNow as the primary submission method; today's quota is UNVERIFIED because the Microsoft Learn URL-submission page returned 404 on 23/10, and an earlier research pass's description of the quota as "adaptive" and readable through an API was not re-opened, so it is dropped — https://blogs.bing.com/webmaster/january-2019/bingbot-Series-Get-your-content-indexed-fast-by-now-submitting-up-to-10,000-URLs-per-day-to-Bing (2019-01-31, note 2025-11)
Grounded 2026-10-24: Bing's batch-mode post says a batch takes 500 URLs per request — https://blogs.bing.com/webmaster/june-2019/bingbot-Series-Introducing-Batch-mode-for-Adaptive-URL-submission-API (2019-06-12)
Grounded 2026-10-24: Bing can import sites from Search Console; imported sites are verified automatically (up to 100 sites at once), Bing re-checks ownership periodically, and data can take up to 48 hours to appear — https://blogs.bing.com/webmaster/september-2019/Import-sites-from-Search-Console-to-Bing-Webmaster-Tools (2019-09-13, updated 2025-06)
Grounded 2026-10-24: Bing announced the AI Performance report as a public preview on 10/02/2026; the post mentions no API, so any API for it is UNVERIFIED — https://blogs.bing.com/webmaster/February-2026/Introducing-AI-Performance-in-Bing-Webmaster-Tools-Public-Preview (2026-02-10)
Grounded 2026-10-24: IndexNow wants a UTF-8 text key file at the host's root directory, accepts up to 10,000 URLs per POST, shares a submission with all participating engines, lists a global endpoint plus endpoints for Amazon, Bing, Naver, Seznam.cz, Yandex and Yep (Google is not listed), and says submission does not guarantee immediate indexing — https://www.indexnow.org/documentation and https://www.indexnow.org/faq (no date shown)
Grounded 2026-10-23: GA4 Data API core quotas are 200,000 tokens per property per day, 40,000 per hour and 10 concurrent requests — https://developers.google.com/analytics/devguides/reporting/data/v1/quotas (2026-10-22)
Grounded 2026-10-24: the GA4 Admin API page lists `properties.create` and `properties.dataStreams.create` under v1beta, with v1alpha links for alpha features; it does not say these methods are specific to web streams — https://developers.google.com/analytics/devguides/config/admin/v1 (2026-10-22)
Grounded 2026-10-23: the GA4 Data API quickstart says you can authenticate with a service account but does not describe adding the account to the property — https://developers.google.com/analytics/devguides/reporting/data/v1/quickstart-client-libraries (2026-10-22)
Grounded 2026-10-23: service-account access to Search Console is described only by third-party guides (add the key's `client_email` under Settings, Users and permissions); no Google page was retrieved, so UNVERIFIED — web search 2026-10-23 (secondary)
Grounded 2026-10-23: the Indexing API "can only be used to crawl pages with either" JobPosting or BroadcastEvent in a VideoObject — https://developers.google.com/search/apis/indexing-api/v3/quickstart (2026-10-16)

## 2. Tag Manager and Business Profile

| Platform | What it gives the site | API status and cost, 2026 | In the estate, and the gap |
|---|---|---|---|
| Google Tag Manager (web container and API v2) | One container for GA4 and later pixels without a redeploy; the API can create tags in code (both model knowledge, unverified) | API: 10,000 requests per project per day and 0.25 QPS per project. Next.js ships a `GoogleTagManager` component (the library is marked experimental) | Nothing. The CSP would block Google collection hosts (inference). No GTM toolkit found in the part of Composio's index that was read |
| Google Business Profile APIs | Business details, local posts, reviews and performance data (model knowledge, unverified); the honest source for review-based proof | Access request and approval first: the profile must be verified and active for 60 or more days. A project shows 0 QPM until approved and 300 QPM once approved. No pricing statement found (UNVERIFIED). The My Business Q&A API was discontinued on 03/11/2025 | Nothing in code. No GBP toolkit found in the part of Composio's index that was read. `seo-gbp-audit` and `seo-gbp-posting` skills are listed in the session's skill catalogue (not opened) |

Grounded 2026-10-23: Tag Manager API v2 allows 10,000 requests per project per day and 0.25 queries per second per project — https://developers.google.com/tag-platform/tag-manager/api/v2/limits-quotas (2026-07-16)
Grounded 2026-10-23: `@next/third-parties/google` provides `GoogleTagManager` (props gtmId, gtmScriptUrl, dataLayer, dataLayerName, auth, preview; no nonce prop listed), `GoogleAnalytics` (gaId, dataLayerName, debugMode, nonce), `GoogleMapsEmbed` and `YouTubeEmbed`; the library is described as experimental; GA records client-side navigation page views automatically when Enhanced Measurement "Page changes based on browser history events" is on — https://nextjs.org/docs/app/guides/third-party-libraries (2026-06-01)
Grounded 2026-10-23: the CSP allows `connect-src` to self, Supabase, api.anthropic.com, accounts.google.com and va.vercel-scripts.com, and `frame-src` to self and accounts.google.com only, so GA4 beacons and YouTube embeds would be blocked (inference from the directive lists; not tested in a browser) — `apps/web/src/proxy.ts:29-41` (read 2026-10-23, ref a3e576e6)
Grounded 2026-10-24: Business Profile API use starts with the "Application for Basic API Access"; the profile must be verified and active for 60 or more days, have a website, and use an owner or manager email; in the API Console a quota of 0 QPM means access is not approved and 300 QPM means approved — https://developers.google.com/my-business/content/prereqs (2026-08-28)
Grounded 2026-10-24: a developer thread dated 13/07/2026 reports a Business Profile access request at 0 QPM for 12 or more days without a reply, and a second user reports 0 QPM on 14/10/2026 — https://discuss.google.dev/t/gbp-api-access-request-no-response-quota-still-0-qpm-after-resubmission/380564 (2026-07-13 and 2026-10-14, anecdote, not Google's statement)
Grounded 2026-10-24: Google's sunset-dates page states "The My Business Q&A API was discontinued on November 3, 2025." — https://developers.google.com/my-business/content/sunset-dates (last updated 2026-08-28)
Grounded 2026-10-24: no pricing statement for the Business Profile APIs appears on the prerequisites page or in the other sources opened, so pricing is UNVERIFIED — https://developers.google.com/my-business/content/prereqs (2026-08-28) and web search 2026-10-23

## 3. Social networks

| Platform | What it gives the site | API status and cost, 2026 | In the estate, and the gap |
|---|---|---|---|
| Meta Graph API (Facebook Pages, Instagram) | Publish to a Page and an Instagram professional account; Page and post insights; comments | No fee shown. Latest Graph v26.0 (29/07/2026); v20.0 expired 24/09/2026. Instagram: 100 API-published posts per 24 hours (a carousel section on the same page says 50), JPEG only. Advanced Access requires App Review and Business Verification; an app that serves only accounts you own or manage can stay on Standard (paraphrase of Meta's wording) | OAuth routes and publisher exist. Calls use v18.0 (1), v19.0 (8), v21.0 (6), v22.0 (5). `FACEBOOK_APP_SECRET` missing (F6) |
| LinkedIn Community Management API | Post as the company page, read page and post analytics, comments and reactions | Vetted product: Development tier, then Standard tier (needs a screencast). Versioned `/rest/` APIs with a `Linkedin-Version` header, latest 202610. No fee found | Posts to `/v2/ugcPosts` (page titled "UGC Post API (Legacy)") and sends header `202401` to `/v2/posts`, a value LinkedIn lists as deprecated for its versioned APIs; whether `/v2/posts` rejects it is untested. `LINKEDIN_*` missing (F6) |
| X API | Post, read and DM from the account | Pay-per-use only: post $0.015, post with a link $0.200, post read $0.005, user read $0.010. The $20 credit needs a saved card and a first credit purchase | No X code in `apps/web/src` |
| TikTok Content Posting API | Direct Post (`video.publish`) or send to drafts (`video.upload`). Unaudited clients post privately only | Audit needed to lift the private limit; review time not stated. The Research API is academic and non-commercial only, so it is not available to Unite-Group | Connector exists. Scope list asks `video.publish` but the code calls the drafts endpoint that needs `video.upload`. `TIKTOK_*` missing (F6) |
| Pinterest API v5 | Pins and boards from a business account | Trial (content visible only to its creator), then Standard (video demo that includes the auth flow). Requests are "reviewed regularly"; no turnaround stated. Apps registered on or after 14/09/2026 may see 403 PINNER_DATA_ACCESS_DENIED | No Pinterest code. Composio has a Pinterest toolkit (27 tools, managed OAuth available; count read on 23/10) |
| YouTube Data API v3 | Upload and manage videos; `YouTubeEmbed` for the page | Default 10,000 units a day plus 100 `videos.insert` and 100 `search.list` calls a day; an audit form raises it | `youtube-upload.ts` and `/api/auth/youtube/*` exist. CSP `frame-src` has no YouTube host |

Grounded 2026-10-24: Graph API v26.0 was released 29/07/2026 with expiry TBD; v25.0 (18/02/2026) expires 29/07/2028, v24.0 on 18/02/2028, v23.0 on 08/10/2027, v22.0 on 20/05/2027 and v21.0 on 21/01/2027; v20.0 expired 24/09/2026 — https://developers.facebook.com/docs/graph-api/changelog/versions (no date shown)
Grounded 2026-10-24: Meta's versioning guide says "For APIs, once a version is no longer usable, any calls made to it will be defaulted to the next oldest, usable version", says "An unversioned call uses the version set in the app dashboard Upgrade API Version card under Settings > Advanced", and recommends always specifying the version; v18.0 and v19.0 are older than v20.0, which expired on 24/09/2026, so the estate's calls to them are on expired versions (inference: versions expire in order; not tested) — https://developers.facebook.com/docs/graph-api/guides/versioning (no date shown)
Grounded 2026-10-24: Instagram accounts are limited to 100 API-published posts in a 24-hour moving period (a carousel section on the same page gives 50, so read it before relying on 100), JPEG is the only image format, and publishing needs `instagram_content_publish` (Facebook Login and Unified Login) or `instagram_business_content_publish` (Instagram Login); the page carries no date and its newest dated note is 2025-03-24 — https://developers.facebook.com/docs/instagram-platform/content-publishing (no page date)
Grounded 2026-10-24: Meta's Instagram Platform overview says Standard Access is the default and that Advanced Access "requires App Review and Business Verification"; its passage on apps that serve only the developer's own or a managed professional account, paraphrased, says they can stay on Standard Access — https://developers.facebook.com/documentation/instagram-platform/overview (page opened 2026-10-24; no date shown)
Grounded 2026-10-24: no Meta page opened states a review turnaround. A vendor blog (bundle.social, a company that sells an alternative to direct Meta integration) reports from its own observation 1 to 3 days until 2025, 4 to 6 days in January to March 2026, 9 to 12 days in April 2026 and 17 to 19 days in May 2026, and says Meta "officially warns developers to expect up to 20 days"; the same article says "This isn't an official corporate timeline from Meta", and no Meta page opened confirms the 20-day warning — https://bundle.social/blog/meta-app-review-20-days (2026-08-04, vendor claim)
Grounded 2026-10-24: Meta's deprecated-metrics page lists `page_fans` as replaced by `page_follows` and `page_impressions` by `page_media_view`, deprecated on 15/11/2025 for all API versions — https://developers.facebook.com/documentation/pages-api/platforminsights/page/deprecated-metrics (no date shown)
Grounded 2026-10-23: the code contains `graph.facebook.com` at v18.0 once, v19.0 eight times, v21.0 six times and v22.0 five times (for example `auth/meta/callback/route.ts:41` v19.0, `social/publisher.ts:35` v19.0, `social/engagement.ts:58` v21.0) — grep of `apps/web/src` (exit 0, read 2026-10-23, ref a3e576e6)
Grounded 2026-10-23: FOUNDER-QUEUE F6 reads "Connectors already built; only FACEBOOK_APP_SECRET, LINKEDIN_*, TIKTOK_* are missing" — `/Users/phillmcgurk/.claude-worktrees/Unite-Group-nexus-brand/FOUNDER-QUEUE.md:52` (opened 2026-07-06)
Grounded 2026-10-23: the Community Management API manages company pages, posts, comments, reactions and analytics; it is a vetted product with a Development tier (limited call volume) and a Standard tier that needs a screencast for each use case; Development limits were raised to 500 per app and 100 per member (period not stated); `r_member_social` is closed — https://learn.microsoft.com/en-us/linkedin/marketing/community-management/community-management-overview (2026-03-31)
Grounded 2026-10-23: versioned LinkedIn APIs use `https://api.linkedin.com/rest/` with a `Linkedin-Version` header in YYYYMM form; the latest is 202610; versions are supported for at least a year; a missing or deprecated header (the page names 202401) returns an error; Marketing version 202511 sunsets on 16/11/2026 — https://learn.microsoft.com/en-us/linkedin/marketing/versioning (2026-10-15)
Grounded 2026-10-24: the estate posts to `https://api.linkedin.com/v2/ugcPosts` (`apps/web/src/lib/integrations/social/publisher.ts:95`) and reads company posts from `https://api.linkedin.com/v2/posts?author=urn:li:organization:${channel.channelId}&q=author&count=50&sortBy=LAST_MODIFIED` with header `'LinkedIn-Version': '202401'` (`apps/web/src/lib/integrations/social/analytics.ts:190-199`, header on line 196); LinkedIn's UGC Post API page is titled "UGC Post API (Legacy)" (ms.date 2025-10-09), and its versioning page names 202401 as a deprecated header value for the versioned `/rest/` APIs, so whether `/v2/posts` honours or rejects that header is untested — https://learn.microsoft.com/en-us/linkedin/marketing/community-management/shares/ugc-post-api (2025-10-09) and https://learn.microsoft.com/en-us/linkedin/marketing/versioning (2026-10-15); code read 2026-10-23, ref a3e576e6
Grounded 2026-10-24: X uses "pay-per-usage pricing" with no subscriptions; Post create $0.015 per request, Post create with URL $0.200 per request, Post summoned $0.010, Posts read $0.005 per resource, User read $0.010 per resource, DM interaction create $0.015 per request; pay-per-usage is capped at 3 million post reads per monthly cycle with Enterprise above that; the page offers "$20 in free X API credits when you save your first eligible payment card and complete your first credit purchase"; no currency code is named and prices are subject to change — https://docs.x.com/x-api/getting-started/pricing (no date shown)
Grounded 2026-10-23: no match for `api.x.com`, `api.twitter.com` or `api.pinterest.com` in `apps/web/src` (empty result; the same grep style found other files in the earlier checks) — grep 2026-10-23, ref a3e576e6
Grounded 2026-10-23: TikTok Direct Post needs the `video.publish` scope and app approval, and "All content posted by unaudited clients will be restricted to private viewing mode" until an audit — https://developers.tiktok.com/doc/content-posting-api-get-started (2026-08-04)
Grounded 2026-10-23: TikTok's Upload flow needs the `video.upload` scope and the endpoint `/v2/post/publish/inbox/video/init/` — https://developers.tiktok.com/doc/content-posting-api-get-started-upload-content (2026-08-04)
Grounded 2026-10-23: the TikTok Direct Post reference lists 403 errors for the daily quota of active publishing users and the daily post cap but gives no numbers; an earlier figure of five posting users a day was not reconfirmed and is UNVERIFIED — https://developers.tiktok.com/doc/content-posting-api-reference-direct-post (2026-08-24)
Grounded 2026-10-23: the TikTok Research API is for academic institutions in eligible regions, "independent of commercial interests", for non-profit or non-commercial research — https://developers.tiktok.com/products/research-api/ (copyright 2026, no other date)
Grounded 2026-10-23: the estate requests TikTok scopes `user.info.basic,video.list,video.publish` while `publisher.ts:117` calls `https://open.tiktokapis.com/v2/post/publish/inbox/video/init/` — `apps/web/src/app/api/auth/tiktok/authorize/route.ts:38`, `apps/web/src/lib/integrations/social.ts:98`, `apps/web/src/lib/integrations/social/publisher.ts:117` (read 2026-10-23, ref a3e576e6)
Grounded 2026-10-24: Pinterest says content created with Trial access is "only visible to their creator as Sandbox entities"; Standard access needs "a video recording of your app completing an action using the Pinterest API" and that video must include the user authentication flow; "Standard upgrade requests are reviewed regularly" with no timeframe; to appeal a denial you submit a help-centre ticket, and the page says "Please allow a few days for teams to review your access requests before following up"; apps registered on or after 14/09/2026 may receive HTTP 403 PINNER_DATA_ACCESS_DENIED when requesting a board or Pin without Pinterest's authorisation for non-business users — https://developers.pinterest.com/docs/key-concepts/access-tiers/ (no date shown; opened 2026-10-24)
Grounded 2026-10-23: YouTube Data API v3 gives a default "100 search.list calls, 100 videos.insert calls" and "10,000 units per day combined for all other endpoints", and more quota needs a compliance audit and the Audit and Quota Extension Form — https://developers.google.com/youtube/v3/guides/quota_and_compliance_audits (2026-10-15)

## 4. The page itself: cards, structured data and Vercel

| Item | What it gives the site | API status and cost, 2026 | In the estate, and the gap |
|---|---|---|---|
| Open Graph and X cards | Link previews on Facebook, LinkedIn, X and messaging apps | Free. Next.js Metadata API sets `metadataBase`, `openGraph`, `twitter` (`summary_large_image`) and `alternates.canonical`. Meta's crawler is `facebookexternalhit` and its Sharing Debugger re-scrapes | Brand images exist as file-convention files (`opengraph-image.png`, `twitter-image.png`). The metadata object sets no `metadataBase`, `openGraph` or `twitter` fields and its title and description still say private CRM |
| Structured data (JSON-LD) | Entity clarity for search and AI answers; rich results where eligible | Google's gallery lists Organization, Local business, Breadcrumb, Review snippet, Article, Product, Video, Event; FAQ is not listed. Star reviews are not allowed for a business reviewing itself | `grow/page.tsx` has OfferCatalog only. `geo-schema.ts` has Article and FAQPage generators |
| Vercel Web Analytics | Page views and custom events per path | Hobby: 50,000 events a month. Pro: $0.03 per 1,000 events, none included. Plus add-on: $10 a month per team; UTM parameters are Plus and Enterprise only, and custom-event properties are 2 on Pro and 8 on Plus | `<Analytics />` is installed in `layout.tsx` |
| Vercel Speed Insights | Real-user performance score | Free: 10,000 events over 30 days, score only. Plus: $10 per project per month plus $0.65 per 10,000 events | Not installed |
| Vercel Observability | Errors, latency and route detail for the deployment | Free with short retention. Plus: $1.20 per million events; on by default for Pro teams created or upgraded from 03/04/2026 | Unknown whether the team has Plus on (see open questions) |

Grounded 2026-10-23: Next.js metadata supports `metadataBase`, `alternates.canonical`, `openGraph` (images must be absolute URLs), `twitter.card: 'summary_large_image'`, `verification` (`google`, `yandex`, `yahoo`, `other`), `robots`, `facebook.appId` and `pinterest.richPin`; file-based metadata overrides the object; metadata blocks rendering for HTML-limited bots such as `facebookexternalhit` — https://nextjs.org/docs/app/api-reference/functions/generate-metadata (2026-08-19)
Grounded 2026-10-24: Meta's crawler is `facebookexternalhit/1.1`; the basic tags are og:url, og:title, og:description, og:image and fb:app_id; the Sharing Debugger shows what the crawler reads and triggers a fresh scrape; the page says to specify image height and width, and recommended image dimensions are UNVERIFIED (not found in the text read) — https://developers.facebook.com/docs/sharing/webmasters (no date shown)
Grounded 2026-10-23: X's card documentation could not be retrieved (docs.x.com returned 404, developer.x.com returned 402); third-party guides agree on a 5 MB image limit and disagree on aspect ratio (2:1, 1.91:1, 16:9), so the card image size is UNVERIFIED — web search 2026-10-23 (secondary)
Grounded 2026-10-23: Google's structured data gallery lists Organization, Local business, Breadcrumb, Review snippet, Article, Product, Video and Event and the fetched text did not list FAQ or Sitelinks search box — https://developers.google.com/search/docs/appearance/structured-data/search-gallery (2026-10-16)
Grounded 2026-10-23: review snippets are not eligible when "the entity that's being reviewed controls the reviews about itself", and LocalBusiness and Organization qualify only for sites that review other entities — https://developers.google.com/search/docs/appearance/structured-data/review-snippet (2026-09-08)
Grounded 2026-10-24: Vercel Web Analytics gives Hobby 50,000 events a month (collection pauses after a 3-day grace), charges Pro $0.03 per 1K events with none included, adds Web Analytics Plus at $10 a month per team, shares events across projects, restricts UTM parameters to Plus and Enterprise, sets custom-event properties at 2 on Pro and 8 on Plus, and keeps reporting data for 1 month (Hobby), 12 months (Pro) and 24 months (Plus) — https://vercel.com/docs/analytics/limits-and-pricing (2026-08-25)
Grounded 2026-10-23: Speed Insights is free on all plans with 10,000 events over a rolling 30 days shared across the team (score only; collection pauses at least 14 days if exceeded); Plus is $10 per project per month on Pro with events at $0.65 per 10,000 — https://vercel.com/docs/speed-insights/limits-and-pricing (2026-09-23)
Grounded 2026-10-23: Observability is free on every plan (Hobby 12 hours, Pro 1 day retention); Observability Plus is $1.20 per 1 million events with 30-day retention and "is enabled by default" for teams created or upgraded to Pro on or after 03/04/2026 — https://vercel.com/docs/observability/observability-plus (2026-07-06)
Grounded 2026-10-23: `layout.tsx` imports `Analytics` from `@vercel/analytics/react` and renders it, sets `title: 'Unite-Group Nexus'` and `description: 'Private founder CRM and operating cockpit'`, and has no `metadataBase`, `openGraph` or `twitter` fields; `package.json` has `@vercel/analytics ^2.0.1` and `next ^16.2.11`; a grep for `speed-insights`, `googletagmanager`, `gtag` and `@next/third-parties` returned nothing — `apps/web/src/app/layout.tsx:7-16,29`, `apps/web/package.json:137,157` (read 2026-10-23, ref a3e576e6; `layout.tsx` re-read 2026-10-24 with the same content)
Grounded 2026-10-23: `opengraph-image.png`, `opengraph-image.alt.txt`, `twitter-image.png`, `twitter-image.alt.txt`, `icon.png` and `apple-icon.png` sit in `apps/web/src/app/`, and a comment in `layout.tsx` says the Open Graph and Twitter cards come from these files through Next's metadata file convention — `ls` of `apps/web/src/app/` (exit 0, 2026-10-23, ref a3e576e6) and `apps/web/src/app/layout.tsx:12-14` (re-read 2026-10-24)
Grounded 2026-10-23: `robots.txt` allows `/`, disallows `/founder/`, `/api/` and `/docs`, blocks at least GPTBot, ChatGPT-User, CCBot, anthropic-ai and Claude-Web, and points at `https://unite-group.in/sitemap.xml`; `sitemap.xml` is documented as a private console listing three public pages (`/`, `/privacy-policy`, `/terms-of-service`); `llms.txt` calls the platform "primarily an internal command centre, not a public marketing surface" — `apps/web/public/robots.txt`, `apps/web/public/sitemap.xml`, `apps/web/public/llms.txt` (head of each read 2026-10-23, ref a3e576e6)

## 5. Aggregators and Composio

| Route | What it does | Cost as printed | Verdict for one founder |
|---|---|---|---|
| Composio (the `composio` CLI is the estate default) | Managed OAuth and tool calls. Toolkits found on 23/10 (counts not re-opened): Facebook 58 tools, Instagram 40, LinkedIn 25, X 83, YouTube 61, TikTok 9, Pinterest 27, Bing Webmaster 13, Search Console 9, Google Analytics 69 (an earlier search said 67), Meta Ads 74. Not found: Tag Manager, Business Profile, IndexNow, Bluesky | Hobby $0: 100,000 tool calls, 50,000 triggers and 3 team members a month, no card. For Composio-managed apps: "Up to 20K of your 100K free, then $0.0005 / tool call". Hobby overage terms not confirmed. Pro $29 a month including a $29 credit, then $0.0003 per call. New pricing applies to sign-ups from 15/08/2026 | Try first. It is free and already the estate default. Whether its managed apps carry production publish permissions is UNVERIFIED |
| Ayrshare | Posting API over 14 networks including Google Business Profile | Premium $149 a month (1 profile, up to 14 accounts). Launch $299 (up to 10 profiles, 140 accounts, 28-day trial). Business $599 (30 profiles, 420 accounts). API on every plan | The dearest option for one founder; at $149 a month it is above the $20-a-week cap (about $87 a month) |
| Postiz | Open-source scheduler (AGPL-3.0) you can self-host (Docker, Coolify, Railway or a VPS; self-hosting is described as a secondary option) or use hosted, with API, MCP and CLI on every plan. The README icons show no Google Business Profile | $29 a month (5 channels), $39 (10), $49 (30), $99 (100). Self-host cost not stated | Cheapest hosted route if Composio fails for a network; below the weekly spend cap but still Phill's spend decision |
| Zernio (docs.getlate.dev now redirects to it) | Posting API on "all 16 platforms" | Per connected account per month, prorated by the day: accounts 1 to 2 free, 3 to 10 $6 each, 11 to 100 $3 each, 101 to 2,000 $1 each, 2,001 and up $1 each. Posts unlimited. Older Late pages showed $19, $49 and $999 plans (search result, secondary) | Pricing changed and the older sources conflict: older pricing UNVERIFIED |
| Buffer | Scheduler with an API on the free plan | Free: 3 channels, 10 scheduled posts per channel, API 1 key and 3,000 requests a month. Essentials $5 and Team $10 per channel a month | Cheap, but API access for new developers is UNVERIFIED |
| Hootsuite | Enterprise-style suite | Paid plans start at $99 (Standard) and $199 (Professional) and go up to $399 (Advanced); the page does not say per user or per month. Enterprise is custom. API access not stated | Not worth it here |

Is a posting aggregator worth it? This paragraph is inference from the rows above, not a sourced fact. An aggregator would, as far as can be told (model knowledge, unverified), post through the vendor's own approved apps instead of Unite-Group's apps, which could save some per-network app review and token upkeep; how much it saves was not measured. The paid options in the tables run from about $5 to $6 per connected account a month (Buffer, Zernio) through $29 a month (Postiz) to $149 a month and up (Ayrshare), and each adds a second place where tokens live. The founder's spend rule is $20 a week (about $87 a month), owned or free options first: Ayrshare at $149 a month is above it, Postiz at $29 a month is below it, and vendor prices here name no currency, so the comparison is approximate. The estate already has built connectors and a free Composio tier, so the proportionate path is Composio first, the built connectors second, and a paid aggregator only if both fail for a network. Any paid aggregator is Phill's spend decision.

Grounded 2026-10-24: Composio Hobby is $0 with 100,000 tool calls, 50,000 triggers and 3 team members a month and no credit card; Pro is $29 a month including a $29 usage credit, then $0.0003 per tool call; for Composio-managed apps the page says "Up to 20K of your 100K free, then $0.0005 / tool call"; Hobby overage terms were not confirmed; "New pricing applies to signups on or after August 15, 2026" and existing customers keep their plan through 31/12/2026 — https://composio.dev/pricing (no page date; the 23/10 reading covered 100,000 of 111,913 characters)
Grounded 2026-10-23: Composio toolkit pages exist for Facebook (58 tools, OAuth2), LinkedIn (25), Twitter (83), YouTube (61), TikTok (9) and Pinterest (27, Composio-managed OAuth available); the index lists Bing Webmaster Tools (13), Meta Ads (74), Instagram (40), Google Search Console (9) and Google Analytics (69), and showed no Tag Manager, Business Profile, IndexNow or Bluesky entry in the first 100,000 of 129,113 characters; direct pages `/toolkits/googletagmanager` and `/toolkits/googlemybusiness` returned 404; these toolkit counts were read on 23/10 and not re-opened on 24/10 — https://docs.composio.dev/toolkits and `/toolkits/{facebook,linkedin,twitter,youtube,tiktok,pinterest}` (no page dates)
Grounded 2026-10-24: Ayrshare lists Premium "$149/mo" (1 profile, up to 14 accounts), Launch "$299/mo" (up to 10 profiles, 140 accounts, 28-day trial) and Business "$599/mo" (30 profiles, 420 accounts), and "All plans include API access and documentation"; its help page names fourteen networks: Bluesky, Facebook, Google Business Profile, Instagram, LinkedIn, Pinterest, Reddit, Snapchat, Telegram, Threads, TikTok, WhatsApp, X/Twitter, YouTube — https://www.ayrshare.com/pricing/ (copyright 2026) and https://www.ayrshare.com/docs/help-center/product/what_social_networks_are_supported.md (no date shown)
Grounded 2026-10-24: Postiz lists $29, $39, $49 and $99 a month for 5, 10, 30 and 100 channels with API, MCP and CLI access on every plan; it is AGPL-3.0 and documents self-hosting on Docker, Coolify, Railway or a VPS, described as a secondary option; the README's network icons show no Google Business Profile — https://postiz.com/pricing (copyright 2026) and https://github.com/gitroomhq/postiz-app (no release date shown)
Grounded 2026-10-24: Zernio's table is headed "Price per account per month" and says "Pricing is graduated": 1 to 2 accounts free (no credit card), 3 to 10 $6 each, 11 to 100 $3 each, 101 to 2,000 $1 each, 2,001 and up $1 each with no cap; "Billing prorates by the day"; "Posts are unlimited on every current plan"; every account includes all 16 platforms; the page names no currency and shows no date; `docs.getlate.dev/pricing` answered with a 301 to `docs.zernio.com/pricing` on 23/10, and a search result showed older Late plans at $0, $19, $49 and $999 while saying the changelog and docs disagree, so older pricing is UNVERIFIED — https://docs.zernio.com/pricing (no date shown; re-opened 2026-10-24) and web search 2026-10-23 (secondary)
Grounded 2026-10-24: Buffer lists Free ("Connect up to 3 channels", "10 scheduled posts per channel", "1 API key" and "3,000 requests/month"), Essentials "$5 /month" and Team "$10 /month" each shown against 1 channel, and its FAQ says "Our pricing was last updated in November 2025" — https://buffer.com/pricing (2025-11; re-opened 2026-10-24)
Grounded 2026-10-24: Hootsuite's FAQ says "Paid plans start at $99 for a Standard plan, $199 for a Professional plan, and range up to $399 for an Advanced plan", lists Enterprise as custom, does not say whether the prices are per user or per month, names no currency and does not mention API access for any plan — https://www.hootsuite.com/plans (no date shown; re-opened 2026-10-24)
Grounded 2026-10-24: the founder's spend cap is $20 per week (the memory file was corrected from a monthly to a weekly cap on 18/09/2026, although its file name still says "a-month"), owned subscriptions or free options first, with a fallback that spends counted as a defect; the Nexus doctrine adds "unless spend maps to a named project goal" — `/Users/phillmcgurk/.claude/projects/-Users-phillmcgurk/memory/founder-cost-law-20-dollars-a-month.md` (modified 2026-09-18) and `/Users/phillmcgurk/2nd Brain/2nd Brain/Wiki/nexus-doctrine.md` section 5, rule 10 (updated 2026-10-23; loaded by this session's SessionStart hook)
Grounded 2026-10-23: `connections.md` has no row for Search Console, Bing, GA4, Meta, LinkedIn, X, YouTube, TikTok, Pinterest, Business Profile or Tag Manager (a case-insensitive grep returned nothing; the same file matched Composio and Exa lines), lists `composio` as the "Cross-environment default for 3rd-party services" and shows the claude.ai Composio connector as "NEEDS AUTH" — `/Users/phillmcgurk/.claude/skills/library/connections.md:19,23,34` (87 lines, read 2026-10-23)

## 6. What the estate already has (file paths and purpose)

- `/Users/phillmcgurk/.claude/skills/library/connections.md`: registry of how each external system is reached; Composio is the cross-environment default; no rows for any platform on this page.
- `/Users/phillmcgurk/.claude/skills/connecting-meta-facebook-instagram/SKILL.md`: Meta OAuth playbook (Facebook Login for Business `config_id`, App Domains versus redirect URIs, App Review and Business Verification as a separate multi-day gate, Development-mode testing on your own Page and Instagram). Re-read 2026-10-24 (84 lines). Its database-first credential notes are written for Synthex, so check them before applying them to Unite-Group.
- `apps/web/src/app/api/auth/google/authorize/route.ts`: Google consent start; Gmail, Calendar and Drive scopes only; `access_type: 'offline'`.
- `apps/web/src/lib/integrations/google-oauth.ts`: stored-token lookup from `credentials_vault` (`service='google'`) and token refresh against Google's token endpoint.
- `apps/web/src/lib/integrations/google-search-console.ts`: Search Console client (`listSites`, `fetchSearchAnalytics`, `fetchTopQueries`, `fetchTopPages`, `fetchDailyTrend`); no URL Inspection or sitemap calls.
- `apps/web/src/lib/integrations/google-analytics.ts`: GA4 Data API client (`runReport`, `fetchTrafficOverview`, `fetchDailyTrafficTrend`, `fetchTrafficByChannel`, `fetchTopPages`).
- `apps/web/src/lib/integrations/CLAUDE.md`: rule that degraded integrations must return a `source` flag (real versus mock) and never show mock data as real.
- `apps/web/src/lib/integrations/social.ts` and `social/{publisher,analytics,channels,engagement,tiktok-upload,youtube-upload,types}.ts`: social publish, insights and engagement code for Meta, LinkedIn, TikTok and YouTube.
- `apps/web/src/app/api/auth/{meta,linkedin,tiktok,youtube,google}/*`: OAuth start and callback routes for those networks.
- `apps/web/src/app/api/health/connectors/route.ts` and `api/health/social/route.ts`: env-presence checks for connectors (they test that variables exist, not that a connection works).
- `apps/web/src/app/layout.tsx`: root layout and metadata (private CRM wording); renders Vercel `<Analytics />`.
- `apps/web/src/proxy.ts`: CSP with nonce and `strict-dynamic`, plus the public-path allow-list.
- `apps/web/public/robots.txt`, `sitemap.xml`, `llms.txt`: static SEO files written for a private console.
- `apps/web/src/app/{opengraph-image.png,twitter-image.png,icon.png,apple-icon.png}`: brand card and icon images.
- `apps/web/src/app/grow/page.tsx` (with `grow/packages.ts`, `__tests__/grow-jsonld.test.tsx`): the only JSON-LD today (OfferCatalog). `apps/web/src/lib/content/geo-schema.ts`: Article and FAQPage generators.
- `apps/web/docs/GOOGLE-OAUTH-SETUP.md`: Google consent setup; keeps the app in Testing mode with test users.
- Planning documents, treated as leads because they are undated prose and were not re-opened after the context reset: `docs/specs/2026-06-28-operator-cli-gui-and-connectors-spec.md`, `docs/specs/synthex-publishing-engine-spec.md` (the internal marketing engine), `apps/web/docs/research/PRECISE_MISSING_CREDENTIALS_REPORT.md`, `docs/convergence/env-matrix.md`.

Grounded 2026-10-24: the estate's Meta playbook says "Business Verification + App Review is a separate, multi-day Meta gate" and that in Development mode an app admin, developer or tester can test against their own Page and Instagram account with no review — `/Users/phillmcgurk/.claude/skills/connecting-meta-facebook-instagram/SKILL.md:26` (read 2026-10-24; the playbook is estate experience, not a Meta statement)
Grounded 2026-10-24: a case-insensitive grep of `google-search-console.ts` for `inspect` and `sitemap` returned no line, while the same command listed the file's five exported functions as a positive control (`listSites` at line 55, `fetchSearchAnalytics` 77, `fetchTopQueries` 112, `fetchTopPages` 148, `fetchDailyTrend` 184) — `apps/web/src/lib/integrations/google-search-console.ts` (/usr/bin/grep, exit 0, read 2026-10-24, ref a3e576e6; one file only)

Defects found while reading, each with its evidence:

Grounded 2026-10-24: the setup guide says a single-user app should stay in Testing mode with no Google verification needed (line 6; lines 16-19 say to leave Publishing status on Testing), that restricted scopes in Testing mode "work indefinitely for test users" while a refresh token "can expire after ~7 days of inactivity", and that publishing the app with verification removes that (lines 89-92); Google's page says an External app in Testing status "is issued a refresh token expiring in 7 days" (not 7 days of inactivity) unless only name, email and profile scopes are requested, and the guide's claim that publishing removes the expiry is UNVERIFIED against Google — `apps/web/docs/GOOGLE-OAUTH-SETUP.md:6,16-19,89-92` (read 2026-10-24) versus https://developers.google.com/identity/protocols/oauth2 (2026-10-16)
Grounded 2026-10-23: Google says unverified apps are limited to "100 new users in total" and that "verification might require several months" depending on data sensitivity; it does not say whether the 7-day limit lifts when the app is moved to production, so that is UNVERIFIED — https://support.google.com/cloud/answer/7454865 (no date shown)
Grounded 2026-10-23: the scope-sensitivity labels for `webmasters`, `analytics.readonly`, `tagmanager.*`, `business.manage` and `youtube.*` could not be read (the scopes page text was truncated before them), so which of them forces Google verification is UNVERIFIED — https://developers.google.com/identity/protocols/oauth2/scopes (read 100,000 of 153,461 characters)

## 7. FOUNDER-QUEUE rows that touch this

| Row | What it is | Opened | Age on 23/10/2026 |
|---|---|---|---|
| F2 | Click Connect Google in the CRM Integrations panel (per-founder OAuth into `credentials_vault`) | 06/07/2026 | 109 days |
| F6 | Retrieve or create the three social platform app secrets (FACEBOOK_APP_SECRET, LINKEDIN_*, TIKTOK_*) | 06/07/2026 | 109 days |
| F4 | Cost metering decision: "Which meter, and the cap that trips it". Any X credit, Vercel add-on or aggregator spend would fall under it (inference) | 16/08/2026 | 68 days |
| F11 | Sign off `@elevenlabs/react` and set `ELEVENLABS_SITE_AGENT_ID`; the agent ID stays unset until UNI-2917 (#1169) is merged | 13/07/2026 | 102 days |
| F9 | Mint the first production site key with a non-empty `allowed_origins` (public site agent) | 05/10/2026 | 18 days |
| F10 | Name the controlled recipient address and approve one test drip campaign (UNI-2354 verify) | 05/10/2026 | 18 days |

Grounded 2026-10-23: `node scripts/founder-queue.mjs` printed 11 open and 2 resolved rows, integrity "OK", and F2 as the oldest at `ageDays` 109 (the exit code was not captured); the other ages are date arithmetic from the Opened column, because the script printed only the oldest row — script output 2026-10-23 and `FOUNDER-QUEUE.md:48-57`
Grounded 2026-10-24: the six rows above were re-read in the repo copy: F2 "Click Connect Google in the CRM Integrations panel" (opened 2026-07-06), F6 "Retrieve/create the three social platform app secrets" (2026-07-06), F4 "Cost metering decision" with "Which meter, and the cap that trips it" (2026-08-16), F11 (2026-07-13; the agent ID stays unset until UNI-2917 (#1169) is merged), F9 (2026-10-05) and F10 (2026-10-05); the file's Age column was not used and the ages are date arithmetic on 23/10/2026 — `/Users/phillmcgurk/.claude-worktrees/Unite-Group-nexus-brand/FOUNDER-QUEUE.md:44-58` (read 2026-10-24, ref a3e576e6)
Grounded 2026-10-23: F2 reads "client id/secret already in prod, so it is one consent click" — `FOUNDER-QUEUE.md:48`. With the scope list above, that click would connect Gmail, Calendar and Drive only.

## 8. Recommended wiring order for the landing page launch

Day one, in this order:

1. Rewrite the public SEO surface first: root metadata (`metadataBase`, title, description, `openGraph`, `twitter`, `alternates.canonical`), `robots.txt`, `sitemap.xml` and `llms.txt` for the public site, keeping `/founder`, `/api`, `/docs` and the auth pages out. Telling a console about a site whose files say "private CRM" wastes the first crawl. Decision needed on whether the public site shares `unite-group.in` with the CRM (open question 1).
2. Search Console: add and verify the property (DNS record, or the `verification.google` metadata tag), then submit the sitemap. Phill signs in once.
3. Bing Webmaster: import the site from Search Console, which verifies it automatically. Then IndexNow: host the key file in `public/` and ping on publish or deploy.
4. GA4: create the property and web stream, install `GoogleAnalytics` from `@next/third-parties` with the request nonce, and widen the CSP `connect-src` for the Google collection hosts (take the host list from Google's tag documentation, not from this page).
5. Keep Vercel Web Analytics as installed. Add Speed Insights free tier only if real-user performance data is wanted.
6. Open Graph and X cards from the existing `opengraph-image.png` and `twitter-image.png`, checked in Meta's Sharing Debugger and X's card validator (the X validator was not verified).
7. JSON-LD: Organization and Breadcrumb now; add Article, Product, Video or Event only where a page really is one. Do not mark up Unite-Group's own testimonials as Review snippets expecting stars.

After launch, weeks 1 to 4:

8. Widen the Google consent list (add `webmasters.readonly` and `analytics.readonly`; later `business.manage` and `tagmanager.readonly`), then Phill clicks F2. Decide how to avoid the 7-day refresh-token expiry of a Testing app (move to production, or use a service account for the read-only APIs; both UNVERIFIED for these scopes).
9. Wire the two idle clients into a founder-only panel that returns the real-versus-mock `source` flag the integrations rule requires.
10. Start the slow queues in parallel: Business Profile API access request, Meta app set to Standard Access for Phill's own Page and Instagram professional account, LinkedIn Community Management Development tier, Pinterest Trial. TikTok's audit and YouTube's quota audit wait until there is content to post.
11. Posting: Composio Hobby first; the built connectors after F6 secrets exist; Postiz hosted as the next-cheapest route.
12. Repair the connector defects before relying on them: Graph calls to a current version (v25.0 expires 29/07/2028 and v26.0 is the latest; v21.0 expires 21/01/2027), LinkedIn calls moved to the versioned `/rest/` APIs with a current `Linkedin-Version` header (202610 is the latest listed), and the TikTok scope versus endpoint mismatch.

## 9. Founder-held steps and each platform's own stated review time

| Step | Held by | Review time the platform states | Note |
|---|---|---|---|
| Google consent click (F2), after scopes are widened | Phill | None for his own account. Google says verification of a public app "might require several months" | Unverified apps are capped at 100 new users |
| Search Console and GA4 property creation, domain verification | Phill's Google login | None stated | DNS record can be added once the token is shown |
| Bing Webmaster sign-in and Import | Phill | None stated | Traffic data can take up to 48 hours |
| Business Profile API access request | Phill (owner or manager email) | Google's prerequisites page asks for a verified profile active for 60 or more days with a website, and states no approval time. A forum thread reports 12 or more days with no reply (13/07/2026) and another user at 0 QPM on 14/10/2026 | Apply first; it is the longest unknown |
| Meta: App Review and Business Verification for Advanced Access | Phill (verification documents) | Meta states the requirement but no time. Vendor claim (bundle.social, 04/08/2026): 4 to 6 days in January to March 2026, 9 to 12 days in April, 17 to 19 days in May; not an official Meta timeline | Standard Access may cover his own accounts; the estate's Meta playbook says a Development-mode app admin can test their own Page and Instagram with no review |
| LinkedIn: Development tier, then Standard tier with a screencast | Phill | Not stated | Closed `r_member_social` cannot be requested |
| TikTok audit (public posting) | Phill | Not stated | Until then every post is private |
| Pinterest Standard access (video demo with the auth flow) | Phill | Not stated; requests are "reviewed regularly" and the page asks for "a few days" before following up | Trial content is visible only to the creator |
| YouTube audit and quota extension form | Phill | Not stated | Only if default quota is not enough |
| X: save a payment card and make a first credit purchase for the $20 credit | Phill (spend) | None | Link posts cost $0.200 each |
| Vercel: confirm Observability Plus is meant to be on | Phill (spend) | None | Default-on for Pro teams created or upgraded from 03/04/2026 |
| Any paid aggregator | Phill (spend) | None | Not recommended yet |

Grounded 2026-10-24: no turnaround was found on the Meta, LinkedIn, TikTok or YouTube pages opened; Pinterest says only that Standard requests are "reviewed regularly" and asks for "a few days" before following up, and Google's Business Profile prerequisites page states no approval time; the only numeric timings are the bundle.social figures and the forum thread above — pages listed in sections 3 and 6 and in Sources (opened 2026-10-23 and 2026-10-24)

## 10. Open questions

1. Will the public site live on `unite-group.in` beside the CRM, or on its own domain? The current `sitemap.xml`, `robots.txt` and `llms.txt` are deliberately written for a private console.
2. Is the Vercel team on Hobby or Pro, and is Observability Plus on? This sets the cost of Web Analytics ($0.03 per 1,000 events on Pro) and whether a default-on add-on is already billing. It was not probed.
3. Which Google account should own Search Console and GA4, and does the CRM's `GOOGLE_CLIENT_*` consent screen sit in Testing or production?
4. Are `GSC_PROPERTY_ID` and `GA4_PROPERTY_ID` set in production? Only the code that checks for them was read; no production probe was run.
5. Which social handles and pages actually exist (Facebook Page, Instagram professional account, LinkedIn company page, YouTube channel, TikTok, Pinterest, X)? No account was checked.
6. Do Composio's managed apps carry production publish permissions for Meta, LinkedIn and TikTok? One `composio link` attempt per network would answer it.
7. Should X link posts be skipped, given $0.200 each?
8. `robots.txt` blocks GPTBot, ChatGPT-User, CCBot, anthropic-ai and Claude-Web, which suits a private CRM but removes a public site from those assistants. That belongs with the search and answer-engine research, not this page.
9. What does "social proof" mean on the page: embedded posts and video, follower counts, or customer reviews? Reviews of the business itself cannot earn star results, and a Business Profile review feed needs API access first.

## 11. What could not be verified

- Exa lane: it returned a 401 error today, against a HEALTHY registry entry (`connections.md:19`).
- Production environment presence of any variable (for example `GSC_PROPERTY_ID`, `GA4_PROPERTY_ID`, the Google client pair and the F6 social secrets); no production system was probed.
- The repo copy's uncommitted state: only the branch ref and the worktree `HEAD` file were read, and no git command was run.
- Today's Bing URL-submission quota (the sources are 2019 posts with a Nov 2025 note; the Microsoft Learn page returned 404) and whether Bing has an API for AI Performance.
- Business Profile pricing and approval time: no pricing statement and no approval time were found, only a forum anecdote.
- Official review turnaround for Meta, LinkedIn, TikTok and the YouTube audit (none stated in the pages opened); Pinterest says only "reviewed regularly" and asks for "a few days" before following up. The Meta figures on this page are a vendor's claims.
- X card image sizing, recommended Meta share-image dimensions, and TikTok's daily posting caps (the Direct Post reference gives no numbers).
- Search Console service-account access (third-party guides only) and whether moving a Google app to production lifts the 7-day refresh-token limit (the Google pages opened do not say).
- Scope sensitivity labels for the Google scopes this site would need (the scopes page was read to 100,000 of 153,461 characters).
- Whether Search Console, Bing Webmaster and GA4 are free on every tier: no pricing page was opened, so "free" is model knowledge.
- Composio: managed-app publish permissions for Meta, LinkedIn and TikTok, Hobby overage terms, and the toolkit counts (read 23/10, not re-opened). Zernio's older Late pricing. Buffer's API availability for new users.
- The Vercel plan (Hobby or Pro) and whether Observability Plus is on; not probed.
- `donectl status` and `donectl selftest` were not run for this write, so Done-gate enforcement is unproven (ENFORCEMENT_UNPROVEN) and nothing on this page is a completion claim.

## Sources

Google
- https://developers.google.com/webmaster-tools/limits — Google — 2025-08-28
- https://developers.google.com/analytics/devguides/reporting/data/v1/quotas — Google — 2026-10-22
- https://developers.google.com/analytics/devguides/reporting/data/v1/quickstart-client-libraries — Google — 2026-10-22
- https://developers.google.com/analytics/devguides/config/admin/v1 — Google — 2026-10-22
- https://developers.google.com/tag-platform/tag-manager/api/v2/limits-quotas — Google — 2026-07-16
- https://developers.google.com/my-business/content/prereqs — Google — 2026-08-28
- https://developers.google.com/my-business/content/sunset-dates — Google — 2026-08-28
- https://discuss.google.dev/t/gbp-api-access-request-no-response-quota-still-0-qpm-after-resubmission/380564 — Google developer forum — 2026-07-13 and 2026-10-14 (anecdote)
- https://developers.google.com/search/apis/indexing-api/v3/quickstart — Google — 2026-10-16
- https://developers.google.com/identity/protocols/oauth2 — Google — 2026-10-16
- https://support.google.com/cloud/answer/7454865 — Google Cloud Help — no date shown
- https://developers.google.com/identity/protocols/oauth2/scopes — Google — partly read
- https://developers.google.com/search/docs/appearance/structured-data/search-gallery — Google — 2026-10-16
- https://developers.google.com/search/docs/appearance/structured-data/review-snippet — Google — 2026-09-08
- https://developers.google.com/youtube/v3/guides/quota_and_compliance_audits — Google — 2026-10-15

Bing and IndexNow
- https://blogs.bing.com/webmaster/january-2019/bingbot-Series-Get-your-content-indexed-fast-by-now-submitting-up-to-10,000-URLs-per-day-to-Bing — Microsoft Bing — 2019-01-31 (note added 2025-11)
- https://blogs.bing.com/webmaster/june-2019/bingbot-Series-Introducing-Batch-mode-for-Adaptive-URL-submission-API — Microsoft Bing — 2019-06-12
- https://blogs.bing.com/webmaster/september-2019/Import-sites-from-Search-Console-to-Bing-Webmaster-Tools — Microsoft Bing — 2019-09-13 (updated 2025-06)
- https://blogs.bing.com/webmaster/February-2026/Introducing-AI-Performance-in-Bing-Webmaster-Tools-Public-Preview — Microsoft Bing — 2026-02-10 (opened 2026-10-24)
- https://www.indexnow.org/documentation and https://www.indexnow.org/faq — IndexNow.org — no date shown

Meta, LinkedIn, X, TikTok, Pinterest
- https://developers.facebook.com/docs/graph-api/changelog/versions — Meta — no date shown
- https://developers.facebook.com/docs/graph-api/guides/versioning — Meta — no date shown
- https://developers.facebook.com/docs/instagram-platform/content-publishing — Meta — no date shown
- https://developers.facebook.com/documentation/instagram-platform/overview — Meta — no date shown (opened 2026-10-24)
- https://developers.facebook.com/documentation/pages-api/platforminsights/page/deprecated-metrics — Meta — no date shown
- https://developers.facebook.com/docs/sharing/webmasters — Meta — no date shown
- https://bundle.social/blog/meta-app-review-20-days — bundle.social (vendor) — 2026-08-04
- https://learn.microsoft.com/en-us/linkedin/marketing/versioning — Microsoft Learn for LinkedIn — 2026-10-15
- https://learn.microsoft.com/en-us/linkedin/marketing/community-management/community-management-overview — Microsoft Learn for LinkedIn — 2026-03-31
- https://learn.microsoft.com/en-us/linkedin/marketing/community-management/shares/ugc-post-api — Microsoft Learn for LinkedIn — 2025-10-09 (page title "UGC Post API (Legacy)")
- https://docs.x.com/x-api/getting-started/pricing — X — no date shown
- https://developers.tiktok.com/doc/content-posting-api-get-started — TikTok — 2026-08-04
- https://developers.tiktok.com/doc/content-posting-api-get-started-upload-content — TikTok — 2026-08-04
- https://developers.tiktok.com/doc/content-posting-api-reference-direct-post — TikTok — 2026-08-24
- https://developers.tiktok.com/products/research-api/ — TikTok — copyright 2026
- https://developers.pinterest.com/docs/key-concepts/access-tiers/ — Pinterest — no date shown (opened 2026-10-24)

Next.js and Vercel
- https://nextjs.org/docs/app/api-reference/functions/generate-metadata — Vercel (Next.js) — 2026-08-19
- https://nextjs.org/docs/app/guides/third-party-libraries — Vercel (Next.js) — 2026-06-01
- https://vercel.com/docs/analytics/limits-and-pricing — Vercel — 2026-08-25
- https://vercel.com/docs/speed-insights/limits-and-pricing — Vercel — 2026-09-23
- https://vercel.com/docs/observability/observability-plus — Vercel — 2026-07-06

Aggregators
- https://composio.dev/pricing — Composio — new pricing from 2026-08-15
- https://docs.composio.dev/toolkits and the toolkit pages for facebook, linkedin, twitter, youtube, tiktok, pinterest — Composio — no page dates
- https://www.ayrshare.com/pricing/ and https://www.ayrshare.com/docs/help-center/product/what_social_networks_are_supported.md — Ayrshare — copyright 2026
- https://postiz.com/pricing and https://github.com/gitroomhq/postiz-app — Postiz — copyright 2026
- https://docs.zernio.com/pricing (redirect from https://docs.getlate.dev/pricing) — Zernio — no date shown (re-opened 2026-10-24)
- https://buffer.com/pricing — Buffer — 2025-11 (re-opened 2026-10-24)
- https://www.hootsuite.com/plans — Hootsuite — no date shown (re-opened 2026-10-24)

Estate files read
- `/Users/phillmcgurk/.claude/skills/library/connections.md` — 87 lines, read 2026-10-23
- `/Users/phillmcgurk/.claude-worktrees/Unite-Group-nexus-brand` at ref a3e576e6ebe56af39e0aeb3e1073bccdc23eaa63 (branch `feat/nexus-brand-assets`) — files named in section 6, read 2026-10-23, with `layout.tsx`, `google-search-console.ts` and `FOUNDER-QUEUE.md` re-read 2026-10-24
- `/Users/phillmcgurk/Unite-Group/.git/refs/heads/feat/nexus-brand-assets` and `/Users/phillmcgurk/Unite-Group/.git/worktrees/Unite-Group-nexus-brand/HEAD` — branch tip a3e576e6ebe56af39e0aeb3e1073bccdc23eaa63, worktree on that branch, read 2026-10-24
- `/Users/phillmcgurk/.claude/skills/connecting-meta-facebook-instagram/SKILL.md` — 84 lines, re-read 2026-10-24
- `/Users/phillmcgurk/.claude/projects/-Users-phillmcgurk/memory/founder-cost-law-20-dollars-a-month.md` — modified 2026-09-18
- `/Users/phillmcgurk/2nd Brain/2nd Brain/Wiki/nexus-doctrine.md` — updated 2026-10-23 (section 5, rule 10; loaded by the SessionStart hook)

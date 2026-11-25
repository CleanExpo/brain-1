---
type: wiki
updated: 2026-11-25
---

# Selling channels for Unite-Group in Australia and New Zealand (developer and seller docs, seen 25/11/2026)

**Summary.** Read on 25/11/2026 from the platforms' own developer and seller pages, by four research passes. For services, digital products and training, the platform "shops" are closed: Meta's Commerce Policies ban services and downloadable digital goods (so Marketplace, Facebook Shops and Instagram Shopping are out), Google Shopping bans services and most digital content, ChatGPT apps may sell physical goods only, and ChatGPT shopping, Instant Checkout and Microsoft Copilot Checkout are US-first and not open in Australia. What works today: ads that send people to our own site (Google Search, Meta, LinkedIn, Microsoft), lead forms (Meta and LinkedIn), being readable by AI search crawlers, and organic posting. Unite-Group itself cannot hold a Google Business Profile because it is online only (see [[google-business-profile-online-only-and-home-page-position-map-2026-10-24]]). The ranked plan that uses this page is [[income-plan-ranked-2026-11-25]]; the law and selling methods are on [[selling-methods-and-law-au-nz-2026-11]]. Shopify detail lives on [[shopify-developer-reference]] and [[shopify-selling-2026-2027]]; Part C below covers only Shopify's channels for services and AI selling.

How to read it: every claim carries `(source: URL, seen 2026-11-25)`. "search summary only" means the page itself could not be opened and the line rests on a search result. UNVERIFIED means no page we opened confirmed it. Several Meta help pages returned 404 and X developer pages returned 402 on 25/11/2026.

## Fit at a glance (cards $249-$449, CARSI courses, RestoreAssist and Unite CRM software)

| Channel | AU / NZ | Can it carry our offers? | Use now? |
|---|---|---|---|
| Facebook Marketplace, Facebook Shops, Instagram Shopping | UNVERIFIED (Meta pages 404) | No: services and downloadable digital goods banned; Shops checkout ended 04/09/2025 | No |
| Meta ads to our own site, Lead Ads, click-to-message | Not region-gated on pages read | Yes | Yes, small capped test |
| Meta Conversions API | Not region-limited on pages read | Measurement only | Later, if a paid test earns a second round |
| X Ads API and posting API | UNVERIFIED | Ads yes; API is pay-per-use | Low priority |
| Google Merchant Center, Shopping, free listings | AU and NZ supported | No for services and most digital content | No |
| Google Search ads, Performance Max with lead goals | AI Max in AU/NZ from trade press only | Yes (PMax can run without a feed) | Yes, small capped test |
| Google Business Profile | AU and NZ | Only for businesses that meet customers in person | Not for Unite-Group; maybe CARSI (UNI-3556) |
| Google UCP / AI Mode agentic checkout | Australia named for "next year"; NZ not named; interest form | Services and digital goods not stated | Watch |
| Microsoft Advertising, Merchant Center | AU/NZ Shopping reported (fetch summary) | Search ads yes; Shopping policy unread | Second channel after Google (campaigns can be imported) |
| Microsoft Copilot Checkout | US only, pilot | No | No |
| OpenAI ChatGPT shopping, Instant Checkout, ACP | Feeds default to US; Australia Post says not available in Australia yet | Apps: physical goods only | No; keep OAI-SearchBot allowed |
| LinkedIn ads, Lead Gen Forms, Conversions API | AUD minimums UNVERIFIED | Yes, best fit for B2B software and training | Yes, for RestoreAssist and Unite CRM |
| LinkedIn Sales Navigator API (SNAP) | n/a | Closed to new applicants | No |
| Shopify Agentic Storefronts (ChatGPT and others) | Store must sell to US customers | Services and digital goods in AI channels UNVERIFIED | No |

Grounded 2026-11-25: unite-group.in/robots.txt lists OAI-SearchBot, ChatGPT-User, ClaudeBot, Claude-SearchBot and PerplexityBot with only /founder/, /api/, /docs and /auth/ disallowed, so the one open OpenAI step is already done — https://unite-group.in/robots.txt (fetched 2026-11-25). The earlier block of GPTBot and ChatGPT-User recorded on [[living-business-cards-offer-2026-10-23]] is gone.

## Part A: Meta and X
Researched 2026-11-25. Read-only. Official pages were read via fetch where possible; several Meta Business Help and X developer pages returned 404 or 402, so some points rest on search summaries and are marked. Pages seldom show a "last updated" date; where none was shown it is noted as "no date shown".

### A1. Facebook Marketplace

1. Lets individuals list physical goods for local sale; it is a consumer-to-consumer venue, not a storefront for services or downloads.
2. AU/NZ: Marketplace exists in both, but neither page I read states AU/NZ availability or rules. AU/NZ: UNVERIFIED. The commerce policy names only the EEA, the Philippines and India as places where business sellers may lose Marketplace access; AU and NZ are not named.
3. Policy limits: Commerce Policies say commerce content may not promote buying, selling or trading services, except through the WhatsApp Business app or Appointments on Facebook/Instagram. They also bar downloadable digital content, digital subscriptions and digital accounts. Marketplace's own safety page lists digital products and subscriptions as not allowed (as summarised by search; the policy page itself was fetched and confirmed the text).
4. Integration: none relevant. No supported API for listing services or digital goods.
5. Cost: not stated on the pages read.
6. Fit: poor. Video business cards ($249-$449, a service plus digital file), online courses and B2B software are services or digital goods. Do not plan on Marketplace.
7. (source: https://www.facebook.com/policies_center/commerce, seen 2026-11-25, no date shown) (source: https://www.meta.com/safety/scam-prevention/marketplace-safety/, seen 2026-11-25, via search summary only)

### A2. Facebook Shops and Meta Commerce Manager

1. A catalogue-driven shop on a Page; since the checkout sunset, buyers are sent to the seller's own website to pay.
2. AU/NZ: Meta's developer guide does not name AU or NZ. Secondary coverage says Meta ended Shops for NZ and most of APAC on 2023-08-10 unless checkout was enabled, with Australia reported as excluded from that deadline. One October 2026 blog (low reliability) says Australia is in an "open beta" and NZ is not listed. Status for AU: UNVERIFIED. Status for NZ: UNVERIFIED, leaning not available.
3. Policy limits: the Commerce Policies bar services (except via Appointments / WhatsApp Business app) and downloadable digital content, subscriptions and accounts. Physical or approved-category goods only. Shops detailed eligibility criteria were not shown on the page I read. 2025-2026 changes: Meta developer guide says Shops checkout on Facebook and Instagram ended on 2025-09-04; Graph API v26.0 (released 2026-07-29) confirms checkout "has been sunset" and deprecates the Commerce Order Management API. Calls are blocked on v26.0+ from 2026-07-29 and the 47 endpoints are removed from all versions on 2026-10-27, with no replacement.
4. Integration: product feed as CSV or XML, with the Batch API for inventory updates. The order-management endpoints are gone.
5. Cost: not stated.
6. Fit: poor for services, courses and software, because all three fall under the services and digital-goods bans. Could carry a physical item only (for example a printed card or NFC card), which is UNVERIFIED as eligible.
7. (source: https://developers.facebook.com/documentation/ads-commerce/commerce-platform/project-guide, seen 2026-11-25, no date shown) (source: https://developers.facebook.com/docs/graph-api/changelog/version26.0, seen 2026-11-25, v26.0 released 2026-07-29) (source: https://innovatedigital.nz/is-this-the-end-of-facebook-and-instagram-shops/, seen 2026-11-25, search summary only) (source: https://www.stuff.co.nz/business/132798282/facebook-instagram-changes-a-blow-to-new-zealand-businesses, seen 2026-11-25, search summary only)

### A3. Instagram Shopping (product tags)

1. Lets an eligible business or creator account tag catalogue products in posts and stories.
2. AU/NZ: a 2026 vendor setup guide lists Australia and New Zealand as supported; a Lightspeed help article lists only Australia. No Meta page opened confirms either. AU/NZ: UNVERIFIED.
3. Limits: same Commerce Policies (no services, no downloadable digital content or subscriptions). Needs a business profile, a Facebook Page, a supported market and at least one eligible product (per secondary sources).
4. Integration: via the same catalogue and Commerce Manager as Shops.
5. Cost: not stated.
6. Fit: poor for the three offers; the policy bans the product types.
7. (source: https://www.facebook.com/policies_center/commerce, seen 2026-11-25, no date shown) (source: https://businessho.com/how-to-start-an-instagram-shop/, seen 2026-11-25, search summary only) (source: https://x-series-support.lightspeedhq.com/hc/en-us/articles/47317968593307, seen 2026-11-25, search summary only)

### A4. Meta Ads (Advantage+, Lead Ads / Instant Forms, click-to-message ads)

1. Paid ads on Facebook, Instagram, Messenger, and WhatsApp Status that send people to a website, an in-app form, or a chat.
2. AU/NZ: ads are not geography-gated on any page I read; AU/NZ targeting specifics UNVERIFIED on a primary page. Ad policies prohibit nothing here that the Commerce Policies ban for ads that link to your own website (the commerce bans apply to commerce features; ad-policy wording for services and courses was not checked: UNVERIFIED).
3. Changes: the legacy Advantage+ Shopping/App campaign APIs were closed (new creation blocked on v24.0, 2025-10-08; creation and updates blocked on all versions by 2026-05-19; remaining legacy campaigns to be paused with v26.0). The replacement is unified Advantage+ campaigns: set `advantage_state` to ADVANTAGE_PLUS_SALES, ADVANTAGE_PLUS_APP or ADVANTAGE_PLUS_LEADS, with budget, audience and placement all Advantage+ enabled. v26.0 also: ad sets with relaxable targeting must set `targeting_automation.advantage_audience` explicitly; Instagram Explore placement removed; Poll ads removed 2026-10-27.
4. Integration (Lead Ads): need a Facebook Page, an app, App Review for `leads_retrieval` and `pages_manage_ads`, then Business Verification; apps in Development mode cannot retrieve leads (except app role holders). Retrieve leads via Graph API bulk reads, webhooks, or the Leads Center in Meta Business Suite; send CRM outcomes back via Conversions API. Marketing API v26.0 is current (v27.0 appears in WhatsApp examples).
5. Cost: ad spend only; no API fee stated. Click-to-WhatsApp ads open a free-messaging window of up to 7 days.
6. Fit: strong. Ads that send people to your own website, a Lead Form, or a WhatsApp/Messenger chat are the supported route for services, courses and B2B software, since Shops and Marketplace are closed to them. Lead Ads and Advantage+ Leads suit B2B software and course enquiries; the website route suits the $249-$449 card.
7. (source: https://developers.facebook.com/docs/marketing-api/guides/lead-ads, seen 2026-11-25, no date shown) (source: https://developers.facebook.com/blog/post/2026/02/13/asc-and-aac-deprecation-mapi-v25/, seen 2026-11-25, via search summary only, posted 2026-02-13) (source: https://developers.facebook.com/docs/marketing-api/advantage-campaigns, seen 2026-11-25, via search summary only) (source: https://developers.facebook.com/docs/graph-api/changelog/version26.0, seen 2026-11-25, released 2026-07-29)

### A5. Conversions API (CAPI) and Marketing API basics

1. Lets your server send conversion events (purchase, lead) straight to Meta, alongside or instead of the browser pixel, so ad optimisation and measurement still work when browsers block tracking.
2. AU/NZ: not region-limited on the pages read; AU/NZ UNVERIFIED as a statement.
3. Limits: events and user data must follow Meta's business tools terms (not read: UNVERIFIED). Customer data parameters are sent hashed; the v26 Business SDK normalises and hashes automatically.
4. Setup: needs a Pixel (dataset) and a Meta Business Suite/Business portfolio. Get an access token in Events Manager, Settings, "Generate access token" under Conversions API, or assign the pixel to a system user in Business Settings and generate a token; no App Review needed. Send `POST /{pixel_id}/events` with `event_name`, `event_time`, `user_data` (such as hashed `em`, `ph`) and `custom_data` (`currency`, `value`). Deduplicate browser and server by sending the same `event_id` and `event_name`; Meta drops the later duplicate within 48 hours. Meta recommends the "Redundant" setup (pixel plus server). Verify in Events Manager (Test Events, Diagnostics, Event Match Quality). The v26 Business SDK includes a Parameter Builder to generate `fbc`, `fbp` and related fields.
   No-code: Events Manager offers partner integrations; Shopify's Facebook and Instagram channel is the common no-code route (vendor sources). I found no official Meta-built Stripe connector; Zapier has a Stripe-to-Facebook-conversions workflow (third party). Stripe: UNVERIFIED as a native partner.
   Marketing API: Graph-based REST API for campaigns, ad sets, ads, creatives and insights; versions roll roughly three times a year; v26.0 is current.
5. Cost: no API charge stated on pages read.
6. Fit: strong and worth doing once ads run. Send a `Purchase` event on card order and a `Lead` or `Purchase` on course and software sign-up, from the same server that takes the payment.
7. (source: https://developers.facebook.com/docs/marketing-api/conversions-api/get-started, seen 2026-11-25, no date shown) (source: https://developers.facebook.com/documentation/ads-commerce/conversions-api/guides/end-to-end-implementation, seen 2026-11-25, no date shown) (source: https://developers.facebook.com/docs/graph-api/changelog/version26.0, seen 2026-11-25) (source: https://zapier.com/apps/facebook-conversions-business/integrations, seen 2026-11-25, search summary only)

### A6. WhatsApp Business Platform and Messenger automation

1. Lets a business message customers through an official API (WhatsApp) or Page inbox (Messenger), with strict windows and opt-in.
2. AU/NZ: WhatsApp pricing page puts AU and NZ in the "Rest of Asia Pacific" rate region and notes AUD billing is available; no specific AU/NZ rates were shown (rate card is a separate file I did not open).
3. Rules: WhatsApp requires opt-in before messaging (policy update of November 2024); the opt-in must name the business and state that the person agrees to receive messages. A 24-hour customer service window opens when the user messages; each user message resets it; after it closes you may send only pre-approved templates. Messenger: standard window 24 hours; up to 7 days after a Click-to-Messenger/Instagram Direct ad message; message tags only for approved uses; Human Agent tag gives 7 days; one-time notification token. Developer policy (via search): do not use Messenger or Instagram messaging to sell digital goods; the Messenger page I read did not address digital goods, so UNVERIFIED on that page.
4. Integration: WhatsApp Cloud API (send messages endpoint, v27.0 shown in examples), webhooks for inbound messages, approved templates.
5. Cost (WhatsApp): per delivered message since 2025-07-01, by category and recipient country. User-to-business messages free. 1,000 free service messages per month per number; charging for service messages beyond that began 2026-10-01. Free entry-point window up to 7 days after a click-to-WhatsApp ad. A "Meta Business Agent" category (from 2026-07-01) is priced per token at $2.00 per million tokens per the page. Meta may change prices only on 1 Jan, 1 Apr, 1 Jul or 1 Oct.
6. Fit: strong for B2B enquiries and course questions via click-to-WhatsApp ads. Send quotes and onboarding by template after opt-in. Don't use it to deliver the digital product itself without checking the messaging-policy clause above.
7. (source: https://developers.facebook.com/docs/whatsapp/pricing, seen 2026-11-25, no date shown) (source: https://developers.facebook.com/docs/whatsapp/overview/getting-opt-in, seen 2026-11-25, no date shown) (source: https://developers.facebook.com/docs/whatsapp/cloud-api/guides/send-messages, seen 2026-11-25, no date shown) (source: https://developers.facebook.com/docs/messenger-platform/policy/policy-overview, seen 2026-11-25, no date shown) (source: https://developers.facebook.com/devpolicy/, seen 2026-11-25, search summary only)

### B1. X API (posting, access tiers, pricing)

1. Programmatic access to read and post on X; pricing is now pay-per-use with prepaid credits.
2. AU/NZ: no country restriction stated on pages read; AU/NZ UNVERIFIED.
3. Limits: the docs say plans are pay-per-usage with no subscriptions, capped at 3 million post reads per monthly billing cycle; above that, Enterprise. Spend limits can be set per billing cycle. The official docs pages did not mention the Free, Basic or Pro tiers. Secondary sources say the Free tier closed to new projects on 2026-02-06 and Basic subscribers were migrated to pay-per-use from 2026-06-01; one source says legacy Pro was deprecated on 2026-08-14. Treat those as UNVERIFIED.
4. Integration: sign up and create an app at console.x.com, get keys and Bearer Token, buy credits. Posting uses the create-post endpoint (v2).
5. Cost (official pricing page, no date shown, "prices subject to change"): post create $0.015 per request; post create containing a URL $0.200 per request; post read $0.005 per resource; user read $0.010; owned reads $0.001. Currency stated as dollars without specifying USD or AUD: UNVERIFIED currency. Posting 100 promotional posts that contain links would be about $20.00 at the stated URL rate (own arithmetic).
6. Fit: weak-to-medium. Organic posting costs 13 times more per post when it contains a link, which is most marketing posts. Use for low-volume scheduled posts or not at all; paid ads matter more.
7. (source: https://docs.x.com/x-api/getting-started/pricing, seen 2026-11-25, no date shown) (source: https://docs.x.com/x-api/getting-started/about-x-api, seen 2026-11-25, no date shown) (source: https://roboin.io/article/en/2026/02/08/x-transitions-api-to-pay-per-use-model-ending-free-plan/, seen 2026-11-25, secondary) (source: https://opentweet.io/x-api-pricing, seen 2026-11-25, secondary)

### B2. X Ads API, website conversion campaigns, X Pixel and Conversion API

1. Lets approved apps manage X ad campaigns and send conversion events; the X Pixel is the browser tag and the Conversion API is the server route.
2. AU/NZ: not stated on pages read. UNVERIFIED.
3. Limits: access is by application. Two levels: Conversion Only (web and mobile conversion endpoints) and Standard Access (analytics, campaign management, creatives, custom audiences, conversions). Search summary says review takes up to 3 business days; the access-guide page itself did not state a review time. Website conversion campaigns require the X Pixel and/or Conversion API. Lead generation objective specifics not confirmed: UNVERIFIED.
4. Steps: create developer account at console.x.com, create an app, store keys and tokens, submit the Ads API Access Form (docs.x.com/forms/ads-api-access) for each app, then regenerate user tokens and test with `GET accounts`. Conversion API is server-side, usable with or without the Pixel; use the same Event ID in both for dedup; limit 60,000 requests per 15 minutes, 500 events each (search summary). An official server-side Google Tag Manager template exists.
5. Cost: no Ads API fee stated on the access guide; the guide notes Basic X API access is needed, and the X API is now pay-per-use. Ad spend is separate. Cost beyond that UNVERIFIED.
6. Fit: low priority. Reach for AU/NZ small-business buyers is unverified; Meta gets the budget first.
7. (source: https://docs.x.com/x-ads-api/getting-started/step-by-step-guide, seen 2026-11-25, no date shown) (source: https://docs.x.com/x-ads-api/measurement/web-conversions, seen 2026-11-25, search summary only) (source: https://business.x.com/en/help/campaign-setup/create-website-conversions-campaign.html, seen 2026-11-25, search summary only) (source: https://docs.x.com/x-ads-api/measurement/gtm-server-side, seen 2026-11-25, search summary only)

### Five most useful facts
1. Meta Commerce Policies bar services (except Appointments or the WhatsApp Business app) and downloadable digital content and subscriptions, so Marketplace, Shops and Instagram Shopping are not routes for the cards, courses or software.
2. Meta's native Shops checkout is sunset (2025-09-04 guide; v26.0 on 2026-07-29), so any shop sends buyers to your website anyway.
3. The workable Meta route is ads to your own site, Lead Ads and click-to-WhatsApp, with the Conversions API sending server-side purchase and lead events (token from Events Manager, no App Review, dedup by `event_id`).
4. Lead Ads retrieval needs App Review (`leads_retrieval`, `pages_manage_ads`) plus Business Verification; Leads Center in Business Suite avoids code.
5. X API is pay-per-use: $0.015 per post, $0.200 per post with a URL; Ads API needs a separate access form.

### UNVERIFIED items
- AU and NZ availability of Marketplace business use, Shops, Instagram Shopping (primary Meta help pages returned 404).
- Whether Meta ad policy permits ads for courses, services and software to AU/NZ audiences without extra restrictions.
- Whether Shops/Instagram tags allow any physical item such as printed cards.
- Stripe as a native Meta CAPI partner.
- Current status of X Free, Basic and Pro tiers (only secondary sources); currency of X prices.
- X Ads API review time (3 business days from search summary only), cost, and AU/NZ availability; lead-gen objective details.
- WhatsApp AU/NZ rate card figures.
- Any "last updated" dates; almost no page showed one.

## Part B: Google and Microsoft
Seen 2026-11-25. Read-only. Most Google help pages show no "updated" date (only a 2026 copyright footer); that is stated per line. Anything not confirmed from an opened page is marked UNVERIFIED.

### A1. Google Merchant Center and product feeds
1. What it does: you upload a product feed and Google shows those products in Shopping ads and free listings.
2. AU/NZ: Australia (AUD) and New Zealand (NZD) are both in the supported countries table, with the Shopping tab available to users there. (source: https://support.google.com/merchants/answer/160637?hl=en, seen 2026-11-25, no updated date shown)
3. Policy limits (this is the key constraint):
   - Services are not allowed: "labor, time, effort, expertise, or actions which do not result in ownership of a tangible product". Examples include accounting, financial planning, streaming content.
   - eBooks/digital books (PDF, ePub, MOBI) are not allowed in Shopping ads (the page says this does not apply to free listings).
   - Goods needing extra software installed to complete purchase are not allowed.
   - Digital content on recurring payment subscriptions is not allowed. Allowed: magazine/newspaper subscriptions and prepaid software subscriptions that auto-renew only annually.
   - Online courses are not mentioned by name. A course or a custom video-card service is closest to "services" or "digital content", so assume it will be disapproved. UNVERIFIED either way.
   - So: $249-$449 video business cards (a service with a digital deliverable) and training courses are poor fits. B2B software on a monthly subscription is also not allowed. Annual-only prepaid auto-renew software is the one allowed shape.
   (source: https://support.google.com/merchants/answer/6150006?hl=en, seen 2026-11-25, no updated date)
4. Developer steps: see A2.
5. Cost: Shopping ads cost per click via Google Ads; free listings are free (free-listings page https://support.google.com/merchants/answer/13889434 appeared in search; not opened, so price details UNVERIFIED). No rates found. Do not quote any.
6. Fit: low for cards and courses. Reasonable only for any physical product or annual prepaid software. Do not build the feed first; test one product in the Merchant Center diagnostics and see whether it is disapproved.

### A2. Merchant API (replaces Content API for Shopping)
1. What it does: the programmatic way to manage Merchant Center accounts, data sources and products.
2. AU/NZ: not country-restricted in the docs I opened; no statement either way. UNVERIFIED for AU/NZ specifically.
3. Policy limits: same as A1; the API does not bypass policy.
4. Integration:
   - Content API for Shopping sunset date was 18 Aug 2026; intermittent HTTP 410 errors from 1 Sep 2026; full decommissioning expected early 2027; extensions do not go beyond that. (source: https://developers.google.com/shopping-content/guides/sunset, seen 2026-11-25)
   - Use Merchant API v1 (GA July 2025 release notes). v1beta was discontinued May 2026; v1 and v1alpha remain. (source: https://developers.google.com/merchant/api/latest-updates, seen 2026-11-25)
   - Auth is OAuth 2.0. API keys are not supported. Create a dedicated Google Cloud project (not a shared one), take its Project Number, call `registerGcp` in the Accounts sub-API by an Admin user, add developers with the `API_DEVELOPER` role. (source: https://developers.google.com/merchant/api/guides/authorization/overview, seen 2026-11-25)
   - Quickstart steps: create Merchant Center account, create Cloud project, set up auth, register as developer, insert first product. Base URL and exact OAuth scope were not shown on the page I opened. UNVERIFIED. (source: https://developers.google.com/merchant/api/guides/quickstart, seen 2026-11-25)
   - Newer: UCP checkout reporting contexts, `UcpCheckoutManagement` service (limited access, Aug 2026), UCP agentic performance reports (v1alpha, Oct 2026), Merchant API MCP service (alpha, May 2026). (latest-updates page above)
5. Cost: no API fee stated on pages opened. UNVERIFIED.
6. Fit: only worth building if a feed is worth having (see A1). Build against v1 only; never the Content API.

### A3. Shopping ads, Performance Max, AI Max
1. What it does: paid ads that use your feed (Shopping, PMax retail) or your site and goals (PMax lead gen, AI Max for Search).
2. AU/NZ: AI Max for Search rolled out across Australia and New Zealand (trade press, June 2026). (source: https://www.bandt.com.au/google-rolls-out-ai-max-in-australia-promises-27-more-conversions/, search result only, page not opened, seen 2026-11-25). AI Max for Shopping/PMax in AU/NZ is UNVERIFIED (IT Brief, May 2026, says extended to Shopping, not AU-specific: https://itbrief.com.au/story/google-expands-ai-max-to-shopping-travel-ad-formats, search result only).
3. Policy: feed-based PMax needs a linked Merchant Center and a product feed, so A1 limits apply. PMax with lead-generation goals can run without a feed (Google lead-gen guidance, search result: https://support.google.com/google-ads/answer/13775965?hl=en-AU; not opened).
4. Integration: Google Ads API; not researched in depth. UNVERIFIED.
5. Cost: auction (pay per click). No figures found.
6. Fit: for cards, courses and B2B software the practical route is PMax/Search with lead or sales conversion goals pointing at your own site, not Shopping feeds.

### A4. Google Business Profile and its APIs
1. What it does: your free map/search listing with reviews, posts, hours.
2. AU/NZ: Australia and New Zealand are in the supported countries list. (source: https://support.google.com/business/answer/6270107?hl=en-AU, seen 2026-11-25)
3. Eligibility: needs a physical location customers can visit, or a business that travels to customers. Service-area businesses get one profile and should hide their address. Virtual offices and P.O. boxes are not eligible; co-working only if signed, staffed and receiving customers. The page never says "online-only", but an online-only business with no premises or travel does not meet the rule. (source: https://support.google.com/business/answer/3038177?hl=en, seen 2026-11-25) Practical read: a purely online card/course/software business is likely ineligible; a business that serves clients in person from a real, staffed address is eligible.
4. Integration: API access needs a Google Account, a valid business reason, a Cloud project and a business website, applied for via a prerequisites page. Posts, photos, reviews can be managed. (source: https://developers.google.com/my-business/content/overview, seen 2026-11-25). The v4 reference lists localPosts and reviews (get, list, updateReply, deleteReply), base `https://mybusiness.googleapis.com`; no products resource (service lists are location data). (source: https://developers.google.com/my-business/reference/rest, seen 2026-11-25). Whether v4 reviews/posts are deprecated: UNVERIFIED.
5. Cost: free (no fee stated; UNVERIFIED on the opened pages).
6. Fit: useful for local trust and reviews only if a legitimate staffed or travel-to-customer base exists. Do not create a profile with a fake address.

### A5. Local Services Ads
1. What it does: pay-per-lead ads for verified local service providers.
2. AU/NZ: not listed. The Help Center country selector shows Austria, Belgium, Canada, France, Germany, Ireland, Italy, Spain, Switzerland, UK, US. (source: https://support.google.com/localservices/answer/6224841, seen 2026-11-25). The Ads help page names no Australian requirements (https://support.google.com/google-ads/answer/6226575?hl=en-AU). Conclusion: not available in AU/NZ as far as published; the selector may not be the complete country list, so treat as "not confirmed".
3-6. Not applicable to online cards/courses/software in any case.

### A6. Google agentic commerce: UCP, AP2, AI Mode, Gemini
1. What it does: Universal Commerce Protocol (UCP) lets shoppers buy directly inside AI Mode in Search and Gemini; merchant stays merchant of record. AP2 (Agent Payments Protocol) is the open payment-authorisation protocol UCP is compatible with. (sources: https://developers.google.com/merchant/ucp ; AP2 launch: https://cloud.google.com/blog/products/ai-machine-learning/announcing-agents-to-payments-ap2-protocol, search result only, Sept 2025)
2. AU/NZ: Australia is named. Merchant Center help scopes UCP checkout to products eligible in the US, Canada and Australia; New Zealand not mentioned. (source: https://support.google.com/merchants/answer/16837055?hl=en). Marketing Live post (20 May 2026): UCP checkout rolling out in Canada and Australia "in the coming months"; AI performance insights roll out in AU, CA, IN, NZ, US. (source: https://blog.google/products-and-platforms/products/shopping/shopping-updates-google-marketing-live). The onboarding page says the Merchant Center UCP integration is rolling out in the US "with Australia and Canada to follow next year" (i.e. 2027). (source: https://support.google.com/merchants/answer/16992327?hl=en). So: Australia likely 2027 for self-serve; a current live date is UNVERIFIED. NZ: not covered for checkout.
3. Policy: the pages do not say whether services or digital products are eligible (UNVERIFIED). It builds on Merchant Center feeds, so A1 limits likely apply.
4. Integration: finish the technical build in the UCP developer guide first, submit the interest form, wait to be selected, then use the sandbox in Merchant Center. Native checkout is default; REST and MCP bindings; payment through payment handlers; Google Pay with a Google Pay & Wallet Console account; listings need the `native_commerce` checkout eligibility attribute. A Merchant Center account is needed. (sources: developers.google.com/merchant/ucp and the two support pages above)
5. Cost: not stated. UNVERIFIED.
6. Fit: watch only. Product eligibility for services and digital items is unknown, and AU access is invitation-based.

### B1. Microsoft Merchant Center and Microsoft Advertising Shopping
1. What it does: free-to-open Microsoft Merchant Center (MMC) holds your feed for Shopping campaigns on Bing, Microsoft network and Copilot.
2. AU/NZ: a help page snippet confirms Microsoft Merchant Center supports Shopping campaigns in Australia and New Zealand (source: https://help.ads.microsoft.com/#apex/ads/en/60001/1-500, fetched summary only; the page is JavaScript-driven and I could not read the table myself). An old developer page also lists AU and NZ (https://msdn.microsoft.com/library/dn913150.aspx, search result, dated). Treat as probable, not fully verified.
3. Policy: I could not read Microsoft's Shopping policy for services/digital goods (page redirects to a script-driven help page). UNVERIFIED. Microsoft restricts "software, freeware and shareware" ads and bars charging for items widely free elsewhere (search result: https://about.ads.microsoft.com/en-us/policies/restricted-categories/alcohol, index only). Do not assume Google's rules apply.
4. Integration: MMC account plus feed; import from Google Ads. Microsoft added import of Google PMax campaigns (April 2026 post says rolled out to all advertisers; AU-specific rollout not stated). (source: https://preview-about.ads.microsoft.com/en/blog/post/april-2026/performance-max-updates-and-other-product-news-for-april-2026, search result only). Microsoft Advertising has its own Campaign Management API (not researched; UNVERIFIED).
5. Cost: pay per click; no figures found.
6. Fit: second priority; the cheap move is importing whatever Google campaigns exist, once Google side works.

### B2. Copilot Checkout and agentic commerce (Microsoft)
1. What it does: shoppers buy inside Copilot; merchant stays merchant of record; works via MMC feed with UCP attributes, or PayPal/Stripe/Shopify routes.
2. AU/NZ: not available. Microsoft's page says only the US market is supported and eligibility is currently English-language merchants selling to US buyers in USD; expansion planned, no timeline. (source: https://about.ads.microsoft.com/en/solutions/technology/agentic-commerce, seen 2026-11-25, no page date; it cites sources Aug-Nov 2025). Launch post 8 Jan 2026: US first on Copilot.com, Shopify merchants auto-enrolled, PayPal/Stripe merchants apply by form. (source: https://about.ads.microsoft.com/en/blog/post/january-2026/conversations-that-convert-copilot-checkout-and-brand-agents)
3-5. Copilot Checkout setting is pilot-only for select customers; no fees stated.
6. Fit: nil for AU/NZ now.

### B3. Bing Places for Business
1. What it does: free business listing in Bing search and Maps.
2. AU/NZ: not stated on the Microsoft post (markets not listed). A third-party claim says 190+ countries (Birdeye, unverified). UNVERIFIED.
3. Eligibility: not stated for service-area or online-only. UNVERIFIED.
4. Integration: new portal at bing.com/forbusiness since 3 Oct 2025; "Import from Google" keeps name, hours, contact; bulk editing. No API found. (source: https://blogs.bing.com/search/October-2025/Introducing-the-New-Bing-Places-for-Business-Built-for-Business-Owners,-Powered-by-Research, seen 2026-11-25)
5. Cost: free.
6. Fit: only after a valid Google Business Profile exists.

### Five most useful facts
1. Google Shopping bans services, eBooks/PDFs in ads, monthly-subscription digital content and software needing extra install; cards, courses and monthly B2B software are unlikely to be accepted. (https://support.google.com/merchants/answer/6150006?hl=en)
2. Content API for Shopping is dead (sunset 18 Aug 2026, errors since 1 Sep); build only on Merchant API v1 with OAuth 2.0, no API keys.
3. Merchant Center supports AU and NZ for Shopping; Business Profile supports AU and NZ but needs a real premises or travel-to-customer model.
4. Google UCP checkout names Australia (not NZ), is invitation-based, and the onboarding page points to Australia "next year" (2027); service/digital eligibility is not stated.
5. Microsoft Copilot Checkout is US-only, USD, English; Local Services Ads is not listed for AU/NZ.

### UNVERIFIED list
- Whether Google lists online courses specifically; whether free listings accept services/courses (policy page 12073010 did not load the right content).
- Merchant API base URL and exact OAuth scope; any Merchant API fee.
- Whether UCP checkout is live in Australia today; any NZ plan; service/digital eligibility for UCP; UCP cost.
- AI Max for Shopping/PMax in AU/NZ (only AI Max for Search AU/NZ reported by trade press).
- Local Services Ads in AU/NZ (not listed, not explicitly denied).
- Business Profile v4 posts/reviews deprecation status; GBP API fees.
- Microsoft Shopping policy on services/digital goods; Microsoft Ads API details; AU/NZ for Microsoft's April 2026 PMax import.
- Bing Places AU/NZ and service-area handling.
- Pricing, cost per click, fees of any channel (none found; none invented).

## Part C: OpenAI, LinkedIn and Shopify
Seen 2026-11-25. Read-only. UNVERIFIED = not confirmed by a primary source. Pages mostly show no "updated" date unless stated.

### A. OpenAI

#### 1. What it does
ChatGPT surfaces products from merchant feeds and (for approved partners) can pass buyers to checkout; the Apps SDK/Plugins let you build apps inside ChatGPT on MCP; OAI-SearchBot lets your site be cited in ChatGPT search.

#### 2. AU/NZ availability
- Product feeds: the feed spec says standard uploads use `target_countries ["US"]` and `store_country US`; the shared format "currently represents US, CA, and MX"; additional markets "require OpenAI to confirm the integration and its allowed countries and currencies". AU/NZ not listed. (source: https://developers.openai.com/commerce/specs/file-upload/products, seen 2026-11-25)
- Onboarding path is Business Hub: claim business, verify identity, upload products, pick countries and currencies. The page lists no other geographic limit, but AU/NZ are not confirmed. (source: https://developers.openai.com/commerce/guides/get-started, seen 2026-11-25)
- Australia Post says selling on AI chat platforms like ChatGPT "isn't available in Australia yet" (published 30 Jan 2026, later updated, update date not shown). (source: https://auspost.com.au/business/business-ideas/selling-online/preparing-your-business-for-agentic-commerce, seen 2026-11-25)
- OAI-SearchBot and ChatGPT search crawling: no country limit on the bot docs. Buyer-side AU/NZ availability of shopping features: UNVERIFIED.
- Apps SDK/Directory: regions of publication not stated on the guidelines page. UNVERIFIED for AU/NZ.

#### 3. Eligibility and policy limits
- Instant Checkout is effectively wound down. OpenAI said it is "moving to Apps"; ChatGPT now prioritises search and discovery, merchants use their own checkout. Reported 6 Mar 2026. (source: https://www.digitalcommerce360.com/2026/03/06/openai-shifts-checkout-plans-agentic-commerce-strategy/, seen 2026-11-25). Submission guidelines still say "Instant Checkout is in beta and limited to select marketplace partners". (source: https://developers.openai.com/apps-sdk/app-submission-guidelines, seen 2026-11-25)
- ACP is an open Apache-2.0 standard co-developed by Stripe and OpenAI; businesses stay merchant of record. Spec versions are date-based and in beta; latest stable 2026-04-17 (adds cart, feed, orders, authentication, MCP). Delegated payment has its own OpenAPI spec. Only OpenAI and Stripe are named as implementers. (sources: https://www.agenticcommerce.dev; https://github.com/agentic-commerce-protocol/agentic-commerce-protocol, seen 2026-11-25)
- Apps/Plugins commerce rule (decisive for you): "Plugins may conduct commerce only for physical goods. Digital products or services, including subscriptions, digital content, tokens, or credits, are not allowed." Checkout must be external on your own domain. Developer must be a verified individual or organisation. No new sign-up flows in the app; demo account required for authenticated MCP. (source: https://developers.openai.com/apps-sdk/app-submission-guidelines, seen 2026-11-25)
- Feed spec has an `is_digital` field but "requires setup"; services not addressed. No policy for services. (source: https://developers.openai.com/commerce/specs/file-upload/products)
- Product-feed delivery: manual upload, hosted HTTPS URL or SFTP; feed does not confirm purchases, live site must verify offer. (source: https://developers.openai.com/commerce/guides/get-started)
- Search citation: allow OAI-SearchBot in robots.txt and allow OpenAI IP ranges (https://openai.com/searchbot.json); changes take about 24 hours; opted-out sites can still appear as navigational links. GPTBot is separate (training). ChatGPT-User is user-initiated; robots.txt may not apply. OAI-AdsBot checks pages submitted as ChatGPT ads. (source: https://developers.openai.com/api/docs/bots, seen 2026-11-25)

#### 4. Developer integration steps
1. Search: allow OAI-SearchBot; make pages server-rendered, clear, structured (Schema.org).
2. Feed (physical goods realistically): Business Hub claim, identity verification, choose countries/currencies, build feed to schema (item_id, title, description, url, brand, seller_name, image_url, availability, price, target_countries, store_country), deliver.
3. Checkout (if ever eligible): implement ACP checkout endpoints plus delegated payment via Stripe; OpenAPI files in the ACP repo. Needs separate enablement by OpenAI.
4. Apps: build MCP server, optional UI, verify organisation in Platform dashboard, submit to ChatGPT Directory. (source: https://developers.openai.com/apps-sdk)

#### 5. Cost/fees
No ChatGPT listing or ACP fee stated on the pages read. Stripe processing fees would apply. Apps monetisation: no ChatGPT-specific fees or surcharges allowed. Merchant fee on Instant Checkout: UNVERIFIED.

#### 6. Fit for Unite-Group
- Video business cards ($249-$449), training courses, B2B software are services/digital: excluded from app commerce and not addressed by feeds. Feeds and Instant Checkout fit physical goods in US/CA/MX only.
- Useful now: OAI-SearchBot access and GEO content so ChatGPT cites your pages and sends buyers to your own checkout. An Apps SDK app could be an info/lead-gen or free-tool app (booking enquiries, quote), but cannot take payment for digital items inside it.
- ACP is worth tracking for later, not for a build now.

#### 7. Sources (also above)
(source: https://developers.openai.com/commerce/guides/get-started, seen 2026-11-25) (source: https://developers.openai.com/apps-sdk/app-submission-guidelines, seen 2026-11-25) (source: https://developers.openai.com/api/docs/bots, seen 2026-11-25) (source: https://www.agenticcommerce.dev, seen 2026-11-25)

### B. LinkedIn

#### 1. What it does
Paid ads and lead capture (Campaign Manager), APIs for posting, lead sync and conversion tracking, and Service Pages for freelancers/providers to receive project requests.

#### 2. AU/NZ availability
- Campaign Manager and Marketing APIs: no country restriction stated on pages read; AU/NZ not named. UNVERIFIED explicitly, though LinkedIn Ads is widely run in AU.
- Service Pages / Services marketplace: help pages do not state countries. Provider and client must share language and location where applicable. AU availability UNVERIFIED. (sources: https://www.linkedin.com/help/lms/answer/a550345; https://www.linkedin.com/help/lms/answer/a6239783)

#### 3. Eligibility and policy limits
- Campaign Manager objectives: Brand awareness; Website visits, Engagement, Video views; Lead generation, Website conversions, Job applicants, Talent leads (Talent Leads needs Recruiter contract). (source: https://www.linkedin.com/help/lms/answer/a424570, seen 2026-11-25)
- Marketing API programs (Advertising, Community Management, Lead Sync, Conversions, Matched Audiences, Events) "open to all approved developers"; Audience Insights and Media Planning restricted; Company Intelligence closed. Lead Sync is a separate application; Advertising API access does not grant it. (sources: https://learn.microsoft.com/en-us/linkedin/marketing/increasing-access, page updated 2026-10-19; https://learn.microsoft.com/en-us/linkedin/marketing/lead-sync/leadsync, page updated 2026-11-04, seen 2026-11-25)
- Tiers: Advertising API Development tier edits up to 5 ad accounts; Standard needs a support ticket. Community Management Development tier: 500 calls/app/24h, 100/member/24h, must finish within 12 months; Standard via app review; LinkedIn may decline upgrades. (same increasing-access page)
- Posting API (Posts API): `w_organization_social` for Company Page posts (roles Administrator, Direct Sponsored Content Poster, Content Admin); `w_member_social` for personal profile; `r_member_social` restricted to approved users. No URL scraping for article posts; must set title/thumbnail. Docs page updated 2026-05-13. (source: https://learn.microsoft.com/en-us/linkedin/marketing/community-management/shares/posts-api, seen 2026-11-25) Version 202601 sunsets 2027-01-15; use a current version.
- Conversions API: partners need verified business email, verified Company Page, company verified developer app. Advertisers can instead generate a non-expiring token in Campaign Manager (Data > Signals Manager > Direct API) with no developer app. (source: https://learn.microsoft.com/en-us/linkedin/marketing/conversions/getting-access-conversions?view=li-lms-2026-11, page dated 2026-08-07)
- Sales Navigator SNAP: closed. "We're not accepting new applications right now." Program is for tech platforms (BI, CRM, sales engagement). CRM sync for end users needs Sales Navigator Advanced Plus. (sources: https://business.linkedin.com/sell/sales-integrations; https://business.linkedin.com/sales-solutions/partners/become-a-partner, seen 2026-11-25)
- Service Pages: some features (receiving additional requests) need Premium Business, Sales Navigator or Recruiter Lite; "Get more service requests" not available for services on Company Pages. (sources: https://www.linkedin.com/help/lms/answer/a550345; https://www.linkedin.com/help/lms/answer/a6239783)
- Automation: User Agreement 8.2 bans software, scripts, bots, crawlers or browser plug-ins that scrape or copy the Services, and using bots or automation to send messages, add contacts, or like/comment/share posts. Third-party software that automates activity is not allowed. (sources: https://www.linkedin.com/legal/user-agreement; https://www.linkedin.com/help/linkedin/answer/90586, seen 2026-11-25) Use official APIs only.

#### 4. Developer integration steps
1. Create Company Page; create Ad Account in Campaign Manager; link them (one page per ad account, permanent).
2. Create developer app at developer.linkedin.com, verify it against the Page (Page super admin).
3. Request products: Community Management API (posting), Lead Sync API, Conversions API (or Direct API token).
4. 3-legged OAuth only; no client-credentials flow for marketing. Send `Linkedin-Version` and `X-Restli-Protocol-Version: 2.0.0` headers.
5. Lead sync: webhook (HTTPS, validated since 16 Mar 2026) via `leadNotifications`, fetch via `leadFormResponses`; scope `r_marketing_leadgen_automation`; lead types SPONSORED, EVENT, COMPANY, ORGANIZATION_PRODUCT. (lead-sync page above)

#### 5. Cost/fees
API access has no fee stated. Ads are auction-based; one LinkedIn page says minimum daily budget "$10" and lifetime "$100", currency unstated (https://business.linkedin.com/advertise/ads/best-practices/maximize-your-budget). AUD minimum UNVERIFIED. Premium Business/Sales Navigator prices not checked.

#### 6. Fit for Unite-Group
Strong for B2B: Lead Gen Forms to a CRM via Lead Sync webhooks; Conversions API to track enquiries/sales; Company Page posting via Community Management API for video business card demos and training content. LinkedIn ads suit the $249-$449 business-card and B2B software offers (professional audience). Apply early: Community Management and Lead Sync need review. Do not use automation tools on personal profiles. Service Pages: possible lead channel for video business cards if available in AU (unverified).

### C. Shopify (limited scope)

#### 1. What it does
Shopify syndicates products to sales channels and, via Shopify Catalog/Agentic Storefronts, to AI platforms (ChatGPT, Copilot, Google AI Mode/Gemini, Meta); it can also sell digital products, services and B2B.

#### 2. AU/NZ availability
- Agentic Storefronts / ChatGPT: store "must sell to customers in the United States, however, your store can be based outside the United States." So an AU/NZ store that ships/sells to US may qualify; AU/NZ buyers are not named. (source: https://help.shopify.com/en/manual/online-sales-channels/agentic-storefronts/chatgpt, seen 2026-11-25) Australia Post says ChatGPT selling isn't available in Australia yet (see A).
- Shopify's AU Agentic Storefronts page: "enabled automatically for eligible stores"; eligibility undefined; no plan or fee stated. (source: https://www.shopify.com/au/agentic-storefronts, seen 2026-11-25)
- Copilot: reports say any merchant in Shopify Catalog selling to US buyers is eligible (search summary; secondary). Perplexity: named at the Dec 2025 launch but absent from current channel list; UNVERIFIED. (sources: https://www.shopify.com/news/winter-26-edition-agentic-storefronts, published 2025-12-10; https://help.shopify.com/en/manual/online-sales-channels/agentic-storefronts)
- Google & YouTube channel: "available only for certain countries and currencies"; AU/NZ not named on the page read. (source: https://help.shopify.com/en/manual/online-sales-channels/google/supported-countries) UNVERIFIED.
- Facebook & Instagram channel: all plans subject to store eligibility; AU/NZ not named. UNVERIFIED. (source: https://help.shopify.com/en/manual/online-sales-channels/facebook)
- TikTok channel: Shopify/TikTok partnership announced for Australian merchants (2021) and AU/NZ in 2022 (TikTok posts); current status UNVERIFIED. TikTok Shop native checkout not planned for Australia per a 2026 article (https://contentgrip.com/tiktok-shop-australia-delay).
- Shopify B2B: country limits not stated. Fall '26 Edition (29 Oct 2026) lists AU items (Shop Pay Instalments, payout currencies). (source: https://itbrief.com.au/story/shopify-unveils-ai-shopping-tools-in-fall-26-update)

#### 3. Eligibility and policy limits
- Agentic Storefronts: products must be eligible for Shopify Catalog; Terms of service, Privacy and Returns policies must be completed; agree to Agentic Storefronts Supplemental Terms; B2B-only products are not supported; OpenAI-prohibited products are excluded. (source: ChatGPT help page above)
- Services and digital products on Shopify: supported (online services, downloadable files); sell alongside physical goods; no additional fees for digital products; Digital Products app handles downloads. Whether these are eligible for Catalog/AI channels: UNVERIFIED (docs silent; examples are physical goods). (source: https://help.shopify.com/en/manual/products/digital-service-product, seen 2026-11-25)
- B2B: available on Basic, Grow, Advanced and Plus; not on Starter or Retail. Features differ by plan (breakdown on a separate page not read). (source: https://help.shopify.com/en/manual/b2b, seen 2026-11-25)
- Channel list: Facebook and Instagram, TikTok, Google, Amazon, Temu, Shop, agentic storefronts, Collective, Buy Button, WordPress. (source: https://help.shopify.com/en/manual/online-sales-channels)
- Shopify Catalog developer docs: Global Catalog (all eligible merchants) and Storefront Catalog; tools search_catalog, lookup_catalog, get_product; eligibility undefined. (source: https://shopify.dev/docs/agents/catalog)

#### 4. Integration steps
Admin: Sales channels > Agentic; complete Settings > Policies; confirm product eligibility; choose channels; agentic checkout on by default for ChatGPT but can be deactivated (buyers then use your online-store checkout). Courses/booking: Digital Products app or third-party apps (not evaluated here).

#### 5. Cost/fees
No ChatGPT-specific fees, only standard payment processing fees. Digital products: no additional fees. Plan prices: not checked (another session covers plans). Facebook/Instagram channel free on all plans.

#### 6. Fit for Unite-Group
Digital downloads and services can be sold on Shopify, and B2B is available from the Basic plan. But AI-channel reach is aimed at physical products and US buyers; do not count on ChatGPT/Copilot discovery for services, courses or software. Facebook/Instagram and Google channels are the realistic Shopify channels, subject to AU eligibility check.

### Top 5 facts
1. ChatGPT Apps may only transact in physical goods; digital products, services and subscriptions are banned, and checkout must be on your own domain.
2. Instant Checkout was scaled back in March 2026; ChatGPT now leads with discovery and sends buyers to merchant checkout. ACP stays open but only OpenAI and Stripe are named implementers.
3. OpenAI feed uploads currently default to the US (shared format US, CA, MX); other markets need OpenAI confirmation. AU/NZ not listed.
4. LinkedIn: Posts API for Company Pages needs Community Management API approval (w_organization_social); Lead Sync needs a separate application; Conversions API can use a Campaign Manager token with no developer app; SNAP is closed; automation tools are banned.
5. Shopify Agentic Storefronts to ChatGPT requires the store to sell to US customers (store may be outside the US); Shopify B2B needs Basic plan or higher.

### UNVERIFIED list
- Whether ChatGPT shopping features or the merchant feed are open to AU/NZ merchants or buyers (no official statement found).
- Apps SDK/Directory publication regions; Apps SDK monetisation beyond the physical-goods rule.
- OpenAI fees on checkout; whether Instant Checkout is formally ended (OpenAI blog not read directly; relied on press).
- LinkedIn Service Pages/Marketplace availability in AU/NZ; LinkedIn Ads AUD minimum budgets and pricing; Premium Business price.
- Shopify: Agentic Storefronts eligibility rules beyond the US-buyer condition; Perplexity status; Copilot country rule (secondary source only); AU/NZ status of Google & YouTube, Facebook & Instagram and TikTok channels; whether digital/service products enter Shopify Catalog; B2B feature-by-plan split; Shopify booking/course apps.
- Not directly read: help.openai.com merchant pages, chatgpt.com/merchants, OpenAI's 24 March 2026 blog post.

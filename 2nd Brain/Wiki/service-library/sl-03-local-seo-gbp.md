---
title: "SL-03 — Local SEO and Google Business Profile"
type: service
service: "local-seo-gbp"
captured: "2026-10-22"
tags: [service-library, local-seo-gbp]
---

# SL-03 — Local SEO and Google Business Profile

Links: [[service-library]] · [[client-journey-map]] · related services [[sl-01-technical-seo]] · [[sl-02-on-page-content-seo]] · [[sl-04-schema-structured-data]] · [[sl-15-reputation-reviews]] · [[sl-05-links-digital-pr]]
Local SEO gets a business into the map pack and local organic results for "service + place" searches, through an accurate Google Business Profile, consistent name/address/phone (NAP) across Australian directories and Apple/Bing maps, reviews, and genuinely useful local landing pages. It is the main phone-call and job-booking channel for the group's service businesses (DR and the NRPG contractor network, CCW), and supports CARSI where it has a physical training location. Candidate client metric: phone calls and direction requests from GBP, and booked jobs from local landing pages; CARSI enrolments only where a local campus page exists. Prior vault leads (all Tier 3, leads not proof): [[local-seo-rank-fast-ulku-2026-08-03-ingest]] (GBP completeness, entity alignment), [[local-seo-one-person-claude-nico-2026-08-03-ingest]], [[local-seo-microsites-cunningham-2026-08-03-ingest]] (city microsites, which conflicts with Google's doorway policy; see Compliance), [[dr-nrpg]].

## What good looks like
- Google's local results "are mainly based on relevance, distance, and popularity" (the help page's section heading is still "Prominence"). Relevance means complete, detailed profile info; distance is from the searcher; prominence/popularity draws on links and reviews — https://support.google.com/business/answer/7091?hl=en [VERIFIED]
- "There's no way to request or pay for a better local ranking on Google." No service, vendor or ad spend buys map-pack position — https://support.google.com/business/answer/7091?hl=en [VERIFIED]
- Reviews matter: prominence uses "how many reviews you have", and Google says more reviews and positive ratings can help local ranking; replying to reviews shows customers you value feedback — https://support.google.com/business/answer/7091?hl=en [VERIFIED]
- Business name: must "reflect your business’s real-world name"; "Including unnecessary information in your business name isn't permitted, and could result in the suspension" (no keywords, locations, taglines or store codes in the name) — https://support.google.com/business/answer/3038177?hl=en [VERIFIED]
- Address: "P.O. boxes or mailboxes located at remote locations aren't acceptable"; a rented mailing address you don't operate from ("a virtual office") is not eligible; co-working offices need signage, staffed hours and customer receipt — https://support.google.com/business/answer/3038177?hl=en [VERIFIED]
- One profile per real location: Google says do not create more than one page per location, and no URLs or keywords in address lines — https://support.google.com/business/answer/3038177?hl=en [VERIFIED]
- Service-area businesses (most DR/NRPG trades): one profile for the central office with a designated service area; if you don't serve customers at the address, remove the address from the profile — https://support.google.com/business/answer/9157481?hl=en [VERIFIED]
- Service area limits: up to 20 service areas, and the overall area "shouldn’t be more than about 2 hours of driving time" from the business base. NRPG-wide coverage must come from real contractor locations, not one inflated profile — https://support.google.com/business/answer/9157481?hl=en [VERIFIED]
- Local landing pages vs doorways: Google lists as doorway abuse "Having multiple domain names or pages targeted at specific regions or cities that funnel users to one page" and "substantially similar pages". A suburb page is acceptable only when it has real local substance (local jobs, photos, staff, response times) — https://developers.google.com/search/docs/essentials/spam-policies [VERIFIED]
- Apple Maps: Apple Business Connect now redirects to "Apple Business", which offers Maps placement ("Put your business on the map for millions to see"), custom actions and insights — https://business.apple.com/ [VERIFIED]
- Yellow Pages Australia (Thryv Australia) offers a "free listing" path for businesses — https://www.yellowpages.com.au/ [VERIFIED]
- True Local and Hotfrog Australia offer free business listings; both returned 403 (bot protection) this run — https://www.truelocal.com.au/ [UNCONFIRMED]
- Bing Places for Business is free and can import from Google Business Profile; bingplaces.com now redirects to bing.com/forbusiness, which is JS-rendered and was not readable this run — https://www.bing.com/forbusiness/ [UNCONFIRMED]
- NAP consistency (same name, address, phone across GBP, website, Apple, Bing and directories) supports the relevance and prominence signals; this is inferred from Google's "accurately represent your business name" and "complete and detailed business info" guidance, not a published citation factor — https://support.google.com/business/answer/3038177?hl=en [INFERENCE]

## How Synthex produces it
1. **Inputs** from [[cj-03-signup-identity]] and [[cj-04-access-connections]]: legal and trading name, ABN, real addresses or service base, phone, hours, categories in use, GBP manager access, Apple Business and Bing access, owned job photos.
2. **Profile audit**: `seo-gbp-audit` skill (primary/secondary category fit vs competitors), `google-business-profile` and `local-seo-agent` skills (Synthex), `competitive-local-strategy` for map-pack competitor comparison, `local-seo-geo-veteran` for suburb strategy. Checks name, address/SAB setup, categories, services, hours, photos, posts, review count and reply rate against the guidelines above.
3. **NAP map**: one canonical NAP record per location, then a citation table (GBP, website footer/contact, Apple Business, Bing Places, Yellow Pages, True Local, Hotfrog, industry bodies). Each row: listing URL, NAP as shown, match/mismatch, last checked.
4. **Fixes and posts**: profile edits and Google Posts (offers, events, call-to-action posts) drafted by `seo-gbp-posting`; owned photos only. Synthex code: `lib/gbp/` is a DR-only, consent-gated service-area updater (`updateGbpServiceArea`, PATCHes service areas when NRPG contractors onboard, idempotent, writes an audit row) — it is not a general GBP client for posts, reviews or insights; `lib/google/business-profile.ts` also exists.
5. **Reviews**: reply drafts for every new review (thank, specific, no incentives, no personal data); review requests sent only to real customers after real jobs ([[sl-15-reputation-reviews]], [[sl-12-email-sms]] for consent).
6. **Local landing pages**: one page per real service location or genuinely distinct service area, each with local proof (jobs done, photos from that area, local team, response time, local FAQs), LocalBusiness schema via [[sl-04-schema-structured-data]]. No city-swap templates.
7. **Review and publish**: human approves profile edits and posts in the client's name; publish via API or manager UI in [[cj-12-delivery-publishing]].

## Automation and agents
- **Unattended**: profile audits, NAP crawl and mismatch detection (where directories allow), review monitoring and reply drafts, post drafts, Performance API pulls (calls, direction requests, website clicks, search keywords), monthly report.
- **Human needed**: verification of new profiles (postcard/video/phone verification is done by the business), any edit to name, address, categories or service area (suspension risk), publishing replies and posts in the client's name until the client grants standing approval, creating directory accounts (an account is created by the business, not by an agent), any paid directory upgrade.
- **Cadence**: review check daily; reply within 48 hours (internal target); one GBP post per week per location (internal target); NAP sweep quarterly; full profile audit monthly via `local-seo-agent`.
- **Rate limits**: GBP edits are capped at 10 per minute per profile, so bulk changes must be throttled.

## Tools and APIs
- **Google Business Profile APIs — access** — requires a Google Cloud project, then a request "via the GBP API contact form" and approval before the APIs can be enabled; OAuth 2.0 with the profile manager's account. Free — https://developers.google.com/my-business/content/prereqs [VERIFIED]
- **GBP API quotas** — Business Information API default 300 QPM; Update Location 10,000 QPD; "Edits: 10 per minute per Google Business Profile" — https://developers.google.com/my-business/content/limits [VERIFIED]
- **Posts (v4 `accounts.locations.localPosts`)** — create, edit (PATCH) and delete Event, Offer and call-to-action posts (BOOK, ORDER, SHOP, LEARN_MORE, SIGN_UP, CALL) with photo media — https://developers.google.com/my-business/content/posts-data [VERIFIED]
- **Reviews (v4)** — list and get reviews (comment, rating, reviewer) and programmatically reply to or delete review replies, per location or across locations — https://developers.google.com/my-business/content/review-data [VERIFIED]
- **Business Profile Performance API v1** — `fetchMultiDailyMetricsTimeSeries` / `getDailyMetricsTimeSeries` daily metrics and monthly search keyword impressions per location — https://developers.google.com/my-business/reference/performance/rest [VERIFIED]
- **Apple Business (formerly Apple Business Connect)** — Maps placement, brands, custom actions and insights in one Apple Business account; price not checked this run — https://business.apple.com/ [VERIFIED]
- **Bing Places for Business** — free listing, GBP import, now under bing.com/forbusiness; not readable this run — https://www.bing.com/forbusiness/ [UNCONFIRMED]
- **Yellow Pages AU** — free listing plus paid advertising by Thryv Australia — https://www.yellowpages.com.au/ [VERIFIED]
- **True Local / Hotfrog AU** — free AU directories; blocked (403) this run — https://www.hotfrog.com.au/ [UNCONFIRMED]
- **DataForSEO Business Data / Google My Business endpoints** — third-party SERP data on profiles, reviews and local packs for competitor comparison; listed on the pricing page, rates not extracted — https://dataforseo.com/pricing [VERIFIED]

## Open-source candidates
- **gosom/google-maps-scraper** — scrapes Google Maps listings (name, category, reviews) for competitor audits — MIT, 6,714 stars, last push 2026-10-21 — https://github.com/gosom/google-maps-scraper [VERIFIED]. Caution: scraping Google Maps likely breaches Google's terms (terms not fetched this run); prefer the official APIs or DataForSEO in production.
- **apify/crawlee** — build a polite NAP checker that fetches each citation page we hold a link to and extracts name/address/phone — Apache-2.0, 26,214 stars, last push 2026-10-21 — https://github.com/apify/crawlee [VERIFIED]

## What we have
- `lib/google/business-profile.ts` (locations, posts, photos, insights, NAP audit) used by `/api/google-business/*` and the `gbp-monitor` cron (cron present). [VERIFIED] (cron)
- Bing Places client and GBP service-area updater exist but run only inside the flag-gated NRPG pipeline. Models `GBPLocation`, `NapCitation`. [UNCONFIRMED]

Inventory of Synthex `3f399d12c` and Unite-Group `origin/main` `e4d92d8ff` (22/10/2026, read-only agent). "Wired" means a route or cron imports it, not that it works with live credentials.

## Gap
GBP management exists; missing is per-client multi-location setup through the journey's access step, AU citation management outside the flag-gated pipeline, and Bing Places/Apple Business Connect for clients. [INFERENCE] (from What we have and this note's research)

## KPIs and tests
KPIs:
- **GBP calls, direction requests and website clicks** per location (Performance API, monthly; weekly for DR).
- **Search keyword impressions** per location (Performance API monthly keyword impressions).
- **Map-pack visibility** for agreed "service + suburb" terms (grid rank checks via DataForSEO or `seo-rankings`, monthly).
- **Review count, average rating and reply rate** (Reviews API, weekly).
- **NAP consistency rate** = matching citations ÷ checked citations (citation table, quarterly).
- **Bookings/calls attributed to local landing pages** (analytics and call tracking, monthly; [[sl-14-analytics-attribution]]).

Automated QA tests (pass/fail):
1. Business name on GBP exactly equals the real-world trading name on signage/website; any extra keyword, suburb or tagline = fail (Business Profile guidelines).
2. Address is not a PO box, remote mailbox or virtual office; SAB profiles with no walk-in customers have the address hidden/removed (guidelines; service-area doc).
3. Service areas ≤ 20 and every area within about 2 hours' drive of the base (service-area doc).
4. Exactly one profile per real location; duplicate detection across accounts = fail (guidelines).
5. NAP on website, Apple, Bing and each directory matches the canonical record character-for-character after normalisation.
6. Every review older than 48 hours has a reply (internal target); no reply contains personal health or job details.
7. No review request offers an incentive, and requests go to all customers, not only happy ones (review-gating risk; see Compliance).
8. Local landing pages: pairwise main-content similarity below the internal threshold (start 0.8 cosine); each page has at least one location-specific proof element (job photo, case, local staff). Fail = doorway risk (spam policies).
9. Posts contain an owned photo, a real offer or update, and a working call-to-action URL.
10. GBP API responses: a 403/unapproved-access result is reported as "not connected", never as zero calls. Positive control: run against a location ID we do not manage and confirm the error surfaces.

## Where it plugs into the journey
- [[cj-01-discovery]] — the group's own GBP and map listings are discovery surfaces.
- [[cj-03-signup-identity]] — ABN and trading name confirm the canonical NAP.
- [[cj-04-access-connections]] — GBP manager access, Apple Business and Bing Places access.
- [[cj-05-analysis-initial-review]] — category audit, NAP table, review and map-pack baseline.
- [[cj-09-production]] — profile fixes, posts, review replies, local landing pages.
- [[cj-10-quality-assurance]] — guideline and doorway tests above.
- [[cj-11-client-review-revisions]] — the business approves edits and replies in its name.
- [[cj-12-delivery-publishing]] — API or manager publishing; service-area updates via `lib/gbp/` for DR.
- [[cj-13-reporting-retention]] — calls, directions, reviews and map-pack visibility.
- [[cj-x4-privacy-consent-cost]] — review requests by SMS/email need Spam Act consent; customer data in replies is a privacy risk.

## Compliance and risks
- **Doorway abuse vs local pages**: Google's doorway examples cover pages or domains "targeted at specific regions or cities that funnel users to one page". The Cunningham city-microsite playbook in [[local-seo-microsites-cunningham-2026-08-03-ingest]] (dozens of exact-match-domain suburb sites) fits that description and must not be used for group businesses — https://developers.google.com/search/docs/essentials/spam-policies
- **GBP suspension**: keyword-stuffed names, virtual offices, duplicate profiles and inflated service areas risk suspension, which removes the business from Maps entirely — https://support.google.com/business/answer/3038177?hl=en
- **Fake and incentivised reviews (ACL)**: the ACCC treats fake reviews, reviews written by the business, and selectively suppressing negative reviews as misleading conduct; the ACCC page returned 403 this run, so its wording is not quoted — https://www.accc.gov.au/business/advertising-and-promotions/online-reviews-for-businesses-and-platforms [UNCONFIRMED]
- **Spam Act**: review-request SMS and emails need consent and an unsubscribe ([[sl-12-email-sms]]).
- **Real-images-only**: GBP photos and post images come from owned job photos; never generated "storefront" or stock images.
- **Scraping terms**: Maps scrapers may breach Google's terms; use official APIs or a licensed data vendor.
- **Consent for DR service-area edits**: `lib/gbp/` refuses to PATCH without `consentGranted: true` and a source job ID; keep that gate.

## Sources
1. https://support.google.com/business/answer/7091?hl=en
2. https://support.google.com/business/answer/3038177?hl=en
3. https://support.google.com/business/answer/9157481?hl=en
4. https://developers.google.com/search/docs/essentials/spam-policies
5. https://business.apple.com/
6. https://www.yellowpages.com.au/
7. https://www.truelocal.com.au/
8. https://www.hotfrog.com.au/
9. https://www.bing.com/forbusiness/
10. https://developers.google.com/my-business/content/prereqs
11. https://developers.google.com/my-business/content/limits
12. https://developers.google.com/my-business/content/posts-data
13. https://developers.google.com/my-business/content/review-data
14. https://developers.google.com/my-business/reference/performance/rest
15. https://dataforseo.com/pricing
16. https://github.com/gosom/google-maps-scraper
17. https://github.com/apify/crawlee
18. https://www.accc.gov.au/business/advertising-and-promotions/online-reviews-for-businesses-and-platforms

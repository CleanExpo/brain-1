---
title: "SL-01 — Technical SEO"
type: service
service: "technical-seo"
captured: "2026-10-22"
tags: [service-library, technical-seo]
---

# SL-01 — Technical SEO

Links: [[service-library]] · [[client-journey-map]] · related services [[sl-02-on-page-content-seo]] · [[sl-03-local-seo-gbp]] · [[sl-04-schema-structured-data]] · [[sl-06-geo-aeo-ai-search]] · [[sl-16-website-design-build]]
Technical SEO makes sure search engines (and AI crawlers) can find, render, index and correctly choose the right URL for every page that matters, and that real users get a fast, stable, responsive page on a phone. It is the floor under every other search service: content, local landing pages and schema earn nothing if the page is blocked, duplicated, mis-canonicalised or slow on mobile. For the group's businesses it protects the pages that carry conversions: CARSI course and enrolment pages, RestoreAssist trial sign-up pages, and DR/NRPG service pages that drive phone calls. Candidate client metric: CARSI paid enrolments and RestoreAssist trial sign-ups through organic landing pages; phone calls from DR service pages. Prior vault leads: [[seo-jesus-doctrine]] (GSC opportunity agent, crawler/WAF checks; Tier 3), [[website-revamp-with-claude-tjin-2026-10-19-ingest]] (Tier 3).

## What good looks like
- Google defines three layers for eligibility: technical requirements, spam policies and key best practices; technical requirements are "What Google needs from a web page to show it in Google Search". Every audit starts by proving those requirements per URL — https://developers.google.com/search/docs/essentials [VERIFIED]
- robots.txt controls crawling, not indexing: Google says it "is not a mechanism for keeping a web page out of Google". Use `noindex` or authentication to keep pages out — https://developers.google.com/search/docs/crawling-indexing/robots/intro [VERIFIED]
- A `noindex` rule only works if the page is crawlable: if blocked by robots.txt "the crawler will never see the noindex rule". QA must flag any URL that is both disallowed and `noindex` — https://developers.google.com/search/docs/crawling-indexing/block-indexing [VERIFIED]
- Sitemaps: one file is capped at 50MB uncompressed or 50,000 URLs; above that, split and use a sitemap index. Sitemap inclusion is only a weak canonical signal — https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap [VERIFIED]
- Sitemaps help most on large, new or poorly linked sites; Google says submitting one does not guarantee crawling or indexing — https://developers.google.com/search/docs/crawling-indexing/sitemaps/overview [VERIFIED]
- Canonicals: redirects and `rel="canonical"` are each "A strong signal" for which URL becomes canonical; sitemap inclusion is "A weak signal". Signals must agree (canonical, internal links, sitemap, redirects all point at the same URL) — https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls [VERIFIED]
- Core Web Vitals thresholds (web.dev): LCP within 2.5 seconds, INP of 200 milliseconds or less, CLS of 0.1 or less, each measured at the 75th percentile of page loads, split by mobile and desktop; a page passes only if all three meet target — https://web.dev/articles/vitals [VERIFIED]
- INP replaced FID: "INP is the successor metric to First Input Delay (FID)". Any report or code still scoring FID is out of date — https://web.dev/articles/inp [VERIFIED]
- Google Search: "We highly recommend site owners achieve good Core Web Vitals for success with Search"; Core Web Vitals are part of page experience, not a standalone ranking guarantee — https://developers.google.com/search/docs/appearance/core-web-vitals [VERIFIED]
- Mobile-first: Google "uses the mobile version of a site's content" for indexing and ranking, so the mobile page must contain the same primary content, headings, structured data and metadata as desktop — https://developers.google.com/search/docs/crawling-indexing/mobile/mobile-sites-mobile-first-indexing [VERIFIED]
- JavaScript SEO: Google processes JS sites in three phases (crawling, rendering, indexing); non-200 pages may skip rendering; server-side or pre-rendering "is still a great idea" because not all bots run JavaScript (this matters for AI crawlers too); single-page apps must avoid soft 404s — https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics [VERIFIED]
- Site moves: use permanent server redirects (301/308) mapped old-to-new, avoid chains (Googlebot follows up to 10 hops but Google advises redirecting straight to the final URL), and "301 and other permanent redirects don't cause a loss in PageRank" — https://developers.google.com/search/docs/crawling-indexing/site-move-with-url-changes [VERIFIED]
- Bing/IndexNow: IndexNow submissions are shared across participating engines ("automatically shared with all other participating search engines"), so one ping on publish reaches every participating engine — https://www.indexnow.org/documentation [VERIFIED]
- Bing Webmaster Guidelines (crawlability, sitemaps, no cloaking) align with Google's; page is JS-rendered and could not be read this run — https://www.bing.com/webmasters/help/webmasters-guidelines-30fba23a [UNCONFIRMED]

## How Synthex produces it
1. **Inputs** from [[cj-04-access-connections]]: Search Console property access (OAuth), the site's domain, CMS/hosting type, and any planned URL changes. No GSC access means the field half of the audit is BLOCKED, not "clean".
2. **Crawl** the site (DataForSEO On-Page via the `seo-technical` skill, or Screaming Frog / crawlee for larger or JS-heavy sites). Capture status codes, redirect chains, canonicals, robots directives, `noindex`, hreflang, sitemap membership, duplicate titles, rendered vs raw HTML differences.
3. **Index truth** from Search Console: Synthex already has GSC routes (`app/api/seo/search-console/{indexing,indexing-status,sitemaps,analytics}`) and services `lib/google/search-console.ts`, plus `app/api/cron/gsc-auto-index`. Join crawl URLs to GSC URL Inspection and Page indexing to classify each important URL.
4. **Field performance**: pull Core Web Vitals (LCP, INP, CLS at p75, mobile and desktop) per origin and per key URL. Today `lib/seo/pagespeed-service.ts` reads field data from the PSI API's `loadingExperience` and still maps `FIRST_INPUT_DELAY_MS`. Google now says PSI's real-world data is "soon to be discontinued" and recommends the CrUX API; this service should switch its field source to the CrUX API (and CrUX History API for trends) and drop FID [INFERENCE] (from the PSI and INP docs read this run plus the code).
5. **Lab diagnostics**: Lighthouse (via PSI lab data, Lighthouse CI or unlighthouse for whole-site scans) to explain *why* a field metric fails.
6. **Prioritised fix list** produced by the `seo-technical` skill (Technical Score 0–100) and `pi-seo-scanner`/`pi-seo-remediation` skills; Synthex service `lib/seo/technical-seo-service.ts` and `lib/seo/audit-scheduler.ts` hold the recurring audit.
7. **Fix production** in [[cj-09-production]]: robots/sitemap/canonical/redirect maps generated as code changes or CMS instructions; `seo-sitemap` skill for sitemaps; `nextjs-image-seo` skill for LCP image issues on Next.js sites.
8. **Site moves**: a redirect map (old URL → final URL, one hop) built from the crawl plus GSC top pages, tested before launch, then GSC Change of Address where the domain changes.
9. **Review**: an independent QA agent re-crawls and re-measures in [[cj-10-quality-assurance]]; the human signs off only redirects on a live domain move.

## Automation and agents
- **Unattended**: crawling, GSC/CrUX pulls, scoring, diffing against last month, sitemap generation, IndexNow pings, building fix tickets, re-crawl verification. Cadence: weekly CrUX/GSC pull (CrUX data is a 28-day rolling window, so daily pulls add little), monthly full crawl, crawl on every deploy for owned sites.
- **Human needed**: approving robots.txt or `noindex` changes on a live site (one wrong line can de-index a business), approving domain moves and redirect maps, any change in a client's CMS made in their name, paid tool spend (Screaming Frog licence, DataForSEO top-up).
- **Fail closed**: a GSC 403, an expired token or a zero-row response must surface as "not measured", never as "no issues". The GSC Search Analytics API returns a *successful* response with zero rows when `startRow` passes the end of results, so zero rows is not proof of zero traffic.

## Tools and APIs
- **Google Search Console API** — Search Analytics (clicks, impressions, CTR, position by query/page/country/device), URL Inspection, Sitemaps. OAuth 2.0 per property. Quota is per-site, per-user and per-project (QPS, QPM, QPD) plus a load quota; URL Inspection has its own per-site quota. `rowLimit` 1–25,000 (default 1,000); `dataState` "final" by default, "all" for fresh data. Free. AU: works for any property — https://developers.google.com/webmaster-tools/limits [VERIFIED]
- **Search Analytics query reference** — documents `rowLimit`, `startRow` and `dataState`; zero rows can be a successful response — https://developers.google.com/webmaster-tools/v1/searchanalytics/query [VERIFIED]
- **PageSpeed Insights API v5** — Lighthouse lab data per URL; works without a key but a key "is recommended for frequent, automated queries"; Google plans to drop CrUX real-world data from this API — https://developers.google.com/speed/docs/insights/v5/get-started [VERIFIED]
- **CrUX API** — real-user p75 LCP/INP/CLS by origin or URL, phone/desktop; "limited to 150 queries per minute per Google Cloud project, which is offered without charge"; 28-day collection period; needs an API key. AU sites with enough Chrome traffic have data; small local sites often return no URL-level data (treat as UNKNOWN, fall back to origin) — https://developer.chrome.com/docs/crux/api [VERIFIED]
- **Screaming Frog SEO Spider** — desktop crawler, free up to 500 URLs; licence £199 per user per year (1–4 licences), dated 22/10/2026; adds JS rendering, scheduling, crawl comparison, GSC/PSI integration — https://www.screamingfrog.co.uk/seo-spider/pricing/ [VERIFIED]
- **DataForSEO On-Page API** — hosted crawler "for extracting website performance data" with customisable crawl parameters and SEO health checks; used by Synthex's `seo-technical` skill. API login/password; pay-as-you-go — https://docs.dataforseo.com/v3/on_page/overview/ [VERIFIED]
- **DataForSEO billing** — "No subscriptions", "$50 minimum top-up", balance never expires (USD, dated 22/10/2026); per-page On-Page rates not extracted this run — https://dataforseo.com/pricing [VERIFIED]
- **IndexNow** — free URL-change notification protocol, key file on the host — https://www.indexnow.org/documentation [VERIFIED]
- **Bing Webmaster Tools** — Bing's equivalent of GSC (site scan, URL inspection, IndexNow reporting); guidelines page not readable this run — https://www.bing.com/webmasters/help/webmasters-guidelines-30fba23a [UNCONFIRMED]

## Open-source candidates
- **harlan-zw/unlighthouse** — runs Lighthouse across every page of a site and reports a site-wide score; good for monthly whole-site lab scans — MIT, 4,902 stars, last push 2026-10-21 — https://github.com/harlan-zw/unlighthouse [VERIFIED]
- **GoogleChrome/lighthouse-ci** — Lighthouse in CI with performance budgets and assertions; the deploy gate for owned sites — Apache-2.0, 7,116 stars, last push 2026-10-19 — https://github.com/GoogleChrome/lighthouse-ci [VERIFIED]
- **apify/crawlee** — Node crawler with Playwright/Puppeteer rendering; lets Synthex build its own rendered-vs-raw HTML crawl without per-page fees — Apache-2.0, 26,214 stars, last push 2026-10-21 — https://github.com/apify/crawlee [VERIFIED]
- **GoogleChrome/lighthouse** — the audit engine itself, for scripted lab runs — Apache-2.0, 30,923 stars, last push 2026-10-21 — https://github.com/GoogleChrome/lighthouse [VERIFIED]
- **GoogleChrome/web-vitals** — small JS library to collect real-user LCP/INP/CLS on owned sites into our own analytics (fills the gap when CrUX has no URL data) — Apache-2.0, 8,653 stars, last push 2026-10-16 — https://github.com/GoogleChrome/web-vitals [VERIFIED]

## What we have
- `lib/seo/technical-seo-service.ts` (robots, mobile parity, Core Web Vitals history) and `lib/seo/pagespeed-service.ts` behind `/api/seo/technical/*` and PageSpeed routes. [UNCONFIRMED]
- `seo-audits` cron runs `lib/seo/audit-scheduler.ts` + `enhancement-engine.ts` (cron present in vercel.json). [VERIFIED]
- `lib/google/indexing.ts`, `gsc-auto-index` cron and sitemap submission. Models `SEOAudit`, `SiteHealthSnapshot`. [UNCONFIRMED]

Inventory of Synthex `3f399d12c` and Unite-Group `origin/main` `e4d92d8ff` (22/10/2026, read-only agent). "Wired" means a route or cron imports it, not that it works with live credentials.

## Gap
Scanners exist; missing is CrUX field data alongside lab scores, a site-move/redirect workflow for redesigns, and wiring results into the CJ-05 initial review and CJ-10 QA gates. [INFERENCE] (from What we have and this note's research)

## KPIs and tests
KPIs:
- **Indexed share of important URLs** = URLs Google reports indexed ÷ URLs in sitemap marked important. Source: GSC URL Inspection / Page indexing. Monthly.
- **Core Web Vitals pass rate** = share of key templates (home, service, course, sign-up) passing all three at p75 on mobile. Source: CrUX API. Weekly pull, monthly report.
- **Crawl error count** (4xx/5xx on internal links, redirect chains > 1 hop). Source: crawl. Monthly and per deploy.
- **Organic clicks to conversion pages**. Source: GSC Search Analytics. Monthly.

Automated QA tests (each pass/fail):
1. LCP p75 mobile ≤ 2.5 s, INP p75 ≤ 200 ms, CLS p75 ≤ 0.1 for each key template (web.dev thresholds). No CrUX data = UNKNOWN, not pass.
2. No report, dashboard or code path labels FID as a Core Web Vital (INP doc).
3. No URL is both disallowed in robots.txt and carrying `noindex` (block-indexing doc).
4. Every important URL returns 200, is self-canonical or canonicalises to a 200 URL, and appears in the sitemap; no sitemap URL returns non-200 or `noindex`.
5. Each sitemap file ≤ 50MB uncompressed and ≤ 50,000 URLs.
6. No internal redirect chain longer than 1 hop; all permanent redirects are 301/308.
7. Rendered HTML and raw HTML both contain the page's title, main heading and primary body text (JS SEO doc); failure means pre-render.
8. Mobile and desktop render the same primary content and structured data (mobile-first doc).
9. Site move: 100% of old URLs with clicks in the last 16 months redirect in one hop to a 200 URL.
10. Positive control: plant a known broken link and a known `noindex`-in-sitemap URL on a staging copy; the crawl must flag both before its "clean" result is trusted.

## Where it plugs into the journey
- [[cj-01-discovery]] — a free instant check of a prospect's site (PSI/CrUX plus a short crawl) is a discovery hook.
- [[cj-04-access-connections]] — collects GSC (and Bing Webmaster) access; without it the audit is marked partial.
- [[cj-05-analysis-initial-review]] — runs the crawl, CrUX and GSC join and produces the first Technical Score with the top fixes.
- [[cj-09-production]] — produces fix code, sitemaps, redirect maps and pre-rendering changes.
- [[cj-10-quality-assurance]] — re-crawls and re-measures against the tests above.
- [[cj-12-delivery-publishing]] — deploy, sitemap resubmission and IndexNow ping; Lighthouse CI on each deploy.
- [[cj-13-reporting-retention]] — monthly indexed share, CWV pass rate and organic clicks to conversion pages.
- [[cj-x3-orchestration-exceptions]] — a de-indexing drop or CWV regression raises an exception to a human.

## Compliance and risks
- **Cloaking and sneaky redirects** are spam: pre-rendering must serve the same content to bots and users — https://developers.google.com/search/docs/essentials/spam-policies
- **Production mutation**: robots.txt, `noindex` and redirect changes on a live client site are high-risk and need a human approval; keep the prior file for rollback.
- **Credentials**: GSC OAuth tokens and DataForSEO keys stay in the vault/Vercel env, never in reports ([[cj-x4-privacy-consent-cost]]).
- **Spend**: DataForSEO has a $50 minimum top-up and per-request charges; Screaming Frog licences are per user. Both need a spend cap and founder approval.
- **Licence**: crawlers of third-party sites must respect robots.txt and site terms; crawl only sites we own or have permission to audit.
- **Stale metric trap**: FID was replaced by INP; PSI field data is being withdrawn. Reports built on either will silently mislead.

## Sources
1. https://developers.google.com/search/docs/essentials
2. https://developers.google.com/search/docs/crawling-indexing/robots/intro
3. https://developers.google.com/search/docs/crawling-indexing/block-indexing
4. https://developers.google.com/search/docs/crawling-indexing/sitemaps/overview
5. https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap
6. https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls
7. https://web.dev/articles/vitals
8. https://web.dev/articles/inp
9. https://developers.google.com/search/docs/appearance/core-web-vitals
10. https://developers.google.com/search/docs/crawling-indexing/mobile/mobile-sites-mobile-first-indexing
11. https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics
12. https://developers.google.com/search/docs/crawling-indexing/site-move-with-url-changes
13. https://www.indexnow.org/documentation
14. https://www.bing.com/webmasters/help/webmasters-guidelines-30fba23a
15. https://developers.google.com/webmaster-tools/limits
16. https://developers.google.com/webmaster-tools/v1/searchanalytics/query
17. https://developers.google.com/speed/docs/insights/v5/get-started
18. https://developer.chrome.com/docs/crux/api
19. https://www.screamingfrog.co.uk/seo-spider/pricing/
20. https://docs.dataforseo.com/v3/on_page/overview/
21. https://dataforseo.com/pricing
22. https://github.com/harlan-zw/unlighthouse
23. https://github.com/GoogleChrome/lighthouse-ci
24. https://github.com/apify/crawlee
25. https://github.com/GoogleChrome/lighthouse
26. https://github.com/GoogleChrome/web-vitals
27. https://developers.google.com/search/docs/essentials/spam-policies

---
title: "CJ-05 — Analysis and initial review"
type: framework
stage: "05"
owner_system: "Synthex"
captured: "2026-10-22"
tags: [client-journey, framework]
---

# CJ-05 — Analysis and initial review

Nexus hands Synthex a URL (and any social or YouTube handles) the moment the client types them in. Synthex then scans the client's current presence automatically: website crawl, tech stack, speed and Core Web Vitals, SEO health, accessibility, brand extraction (colours, fonts, logo), competitors, keyword volumes, visibility in AI search answers, and a social/YouTube channel check. It returns a short, plain-English first review within minutes, ideally before sign-up finishes. "Done" for the client is a review on their phone that names three to five specific problems on their own site, shows their extracted brand back to them for correction, and leads straight into the next stage. "Done" for Synthex is a stored, versioned scan record and a draft `DESIGN.md` that later stages (persona, creative direction, build) read instead of re-scanning. This builds on the vault plan's Stage B (site scan, DESIGN.md per client) and Stage C (initial review before sign-up ends); it does not replace them.

## What it looks like
1. **URL in, scan starts.** On the Nexus sign-up screen the client types or says their website. Nexus emits `client.url_submitted`; Synthex starts the scan straight away while the client keeps filling the rest of the form (ABN, address, goals).
2. **Live progress on the phone.** A progress card shows each check landing in turn: "Speed checked", "42 pages found", "Brand colours found", "3 competitors found". Each tick appears as its result arrives, so the wait feels short.
3. **Brand shown back for correction.** The client sees their logo, colour swatches and fonts as Synthex extracted them, with one tap each for "right" or "wrong, fix it". Corrections are saved as client-confirmed facts.
4. **First review (under five minutes for a small site).** A one-screen summary in plain AU English: an overall health grade, the three to five issues that matter most (for example "Your homepage takes 6.1 s to show on a phone", "12 pages have no title", "ChatGPT does not mention you for 'carpet cleaning Brisbane'"), and what each costs them in plain words. Every number is labelled with where it came from and when it was measured (DD/MM/YYYY).
5. **"Broken details" checklist.** Below the summary, an expandable list of every finding, grouped by area (speed, SEO, accessibility, AI search, social), each with a severity and a one-line fix.
6. **Honest gaps.** Anything the scan could not read (site blocks bots, no YouTube channel given, field speed data not available for a small site) is shown as "Not checked: reason", never as a pass.
7. **Next step.** One button: "See how we would fix this", which opens the creative direction stage (CJ-08) or the service quote, depending on what the client bought.

Service-specific differences: website redesign weights the crawl, speed, accessibility and brand extraction; SEO weights keywords, competitors and AI-search visibility; social and YouTube weight channel statistics, posting cadence and top content; video weights the owned-footage inventory (what real footage exists to cut from).

## How to build it
**Trigger and orchestration**
- Event in: `client.url_submitted` from Nexus (org ID, URL, optional social/YouTube handles, consent flag). Event out: `analysis.check_completed` per check (streamed to the phone), then `analysis.review_ready` with the review ID, or `analysis.partial` if some checks failed.
- One orchestrator job fans out independent checks in parallel, each with its own timeout, retry cap and per-organisation cost meter. The review is assembled from whatever has returned by a deadline (for example 4 minutes); late checks update the review afterwards and the client is told "updated".

**Checks and the instrument behind each**
- **Crawl and page inventory.** A headless crawler (Crawlee or Crawl4AI) capped at a page budget (for example 100 pages for the instant review, full crawl later), respecting robots.txt. Writes page list, status codes, titles, meta descriptions, headings, canonical tags, internal links, image alt text and clean Markdown of each page (reused later for copy and the AI-search check).
- **Speed and Core Web Vitals.** Lab data from Lighthouse (self-hosted, or the PageSpeed Insights API) on the homepage and top templates, mobile profile. Field data from the CrUX API, which is free within a per-project rate limit. Google's PageSpeed Insights docs say real-world CrUX data is being removed from that API, so the two must be called separately. Run Lighthouse three times and report the median; lab scores vary run to run.
- **SEO health.** Rules over the crawl output (titles, duplicates, broken links, redirects, sitemap, robots, schema). A paid option is the DataForSEO On-Page API, priced per crawled page, which also returns Lighthouse scores.
- **Accessibility.** axe-core run inside the crawler's browser on each sampled page; summarise by WCAG rule and count.
- **Tech stack.** Wappalyzer-style fingerprinting (wappalyzergo) over headers, HTML and scripts: CMS, hosting, analytics, tag manager, booking/e-commerce tools. Tells the build stage what must be migrated.
- **Brand extraction.** dembrandt over the homepage and two inner pages: logo, colour palette, type scale, spacing, borders, exported as W3C design tokens and as a draft `DESIGN.md` (google-labs-code/design.md format). Brandfetch's Brand API is a paid fallback for logo and colours when the site is blocked or rendered in canvas.
- **Competitors and keywords.** Seed keywords from the crawled page text and the business category; volumes, difficulty and ranking competitors from a keyword data provider (DataForSEO Labs, or Semrush via its connector once authorised). Local businesses: add suburb and city modifiers.
- **AI-search visibility.** For 5 to 10 buyer questions ("best carpet cleaner in Brisbane"), record whether the brand is mentioned or cited. Either the DataForSEO AI Optimization / LLM Mentions API (its FAQ names ChatGPT and Google AI Overview as mention sources) or our own fixed prompt set run through the models we already pay for. Store the exact prompt, model, date and answer so later reports compare like with like.
- **Social and YouTube.** YouTube Data API `channels` statistics (view, subscriber and public video counts; the subscriber count is rounded down to three significant figures) plus recent uploads and cadence. Other networks only through accounts the client connects in Nexus; no scraping of logged-in pages.

**AI roles**
- A small fast model classifies and de-duplicates findings and maps each to a severity rubric (fixed, versioned rubric, not free judgement).
- A stronger model writes the plain-English summary from the structured findings only. It may not introduce a number that is not in the findings table; a post-check rejects any summary whose numbers do not match.
- No image generation at this stage. Screenshots of the client's own site are the only visuals.

**Data written**
- `analysis_runs` (org, URL, started/finished, instrument versions, cost), `analysis_findings` (check, page, rule, severity, evidence, source, measured_at), `brand_extraction` (tokens JSON, DESIGN.md draft, client corrections), `ai_visibility_samples` (prompt, engine, answer, mentioned, cited URL). All organisation-scoped.

**Failure states (each shown honestly)**
- Site blocks the crawler or returns 403: mark crawl "Not checked: site blocked automated access", offer the client a one-tap "allow our checker" instruction, fall back to Brandfetch for brand.
- Canvas/WebGL or heavy single-page apps: brand extraction low-confidence; ask the client to confirm swatches.
- No CrUX field data (common for small sites): show lab data only, labelled as lab.
- Provider quota or outage: that check shows "Unavailable", never zero. A failed read never looks like an empty successful read.
- Spend cap reached for the org: paid checks are skipped and listed as skipped.

## Who already does it
- **Google PageSpeed Insights API** — lab Lighthouse data plus (for now) CrUX field data for any URL, with or without a key; the copyable idea is lab and field shown separately, and the docs say CrUX data will leave this API — https://developers.google.com/speed/docs/insights/v5/get-started [VERIFIED]
- **Chrome UX Report (CrUX) API** — free real-user metrics at page or origin level within a per-project rate limit; use it for the "what your real visitors feel" line — https://developer.chrome.com/docs/crux/api [VERIFIED]
- **Ahrefs Webmaster Tools** — free Site Audit, Site Explorer and Web Analytics for verified sites, checking 170+ technical and on-page issues with a Health Score over time; copy the single health score that is tracked month to month — https://ahrefs.com/webmaster-tools [VERIFIED]
- **Semrush Site Audit** — more than 140 on-page and technical checks and now GEO coverage; copy the grouping of issues by area and the inclusion of AI-search checks in the same audit — https://www.semrush.com/kb/31-site-audit [VERIFIED]
- **Semrush AI SEO toolkit** — prompt tracking for brand visibility on Google AI Mode and ChatGPT, day by day; copy the fixed prompt set re-run over time — https://www.semrush.com/kb/1493-ai-seo-toolkit [VERIFIED]
- **DataForSEO On-Page API** — pay-per-page technical audit with JavaScript rendering and Lighthouse scoring; the cheapest way to buy the crawl and audit as an API rather than build it — https://dataforseo.com/apis/on-page-api [VERIFIED]
- **DataForSEO AI Optimization API** — AI-search visibility monitoring and LLM mentions data (its FAQ names ChatGPT and Google AI Overview as mention sources); a buy option for the AI-visibility check — https://dataforseo.com/apis/ai-optimization-api [VERIFIED]
- **Screaming Frog SEO Spider** — desktop crawler, free up to 500 URLs, with PageSpeed, Analytics and Search Console integrations and custom AI prompts during a crawl (the page quotes two different licence prices); copy "run an AI prompt per crawled page" — https://www.screamingfrog.co.uk/seo-spider/ [VERIFIED]
- **Seobility SEO Checker** — free single-page check over 200+ factors with a score and ranked to-do list; copy the ranked to-do list format for the "broken details" checklist — https://www.seobility.net/en/seocheck/ [VERIFIED]
- **Wappalyzer Technology lookup API** — returns the technologies behind a site with categories and versions; copy the category grouping for the tech-stack card — https://www.wappalyzer.com/api/ [VERIFIED]
- **BuiltWith Domain API** — current and historical technologies with confidence scores; history tells us what the client migrated from — https://api.builtwith.com/ [VERIFIED]
- **Brandfetch Brand API** — logos, colours, fonts and company details by domain; fallback when our own extraction fails (display only, never reuse a competitor's logo) — https://docs.brandfetch.com/ [VERIFIED]
- **vidIQ** — automatic review and suggestions for every video on a channel, plus competitor tracking; copy the per-video review list for the YouTube audit — https://vidiq.com/features/ [VERIFIED]
- **TubeBuddy** — channel optimisation, analytics and a keyword explorer; the features page has little detail, so treat as a reference product only — https://www.tubebuddy.com/features [VERIFIED]
- **SEOptimer** — embeddable audit widget and white-label audit reports used by agencies as a lead magnet; the instant-audit-before-sign-up idea is closest to ours (site returned 403, not read) — https://www.seoptimer.com/ [UNCONFIRMED]
- **HubSpot Website Grader** — free speed and SEO grader; the fetched page held only its title, so features are not confirmed — https://website.grader.com/ [UNCONFIRMED]

## Open-source candidates
- **harlan-zw/unlighthouse** — runs Google Lighthouse on every page of a site, not just the homepage; good for the full scan after the instant review — MIT, 4,902 stars, last push 2026-10-21 — https://github.com/harlan-zw/unlighthouse [VERIFIED]
- **GoogleChrome/lighthouse** — the audit engine itself (performance, accessibility, best practices, SEO); self-hosting removes per-call API dependence. Lighthouse CI (GoogleChrome/lighthouse-ci, Apache-2.0, 7,116 stars) adds before/after regression tracking for the build stage — Apache-2.0, 30,923 stars, last push 2026-10-21 — https://github.com/GoogleChrome/lighthouse [VERIFIED]
- **apify/crawlee** — Node/TypeScript crawling library (Playwright, Puppeteer, Cheerio) with queues and retries; fits our Node stack — Apache-2.0, 26,213 stars, last push 2026-10-21 — https://github.com/apify/crawlee [VERIFIED]
- **unclecode/crawl4ai** — Python crawler that turns sites into clean LLM-ready Markdown; useful for the AI-search and copy analysis (its README links a Discord, not visited) — Apache-2.0, 85,989 stars, last push 2026-10-21 — https://github.com/unclecode/crawl4ai [VERIFIED]
- **firecrawl/firecrawl** — crawl/scrape API to Markdown. LICENCE RISK: core is AGPL-3.0 (SDKs and some UI components MIT); self-hosting it inside a network service triggers AGPL obligations, so prefer the paid hosted API or Crawl4AI/Crawlee — AGPL-3.0, 193,895 stars, last push 2026-10-21 — https://github.com/firecrawl/firecrawl [VERIFIED]
- **dembrandt/dembrandt** — extracts a site's logo, colours, typography, borders and more into design tokens in one command; the core of brand extraction — MIT, 3,771 stars, last push 2026-10-11 — https://github.com/dembrandt/dembrandt [VERIFIED]
- **google-labs-code/design.md** — open format for describing a visual identity to coding agents (YAML tokens plus prose), with lint and export to Tailwind and DTCG; the storage format for the scan's brand output — Apache-2.0, 28,449 stars, last push 2026-10-16 — https://github.com/google-labs-code/design.md [VERIFIED]
- **projectdiscovery/wappalyzergo** — fast Go implementation of Wappalyzer technology detection. Its fingerprint data lineage matters: the maintained community fingerprint set enthec/webappanalyzer is GPL-3.0 (LICENCE RISK if bundled and distributed) — MIT, 1,121 stars, last push 2026-10-18 — https://github.com/projectdiscovery/wappalyzergo [VERIFIED]
- **dequelabs/axe-core** — accessibility engine for automated UI testing; run inside the crawler's browser. MPL-2.0 is file-level copyleft: fine to use unmodified, changes to its files must be shared — MPL-2.0, 7,679 stars, last push 2026-10-21 — https://github.com/dequelabs/axe-core [VERIFIED]
- **pa11y/pa11y** — accessibility test runner (CLI and Node) with a dashboard option. LGPL-3.0: fine to call as a library, modifications to pa11y itself must be shared — LGPL-3.0, 4,580 stars, last push 2026-10-19 — https://github.com/pa11y/pa11y [VERIFIED]

## Community signals
- A UK business forum moderator says of free SEO audit tools that they are "mostly useless", and another poster says clients expect professional-looking charts; our review must lead with plain-language specifics, not a generic score dump — https://www.ukbusinessforums.co.uk/threads/best-tools-for-website-seo-audit.409902/ [UNCONFIRMED]
- dembrandt's author says it "won't replace a proper brand guide" and recommends a slow mode for JavaScript-heavy single-page apps; so extraction must be shown to the client for correction, not taken as truth — https://dev.to/thevangelist/i-built-dembrandt-extract-any-websites-design-system-in-seconds-open-source-2n6d [VERIFIED]
- A blog review of dembrandt reports it does not work on Canvas/WebGL-rendered sites (search snippet only) — https://themenonlab.blog/blog/dembrandt-extract-website-design-system-tokens-cli [UNCONFIRMED]
- Practitioners note Lighthouse lab scores swing by about five points between runs and that PSI uses simulated throttling only (third-party guide, search snippet only); supports median-of-three runs — https://unlighthouse.dev/learn-lighthouse/pagespeed-insights-vs-lighthouse [UNCONFIRMED]
- A Product Hunt commenter on an embedded audit widget (OUTAUDITS) reported an audit in about 40 seconds and painless lead capture; one user's impression, search snippet only — https://www.producthunt.com/products/outaudits-embedded-seo-audit-widget [UNCONFIRMED]
- reddit.com-filtered searches for practitioner views on instant audits returned no Reddit threads in this run; Reddit opinion is not covered here. [INFERENCE] (from two site-filtered searches returning only non-Reddit results)

## What we have
- S `runOnboardingPipeline` (`lib/ai/onboarding-pipeline.ts`): site scan; the function exists [VERIFIED]. That onboarding and the opportunity map call it is from the inventory agent only [UNCONFIRMED].
- S `lib/brand-dna/extractor.ts`: the file exists [VERIFIED]; that it extracts colours and voice and is wired to routes is from the inventory agent only [UNCONFIRMED].
- S PageSpeed, technical SEO and a scheduled `seo-audits` cron. [UNCONFIRMED]
- S AI-overview citation adapter is a stub (no DataForSEO client). U `lib/campaigns/brand-extractor.ts` is a second brand scanner. [UNCONFIRMED]

Read from Synthex `3f399d12c` and Unite-Group `origin/main` `e4d92d8ff` on 22/10/2026 by a read-only inventory agent; lines marked [VERIFIED] were re-checked by the coordinator with grep, the rest are [UNCONFIRMED]. Full list: [[cj-gap-register]].

## Gap
Most parts exist; they are not joined into one initial-review report delivered before sign-up ends. Add CrUX field data and a real DataForSEO client. [INFERENCE] (from the What we have list above and this note's research)

## Voice angle
The client can do this stage entirely by talking. On a phone call or in-app voice chat (the Nexus voice agent, built on a realtime speech stack such as OpenAI Realtime, ElevenLabs Conversational AI or Vapi/Retell, whichever Nexus standardises on), the agent asks "What's your website address, and do you have a YouTube or Instagram?", reads the URL back letter by letter to confirm, and fires `client.url_submitted`. While the scan runs it narrates progress ("I've found 42 pages, I'm checking speed now"). When the review is ready it reads the top three issues in plain words and texts the full review link by SMS or shows it in the app. Brand correction by voice: "Your main colour looks like dark navy, is that right?" Spoken numbers must come from the stored findings table only, the same no-new-numbers check as the written summary. Spoken caveats (lab versus real-visitor speed, "I couldn't check X") are mandatory, not trimmed for brevity.

## Human checkpoint
- **Running the scan: automatic.** Read-only checks against a public website the client has named are safe to run without a human, inside per-organisation spend caps set by the founder. Paid API calls (DataForSEO, Brandfetch, keyword data) need a founder-set budget per run; above it, checks are skipped and labelled skipped, not silently bought.
- **Analytics, Search Console, social account access: client plus Nexus, never automatic.** Connecting Google Analytics, Search Console, Meta or YouTube owner data needs the client's own OAuth consent in Nexus (identity and Privacy Act 1988 duties). Synthex never asks for or stores passwords.
- **Sending the review in Unite Group's name: operator spot-check at first.** The review is published to the client in Unite Group's name, so the first reviews per service type need an operator to read them before release; once the rubric and the numbers check have held across a sample (for example 20 reviews with no corrections), switch to automatic release with random sampling. Guard: summary rejected automatically if any number does not match the findings table or if a claim names a competitor negatively (Australian Consumer Law, misleading conduct).
- **Competitor naming and AI-visibility claims: operator.** Statements such as "ChatGPT recommends your competitor instead" are taste and legal-risk calls; keep human review until a vetted template wording exists.
- **Brand corrections: client.** Only the client confirms that the extracted logo, colours and fonts are theirs; unconfirmed extraction stays labelled "draft".

## Sources
1. https://developers.google.com/speed/docs/insights/v5/get-started
2. https://developer.chrome.com/docs/crux/api
3. https://web.dev/articles/lab-and-field-data-differences
4. https://ahrefs.com/webmaster-tools
5. https://www.semrush.com/kb/31-site-audit
6. https://www.semrush.com/kb/1493-ai-seo-toolkit
7. https://dataforseo.com/apis/on-page-api
8. https://dataforseo.com/apis/ai-optimization-api
9. https://www.screamingfrog.co.uk/seo-spider/
10. https://www.seobility.net/en/seocheck/
11. https://www.wappalyzer.com/api/
12. https://api.builtwith.com/
13. https://docs.brandfetch.com/
14. https://vidiq.com/features/
15. https://www.tubebuddy.com/features
16. https://developers.google.com/youtube/v3/docs/channels
17. https://www.seoptimer.com/ (403, not read)
18. https://website.grader.com/ (title only)
19. https://github.com/harlan-zw/unlighthouse
20. https://github.com/GoogleChrome/lighthouse
21. https://github.com/GoogleChrome/lighthouse-ci
22. https://github.com/apify/crawlee
23. https://github.com/unclecode/crawl4ai
24. https://github.com/firecrawl/firecrawl
25. https://github.com/dembrandt/dembrandt
26. https://github.com/google-labs-code/design.md
27. https://github.com/projectdiscovery/wappalyzergo
28. https://github.com/enthec/webappanalyzer
29. https://github.com/dequelabs/axe-core
30. https://github.com/pa11y/pa11y
31. https://www.ukbusinessforums.co.uk/threads/best-tools-for-website-seo-audit.409902/
32. https://dev.to/thevangelist/i-built-dembrandt-extract-any-websites-design-system-in-seconds-open-source-2n6d
33. https://themenonlab.blog/blog/dembrandt-extract-website-design-system-tokens-cli
34. https://unlighthouse.dev/learn-lighthouse/pagespeed-insights-vs-lighthouse
35. https://www.producthunt.com/products/outaudits-embedded-seo-audit-widget

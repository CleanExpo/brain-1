---
title: "SL-02 — On-page and content SEO"
type: service
service: "on-page-content-seo"
captured: "2026-10-22"
tags: [service-library, on-page-content-seo]
---

# SL-02 — On-page and content SEO

Links: [[service-library]] · [[client-journey-map]] · related services [[sl-01-technical-seo]] · [[sl-03-local-seo-gbp]] · [[sl-07-eeat]] · [[sl-08-content-marketing]] · [[sl-06-geo-aeo-ai-search]] · [[sl-13-cro-landing-pages]]
On-page and content SEO decides what each page is about, which real searches it should answer, and how its title, snippet, headings, body and internal links present that answer to people and to Google. Because Synthex writes with AI, this service also carries the group's guardrail against Google's spam policies: AI-assisted pages are allowed, but pages produced at scale without added value, keyword-stuffed pages and third-party content parked on a strong domain are not. It matters most for CARSI course pages and articles (searches for restoration and cleaning training), RestoreAssist feature and comparison pages, and DR/NRPG service pages. Candidate client metric: CARSI paid enrolments and RestoreAssist trial sign-ups from organic sessions; phone calls from service pages. Prior vault leads: [[seo-google-june-spam-2026-06]] (Tier 3: June 2026 spam update), [[seo-jesus-doctrine]] (Tier 3), [[seo-linkable-assets]].

## What good looks like
- Google asks for people-first content and warns against "search engine-first content made primarily to gain search engine rankings"; the page must leave a reader satisfied without needing to search again — https://developers.google.com/search/docs/fundamentals/creating-helpful-content [VERIFIED]
- Word count is not a target: Google asks "Are you writing to a particular word count…?" and answers "(No, we don't.)". Briefs must set coverage of the searcher's question, not a length — https://developers.google.com/search/docs/fundamentals/creating-helpful-content [VERIFIED]
- E-E-A-T: of experience, expertise, authoritativeness and trust, "trust is most important"; YMYL topics must match expert consensus. Show who wrote it, how it was made, and why it exists ("Who, How, and Why") — https://developers.google.com/search/docs/fundamentals/creating-helpful-content [VERIFIED]
- AI content: Google says it is "critical to manually factcheck and review all AI-generated content for accuracy and trustworthiness before publishing", including titles, meta descriptions and structured data. A human or independent checker reviews every AI page — https://developers.google.com/search/docs/fundamentals/using-gen-ai-content [VERIFIED]
- Scaled content abuse: "many pages are generated for the primary purpose of manipulating search rankings and not helping users", judged "no matter how it's created"; the first listed example is using generative AI "to generate many pages without adding value for users" — https://developers.google.com/search/docs/essentials/spam-policies [VERIFIED]
- Site reputation policy (the page summary still says "site reputation abuse"): third-party content published on a host "mainly because of that host's already-established ranking signals" is a violation. Synthex must never place client or affiliate content on a partner's strong domain to borrow its rankings — https://developers.google.com/search/docs/essentials/spam-policies [VERIFIED]
- Keyword stuffing is "filling a web page with keywords or numbers in an attempt to manipulate rankings"; it is a spam policy breach, not an aggressive tactic — https://developers.google.com/search/docs/essentials/spam-policies [VERIFIED]
- Title links: every page has a `title` element that is "descriptive and concise", not vague ("Home"), not verbose, branded concisely, and without repeated keywords ("there's no reason to have the same words or phrases appear multiple times") — https://developers.google.com/search/docs/appearance/title-link [VERIFIED]
- Snippets are "automatically created from page content"; Google may use the meta description "when it describes the page better than other parts of the content". Write a unique, specific meta description per page, but make the opening body text a good answer too — https://developers.google.com/search/docs/appearance/snippet [VERIFIED]
- Headings: break content into sections with headings to help users; heading order "doesn't matter" to Google Search, so headings serve readers and accessibility, not ranking tricks. Google "doesn't use the keywords meta tag" — https://developers.google.com/search/docs/fundamentals/seo-starter-guide [VERIFIED]
- Internal links: Google can generally crawl a link only if it is an `a` element with an `href`; anchor text "tells people and Google something about the page you're linking to", so use descriptive anchors, not "click here" — https://developers.google.com/search/docs/crawling-indexing/links-crawlable [VERIFIED]
- Keyword research uses real volumes: Google Ads' KeywordPlanIdeaService returns keyword ideas with historical metrics such as search volume, the same function as Keyword Planner in the Ads UI — https://developers.google.com/google-ads/api/docs/keyword-planning/generate-keyword-ideas [VERIFIED]
- Keyword Planner without active ad spend shows bucketed volume ranges rather than exact counts; treat ranges as ranges in briefs — https://support.google.com/google-ads/answer/7337243?hl=en [UNCONFIRMED]
- Search intent: match the page type to what ranks and what the searcher wants (learn, compare, buy, call). This is inferred from Google's people-first questions and the snippet doc's "best relates to a user's specific search" framing, not a Google-published taxonomy — https://developers.google.com/search/docs/appearance/snippet [INFERENCE]

## How Synthex produces it
1. **Inputs** from [[cj-05-analysis-initial-review]] and [[cj-04-access-connections]]: GSC queries and pages (what already earns impressions), the business's approved facts and offers, real customer questions (support tickets, call notes), and owned photos.
2. **Keyword and intent research**: `seo-keywords` skill (DataForSEO Keywords Data and Labs: volume, CPC, competition, intent) plus GSC query data via `app/api/seo/search-console/analytics`. Synthex also has `lib/seo/keyword-seeder.ts` and `lib/seo/rank-tracker.ts`. Every keyword in a brief carries its volume source and date; no invented volumes.
3. **Topic and gap map**: `seo-content` and `seo-content-gap` skills cluster ranked keywords into topics and name missing clusters; one page per distinct intent (no near-duplicate pages per keyword variant).
4. **Brief** per page: target query cluster, intent, page type, the questions to answer, facts with sources, internal links to and from, title and meta description drafts. `seo-page` and `seo-plan` skills; `nexus-copywriter` for any client-facing words.
5. **Draft** with the content pipeline (`content-pipeline`, `senior-copywriter`, `agent-ready-content`), grounded in the client's approved facts. Visuals only through `lib/services/ai/image-generation.ts` (real-images-only).
6. **On-page pass**: title, meta description, H1/headings, descriptive internal anchors, image alt text, schema hand-off to [[sl-04-schema-structured-data]]. `lib/seo/metadata.ts` and `lib/seo/enhancement-engine.ts` exist for Synthex's own pages.
7. **Spam-policy and fact gate** (independent agent, not the writer): checks every claim against sources, checks for scaled/near-duplicate content, keyword stuffing, and that author/review information is present ([[sl-07-eeat]]).
8. **Human review** in [[cj-11-client-review-revisions]] for claims made in the client's name, then publishing in [[cj-12-delivery-publishing]].

## Automation and agents
- **Unattended**: keyword pulls, clustering, gap analysis, brief drafting, first drafts, on-page checks (title length, duplicates, missing meta, broken internal links), similarity checks across pages, monthly refresh suggestions from GSC decay.
- **Human needed**: final approval of anything published in the client's name; any YMYL claim (health, safety, money, legal, e.g. mould remediation health claims or course accreditation claims); taste on brand voice; spend on paid keyword data beyond the cap.
- **Cadence**: briefs and drafts weekly per business; monthly GSC review of pages losing clicks; quarterly content pruning/merging review.
- **Never automated**: bulk generation of many similar pages (city × service × keyword grids) without unique value per page. That is the pattern the scaled content abuse policy describes.

## Tools and APIs
- **Google Ads API — KeywordPlanIdeaService** — keyword ideas from keywords or a URL with historical metrics; free to call but needs a Google Ads manager account, developer token and OAuth; access levels and quotas not extracted this run. AU location and English language targeting supported — https://developers.google.com/google-ads/api/docs/keyword-planning/generate-keyword-ideas [VERIFIED]
- **Google Keyword Planner (Ads UI)** — the same data for manual research; free with a Google Ads account — https://support.google.com/google-ads/answer/7337243?hl=en [VERIFIED]
- **DataForSEO Keywords Data — Google Ads search volume (live)** — "search volume, monthly searches, competition" for up to 1000 keywords per request, 4 years of history, max 12 requests per minute per account on Google Ads Live endpoints; charged per request (rate on pricing page, not extracted) — https://docs.dataforseo.com/v3/keywords_data/google_ads/search_volume/live/ [VERIFIED]
- **DataForSEO billing** — pay-as-you-go, "$50 minimum top-up" (USD, dated 22/10/2026) — https://dataforseo.com/pricing [VERIFIED]
- **Google Search Console Search Analytics API** — the client's own queries, clicks, impressions and positions; free; the best source of real demand for an existing site — https://developers.google.com/webmaster-tools/v1/searchanalytics/query [VERIFIED]

## Open-source candidates
- **MaartenGr/KeyBERT** — extracts key phrases from a page or draft with embeddings; useful to check a draft covers its target topic and to spot keyword stuffing — MIT, 4,224 stars, last push 2026-08-25 — https://github.com/MaartenGr/KeyBERT [VERIFIED]
- **sethblack/python-seo-analyzer** — crawls a site and reports on-page issues (titles, descriptions, word counts, headings) — licence NOASSERTION in GitHub's metadata (check the LICENSE file before use), 1,485 stars, last push 2026-10-08 — https://github.com/sethblack/python-seo-analyzer [VERIFIED]
- **apify/crawlee** — for fetching competitor SERP pages to study intent and page types (respecting robots.txt and terms) — Apache-2.0, 26,214 stars, last push 2026-10-21 — https://github.com/apify/crawlee [VERIFIED]

## What we have
- `lib/seo/rank-tracker.ts` via the `rank-snapshot` cron (cron present) and `lib/seo/keyword-seeder.ts` seeding keywords from GBP. [VERIFIED] (cron)
- Competitor displacement, page analysis and recommendations routes; GSC search analytics via `gsc-topic-sync`. Models `KeywordTarget`, `KeywordRankSnapshot`, `CompetitorKeywordGap`. [UNCONFIRMED]

Inventory of Synthex `3f399d12c` and Unite-Group `origin/main` `e4d92d8ff` (22/10/2026, read-only agent). "Wired" means a route or cron imports it, not that it works with live credentials.

## Gap
Rank tracking exists; missing is real search volumes in keyword choice (DataForSEO client absent) and a people-first/scaled-content check on AI drafts before publish. [INFERENCE] (from What we have and this note's research)

## KPIs and tests
KPIs:
- **Organic clicks and impressions to target pages** (GSC, monthly).
- **Share of target queries ranking top 10** (GSC average position by query cluster, or `rank-tracker`, monthly).
- **Organic-sourced conversions** (CARSI enrolments, RestoreAssist trial sign-ups, calls) per page (analytics, monthly; see [[sl-14-analytics-attribution]]).
- **Content decay list**: pages with ≥ 30% click drop vs prior 3 months (GSC, monthly). Threshold is an internal choice, not a Google standard.

Automated QA tests (pass/fail):
1. Every page has exactly one non-empty `title`; no two indexable pages share a title or meta description (title-link and snippet docs).
2. Title does not repeat the same word or phrase (case-insensitive, stemmed) more than once, and is not a vague label like "Home" (title-link doc).
3. Every factual claim in an AI draft has a source or an approved-fact ID; reviewer is a different agent or a human (gen-AI guidance).
4. Near-duplicate check: no two pages in the batch exceed a set similarity score on main content (internal threshold, start at 0.8 cosine); fails as scaled-content risk (spam policies).
5. Keyword density sanity: no single target term exceeds an internal density ceiling and no lists of place names or keywords appear outside natural sentences (keyword stuffing definition).
6. Every internal link is an `a` element with an `href` and descriptive anchor text; zero "click here" anchors (links doc).
7. Every page shows author or reviewer and date; YMYL pages show a qualified reviewer ([[sl-07-eeat]]).
8. Every keyword in a brief has a volume source (DataForSEO, Keyword Planner or GSC) and a date; missing source = fail.
9. No page is published on a third-party domain to borrow its ranking (site reputation policy).
10. Positive control: feed the checker a planted keyword-stuffed title and two near-identical pages; it must fail both.

## Where it plugs into the journey
- [[cj-05-analysis-initial-review]] — GSC query mining, keyword gap and the first list of pages to write or fix.
- [[cj-08-creative-direction]] — the client picks topic and angle cards built from real demand.
- [[cj-09-production]] — briefs, drafts, on-page metadata and internal links.
- [[cj-10-quality-assurance]] — the spam-policy, fact and on-page tests above.
- [[cj-11-client-review-revisions]] — the client approves claims made in their name.
- [[cj-12-delivery-publishing]] — publish, then request indexing / IndexNow ([[sl-01-technical-seo]]).
- [[cj-13-reporting-retention]] — clicks, rankings and conversions per page; decay list drives the next cycle.

## Compliance and risks
- **Google spam policies** (scaled content abuse, keyword stuffing, site reputation, doorway pages): https://developers.google.com/search/docs/essentials/spam-policies
- **Generative AI guidance**: fact-check and review everything; AI images on commerce surfaces need IPTC `TrainedAlgorithmicMedia` metadata under Merchant Center policy — https://developers.google.com/search/docs/fundamentals/using-gen-ai-content
- **Australian Consumer Law**: claims about results, accreditation, prices or comparisons must not mislead; the ACCC guidance page was not reachable this run (403), so specific wording is not quoted here.
- **Real-images-only**: any image in content comes from the owned reference library via `generateImage()`; no stock or invented images.
- **YMYL**: health and safety claims (mould, asbestos, water damage hazards) need an expert reviewer and must match expert consensus.
- **Licence trap**: python-seo-analyzer's licence is not identified by GitHub; check before embedding.

## Sources
1. https://developers.google.com/search/docs/fundamentals/creating-helpful-content
2. https://developers.google.com/search/docs/fundamentals/using-gen-ai-content
3. https://developers.google.com/search/docs/essentials/spam-policies
4. https://developers.google.com/search/docs/appearance/title-link
5. https://developers.google.com/search/docs/appearance/snippet
6. https://developers.google.com/search/docs/fundamentals/seo-starter-guide
7. https://developers.google.com/search/docs/crawling-indexing/links-crawlable
8. https://developers.google.com/google-ads/api/docs/keyword-planning/generate-keyword-ideas
9. https://support.google.com/google-ads/answer/7337243?hl=en
10. https://docs.dataforseo.com/v3/keywords_data/google_ads/search_volume/live/
11. https://dataforseo.com/pricing
12. https://developers.google.com/webmaster-tools/v1/searchanalytics/query
13. https://github.com/MaartenGr/KeyBERT
14. https://github.com/sethblack/python-seo-analyzer
15. https://github.com/apify/crawlee

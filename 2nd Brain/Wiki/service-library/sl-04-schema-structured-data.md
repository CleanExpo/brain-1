---
title: "SL-04 — Schema and structured data"
type: service
service: "schema-structured-data"
captured: "2026-10-22"
tags: [service-library, schema-structured-data]
---

# SL-04 — Schema and structured data

Links: [[service-library]] · [[client-journey-map]] · related services [[sl-01-technical-seo]] · [[sl-02-on-page-content-seo]] · [[sl-03-local-seo-gbp]] · [[sl-06-geo-aeo-ai-search]] · [[sl-07-eeat]] · [[sl-10-video-youtube-seo]] · [[sl-15-reputation-reviews]]
Structured data is machine-readable markup (JSON-LD using the schema.org vocabulary) that tells Google and other systems what a page is about: the business, its location and hours, its courses, its videos, its articles. It does not lift rankings by itself; it makes pages eligible for richer search displays and removes ambiguity about the entity (which RestoreAssist, which CARSI). For the group it matters most on CARSI course pages (Course list carousel), on DR/NRPG/RestoreAssist location and service pages (LocalBusiness), and on every video watch page (VideoObject). Candidate client metrics: CARSI paid enrolments (course-page click-through), phone calls and bookings from local pages. Two 2025–2026 changes reset the playbook: Google retired the Course info result and, from 07/05/2026, the FAQ rich result, so older "add FAQ schema everywhere" advice is now wasted work.

## What good looks like
- JSON-LD is the default format: Google says "In general, Google recommends using JSON-LD for structured data if your site's setup allows it" — https://developers.google.com/search/docs/appearance/structured-data/intro-structured-data [VERIFIED]
- Synthex emits JSON-LD only, rendered server-side [UNCONFIRMED] (not shown by the Google page; Synthex's renderers were not re-read in this run, see "What we have")
- Markup earns eligibility, not a guaranteed display: "Google does not guarantee that your structured data will show up in search results". QA tests validity and eligibility, never "rich result shown" as a pass condition — https://developers.google.com/search/docs/appearance/structured-data/sd-policies [VERIFIED]
- Markup must describe what the reader can see: "Don't mark up content that is not visible to readers of the page" and "Your structured data must be a true representation of the page content." Every marked-up field must be traceable to visible text on the same URL — https://developers.google.com/search/docs/appearance/structured-data/sd-policies [VERIFIED]
- Spammy structured data is a manual action: Google lists "marking up content that is invisible to users, marking up irrelevant or misleading content, or other manipulative behavior", and the remedy is a reconsideration request after fixing it — https://support.google.com/webmasters/answer/9044175 [VERIFIED]
- LocalBusiness: `name` and `address` are required; `telephone`, opening hours, `geo` and `url` are recommended, and Google says to "Use the most specific LocalBusiness sub-type possible". The markup must match the Google Business Profile NAP exactly (see [[sl-03-local-seo-gbp]]) — https://developers.google.com/search/docs/appearance/structured-data/local-business [VERIFIED]
- Organization on the home page: it helps Google understand "your organization's administrative details and disambiguate your organization"; "There are no required properties", so add `logo`, `sameAs` (official profiles), `url`, contact details and disambiguating identifiers (the page names `iso6523` and `naics`) where true — https://developers.google.com/search/docs/appearance/structured-data/organization [VERIFIED]
- Service is a schema.org type ("A service provided by an organization, e.g. delivery service, print services, etc."), not a Google rich-result type. Use it to describe restoration, cleaning and training services with `provider` and `areaServed`; expect no visual SERP feature from it — https://schema.org/Service [VERIFIED]
- CARSI courses: Course info structured data was retired; Google's changelog says "Removed documentation for the following structured data types: course info" on 09/09/2025. Course list (carousel) is still live: "You must mark up at least three courses" and add Carousel markup on a summary or all-in-one page — https://developers.google.com/search/updates · https://developers.google.com/search/docs/appearance/structured-data/course [VERIFIED]
- FAQ and HowTo: HowTo results were deprecated in 2023 ("As of September 13, Google Search no longer shows How-to rich results on desktop"), and FAQ rich results were already restricted to "well-known, authoritative government and health websites". Google's changelog then records "Deprecating the FAQ rich result feature", which "will no longer appear in Google Search starting May 7, 2026". Keep on-page FAQs for readers if useful; do not sell FAQ schema as a visibility lever — https://developers.google.com/search/blog/2023/08/howto-faq-changes · https://developers.google.com/search/updates [VERIFIED]
- Review snippets: self-serving reviews are ineligible. If "the entity that's being reviewed controls the reviews about itself", LocalBusiness/Organization pages are "ineligible for star review feature"; "Ratings must be sourced directly from users"; and (added 24/07/2026) "Don't include fake or undisclosed incentivized reviews". Group sites therefore get no star markup for their own testimonials — https://developers.google.com/search/docs/appearance/structured-data/review-snippet [VERIFIED]
- Whether a training provider's reviews of its own courses count as "self-serving" for Course list is not stated by Google; the stated rule names LocalBusiness and Organization only. Treat own-course star markup as off-limits until Google says otherwise (from the review-snippet self-serving rule and its intent) — https://developers.google.com/search/docs/appearance/structured-data/review-snippet [INFERENCE]
- VideoObject: required `name`, `thumbnailUrl` and `uploadDate`; Clip/SeekToAction power key moments; and "VideoObject structured data must be added to a page where users can watch the video" — https://developers.google.com/search/docs/appearance/structured-data/video [VERIFIED]
- Validate twice: the Rich Results Test for Google eligibility ("an easy and useful tool for validating your structured data") and the Schema Markup Validator at validator.schema.org for generic schema.org syntax — https://developers.google.com/search/docs/appearance/structured-data/intro-structured-data · https://validator.schema.org/ [VERIFIED]
- Structured data is not an AI-search lever on Google: "Structured data isn't required for generative AI search, and there's no special schema.org markup you need to add." Keep it for rich-result eligibility and entity clarity only (see [[sl-06-geo-aeo-ai-search]]) — https://developers.google.com/search/docs/fundamentals/ai-optimization-guide [VERIFIED]
- Google's list of displayed types shrinks over time (June 2025: Book Actions, Course Info, Claim Review, Estimated Salary, Learning Video, Special Announcement and Vehicle Listing phased out; November 2025: Search Console support removed from January 2026). QA must re-read the search gallery and changelog each quarter rather than trust a stored type list — https://developers.google.com/search/blog/2025/06/simplifying-search-results · https://developers.google.com/search/blog/2025/11/update-on-our-efforts [VERIFIED]

## How Synthex produces it
1. **Inputs** from [[cj-04-access-connections]]: site URL and sitemap, Search Console access (Enhancements and Manual actions reports), Google Business Profile (for exact NAP and hours), CMS access, YouTube channel, course catalogue (CARSI).
2. **Detect.** The `seo-schema` skill (`~/.claude/skills/seo-schema/SKILL.md`) and the `seo-schema` agent scan each template for JSON-LD, Microdata and RDFa, flag missing `@context`, wrong types, placeholder text and relative URLs. The `seo-schema` skill's stored type list is dated February 2026 and still recommends nothing about the FAQ retirement, so the coordinator should re-check it against the changelog (finding, not edited here).
3. **Model the entity once.** Build one entity record per business (legal name, trading names, ABN, addresses, phones, hours, logo, official profiles) from the brand facts layer (`brand-facts` skill, `lib/brand/entity-graph-builder.ts`). Every page's JSON-LD is generated from that record so NAP never drifts.
4. **Generate per template.** Existing code: `lib/seo/schema-markup-service.ts`, `lib/geo/schema-enhancer.ts`, `lib/video/schema-injector.ts` (VideoObject for video pages), `lib/dr-repo-writer/page-renderer.ts` (DR pages). Types by template: Organization (home), LocalBusiness subtype per location, Service per service page, BreadcrumbList site-wide, Article/BlogPosting with `author` Person (see [[sl-07-eeat]]), Course plus ItemList carousel on CARSI catalogue pages (at least three courses), VideoObject plus Clip on watch pages.
5. **Visible-content check.** An agent compares each JSON-LD field against the rendered page text (Playwright render) and fails any value not visible on the page.
6. **Validate.** Run Rich Results Test (manually or via the URL Inspection API in Search Console) and validator.schema.org; record results per URL.
7. **Ship** through the client's CMS or the site repo in [[cj-12-delivery-publishing]]; then watch Search Console Enhancements reports.

Example output shape (Organization, values illustrative only):

```json
{
  "@context": "https://schema.org",
  "@type": "Organization",
  "name": "Example Training Pty Ltd",
  "url": "https://www.example.com.au",
  "logo": "https://www.example.com.au/logo.png",
  "sameAs": ["https://www.linkedin.com/company/example"]
}
```

## Automation and agents
- **Unattended:** template scan, entity-record diffing, JSON-LD generation, visible-content matching, validator runs, weekly Search Console Enhancements pull, quarterly re-read of Google's changelog for retired types.
- **Human:** confirming legal entity facts (ABN, legal name, addresses) the first time; publishing changes into a client's live site (client approval per [[cj-11-client-review-revisions]]); any decision to mark up reviews (compliance call).
- **Cadence:** full scan at onboarding ([[cj-05-analysis-initial-review]]); validation on every deploy; weekly Search Console check; quarterly type-list review.

## Tools and APIs
- **Google Rich Results Test** — Google-specific eligibility for a URL or code snippet; free; no API of its own (use URL Inspection API for indexed URLs) — https://search.google.com/test/rich-results [INFERENCE] (named and recommended on the intro-structured-data page; the tool page itself is JS-rendered and was not read)
- **Schema Markup Validator** — generic schema.org validation of any type, including types Google does not display; free; web UI — https://validator.schema.org/ [VERIFIED]
- **Search Console (Enhancements, Manual actions, URL Inspection API)** — per-type valid/invalid counts and manual-action notices; OAuth via the client's property; free; quotas per property — https://support.google.com/webmasters/answer/9044175 [VERIFIED] (manual-actions coverage only; API quota not read this run)
- **Google Search gallery** — the current list of supported features; the only authoritative type list — https://developers.google.com/search/docs/appearance/structured-data/search-gallery [VERIFIED]
- **Google Search Central documentation updates** — dated changelog of added, changed and retired features; poll quarterly — https://developers.google.com/search/updates [VERIFIED]
- **schema.org vocabulary** — type and property definitions (current release V30.1 per the Service page footer) — https://schema.org/Service [VERIFIED]

## Open-source candidates
- **google/schema-dts** — "JSON-LD TypeScript types for Schema.org vocabulary"; type-checks generated JSON-LD in Synthex's TypeScript code — Apache-2.0, 1,251 stars, last push 02/10/2026 — https://github.com/google/schema-dts [VERIFIED]
- **schemaorg/schemaorg** — "Schema.org - schemas and supporting software"; source of the vocabulary for offline checks — Apache-2.0, 6,280 stars, last push 21/10/2026 — https://github.com/schemaorg/schemaorg [VERIFIED]
- **digitalbazaar/jsonld.js** — "A JSON-LD Processor and API implementation in JavaScript"; expands/flattens JSON-LD for automated field checks — licence NOASSERTION on GitHub (check the repo licence file before use), 1,817 stars, last push 04/03/2026 — https://github.com/digitalbazaar/jsonld.js [VERIFIED]
- **garmeeh/next-seo** — Next.js helper that "makes managing your SEO easier in Next.js projects", including JSON-LD components — MIT, 8,530 stars, last push 29/07/2026 — https://github.com/garmeeh/next-seo [VERIFIED]

## What we have
- `lib/seo/schema-markup-service.ts` (validate, templates, extract) behind `/api/seo/schema-markup/*`; the file exists. [VERIFIED] (file)
- Author Person schema route; JSON-LD in the AI website generator (`lib/site-generator/jsonld.ts`); VideoObject injector for Remotion videos. `lib/aeo/faq-schema.ts` probably unused. [UNCONFIRMED]

Inventory of Synthex `3f399d12c` and Unite-Group `origin/main` `e4d92d8ff` (22/10/2026, read-only agent). "Wired" means a route or cron imports it, not that it works with live credentials.

## Gap
Schema tools exist; missing is a QA gate that validates every built page against Google's rich-result rules before publish. [INFERENCE] (from What we have and this note's research)

## KPIs and tests
**KPIs**
- Valid items per type (Search Console Enhancements), weekly; target zero "invalid" items on priority templates.
- Rich-result impressions and CTR for eligible types (Search Console performance, search appearance filter), monthly; attribute to CARSI course pages and video pages.
- Manual actions: zero, checked weekly.

**Automated QA checks (pass/fail)**
1. Every indexable template has at least one JSON-LD block that parses as JSON. Fail on parse error. Source: intro-structured-data.
2. Validator: zero errors from validator.schema.org; zero errors (warnings allowed) in Rich Results Test for each Google-supported type. Source: intro-structured-data.
3. Visible-content match: 100% of `name`, `telephone`, `address`, `price`, `ratingValue` values appear in the rendered page text. Fail on any miss. Source: sd-policies.
4. NAP parity: LocalBusiness `name`/`address`/`telephone` equal the Google Business Profile values character-for-character after normalisation. Source: local-business doc plus [[sl-03-local-seo-gbp]].
5. No self-serving review markup: fail if `AggregateRating` or `Review` is nested in the site's own Organization/LocalBusiness (or its own Course list) entity. Source: review-snippet.
6. No retired types: fail if new work adds `FAQPage`, `HowTo` or Course info-only markup as a deliverable claimed to produce a rich result. Source: Google updates changelog.
7. CARSI catalogue: at least 3 `Course` items inside an `ItemList` with unique `url` values. Source: course list doc.
8. VideoObject has `name`, `thumbnailUrl`, `uploadDate` and sits on a page where the video plays. Source: video doc.
9. JSON-LD present in the server-rendered HTML (curl without JavaScript), not only after client-side hydration. Source: `seo-schema` skill note on JavaScript-injected markup [INFERENCE].

## Where it plugs into the journey
- [[cj-05-analysis-initial-review]] scans every template for existing markup, errors and manual actions, and lists retired types still being relied on.
- [[cj-06-proposal-scope-agreement]] states which types are in scope and that rich results are eligibility only, never promised.
- [[cj-09-production]] generates JSON-LD from the single entity record.
- [[cj-10-quality-assurance]] runs checks 1–9 above.
- [[cj-12-delivery-publishing]] deploys markup with the page, then requests indexing.
- [[cj-13-reporting-retention]] reports valid items, rich-result impressions and any manual action.
- [[cj-x3-orchestration-exceptions]] raises a human exception on a manual action notice.

## Compliance and risks
- **Spam policy / manual action:** misleading, hidden or irrelevant markup can lose rich-result eligibility for the whole site — https://support.google.com/webmasters/answer/9044175.
- **Fake or incentivised reviews:** Google's review-snippet rules ban them in markup; the ACCC also treats fake reviews and undisclosed incentives as misleading under the Australian Consumer Law (ACCC pages blocked automated fetches this run, so see [[sl-15-reputation-reviews]] for the ACL detail) [UNCONFIRMED].
- **Wrong entity facts** (old address, wrong ABN) in markup are a misleading-claim risk as well as an SEO defect; entity facts come only from the brand facts layer.
- **Selling retired features:** FAQ, HowTo and Course info no longer produce Google displays; promising them would be a misleading service claim.
- **Images in markup** (`logo`, `thumbnailUrl`, `image`) must be owned, real assets per the real-images-only rule (`.claude/rules/real-images-only.md`).

## Sources
1. https://developers.google.com/search/docs/appearance/structured-data/intro-structured-data
2. https://developers.google.com/search/docs/appearance/structured-data/sd-policies
3. https://support.google.com/webmasters/answer/9044175
4. https://developers.google.com/search/docs/appearance/structured-data/local-business
5. https://developers.google.com/search/docs/appearance/structured-data/organization
6. https://schema.org/Service
7. https://developers.google.com/search/updates
8. https://developers.google.com/search/docs/appearance/structured-data/course
9. https://developers.google.com/search/blog/2023/08/howto-faq-changes
10. https://developers.google.com/search/docs/appearance/structured-data/review-snippet
11. https://developers.google.com/search/docs/appearance/structured-data/video
12. https://validator.schema.org/
13. https://search.google.com/test/rich-results
14. https://developers.google.com/search/docs/fundamentals/ai-optimization-guide
15. https://developers.google.com/search/blog/2025/06/simplifying-search-results
16. https://developers.google.com/search/blog/2025/11/update-on-our-efforts
17. https://developers.google.com/search/docs/appearance/structured-data/search-gallery
18. https://github.com/google/schema-dts
19. https://github.com/schemaorg/schemaorg
20. https://github.com/digitalbazaar/jsonld.js
21. https://github.com/garmeeh/next-seo

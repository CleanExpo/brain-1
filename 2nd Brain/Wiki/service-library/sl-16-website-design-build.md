---
title: "SL-16 — Website design and build"
type: service
service: "website-design-build"
captured: "2026-10-22"
tags: [service-library, website-design-build]
---

# SL-16 — Website design and build

Links: [[service-library]] · [[client-journey-map]] · related services [[sl-01-technical-seo]] · [[sl-04-schema-structured-data]] · [[sl-06-geo-aeo-ai-search]] · [[sl-07-eeat]] · [[sl-13-cro-landing-pages]] · [[sl-14-analytics-attribution]]

The website service is the build itself: information architecture, accessible and mobile-first design, a performance budget, the CMS, a redesign that does not lose search traffic, schema, E-E-A-T and AI-answer readiness built in from day one, hosting and DNS, and a clean hand-over. It is the first catalogued service: the website-redesign Stages A–F in [[ai-service-ideas-catalogue]] are its worked example (A intake, B profile and scan, C initial review, D vision flashcards, E build and hand-over, F answer-engine-ready by default), and this note supplies the external standard each stage is tested against. The site is where every other service lands, so it carries the conversion: candidate client metrics are CARSI paid enrolments, RestoreAssist trial sign-ups, and phone calls and bookings for DR, NRPG and CCW. Vault leads (Tier 3): [[polsia-ben-cera-nextnewthing-2026-10-22-ingest]] (skipping taste made sites look alike), [[agent-loops-matthew-berman-nextnewthing-2026-10-22-ingest]] (finish on measurable targets), [[wpvibe-john-turner-nextnewthing-2026-10-22-ingest]] (WordPress redesign in place), [[impeccable-paul-bakaus-nextnewthing-2026-10-22-ingest]] (design critique pass).

## What good looks like
- **WCAG 2.2 AA is the accessibility bar.** WCAG 2.2 (first a W3C Recommendation on 05/10/2023, https://www.w3.org/TR/2023/REC-WCAG22-20231005/; current version dated 12/12/2024, both read 22/10/2026) "extends WCAG 2.1 by adding new success criteria", including AA criteria Focus Not Obscured (Minimum), Dragging Movements, Target Size (Minimum) and Accessible Authentication (Minimum), and A criteria Consistent Help and Redundant Entry — https://www.w3.org/TR/WCAG22/ [VERIFIED]
- **Tap targets at least 24 by 24 CSS pixels** (2.5.8, with listed exceptions) — matters for mobile forms and booking buttons — https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html [VERIFIED]
- **Australian DDA context.** The AHRC advisory notes (archived, written against WCAG 2.0) say a disability discrimination complaint is "much less likely to succeed if reasonable steps" were taken on accessibility at design stage. No newer WCAG 2.2 statement from the AHRC was read this run; WCAG 2.2 AA is Synthex's inferred current bar — https://humanrights.gov.au/our-work/disability-rights/world-wide-web-access-disability-discrimination-act-advisory-notes-ver-41-2014 [UNCONFIRMED]
- **Automated tools are not the whole audit.** W3C: "Human judgement is required"; tools can only assist, and can give false results — so QA pairs axe/Pa11y with a keyboard and screen-reader pass — https://www.w3.org/WAI/test-evaluate/tools/selecting/ [VERIFIED]
- **Mobile-first, with content parity.** "Google uses the mobile version of a site's content" for indexing; mobile must carry "the same content as your desktop site" (accordions are fine, removal is not) — https://developers.google.com/search/docs/crawling-indexing/mobile/mobile-sites-mobile-first-indexing [VERIFIED]
- **Core Web Vitals pass at the 75th percentile:** LCP ≤ 2.5 s, INP ≤ 200 ms, CLS ≤ 0.1, mobile and desktop separately — https://web.dev/articles/vitals [VERIFIED]
- **A written performance budget.** Quantity (JS/image/font size), milestone timings and rule-based (Lighthouse) budgets; web.dev's starting baseline is under 170 KB of critical-path resources compressed — https://web.dev/articles/performance-budgets-101 [VERIFIED]
- **Redesign/migration follows Google's site-move method:** "Prepare a URL mapping" from sitemaps, logs, analytics and CMS; 301/308 each old URL to its specific new URL (not all to the home page); keep redirects at least a year; "Submit the new sitemap in Search Console" — https://developers.google.com/search/docs/crawling-indexing/site-move-with-url-changes [VERIFIED]
- **Server-side permanent redirects only.** Permanent redirects "Show the new redirect target in search results"; JavaScript redirects are a last resort — https://developers.google.com/search/docs/crawling-indexing/301-redirects [VERIFIED]
- **Domain change uses Change of Address,** after redirects are live, to "migrate your Google Search results from your old site"; not for http→https or www changes — https://support.google.com/webmasters/answer/9370220 [VERIFIED]
- **E-E-A-T is designed in.** Google: "Of these aspects, trust is most important"; pages answer "Who, How, and Why" (bylines, about, how content is made). See [[sl-07-eeat]] — https://developers.google.com/search/docs/fundamentals/creating-helpful-content [VERIFIED]
- **Organization schema ships with every build** to "help Google better understand your organization's administrative details" (logo ≥ 112×112, `sameAs`, addresses). Details in [[sl-04-schema-structured-data]] — https://developers.google.com/search/docs/appearance/structured-data/organization [VERIFIED]
- **AI-search ready (Stage F).** robots.txt allows OAI-SearchBot ("OAI-SearchBot is for search") separately from the training crawler GPTBot, per a founder decision on training opt-out; same for other AI crawlers in [[sl-06-geo-aeo-ai-search]] — https://developers.openai.com/api/docs/bots [VERIFIED]

## How Synthex produces it
Follows catalogue Stages A–F; the production steps per stage:
1. **A–B Intake and scan ([[cj-03-signup-identity]], [[cj-04-access-connections]]):** crawl the current site, export every indexable URL (sitemap + GSC pages + GA4 landing pages + CMS export) as the redirect inventory; extract brand persona into a per-client `DESIGN.md`. Skills: `seo-technical`, `design-audit`, `brand-strategist`, Synthex `project-scanner`.
2. **C Initial review ([[cj-05-analysis-initial-review]]):** Lighthouse/CWV field data, axe scan, IA map, schema inventory, AI-crawler robots check. `impeccable` critique pass for design.
3. **IA:** page tree from GSC queries and services offered (one page per service per location only where genuinely different, to avoid doorway pages); nav ≤ 7 top items; every page has one job and one primary CTA ([[sl-13-cro-landing-pages]]).
4. **D Vision flashcards ([[cj-08-creative-direction]]):** direction cards from the client's own photos (real-images-only rule); ticks and rejections stored.
5. **E Build ([[cj-09-production]]):** default stack Next.js on Vercel via Synthex `lib/site-generator/` (builder, industry starters, `jsonld.ts`, lead capture) and `ai-website` skill; WordPress clients redesigned in place. CMS choice rule: client edits often → headless CMS (Payload) or WordPress; rarely → Git-based content. Skills: `synthex-design`, `ui-ux`, `web-design-guidelines`, `frontend-design`.
6. **Built-in readiness (Stage F):** Organization/LocalBusiness/Course schema, bylines and about pages (E-E-A-T), key-points block and FAQ, `llms.txt`, AI-crawler robots policy, GA4 + consent mode ([[sl-14-analytics-attribution]]).
7. **Migration:** redirect map (old → new, 1:1, no chains), staged on preview, tested, then DNS cut-over at low traffic; GSC new sitemap; Change of Address if the domain changes.
8. **QA ([[cj-10-quality-assurance]]):** tests below; finishes on measurable targets, not on the builder's word.
9. **Hand-over ([[cj-12-delivery-publishing]]):** registrar/DNS records documented, CMS admin accounts in the client's name, redirect file, performance budget, accessibility statement, runbook; only a human moves the job to Done.

## Automation and agents
- **Unattended:** crawl and URL inventory, redirect-map draft (match by slug/title/content similarity), IA draft, component build from approved direction, schema generation, Lighthouse CI and axe runs on every preview, broken-link and redirect tests, post-launch 404 and GSC coverage monitoring.
- **Human:** direction picks (taste), copy claims and legal pages, final redirect-map sign-off for top-traffic URLs, DNS cut-over and domain/registrar changes (client account, irreversible risk), publishing to the live domain, manual screen-reader pass, any paid hosting or CMS plan (founder spend cap).
- **Cadence:** per build; then weekly CWV and 404 watch for 8 weeks after launch, monthly after.

## Tools and APIs
- **Google Search Console (Change of Address, sitemaps, URL Inspection)** — migration control; free; Change of Address only for domain/subdomain moves — https://support.google.com/webmasters/answer/9370220 [VERIFIED]
- **Search Console API limits** — URL Inspection 2,000 per site per day, for post-launch indexing checks — https://developers.google.com/webmaster-tools/limits [VERIFIED]
- **PageSpeed/CrUX field data via Core Web Vitals definitions** — pass/fail at p75 — https://web.dev/articles/vitals [VERIFIED]
- **Vercel hosting** — Synthex's existing deploy path for Next.js builds (Synthex CLAUDE.md); plan pricing not checked this run — https://vercel.com/docs [UNCONFIRMED]
- **OpenAI crawler documentation** — user-agent names for robots.txt policy — https://developers.openai.com/api/docs/bots [VERIFIED]

## Open-source candidates
- **dequelabs/axe-core** — automated WCAG rule engine — MPL-2.0, 7,683 stars, pushed 2026-10-21 — https://github.com/dequelabs/axe-core [VERIFIED]
- **pa11y/pa11y** — CLI accessibility tests for CI — LGPL-3.0, 4,580 stars, pushed 2026-10-19 — https://github.com/pa11y/pa11y [VERIFIED]
- **GoogleChrome/lighthouse** — performance, accessibility, SEO audits — Apache-2.0, 30,923 stars, pushed 2026-10-21 — https://github.com/GoogleChrome/lighthouse [VERIFIED]
- **GoogleChrome/lighthouse-ci** — budgets enforced per commit, "preventing regressions" — Apache-2.0, 7,116 stars, pushed 2026-10-19 — https://github.com/GoogleChrome/lighthouse-ci [VERIFIED]
- **GoogleChrome/web-vitals** — field CWV collection into GA4 — Apache-2.0, 8,653 stars, pushed 2026-10-16 — https://github.com/GoogleChrome/web-vitals [VERIFIED]
- **payloadcms/payload** — Next.js-native headless CMS and admin — MIT, 45,403 stars, pushed 2026-10-21 — https://github.com/payloadcms/payload [VERIFIED]
- **strapi/strapi** — headless CMS — GitHub SPDX NOASSERTION (check licence for enterprise features), 73,355 stars, pushed 2026-10-21 — https://github.com/strapi/strapi [VERIFIED]
- **withastro/astro** — content-site framework — GitHub SPDX NOASSERTION (licence text not read this run), 63,368 stars, pushed 2026-10-21 — https://github.com/withastro/astro [VERIFIED]

## What we have
- AI website generator (`lib/ai-websites/generate-for-org.ts` → `lib/site-generator/pipeline.ts`) and web-projects CRUD; DR repo writer and landing pages flag-gated; design skills (synthex-design, ui-ux, site-smoke-test). See also [[cj-09-production]]. [UNCONFIRMED]

Inventory of Synthex `3f399d12c` and Unite-Group `origin/main` `e4d92d8ff` (22/10/2026, read-only agent). "Wired" means a route or cron imports it, not that it works with live credentials.

## Gap
Generator exists; missing is SEO-safe migration (redirect map), WCAG 2.2 AA gate, and deploy to the client's hosting (see [[cj-12-delivery-publishing]]). [INFERENCE] (from What we have and this note's research)

## KPIs and tests
KPIs:
- **Conversion rate on the business's key event** (GA4, weekly): CARSI enrolment, RestoreAssist trial, calls/bookings.
- **Organic clicks vs pre-launch baseline** (GSC, weekly for 8 weeks, then monthly); migration target: no sustained drop beyond normal variance after 8 weeks.
- **CWV pass rate** (CrUX/field, monthly) and **accessibility defect count** (axe, per release).

Automated QA tests (pass/fail):
1. **Redirect map:** 100% of inventoried old URLs return a single 301/308 hop to a 200 page; FAIL on 404, chain > 1 hop, or > 5% pointing at the home page (Google site move doc).
2. **No JS/meta-delay redirects** on migrated URLs; FAIL on match (redirects doc).
3. **CWV lab budget:** Lighthouse CI LCP ≤ 2.5 s, CLS ≤ 0.1, TBT budget met on mobile preset for top templates; field INP ≤ 200 ms once CrUX has data (web.dev vitals).
4. **Performance budget:** critical-path JS + CSS ≤ the budget set in scope (default 170 KB compressed); FAIL over (web.dev budgets).
5. **Accessibility:** axe-core zero serious/critical violations on every template; targets ≥ 24×24 CSS px; keyboard-only run reaches every CTA; manual screen-reader pass recorded (WCAG 2.2, W3C tools note).
6. **Mobile parity:** main content text of mobile render ≥ 95% of desktop render per template; FAIL below (mobile-first doc).
7. **Schema:** Organization (or LocalBusiness) JSON-LD validates; no self-serving `aggregateRating` ([[sl-15-reputation-reviews]]).
8. **Robots:** robots.txt allows Googlebot, Bingbot and OAI-SearchBot; GPTBot per recorded founder decision; FAIL if staging `noindex` reaches production.
9. **Analytics:** GA4 key events fire on the live domain (tests in [[sl-14-analytics-attribution]]).
10. **Hand-over:** DNS records, CMS admin, registrar ownership and redirect file listed in the hand-over pack; FAIL if any is missing.

## Where it plugs into the journey
- [[cj-03-signup-identity]] and [[cj-04-access-connections]] collect domain, CMS, registrar and GSC/GA4 access (Stage A).
- [[cj-05-analysis-initial-review]] runs the site scan, CWV, axe and URL inventory (Stages B–C).
- [[cj-06-proposal-scope-agreement]] freezes page tree, CMS choice and performance budget.
- [[cj-08-creative-direction]] runs the vision flashcards (Stage D).
- [[cj-09-production]] builds with Stage F readiness built in (Stage E–F).
- [[cj-10-quality-assurance]] runs tests 1–10.
- [[cj-11-client-review-revisions]] reviews on a preview URL.
- [[cj-12-delivery-publishing]] handles DNS cut-over, redirects, sitemap and hand-over.
- [[cj-13-reporting-retention]] watches traffic, CWV and conversions after launch.

## Compliance and risks
- **Accessibility / DDA:** inaccessible sites risk complaints under the Disability Discrimination Act; reasonable steps at design stage matter (AHRC notes are archived and reference WCAG 2.0) — https://humanrights.gov.au/our-work/disability-rights/world-wide-web-access-disability-discrimination-act-advisory-notes-ver-41-2014
- **Migration risk:** lost redirects and changed content are the main causes of traffic loss; keep redirects at least a year — https://developers.google.com/search/docs/crawling-indexing/site-move-with-url-changes
- **Spam policies:** templated location/service pages with no unique value are doorway pages ([[sl-01-technical-seo]]).
- **ACL:** claims, testimonials and prices on the site must be accurate ([[sl-15-reputation-reviews]]).
- **Privacy:** forms need a collection notice and privacy policy (APPs); consent mode per [[sl-14-analytics-attribution]].
- **Real images only:** all visuals from the client's owned library through `lib/services/ai/image-generation.ts`; no stock or placeholder imagery in a client build.
- **Licences:** fonts, themes and plugins need licences in the client's name; MPL/LGPL tools are fine as dev dependencies; check NOASSERTION licences (Strapi, Astro) before use.
- **Irreversible steps:** DNS and registrar changes are done or approved by a human, with the old records saved for rollback.

## Sources
1. https://www.w3.org/TR/WCAG22/
2. https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html
3. https://humanrights.gov.au/our-work/disability-rights/world-wide-web-access-disability-discrimination-act-advisory-notes-ver-41-2014
4. https://www.w3.org/WAI/test-evaluate/tools/selecting/
5. https://developers.google.com/search/docs/crawling-indexing/mobile/mobile-sites-mobile-first-indexing
6. https://web.dev/articles/vitals
7. https://web.dev/articles/performance-budgets-101
8. https://developers.google.com/search/docs/crawling-indexing/site-move-with-url-changes
9. https://developers.google.com/search/docs/crawling-indexing/301-redirects
10. https://support.google.com/webmasters/answer/9370220
11. https://developers.google.com/search/docs/fundamentals/creating-helpful-content
12. https://developers.google.com/search/docs/appearance/structured-data/organization
13. https://developers.openai.com/api/docs/bots
14. https://vercel.com/docs
15. https://github.com/dequelabs/axe-core
16. https://github.com/pa11y/pa11y
17. https://github.com/GoogleChrome/lighthouse
18. https://github.com/GoogleChrome/lighthouse-ci
19. https://github.com/GoogleChrome/web-vitals
20. https://github.com/payloadcms/payload
21. https://github.com/strapi/strapi
22. https://github.com/withastro/astro

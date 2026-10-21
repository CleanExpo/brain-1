---
title: "SL-08 — Content marketing"
type: service
service: "content-marketing"
captured: "2026-10-22"
tags: [service-library, content-marketing]
---

# SL-08 — Content marketing

Links: [[service-library]] · [[client-journey-map]] · related services [[sl-02-on-page-content-seo]] · [[sl-06-geo-aeo-ai-search]] · [[sl-07-eeat]] · [[sl-09-social-media]] · [[sl-10-video-youtube-seo]] · [[sl-12-email-sms]] · [[sl-14-analytics-attribution]]
Content marketing is the plan-and-produce engine behind everything else: a content strategy per business, topic clusters that map to what buyers actually search and ask, an editorial calendar, one source piece repurposed into many channel cuts, and a refresh cycle that catches pages as they decay. For the group it is how CARSI earns course-intent traffic, how RestoreAssist answers restoration-industry questions before a trial, and how DR, NRPG and CCW stay visible for local service searches. Google allows AI-assisted content but penalises pages made at scale "without adding value", so Synthex's job is first-hand, substantiated, Australian-English content that a human operator would sign. Candidate client metric: CARSI paid enrolments and RestoreAssist trial sign-ups from organic landing pages; phone calls and bookings for the trade businesses.
Prior leads (Tier 3, not proof): [[marketing-brain-system]] (topic-cluster workbook and cannibalisation ledger), [[content-automation-blotato-higgsfield-zubair-2026-07-08b-ingest]] (brand-voice file driving per-platform tailoring), [[nexus-human-voice-2026-05-11]] (group voice spec).

## What good looks like
- Content is written for people first, not for rankings: Google defines people-first content as "created primarily for people, and not to manipulate search engine rankings". Every brief starts from a real buyer question, not a keyword list — https://developers.google.com/search/docs/fundamentals/creating-helpful-content [VERIFIED]
- Demonstrable first-hand experience: Google asks whether content shows "first-hand expertise and a depth of knowledge". For the group this means job photos, course outcomes and operator quotes, not rewritten competitor pages — https://developers.google.com/search/docs/fundamentals/creating-helpful-content [VERIFIED]
- Add value, do not summarise: "mainly summarizing what others have to say without adding much value" is a warning sign. A brief must name the new thing each piece adds (data, case, method, local detail) — https://developers.google.com/search/docs/fundamentals/creating-helpful-content [VERIFIED]
- Scaled content abuse is the hard limit for AI: "Using generative AI tools or other similar tools to generate many pages without adding value for users" is spam. Programmatic or bulk runs need a per-page value test, not a template swap — https://developers.google.com/search/docs/essentials/spam-policies [VERIFIED]
- Synonymising, translating or stitching content does not make it original: the policy names "Stitching or combining content from different web pages without adding value" — https://developers.google.com/search/docs/essentials/spam-policies [VERIFIED]
- Every AI draft is fact-checked by a person before publishing: "It is critical to manually factcheck and review all AI-generated content for accuracy", including titles and metadata — https://developers.google.com/search/docs/fundamentals/using-gen-ai-content [VERIFIED]
- Disclose how content was made where readers would expect it: Google asks whether AI use is "self-evident to visitors through disclosures or in other ways" — https://developers.google.com/search/docs/fundamentals/creating-helpful-content [VERIFIED]
- Refresh, prune or delete decaying content, honestly: Google says "Check in on previously published content and update it as needed, or even delete it if it's not relevant anymore" — https://developers.google.com/search/docs/fundamentals/seo-starter-guide [VERIFIED]
- Never fake freshness: Google lists "changing the date of pages to make them seem fresh when the content has not substantially changed" as a warning sign; visible dates must be labelled "Publish" or "Last updated" and match structured data — https://developers.google.com/search/docs/fundamentals/creating-helpful-content and https://developers.google.com/search/docs/appearance/publication-dates [VERIFIED]
- Topic clusters live in a sensible URL structure: Google says directories that "group similar topics" help it learn how often URLs change, and links "connect your users and search engines to other parts of your site" (cluster hub ↔ spoke internal links) — https://developers.google.com/search/docs/fundamentals/seo-starter-guide [VERIFIED]
- Every claim is substantiated before it ships: the ACCC says claims "must be accurate, truthful and based on reasonable grounds" and businesses should "back up claims with facts and evidence" and "be prepared to prove claims" — https://www.accc.gov.au/business/advertising-and-promotions/false-or-misleading-claims [UNCONFIRMED]
- No guessed facts, vague promises or unsupported predictions: the ACCC says businesses shouldn't "guess the facts" or "make predictions without solid evidence" — https://www.accc.gov.au/business/advertising-and-promotions/false-or-misleading-claims [UNCONFIRMED]
- Branded or native content must still read as advertising where it is advertising: AANA Code clause 2.7 says "Advertising shall be clearly distinguishable as such", and the Code covers native and integrated content — https://aana.com.au/code-of-ethics/ [VERIFIED]
- Australian English uses one Australian dictionary: the Australian Government Style Manual says to "choose one dictionary of Australian English" (Macquarie). Synthex should pin Macquarie spellings in its lint dictionary — https://www.stylemanual.gov.au/grammar-punctuation-and-conventions/spelling [VERIFIED]

## How Synthex produces it
1. **Inputs** from [[cj-04-access-connections]] (Search Console, GA4, CMS) and [[cj-05-analysis-initial-review]] (existing pages, rankings, competitor gaps), plus the business's approved fact sheet and brand-voice file from [[cj-08-creative-direction]].
2. **Strategy and clusters:** `seo-content-gap` and `marketing-seo-researcher` (global skills) build a keyword/question map; clusters become hub + spoke briefs with a cannibalisation check (one intent per URL). `marketing-orchestrator` sequences the work.
3. **Editorial calendar:** `lib/calendar/generateWeeklyCalendar.ts` and `lib/content/calendar-service.ts` place slots; seasonal signals come from `lib/calendar/seasonalSignalsMatcher.ts`.
4. **Drafting:** `senior-copywriter` / `nexus-copywriter` write from the brief; every claim carries a source and evidence tag (`.claude/rules/fabel-evidence-standard.md`).
5. **Voice and slop gates:** `brand-voice-enforce` (mechanical pass/fail against the foundation file), `anti-ai-slop`, `lib/content/banned-phrases.ts`; AU-English lint.
6. **Quality bar:** `seo-content` and `eeat` score people-first value, first-hand evidence and author attribution; `seo-schema` adds Article/author markup.
7. **Repurposing:** `lib/ai/content-repurposer.ts`, `platform-content-adaptor` and `lib/video/blog-companion.ts` turn one source into blog, social, email and video-script cuts ([[sl-09-social-media]], [[sl-10-video-youtube-seo]], [[sl-12-email-sms]]). Visuals only through `generateImage()` (real-images-only).
8. **Claims gate:** `lib/marketing-agency/campaign-authority-manifest.ts` + `publish-gate.ts` require evidence, claims, rights and human approval before anything publishes.
9. **Refresh loop:** monthly Search Console pull flags decaying URLs (clicks/impressions down against the prior period); the agent proposes update, merge (with redirect) or delete.

## Automation and agents
- **Unattended:** cluster research, brief generation, calendar slotting, first drafts, voice/slop/AU-English lint, schema, internal-link suggestions, decay detection, repurposed cuts, scoring.
- **Human required:** approving the strategy and clusters per business; signing off any factual, price, outcome, health/safety or regulatory claim (ACL exposure); publishing in the business's name; anything bylined to a real person (first-hand experience must be real); delete/merge decisions on ranking pages.
- **Cadence:** calendar weekly; refresh scan monthly; full cluster review quarterly or after a Google core update (`google-updates-sentinel`).

## Tools and APIs
- **Google Search Console API (searchanalytics.query)** — clicks, impressions, position by page/query for decay detection; OAuth via the client's connected property; rowLimit "1–25,000", returns "top ones" not all rows; free — https://developers.google.com/webmaster-tools/v1/searchanalytics/query [VERIFIED]
- **Google Analytics 4 Data API** — engagement and conversions per landing page for content ROI; OAuth; free within quotas — https://developers.google.com/analytics/devguides/reporting/data/v1 [UNCONFIRMED]
- **DataForSEO (Labs / SERP)** — keyword volumes, SERP and People Also Ask for cluster maps; already used by Synthex seo-* agents; pay-per-call (price not checked this run) — https://dataforseo.com/apis [UNCONFIRMED]
- **Macquarie Dictionary** — the Australian spelling authority recommended by the Style Manual; subscription — https://www.stylemanual.gov.au/grammar-punctuation-and-conventions/spelling [VERIFIED]

## Open-source candidates
- **vale-cli/vale** — prose linter that enforces a house style guide (AU spellings, banned phrases, claim words) in CI — MIT, 6,272 stars, pushed 16/10/2026 — https://github.com/vale-cli/vale [VERIFIED]
- **languagetool-org/languagetool** — grammar/spelling checker with an en-AU variant — LGPL-2.1, 15,173 stars, pushed 21/10/2026 — https://github.com/languagetool-org/languagetool [VERIFIED]
- **textstat/textstat** — readability scores for a plain-English threshold — MIT, 1,392 stars, pushed 13/10/2026 — https://github.com/textstat/textstat [VERIFIED]
- **adbar/trafilatura** — clean main-text extraction for content inventories, duplicate and decay audits — Apache-2.0, 7,002 stars, pushed 21/10/2026 — https://github.com/adbar/trafilatura [VERIFIED]

## What we have
- Calendar generation cron, content calendar service, marketing-agents scheduler, Hermes discover/draft/digest crons, daily-post and autopilot. Many writing skills (senior-copywriter, anti-ai-slop, content-pipeline). [UNCONFIRMED]

Inventory of Synthex `3f399d12c` and Unite-Group `origin/main` `e4d92d8ff` (22/10/2026, read-only agent). "Wired" means a route or cron imports it, not that it works with live credentials.

## Gap
Lots of generation; missing is a refresh/decay loop and a scaled-content-abuse guard. [INFERENCE] (from What we have and this note's research)

## KPIs and tests
**KPIs**
- Organic landing-page conversions per cluster (CARSI enrolment starts, RestoreAssist trial sign-ups, call/booking events) — GA4, monthly.
- Clicks and impressions per cluster vs prior 28 days — Search Console API, monthly.
- Decay rate: share of URLs with a fall of 30% or more in clicks against the same period last quarter — Search Console, monthly.
- Publish cadence vs calendar (planned slots shipped) — Synthex calendar, weekly.

**Automated QA tests ([[cj-10-quality-assurance]])**
- Value test: brief names at least one first-hand element (photo, data, case, quote) and the draft contains it — pass/fail.
- Similarity test: under 30% n-gram overlap with any other page on the site or top-10 competitor pages (trafilatura text) — catches stitched/scaled content.
- Claims test: every price, outcome, comparison or "best/fastest" claim has a source in the campaign authority manifest — zero unsourced claims.
- AU-English test: Vale/LanguageTool en-AU — zero US spellings; dates DD/MM/YYYY; AUD.
- Voice test: `brand-voice-enforce` pass and `anti-ai-slop` score at threshold.
- Freshness honesty test: if the visible "Last updated" date changes, the body diff exceeds a minimum (for example 15% of words or a new section) and the structured-data date matches.
- Readability: textstat grade at or below the business's set level (for example Year 9 for trade audiences).
- Cannibalisation test: no two published URLs target the same primary query.

## Where it plugs into the journey
- [[cj-05-analysis-initial-review]] inventories existing content, ranking clusters and decaying pages.
- [[cj-06-proposal-scope-agreement]] fixes the cluster list and monthly volume.
- [[cj-08-creative-direction]] locks voice, fact sheet and the first-hand material (photos, cases).
- [[cj-09-production]] drafts, repurposes and schedules.
- [[cj-10-quality-assurance]] runs the value, similarity, claims, AU-English and freshness tests.
- [[cj-11-client-review-revisions]] gets human sign-off on claims and bylines.
- [[cj-12-delivery-publishing]] publishes to the CMS and hands cuts to [[sl-09-social-media]] and [[sl-12-email-sms]].
- [[cj-13-reporting-retention]] reports cluster traffic, conversions and the refresh queue.
- [[cj-x4-privacy-consent-cost]] caps paid research calls and model spend per business.

## Compliance and risks
- **Google spam policies:** scaled content abuse and site reputation abuse; mass AI pages without per-page value are the main risk to the group's domains — https://developers.google.com/search/docs/essentials/spam-policies
- **Australian Consumer Law:** misleading claims, including by silence or fine print; penalties apply whether or not the business meant to mislead ("It makes no difference whether a business intends to mislead or not") — https://www.accc.gov.au/business/advertising-and-promotions/false-or-misleading-claims
- **Testimonials and reviews** in content must be genuine — https://www.accc.gov.au/business/advertising-and-promotions/social-media-promotions (see [[sl-15-reputation-reviews]]).
- **AANA Code 2.7:** advertorials and native content must be distinguishable as advertising — https://aana.com.au/code-of-ethics/
- **Real-images-only:** every visual through `lib/services/ai/image-generation.ts`; no stock or invented imagery; if no owned references exist, the visual is BLOCKED.
- **Licence traps:** LanguageTool is LGPL (fine as a service, take care if bundled); competitor text used for gap analysis must not be republished.

## Sources
1. https://developers.google.com/search/docs/fundamentals/creating-helpful-content
2. https://developers.google.com/search/docs/essentials/spam-policies
3. https://developers.google.com/search/docs/fundamentals/using-gen-ai-content
4. https://developers.google.com/search/docs/appearance/publication-dates
5. https://developers.google.com/search/docs/fundamentals/seo-starter-guide
6. https://www.accc.gov.au/business/advertising-and-promotions/false-or-misleading-claims
7. https://www.accc.gov.au/business/advertising-and-promotions/social-media-promotions
8. https://aana.com.au/code-of-ethics/
9. https://www.stylemanual.gov.au/grammar-punctuation-and-conventions/spelling
10. https://developers.google.com/webmaster-tools/v1/searchanalytics/query
11. https://developers.google.com/analytics/devguides/reporting/data/v1
12. https://dataforseo.com/apis
13. https://github.com/vale-cli/vale
14. https://github.com/languagetool-org/languagetool
15. https://github.com/textstat/textstat
16. https://github.com/adbar/trafilatura

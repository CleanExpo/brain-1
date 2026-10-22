---
title: "CJ-05 dossier — Analysis and initial review"
type: dossier
stage: "05"
owner_system: "Synthex"
captured: "2026-10-22"
tags: [client-journey, dossier]
---

# CJ-05 dossier — Analysis and initial review

Links: framework [[cj-05-analysis-initial-review]] · hub [[client-journey-map]] · gaps [[cj-gap-register]]

The framework note says what the initial review is and which tools could run each check. This dossier adds what an engineer and a tester need: testable requirements (R-05-xx), acceptance tests (AT-05-xx), the report layout and a scoring model in which "not measured" can never score as zero or as a pass, the data contract mapped onto SFC v1 names (`cc_tasks`, `fulfilment.context`, `allowedActions` `scan_public_site` and `draft_review`, `costBound`), dated vendor quotas and prices, and the source files inside the reference repos that do each job. It also lists what Synthex already has at `3f399d12c` (22/10/2026), so the build joins existing code rather than writing it again. Already in Synthex (file and exported function confirmed by grep this run): `lib/seo/pagespeed-service.ts` `runPageSpeedAnalysis` (reads field data from the PSI `loadingExperience` block, which Google says it will drop from PSI, and returns null scores when unavailable); `lib/seo/technical-seo-service.ts` `validateRobotsTxt`, `checkMobileParity`, `getCwvHistory`; `lib/seo/schema-markup-service.ts` `extractSchemaFromUrl`, `validateSchema`; `lib/geo/geo-analyzer.ts` `analyzeGEO`; `lib/seo/geo-readiness-service.ts` `analyzeReadiness`; `lib/eeat/eeat-scorer.ts` `scoreEEAT`; `lib/google/business-profile.ts` `getInsights`, `getReviews`, `getCategories`; `lib/geo-citation/query-generator.ts` `generateQueries` and `run-weekly-monitor.ts` `runWeeklyGeoCitationMonitor`, whose `ai-overview-adapter.ts` `isAiOverviewProviderConfigured()` returns `false` (no provider wired); `lib/brand-dna/extractor.ts` `extractAndPersistBrandDNA`; and `lib/ai/onboarding-pipeline.ts` `runOnboardingPipeline`. Prior vault research reused: [[sfc-v1-pagespeed-insights-quota-2026-10-22]], [[sfc-v1-brand-scan-tools-trial-2026-10-22]], [[ree-measurement-and-unit-economics-2026-10]], [[ree-market-and-competitors-2026-10]], [[wave1-L2-local-eeat]], [[seo-jesus-doctrine]]. Consent and cost rules sit in [[cj-x4-privacy-consent-cost]]; owner-data grants (Search Console, GA4, GBP) come from [[cj-04-access-connections]].

**Conflict to settle (flagged, not resolved here).** The framework note starts the scan the moment the client types a URL. SFC v1 §9.2 Stage C says Layer 1 runs only after email verification and ABN validation, so anonymous visitors cannot run up costs. This dossier follows the spec. A free, public-data "speed and title check" before verification would need the founder's decision. [INFERENCE] (from the two documents)

**Report layout (what the client sees, top to bottom).**
1. Header: business name, URL, scan date (DD/MM/YYYY), scan ID, coverage line ("7 of 8 areas checked").
2. Overall grade (A–E) with coverage %, or "Grade withheld: not enough was measured" when coverage is under 60%.
3. Top 3–5 issues in plain AU English, each with source, date and the label "measured" or "suggested".
4. Brand card: logo, colour swatches, fonts and voice sample, each with "right / wrong, fix it".
5. Pillar cards in fixed order: Technical SEO · Speed and Core Web Vitals · On-page SEO · Structured data (schema) · Local and Google Business Profile · AI answers (GEO/AEO) · Trust and expertise signals (E-E-A-T proxies). Each card shows score or "Not measured: reason", the instrument, and lab and field data apart.
6. Competitors: 3–5 named businesses with side-by-side public measures only (no negative claims).
7. Broken-details checklist: every finding with severity, page, evidence and one-line fix.
8. "Not checked" list: each skipped check with its reason (blocked, no data, over budget, not connected).
9. Method and sources: instrument versions, prompt set, engines and dates.
10. Next step button into [[cj-06-proposal-scope-agreement]] or [[cj-08-creative-direction]].

**Scoring model (rubric version `cj05-score-v1`, PRESCRIBED default the founder may change).**

| Pillar | Weight | What scores it | Evidence classes that may score |
|---|---|---|---|
| Technical SEO | 15 | crawl status codes, robots, sitemap, canonicals, redirects, HTTPS, mobile parity | O |
| Speed and Core Web Vitals | 15 | CrUX p75 LCP ≤ 2.5 s, INP ≤ 200 ms, CLS ≤ 0.1 (origin, then URL); else Lighthouse median of 3 marked `basis: lab` | A (CrUX), O (lab) |
| On-page SEO | 15 | titles, meta descriptions, H1, duplicates, alt text, internal links, thin pages | O |
| Structured data | 10 | JSON-LD parses; valid schema.org types; required properties for the Google feature it targets; markup matches visible content | O |
| Local and GBP | 15 | GBP found, category, hours, NAP match with site, reviews count and recency (public data; owner insights only with a grant) | O, A |
| AI answers (GEO/AEO) | 15 | mention rate and citation share across the fixed prompt set; readiness checklist (llms.txt, FAQ blocks, visible update dates) | O |
| Trust and expertise signals | 15 | named author/business, contact, ABN shown, reviews, credentials, policies, About page; our checklist, not a Google score | O, I (shown, weight 0) |

Rules: each finding carries one evidence class: O (our instrument observed it this run), A (an authoritative API returned it, e.g. CrUX), I (a rubric inference from named O/A findings), L (lead only). Only O and A move a score; I findings show as "suggested"; L never shows to the client. A pillar with no O/A result is `not_measured`, is left out of the total, and the remaining weights are re-normalised; coverage % = sum of measured weights. A failed instrument is `unavailable`, never 0 and never 100. Brand and competitors are not scored. Pillar score = 100 − Σ(severity points of failed checks)/Σ(severity points of checks run) × 100, with severities critical 10, high 5, medium 2, low 1.

## Requirements

1. **R-05-01** The scan MUST start only from a `scan_public_site` action on an admitted request whose email is verified and ABN validated (SFC §9.2 Stage C); otherwise the API returns 409 `NOT_ELIGIBLE` and writes no `analysis_runs` row.
2. **R-05-02** Each scan MUST be idempotent on `costBound.dedupKey` (normalised URL + ABN, 30-day window); a repeat returns the existing `analysis_run_id` with `reused: true`.
3. **R-05-03** The crawler MUST fetch robots.txt first and obey it for its own user agent (Crawlee `respectRobotsTxtFile: true`, Crawl4AI `check_robots_txt=True`; both default to off); disallowed paths become findings of type `not_checked:robots`.
4. **R-05-04** The instant crawl MUST stop at `costBound.maxPagesPerScan` (default 50) and record `pages_found` and `pages_crawled` separately.
5. **R-05-05** Speed MUST call the CrUX API for origin and URL, `formFactor=PHONE`, and record p75 for LCP, INP and CLS with the `collectionPeriod`; no record MUST produce `field: not_available` (small-site data gap), never a pass.
6. **R-05-06** The CrUX History API (`records:queryHistoryRecord`) SHOULD be called for the origin and store up to 40 weekly points as a baseline trend for CJ-13 reporting.
7. **R-05-07** Lab data MUST come from Lighthouse (self-run or PSI v5) on the homepage and up to 4 templates, mobile, run 3 times, storing the median run and the spread; lab and field MUST be stored and shown apart.
8. **R-05-08** CWV pass/fail MUST use Google's thresholds at p75: LCP ≤ 2.5 s, INP ≤ 200 ms, CLS ≤ 0.1; values between good and poor are "needs improvement", not fail.
9. **R-05-09** On-page rules MUST run over the crawl output (title missing/duplicate/length, meta description, H1, canonical, alt text, broken internal links, redirect chains) and each finding MUST name page URL and rule ID.
10. **R-05-10** Schema MUST be parsed from JSON-LD, Microdata and RDFa, checked against schema.org types, and checked separately for Google rich-result eligibility; the report MUST NOT say a result "will appear", because Google does not guarantee it.
11. **R-05-11** Local MUST find the business's public Google Business Profile and compare name, address, phone and website with the site; owner-only insights (`fetchMultiDailyMetricsTimeSeries`) MUST be read only through a client OAuth grant from CJ-04, else `not_connected`.
12. **R-05-12** GEO/AEO MUST run a fixed, versioned prompt set (5–10 buyer questions from `generateQueries` plus service area) across each configured engine, 3 repetitions each, storing prompt, engine, model, interface, location, date, full answer, mentioned (bool) and cited URLs.
13. **R-05-13** GEO metrics MUST be mention rate (answers naming the brand / answers) and citation share (cited URLs on client domain / all cited URLs), per engine, never blended into one "AI rank"; an unconfigured engine MUST show `not_configured`.
14. **R-05-14** The report MUST print the GEO caveat: API answers are not the same as what a person sees in the consumer app, answers vary run to run, and Search Console does not split AI Overview traffic from web search.
15. **R-05-15** E-E-A-T MUST be scored only as a checklist of observable trust and expertise signals, labelled "our checklist, not a Google score"; no "E-E-A-T score from Google" wording anywhere.
16. **R-05-16** Brand extraction MUST produce colours, fonts, logo URL and a voice sample from the client's own site, saved as DTCG tokens and a draft `DESIGN.md`, status `draft` until the client confirms each item (human checkpoint: client).
17. **R-05-17** Competitors MUST be 3–5 businesses from client input or ranking data, compared only on public, measured facts; no adjective about a competitor's quality.
18. **R-05-18** Every finding MUST carry `evidence_class`, `source`, `instrument_version` and `measured_at`; scoring MUST follow `cj05-score-v1` with `not_measured` and `unavailable` excluded from totals.
19. **R-05-19** The overall grade MUST be withheld when coverage is below 60% and the screen MUST say why.
20. **R-05-20** The plain-English summary MUST be written only from the findings table; a post-check MUST reject any number not present in findings (`summary_rejected: number_mismatch`).
21. **R-05-21** Paid calls (keyword data, SERP/AI Overview provider, Brandfetch) MUST check `costBound.maxPerJob` and `globalDailyMax` before calling; over budget gives `skipped:budget`, no call made.
22. **R-05-22** Latency (non-functional): for a site of 50 pages or fewer, the review SHOULD reach `analysis.review_ready` or `analysis.partial` within 5 minutes p95; each check has its own timeout, and late checks update the review with `analysis.review_updated`.
23. **R-05-23** Availability (non-functional): a single failed provider MUST NOT fail the run; the run ends `partial` with the failed check `unavailable`.
24. **R-05-24** Privacy (non-functional): the scan MUST read only public pages with no logins, MUST NOT store visitors' personal information found on pages, and prospect runs that never commit MUST be purged after the retention period set in W2.
25. **R-05-25** Release to client (human checkpoint: operator) MUST require an operator approval for the first 20 reviews per service type, and for any review naming a competitor or making an AI-answer comparison; approval is a `cc_task_events` row with actor and time.
26. **R-05-26** Images MUST be screenshots of the client's own pages or the client's own logo only; no generated imagery at this stage.

## Acceptance tests

1. **AT-05-01** (R-05-01) Given a request with email unverified, When `scan_public_site` is called, Then HTTP 409 `{code:"NOT_ELIGIBLE"}` and `SELECT count(*) FROM analysis_runs WHERE request_id=…` is 0.
2. **AT-05-02** (R-05-02) Given a completed run for `https://fixture.test/` + ABN X on 01/10/2026, When the same URL with a trailing slash variant is scanned on 15/10/2026, Then the response has the same `analysis_run_id` and `reused: true`, and no new provider calls are logged.
3. **AT-05-03** (R-05-03) Given the fixture's robots.txt disallows `/private/`, When crawled, Then no request to `/private/*` appears in the crawler log and a finding `not_checked:robots` lists the path.
4. **AT-05-04** (R-05-04) Given a fixture with 120 pages, When the instant scan runs, Then `pages_crawled` = 50 and `pages_found` ≥ 120.
5. **AT-05-05** (R-05-05, R-05-19) Given a low-traffic fixture origin with no CrUX record, When speed runs, Then `field_status = "not_available"`, the speed card says "Real-visitor data: not available for this site (not enough Chrome users)", and the pillar shows `basis: lab`; it never shows "Passed".
6. **AT-05-06** (R-05-05, R-05-08) Given a recorded CrUX response with p75 LCP 2,600 ms, INP 180 ms, CLS 0.05, When scored, Then LCP = "needs improvement", INP = "good", CLS = "good", and the CWV assessment = not passed.
7. **AT-05-07** (R-05-06) Given a public high-traffic origin, When history runs, Then 1–40 weekly points are stored with dates, and a 404 from the history endpoint stores `history_status = "not_available"`.
8. **AT-05-08** (R-05-07) Given 3 Lighthouse runs scoring 71, 78, 74, When stored, Then `lab_score_median = 74`, `lab_spread = 7`, and the screen labels it "Lab test (simulated phone)".
9. **AT-05-09** (R-05-09) Given the fixture's `/no-title` page, When on-page rules run, Then a finding `rule_id = "title.missing"`, `page = "/no-title"`, `severity = "high"` exists.
10. **AT-05-10** (R-05-10) Given a page with LocalBusiness JSON-LD missing `address`, When schema runs, Then the finding states "schema.org valid: yes; Google LocalBusiness requirements: missing address", and no text contains "will appear in Google".
11. **AT-05-11** (R-05-11) Given no GBP grant, When local runs, Then public profile checks complete and owner insights show "Not connected: connect your Business Profile to see calls and clicks"; no call to `fetchMultiDailyMetricsTimeSeries` is logged.
12. **AT-05-12** (R-05-12, R-05-13) Given a stubbed engine returning 3 answers with 1 mention and 4 citations of which 1 is the client domain, When GEO scores, Then mention rate = 33% and citation share = 25% for that engine, with prompt text, model and date stored per sample.
13. **AT-05-13** (R-05-13) Given no AI Overview provider configured (`isAiOverviewProviderConfigured() === false`), When GEO runs, Then the Google AI Overviews row reads "Not configured" and contributes nothing to the pillar; it is not 0%.
14. **AT-05-14** (R-05-14, R-05-15) Given any completed report, When rendered, Then the GEO caveat text and "our checklist, not a Google score" are both present, and the string "Google E-E-A-T score" is absent.
15. **AT-05-15** (R-05-16) Given the CARSI site, When brand runs, Then tokens include colours and fonts with `status = "draft"`, and after the client taps "wrong" on a colour and enters `#123456`, a `brand_correction` row with `confirmed_by = client` exists and the token updates.
16. **AT-05-16** (R-05-17, R-05-25) Given a summary draft containing "Competitor X is unreliable", When the guard runs, Then the summary is rejected (`competitor_claim`) and the review stays `awaiting_operator`.
17. **AT-05-17** (R-05-18, R-05-19) Given 4 of 7 pillars `unavailable` (coverage 45%), When graded, Then the grade reads "Grade withheld: not enough was measured (45%)", and no pillar shows 0.
18. **AT-05-18** (R-05-20) Given a summary saying "6.1 s" while the findings table holds 5.8 s, When the number check runs, Then `summary_rejected: number_mismatch` is stored and the client sees no summary until a valid one passes.
19. **AT-05-19** (R-05-21) Given `maxPerJob` AUD reached, When the keyword check is due, Then the provider is not called (zero outbound requests in the log) and the card reads "Skipped: over this scan's budget".
20. **AT-05-20** (R-05-22, R-05-23) Given the CrUX endpoint returns 503, When the run reaches its 4-minute deadline, Then `analysis.partial` is emitted with `speed.field = unavailable`, other pillars are scored, and the run state is `partial`, not `complete`.
21. **AT-05-21** (R-05-24) Given a fixture page containing a fake email and phone in its footer, When stored, Then `analysis_findings.evidence` holds a redacted excerpt and no raw contact string.
22. **AT-05-22** (R-05-25) Given review number 3 for service `website-redesign`, When ready, Then state = `awaiting_operator` and no client notification event is sent until an operator approval row exists.
23. **AT-05-23** (R-05-26) Given a completed review, When its assets are listed, Then every image URL is a screenshot of the client domain or the client's logo URL, and none comes from an image-generation call.

## Data contract

**Fields (new tables are PROPOSED; organisation-scoped; SFC v1 keys reused).**

| Name | Type | Required | Source | PII |
|---|---|---|---|---|
| `analysis_run_id` | uuid | yes | Synthex | no |
| `task_id` | `cc_tasks.id` | yes | SFC job (`external_ref = sfc:<service>:<submission_id>`) | no |
| `context_revision`, `context_hash` | int, sha256 | yes | `cc_tasks.metadata.fulfilment.context` | no |
| `website_url` | text (normalised) | yes | fact `website_url` (class S) | no |
| `dedup_key` | text | yes | `costBound.dedupKey` = normalised URL + ABN | no (ABN of a sole trader is N-class: hash it) |
| `service_area`, `industry`, `trading_name` | text | no | facts (class S) | no |
| `status` | enum queued, running, partial, complete, failed | yes | orchestrator | no |
| `rubric_version` | text (`cj05-score-v1`) | yes | config | no |
| `pillar_scores` | jsonb {pillar: {score, status ∈ measured, not_measured, unavailable, skipped, not_configured, not_connected, basis}} | yes | scorer | no |
| `coverage_pct` | int | yes | scorer | no |
| `analysis_findings.*` | check, page, rule_id, severity, evidence (redacted), evidence_class ∈ O, A, I, L, source, instrument_version, measured_at | yes | each check | evidence may contain PII: redact |
| `cwv_field` | jsonb {scope origin or url, form_factor, lcp_p75, inp_p75, cls_p75, collection_period} | no | CrUX API | no |
| `cwv_history` | jsonb [{period_end, lcp_p75, inp_p75, cls_p75}] | no | CrUX History API | no |
| `cwv_lab` | jsonb {runs[], median, spread, lighthouse_version} | no | Lighthouse | no |
| `ai_visibility_samples` | prompt, prompt_set_version, engine, model, interface (api), location, rep, answer_text, mentioned, cited_urls[], sampled_at | no | engines | no (answers may name people: do not show) |
| `brand_extraction` | tokens (DTCG json), design_md_draft, voice_sample, status ∈ draft, confirmed, corrections[] | no | dembrandt-style extractor | no |
| `competitors` | [{name, url, source ∈ client, ranking}] | no | fact `competitors` (S, optional) | no |
| `cost_aud` | numeric per check | yes | cost meter | no |

**Events in:** `client.url_submitted` {org_id, task_id, website_url, handles[], consent_flag} — producer Nexus, consumer Synthex orchestrator (accepted only after `checkFulfilment(taskId, 'handoff')` returns ok; the `sfc.handoff.v1` envelope carries `externalRef#scopeRevision` as idempotency key). `brand.correction_submitted` {analysis_run_id, token_path, value, actor} — Nexus portal → Synthex.

**Events out:** `analysis.check_completed` {analysis_run_id, check, status, summary_line} (Synthex → Nexus portal, streamed); `analysis.review_ready` / `analysis.partial` {analysis_run_id, coverage_pct, grade or null, review_url} (Synthex → Nexus); `analysis.review_updated` (late checks); `sfc.return.v1` with `outcome = draft_ready` and artifact refs {ref, sha256} for the review and `DESIGN.md` draft. Every event is also a `cc_task_events` row.

**State this stage owns:** `analysis_runs.status` queued → running → (complete | partial | failed); `review.status` drafted → awaiting_operator → released (or rejected → drafted). It does not move `fulfilment.state`; the founder-side route does, after the return envelope. `brand_extraction.status` draft → confirmed per token (client only).

**Idempotency key:** `dedup_key` for the run; `<analysis_run_id>#<check>#<attempt>` for each check (attempts bounded at 3, as SFC `attempt.started/ended`).

## Vendor and API specifics

- **PageSpeed Insights API v5** — works with or without an API key, key recommended for automated use; the get-started page states no quota; Google plans to drop CrUX field data from PSI, which matters because Synthex's `runPageSpeedAnalysis` reads field data from PSI today (page last updated 28/08/2025; fetched 22/10/2026) — https://developers.google.com/speed/docs/insights/v5/get-started [VERIFIED]
- **Chrome UX Report (CrUX) API** — Google Cloud API key provisioned for the CrUX API; 150 queries per minute per Cloud project, free, and the quota cannot be bought up; origin queries aggregate all pages, URL queries return one page; 28-day rolling data; `formFactor` PHONE, TABLET or DESKTOP; p75 means 75% of loads were at or under the value (fetched 22/10/2026) — https://developer.chrome.com/docs/crux/api [VERIFIED]
- **CrUX History API** — `records:queryHistoryRecord`, previous 40 weeks, one point per week, 25 by default (`collectionPeriodCount` 1–40), updated Mondays; same key and same 150/min quota as the daily API (fetched 22/10/2026) — https://developer.chrome.com/docs/crux/history-api [VERIFIED]
- **CrUX eligibility (low-traffic gap)** — a page or origin must be publicly discoverable and reach a minimum number of visitors; Google does not disclose the number, and pages below it are not in the dataset. So "no field data" is normal for small AU trade sites and must show as not available (fetched 22/10/2026) — https://developer.chrome.com/docs/crux/methodology [UNCONFIRMED]
- **Core Web Vitals thresholds** — LCP within 2.5 s, INP 200 ms or less, CLS 0.1 or less, measured at the 75th percentile split by mobile and desktop (fetched 22/10/2026) — https://web.dev/articles/vitals [VERIFIED]
- **Google structured data policies** — JSON-LD recommended; do not mark up content readers cannot see; Google does not guarantee rich results even for correct markup; use the Rich Results Test for technical checks (fetched 22/10/2026) — https://developers.google.com/search/docs/appearance/structured-data/sd-policies [VERIFIED]
- **Google structured data intro** — Google Search does not need every schema.org attribute; Google's feature gallery is the authority for rich results; Rich Results Test recommended for validation. So validate twice: schema.org validity, then Google eligibility (fetched 22/10/2026) — https://developers.google.com/search/docs/appearance/structured-data/intro-structured-data [VERIFIED]
- **Schema Markup Validator (schema.org)** — the generic schema.org validator; its page held only a title and a Validate button when fetched, so its scope is not confirmed from the page — https://validator.schema.org/ [UNCONFIRMED]
- **Google helpful content and E-E-A-T** — Google names experience, expertise, authoritativeness and trustworthiness, says trust is most important, points to the Search Quality Rater Guidelines, and says rater data is not used directly in ranking; basis for our "checklist, not a Google score" rule (fetched 22/10/2026) — https://developers.google.com/search/docs/fundamentals/creating-helpful-content [VERIFIED]
- **Google AI features (AI Overviews, AI Mode)** — no extra requirements or special optimisation; a page must be indexed and snippet-eligible to be a supporting link; AI feature traffic sits inside Search Console's Performance report "Web" type, so it cannot be split out; answers use query fan-out (fetched 22/10/2026) — https://developers.google.com/search/docs/appearance/ai-features [VERIFIED]
- **Google Business Profile Performance API** — lets merchants fetch performance reports for their profile; methods `fetchMultiDailyMetricsTimeSeries`, `getDailyMetricsTimeSeries`, search keywords `list`; OAuth with the business.manage scope and GBP API access approval (quota 0 until approved, per search summary) (fetched 22/10/2026) — https://developers.google.com/my-business/reference/performance/rest [VERIFIED]
- **OpenAI Responses API web search tool** — returns `url_citation` annotations (URL, title, location); inline citations must be shown clearly and be clickable; `user_location` accepts country, city, region, timezone, so samples can be set to AU and the service city. Per-call price not fetched this run (fetched 22/10/2026) — https://developers.openai.com/api/docs/guides/tools-web-search [VERIFIED]
- **Perplexity Sonar API** — base `https://api.perplexity.ai/v1/sonar`; responses carry `citations` and a `search_results` item for sources, which gives cited URLs for citation share. Price per request not on the page fetched (fetched 22/10/2026) — https://docs.perplexity.ai/docs/sonar/openai-compatibility [VERIFIED]
- **Gemini API grounding with Google Search and Google AI Overviews by SERP API** — Gemini grounding metadata and a SERP provider (DataForSEO, per the framework note) are the routes for Gemini and AI Overview samples; neither page was fetched this run and Synthex has no provider wired — https://ai.google.dev/gemini-api/docs/google-search [UNCONFIRMED]
- **Bing Webmaster Tools AI Performance** — first-party citation counts for Copilot/Bing AI answers, export weekly; carried from [[ree-measurement-and-unit-economics-2026-10]], not re-fetched — https://blogs.bing.com/webmaster/2026/2/Introducing-AI-Performance-in-Bing-Webmaster-Tools-Public-Preview/ [UNCONFIRMED]

## Competitor teardowns

- **Semrush Site Audit (plus AI visibility in the same plans)** — the user adds a project, sets a crawl scope, and gets a Site Health score with issues grouped by area, with an "AI Search" category for GEO alongside 140+ technical and on-page checks. Pages crawled per month: 100 without a toolkit, 100,000 Pro, 300,000 Guru, 1,000,000 Business; per audit up to 20,000 (Pro/Guru) or 100,000 (Business). The pricing page fetched the same day lists different plan names: SEO US$139/month (US$117.33 annual), Starter US$199, Pro+ US$299, Advanced custom, with 50 to 100 AI prompts tracked daily. The knowledge base and pricing page disagree on plan names, so record both and re-check before quoting (fetched 22/10/2026). Copy: AI-search checks inside the same audit, not a separate tool. Avoid: a single Site Health number with the method behind a link; ours shows coverage and "not measured" — https://www.semrush.com/kb/31-site-audit and https://www.semrush.com/prices/ [VERIFIED]
- **Ahrefs Site Audit (and free Webmaster Tools)** — crawls for 170+ technical and on-page issues, gives one overall health score, offers JavaScript rendering, connects to the PageSpeed Insights API and shows CrUX and Lighthouse metrics, with "always-on" crawling. Plans: Lite US$129/month, Standard US$249, Advanced US$449, Enterprise US$1,499 (annual commitment); crawl credits 100,000 / 500,000 / 1,500,000; Brand Radar AI from US$199/month (fetched 22/10/2026). Copy: field and lab performance pulled into the same audit. Avoid: AI visibility as a separate paid add-on; ours keeps GEO as a pillar in the same report — https://ahrefs.com/site-audit and https://ahrefs.com/pricing [VERIFIED]
- **Screaming Frog SEO Spider** — desktop crawler; free version crawls 500 URLs; licence £199 per licence per year (1–4 licences); includes PageSpeed Insights integration, structured data validation and JavaScript rendering. The user runs the crawl locally and exports reports; nothing is client-facing (fetched 22/10/2026). Copy: structured data validation inside the crawl, per URL. Avoid: an expert-only output; our client sees five plain issues, not 40 tabs — https://www.screamingfrog.co.uk/seo-spider/pricing/ [VERIFIED]
- **BrightLocal (with Local Falcon as the geo-grid comparison)** — BrightLocal plans, per location: Track US$41/month monthly (US$31 annual), Manage US$54 (US$40), Grow US$65 (US$49); each includes a Local Search Grid (geo-grid rankings for up to five keywords on Track), Citation Tracker and GBP Audit benchmarked against top competitors. Local Falcon sells credits where one credit is one map pin (a 5x5 grid uses 25): Starter US$24.99/month for 7,500 credits up to Premium US$199.99 for 63,150; lists AI visibility tracking with no credit price shown (fetched 22/10/2026). Copy: the GBP audit benchmarked against the top local competitors. Avoid: large paid grids for an instant review; one small grid after commit is enough — https://www.brightlocal.com/pricing/ and https://www.localfalcon.com/pricing [VERIFIED]
- **Otterly.AI (with Profound and Peec AI as comparisons)** — the user enters prompts; Otterly tracks ChatGPT, Google AI Overviews, Perplexity and MS Copilot on every plan, with AI Mode, Gemini and Claude as add-ons. Lite US$29/month (15 prompts), Standard US$189 (100), Premium US$489 (400), Enterprise custom; AI Mode/Gemini add-on US$9–149, Claude US$29–439. Profound: free 7-day trial with 50 prompts across ChatGPT, Gemini and Google AI Overviews, Enterprise custom with up to 9 engines. Peec AI: plan names only, no public prices on the page; tracking volume is prompts × models × frequency (all fetched 22/10/2026). Copy: a fixed prompt set re-run per engine with the engine named on each result. Avoid: pricing that rises per engine add-on, which pushes clients to measure only the cheap engines; ours names unmeasured engines as "Not configured" — https://otterly.ai/pricing, https://www.tryprofound.com/pricing and https://peec.ai/pricing [VERIFIED]

## Reference implementation

- **harlan-zw/unlighthouse** — MIT, 4,902 stars, last push 21/10/2026. `packages/core/src/discovery/robotsTxt.ts` (`fetchRobotsTxt`, `matchPathToRule`) and `discovery/sitemap.ts` (`extractSitemapRoutes`) find pages; `puppeteer/tasks/html.ts` (`processHtml`) pulls SEO fields and internal links; `puppeteer/tasks/lighthouse.ts` `runLighthouseTask` loops `scanner.samples` runs and calls Lighthouse's own `computeMedianRun`, which is exactly our median-of-3 rule (R-05-07). Verdict: adopt as the full-site lab scanner after commit; study `normaliseLighthouseResult` for our findings mapping (source read via `gh api` at packages/core/src/puppeteer/tasks/lighthouse.ts) — https://github.com/harlan-zw/unlighthouse [VERIFIED]
- **apify/crawlee** — Apache-2.0, 26,214 stars, last push 21/10/2026. `packages/basic-crawler/src/internals/basic-crawler.ts` option `respectRobotsTxtFile` (defaults to `false`, so we must set it); `packages/utils/src/internals/robots.ts` class `RobotsTxtFile` (`isAllowed`, `getCrawlDelay`, `parseUrlsFromSitemaps`); `utils/src/internals/sitemap.ts` class `Sitemap.load`; `playwright-crawler/src/internals/playwright-crawler.ts` `PlaywrightCrawler` gives a real browser for axe-core and screenshots. Verdict: adopt for the crawl (Node, matches the Synthex stack) — https://github.com/apify/crawlee [VERIFIED]
- **unclecode/crawl4ai** — Apache-2.0, 85,990 stars, last push 21/10/2026. `crawl4ai/async_webcrawler.py` `AsyncWebCrawler.arun` / `arun_many`; `markdown_generation_strategy.py` `DefaultMarkdownGenerator` (with `convert_links_to_citations`); `content_filter_strategy.py` `PruningContentFilter`, `BM25ContentFilter`; `async_configs.py` `check_robots_txt` defaults to `False`. Verdict: study only, or use as a Python sidecar for clean page Markdown for GEO readiness and E-E-A-T text checks; its README links Discord and a paid cloud, neither used — https://github.com/unclecode/crawl4ai [VERIFIED]
- **dembrandt/dembrandt** — MIT, 3,772 stars, last push 11/10/2026 (owner/repo confirmed with `gh api`). `lib/extractors/colors.ts` `extractColors`, `extractWcagPairs`; `lib/extractors/typography.ts` `extractTypography`; `lib/extractors/logo.ts` `extractLogo`, `extractSiteName`; `lib/extractors/voice.ts` `extractVoice` (voice sample); `lib/robots.ts` `checkAgainstRules`; `lib/formatters/dtcg.ts` `toDtcgTokens`; markdown and DESIGN.md formatters under `lib/formatters/`. Our earlier trial found its auto DESIGN.md needs curation ([[sfc-v1-brand-scan-tools-trial-2026-10-22]]). Verdict: adopt, pinned, browser pre-installed, output always `draft` until the client confirms — https://github.com/dembrandt/dembrandt [VERIFIED]
- **GoogleChrome/lighthouse** — Apache-2.0, 30,923 stars, last push 21/10/2026. The audit engine behind PSI and Unlighthouse; `core/lib/median-run.js` `computeMedianRun` is the function Unlighthouse imports. Verdict: adopt self-hosted for lab runs so the scan does not depend on PSI quotas — https://github.com/GoogleChrome/lighthouse [VERIFIED]

## Failure modes

| Failure | Detection | What the client sees | Recovery | Owner |
|---|---|---|---|---|
| Site blocks crawler (403, WAF, robots disallow all) | HTTP status, robots verdict | "Not checked: your site blocked automated access" plus how to allow it | one-tap allow instruction; Brandfetch fallback only within budget | Synthex orchestrator |
| No CrUX record (low traffic) | CrUX returns no record | "Real-visitor speed: not available for this site"; lab shown as lab | none needed; CJ-13 re-checks monthly | Synthex |
| CrUX/PSI quota or 5xx | 429/5xx | "Speed: unavailable right now, we will update this" | retry with backoff, max 3; `analysis.review_updated` | Synthex |
| Lighthouse variance | spread > 10 points across 3 runs | median shown with "results varied" note | re-run off-peak | Synthex |
| JS-heavy or canvas site breaks brand extraction | low confidence, few colours found | swatches marked "please check" | client corrects; corrections stored | Client + Synthex |
| AI engine not configured or rate-limited | adapter `configured: false`, 429 | "Not configured" or "Unavailable" per engine | wire provider (founder spend decision) | Founder (spend), Synthex |
| AI answer non-determinism mistaken for change | rep-to-rep disagreement | mention rate with range across 3 reps | keep reps; compare same prompt set version | Synthex |
| Summary invents a number | number-match post-check | no summary until valid one passes | regenerate from findings | Synthex |
| Summary disparages a competitor | competitor-claim guard | review held | operator edits or approves | Operator |
| Spend cap reached | `costBound` check | "Skipped: over this scan's budget" | founder raises cap or waits | Founder |
| Abuse: many scans from free emails | `globalDailyMax`, per-ABN rate | "We are busy, your review will follow" | queue; block abusive ABN | Nexus |
| PII scraped from pages | redaction test on evidence | nothing shown | purge evidence row | Synthex |

## KPIs

| Metric | Definition | Target | Where measured |
|---|---|---|---|
| Time to first review | `analysis.review_ready` or `partial` minus scan start, p95, sites ≤ 50 pages | ≤ 5 min (assumed) | `cc_task_events` |
| Coverage | mean `coverage_pct` across released reviews | ≥ 80% (assumed) | `analysis_runs` |
| Honest-gap rate | share of unavailable checks shown as unavailable (not 0 or pass) | 100% (required) | AT-05-05, AT-05-13, AT-05-17 in CI |
| Operator correction rate | released reviews needing an operator edit | ≤ 1 in 20 before auto-release | `cc_task_events` approvals |
| Brand confirmation rate | brand tokens confirmed by client within 7 days | ≥ 60% (assumed) | `brand_extraction` |
| Review → proposal | reviews that lead to a CJ-06 proposal view within 7 days | baseline first 30 reviews | Nexus events |
| Cost per scan | `cost_aud` sum per run | ≤ AUD cap set by founder (no figure yet) | cost meter |
| Client metric link | for CARSI or RestoreAssist own-site scans: count of review findings fixed that sit on enrolment or trial sign-up pages, then paid enrolments / trial sign-ups in the 30 days after the fix | candidate; not decided | CARSI enrolment records / RestoreAssist sign-ups |

## Australian legal specifics

- **Privacy Act 1988 and the APPs** apply to organisations the Act covers; the scan collects business information from public pages, but pages can contain personal information (staff names, reviewer names), so collect only what the review needs (APP 3), tell the client what is collected (APP 5 notice at sign-up), and set a retention/purge period for prospects (APP 11). Whether Unite Group is an APP entity under the small-business exemption needs counsel — https://www.oaic.gov.au/privacy/australian-privacy-principles [VERIFIED]
- **Australian Consumer Law (misleading or deceptive conduct, comparative advertising)**: statements comparing the client with named competitors, or claims such as "ChatGPT recommends your competitor", must be accurate and verifiable at the time; the ACCC page returned 403 this run. Counsel should approve the competitor and AI-answer template wording — https://www.accc.gov.au/consumers/advertising-and-promotions/comparative-advertising [UNCONFIRMED]
- **Spam Act 2003**: the review link is sent only to the client who asked for it (a transactional message); any follow-up marketing needs `consent_marketing` from SFC facts. Not re-fetched this run. [INFERENCE] (from SFC §9.2 rule on outbound email)
- **Google APIs terms**: caching and display limits on PSI and other Google API output; summarise in our own words (from [[sfc-v1-pagespeed-insights-quota-2026-10-22]]). [UNCONFIRMED]
- **Copyright**: screenshots of the client's own site for the client's own review are low risk; do not reproduce competitor logos or page content beyond names and measured facts. Counsel for any wider use. [UNCONFIRMED] (no source cited or fetched this run)

## Test pack

- **Fixture site `fixture.test` (local or a staging host we own):** 120 pages; robots.txt disallowing `/private/`; sitemap.xml; `/no-title`, a duplicate-title pair, a missing meta description, a broken internal link, a 3-hop redirect chain, an image without alt, a page with `console.error`, an axe failure (low contrast), LocalBusiness JSON-LD missing `address`, an FAQPage block marking up hidden text, no llms.txt, a fake footer email and phone (for the redaction test), and a known brand palette and two web fonts. Serves AT-05-02 to 05-04, 05-09, 05-10, 05-15, 05-21.
- **Recorded API responses (fixtures, not live):** CrUX record with LCP 2,600 ms / INP 180 ms / CLS 0.05; CrUX "no record" response; CrUX 503; History API 25-week series; three Lighthouse JSON runs scoring 71, 78, 74; GBP public profile JSON. Serves AT-05-05 to 05-08, 05-11, 05-20.
- **Stub AI engines:** deterministic answers per prompt (1 of 3 mentions the brand; 4 citations with 1 on client domain) and an unconfigured AI Overview adapter. Serves AT-05-12, 05-13.
- **Live control (read-only, our own sites):** carsi.com.au and the RestoreAssist site, to confirm real CrUX, schema and brand extraction behave like the fixtures; no client data.
- **Test GBP:** a profile Unite Group owns, or recorded JSON only; never a client's live profile without a grant.
- **Seeded SFC records:** one `cc_tasks` job per state (identity unverified; verified + ABN valid; existing run in dedup window), one with `costBound.maxPerJob` already spent.
- **Test ABN:** a synthetic ABN that passes the checksum, used only against a stubbed ABR lookup.
- **Synthetic personas (fictional):** "Mia Tran, owner of Bayside Steam Clean, Brisbane" (small site, no CrUX data, has GBP); "Dev Kapoor, practice manager at Riverbend Physio, Geelong" (JS-heavy site, blocks bots); "Sam O'Leary, sole trader carpenter, Hobart" (sole-trader ABN, so legal name is N-class; no website schema).
- **Needs a human:** AT-05-15 (client correcting brand on a phone), AT-05-16 and AT-05-22 (operator approval), and a read-through of the first live review against the founder's taste.

## Sources

1. https://developers.google.com/speed/docs/insights/v5/get-started
2. https://developer.chrome.com/docs/crux/api
3. https://developer.chrome.com/docs/crux/history-api
4. https://developer.chrome.com/docs/crux/methodology
5. https://web.dev/articles/vitals
6. https://developers.google.com/search/docs/appearance/structured-data/sd-policies
7. https://developers.google.com/search/docs/appearance/structured-data/intro-structured-data
8. https://validator.schema.org/
9. https://developers.google.com/search/docs/fundamentals/creating-helpful-content
10. https://developers.google.com/search/docs/appearance/ai-features
11. https://developers.google.com/my-business/reference/performance/rest
12. https://developers.openai.com/api/docs/guides/tools-web-search
13. https://docs.perplexity.ai/docs/sonar/openai-compatibility
14. https://ai.google.dev/gemini-api/docs/google-search (not fetched)
15. https://blogs.bing.com/webmaster/2026/2/Introducing-AI-Performance-in-Bing-Webmaster-Tools-Public-Preview/ (not re-fetched)
16. https://www.semrush.com/kb/31-site-audit
17. https://www.semrush.com/prices/
18. https://ahrefs.com/site-audit
19. https://ahrefs.com/pricing
20. https://www.screamingfrog.co.uk/seo-spider/pricing/
21. https://www.brightlocal.com/pricing/
22. https://www.localfalcon.com/pricing
23. https://otterly.ai/pricing
24. https://www.tryprofound.com/pricing
25. https://peec.ai/pricing
26. https://github.com/harlan-zw/unlighthouse
27. https://github.com/harlan-zw/unlighthouse/blob/main/packages/core/src/puppeteer/tasks/lighthouse.ts
28. https://github.com/apify/crawlee
29. https://github.com/unclecode/crawl4ai
30. https://github.com/dembrandt/dembrandt
31. https://github.com/GoogleChrome/lighthouse
32. https://www.oaic.gov.au/privacy/australian-privacy-principles
33. https://www.accc.gov.au/consumers/advertising-and-promotions/comparative-advertising (403, not read)

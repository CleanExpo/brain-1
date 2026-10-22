---
title: "CJ-10 dossier — Quality assurance"
type: dossier
stage: "10"
owner_system: "Synthex"
captured: "2026-10-22"
tags: [client-journey, dossier]
---

# CJ-10 dossier — Quality assurance

Links: framework [[cj-10-quality-assurance]] · hub [[client-journey-map]] · gaps [[cj-gap-register]]
The framework note says what QA is and which tools exist. This dossier turns it into a buildable gate: one QA job per build hash, a per-service check list with numeric thresholds taken from the primary source (Core Web Vitals, WCAG 2.2 AA, structured data, SEO basics, AI-crawler access, E-E-A-T signals, AU English, ACL claims, real-image provenance, independent critic), a typed result for every check (`pass | fail | not_run | error`) and a verdict rule under which anything not run blocks. It plugs into the SFC v1 engine: QA consumes the production artifact from [[cj-09-production]], writes a QA report artifact into `fulfilment.artifacts[]`, and feeds the founder-session `checkFulfilment(taskId, 'verification')` checkpoint; it never writes `verified` itself (SFC v1 §9.1 separation of duties). Build it from the Requirements and Data contract; prove it with the Acceptance tests and Test pack. Three defects found in the current Synthex code are named under Reference implementation and Failure modes, because they are exactly the failures this stage exists to stop.

## Requirements

Human checkpoints are marked **[HUMAN]**. "Required check" means listed as required for that service in the QA profile (R-10-03).

- **R-10-01** The QA runner MUST create exactly one QA job per `(externalRef, scopeRevision, buildId)`, where `buildId` is the commit SHA or render hash of the artifact under test. Observable: one `qa_run` record per key; a repeat event returns the existing run.
- **R-10-02** Every check MUST write a typed result `pass | fail | not_run | error` with `toolName`, `toolVersion`, `startedAt`, `finishedAt`, `evidenceRef` and `evidenceSha256`. Observable: no result row with a null status or a missing tool version.
- **R-10-03** The required check list MUST come from a versioned per-service QA profile (website build, technical SEO, on-page content, local SEO/GBP post, schema, GEO/AEO, social, video, email), stored with the scope revision. Observable: the report names `profileId` and `profileVersion`.
- **R-10-04** The verdict MUST be `PASS` only when every required check is `pass`. `fail` gives `REJECTED`; any `not_run` or `error` gives `BLOCKED`. There is no other path to `PASS`. Observable: `qa.passed` is never emitted while any required result is not `pass`.
- **R-10-05** The QA report MUST list every check that did not run, by name, with the reason, under a heading "Checks that did not run", and the client-facing count MUST use the required total as denominator (for example "9 of 11 passed, 2 did not run"). Observable: report text.
- **R-10-06** Core Web Vitals (website services) MUST assert lab budgets LCP at or below 2,500 ms and CLS at or below 0.1 on the mobile profile, plus Total Blocking Time as the lab proxy for INP; where field data exists (CrUX, 28-day window, 75th percentile) it MUST be reported as LCP at or below 2.5 s, INP at or below 200 ms, CLS at or below 0.1 for "good". A site with no field data reports field CWV as `not_run` with reason `no_crux_data`, never `pass`. Observable: report fields `lab.lcpMs`, `field.p75.inpMs` or `not_run`.
- **R-10-07** Accessibility MUST run axe-core with tags `wcag2a, wcag2aa, wcag21a, wcag21aa, wcag22aa` (so `target-size`, WCAG 2.5.8, actually executes) on every template URL, and pa11y (HTML_CodeSniffer runner) as a second runner. Zero `serious` or `critical` violations is the pass bar. Observable: the axe result lists `wcag22aa` in `testEngine`/`toolOptions` tags.
- **R-10-08** The accessibility section MUST list the WCAG 2.2 AA criteria that were not machine-checked (at minimum 2.4.11 Focus Not Obscured, 2.5.7 Dragging Movements, 3.2.6 Consistent Help, 3.3.7 Redundant Entry, 3.3.8 Accessible Authentication) as `not_run` until a scripted or human pass is attached. The report MUST NOT say "WCAG 2.2 AA conformant" from automated results alone. **[HUMAN]** for the manual pass.
- **R-10-09** Structured data MUST be parsed from rendered HTML, have zero JSON-LD syntax errors, and pass the Schema.org validator; for types Google supports, the Rich Results Test (or equivalent check of Google's required properties) MUST show the item eligible. Observable: per-item `schemaType`, `errors[]`, `warnings[]`.
- **R-10-10** SEO basics MUST pass on every indexable URL: one `title` (target 30 to 60 characters, assumed house target), one meta description, a self-referencing or deliberate canonical returning 200, no unintended `noindex`, robots.txt reachable, URL present in the XML sitemap, and reciprocal `hreflang` with `x-default` where more than one locale exists. Observable: per-URL check rows.
- **R-10-11** GEO/AEO crawler access MUST be checked by parsing robots.txt for each named token: `OAI-SearchBot`, `ChatGPT-User`, `GPTBot`, `PerplexityBot`, `Perplexity-User`, `Claude-SearchBot`, `Claude-User`, `ClaudeBot`, `Google-Extended`, `Googlebot`, `Bingbot`. Search/answer bots (OAI-SearchBot, PerplexityBot, Claude-SearchBot, Googlebot, Bingbot) MUST be allowed unless the client's signed scope says otherwise; training bots (GPTBot, ClaudeBot, Google-Extended) follow the client's recorded choice. Observable: a per-token allow/deny table compared with `scope.aiCrawlerPolicy`.
- **R-10-12** E-E-A-T signals MUST be present on content pages: named author byline linking to an author page, an About page, a Contact page with a real business address or ABN, a published or updated date, and outbound citations for each factual claim. Missing items fail; there is no "E-E-A-T score". Observable: per-page signal checklist.
- **R-10-13** Copy MUST pass an AU English lint (Vale with an AU style: -ise, -our, metric, AUD, DD/MM/YYYY) with zero errors, and the persona's banned-term list with zero hits. Observable: Vale JSON output attached.
- **R-10-14** A claims extractor MUST list every factual, comparative, price, "best", "guaranteed", testimonial and before-and-after claim, and match each to the approved-claims register or a cited source. An unmatched claim fails. Observable: `claims[]` with `matchedTo` or `unmatched`.
- **R-10-15** Any claim tagged ACL-risk (price comparison, "guaranteed", "Australia's best", testimonials, results claims) MUST stop at a human decision even if matched; automation may block but never approve. **[HUMAN]**
- **R-10-16** Every image and video frame in the deliverable MUST map, by sha256 or perceptual hash, to an owned source in the reference library or the client's private bucket (Synthex real-images-only rule), or carry a valid C2PA manifest whose ingredient chain ends at an owned source. Any unmatched asset fails. Observable: `provenance[]` with `assetSha256`, `sourceRef`, `method`.
- **R-10-17** The judgement critic MUST be a different model family from the builder, recorded as `builderModel` and `criticModel`; the runner MUST refuse to start if the families match. The critic receives the brief, persona, approved claims and artifact only, never the builder's reasoning. Observable: report fields and a refusal code `critic_same_family`.
- **R-10-18** The critic MUST score against a fixed, versioned rubric, with presentation order randomised, and its agreement with a monthly human-labelled calibration set (at least 20 items, assumed) MUST be at or above 80% (assumed) or auto-pass is frozen. **[HUMAN]** for labelling.
- **R-10-19** Visual regression MUST compare against an approved baseline; with no approved baseline the check is `not_run` with reason `baseline_missing` and the verdict is BLOCKED. **[HUMAN]** approves the first baseline.
- **R-10-20** Link checks MUST crawl internal and external links; any internal 4xx/5xx fails; external failures are retried once and then fail.
- **R-10-21** Video/social deliverables MUST pass an ffprobe spec probe against the platform target (container, codec, resolution, aspect, frame rate, audio sample rate, captions present) as set out in the framework note.
- **R-10-22** A rejection MUST emit `qa.rejected` with findings mapped to modules and requirement IDs; a fix creates a new `buildId` and a fresh run; the old report is marked `superseded` and cannot be reused. Three consecutive rejections on one `scopeRevision` MUST emit `qa.escalated` to an operator. **[HUMAN]**
- **R-10-23** Non-functional, latency: the deterministic tier SHOULD finish within 10 minutes (assumed) for a site of up to 50 template URLs; the run MUST time out at 30 minutes and record each unfinished check as `error: timeout`.
- **R-10-24** Non-functional, cost: model spend per QA run (critic plus claims extractor) MUST be metered against the organisation's spend cap and stop at the cap with `not_run: cost_cap`; paid third-party audit APIs MUST NOT be called without a configured budget. Observable: `costAud` on the run.
- **R-10-25** Non-functional, privacy: preview URLs MUST require a signed, expiring token; QA evidence (screenshots, HTML) MUST be stored in the private bucket, scoped to the organisation, and never sent to a third-party scanner that is not listed in the client's privacy notice. Observable: storage path and an allowlist check.
- **R-10-26** QA PASS MUST NOT authorise publishing. It only moves the job to the client review stage ([[cj-11-client-review-revisions]]); publishing in the client's name stays a client checkpoint. **[HUMAN]**

## Acceptance tests

- **AT-10-01** (R-10-01) Given `production.ready_for_qa` for `sfc:website-redesign:S1#3` with buildId `abc123`, When the same event is delivered twice, Then exactly one `qa_run` exists for that key and the second delivery returns HTTP 200 with the existing `runId`.
- **AT-10-02** (R-10-04, R-10-05) Given a profile with 11 required checks, When axe is unavailable (binary missing) and the other 10 pass, Then the verdict is `BLOCKED`, `qa.not_run` is emitted, no `qa.passed` event exists, and the report shows "10 of 11 passed, 1 did not run: accessibility (axe) — tool unavailable".
- **AT-10-03** (R-10-04) Given every required check returns `pass`, When the run completes, Then exactly one `qa.passed` event exists with `buildId` equal to the tested hash and the report is attached to `fulfilment.artifacts[]` with its sha256.
- **AT-10-04** (R-10-06) Given the fixture page with a 3.2 s lab LCP, When Lighthouse CI asserts, Then the LCP check is `fail` with `observed 3200 ms, budget 2500 ms` and the verdict is `REJECTED`.
- **AT-10-05** (R-10-06) Given a new test site with no CrUX record, When field CWV is requested, Then the field check is `not_run` with reason `no_crux_data` and the client copy says "Real-visitor speed data is not available yet", never "passed".
- **AT-10-06** (R-10-07) Given a fixture with a 16x16 CSS px icon button and no spacing exception, When axe runs with the R-10-07 tags, Then a `target-size` violation is reported and the accessibility check fails. Negative control: the same page run with tags `wcag2a, wcag2aa, wcag21aa` only reports no `target-size` result (proves the tag set matters).
- **AT-10-07** (R-10-08) Given all automated accessibility checks pass, When the report renders, Then it shows "Automated checks passed; 5 WCAG 2.2 AA criteria not machine-checked" with the five criteria listed as `not_run`, and the string "conformant" does not appear.
- **AT-10-08** (R-10-09) Given a page whose LocalBusiness JSON-LD has a trailing comma, When the schema check runs, Then the result is `fail` with a parse error and the line number.
- **AT-10-09** (R-10-10) Given a page whose canonical points to a 404 URL, When SEO basics run, Then `canonical` is `fail` with `targetStatus 404`.
- **AT-10-10** (R-10-11) Given robots.txt containing `User-agent: OAI-SearchBot` / `Disallow: /` and a scope whose `aiCrawlerPolicy.search = allow`, When the GEO check runs, Then it fails with "OAI-SearchBot is blocked; the site cannot appear in ChatGPT search".
- **AT-10-11** (R-10-11) Given robots.txt that is unreachable (timeout), When the GEO check runs, Then it is `error: robots_unreachable`, the verdict is `BLOCKED`, and it is not reported as "all bots allowed".
- **AT-10-12** (R-10-12) Given a blog post with no byline, When E-E-A-T checks run, Then `author_byline` fails and the finding routes to the content module.
- **AT-10-13** (R-10-13) Given copy containing "optimize", "color" and "10/23/2026", When Vale runs, Then three AU English errors are reported and the copy check fails.
- **AT-10-14** (R-10-14, R-10-15) Given copy that says "guaranteed first page on Google" with no register match, When the claims check runs, Then the claim is `unmatched`, the check fails, and an ACL-risk item is queued for a human with the job held.
- **AT-10-15** (R-10-15) Given a matched testimonial claim, When QA finishes all other checks with `pass`, Then the verdict is `BLOCKED: awaiting_legal_decision` until an operator records a decision; after an approve decision with `decidedBy` and `decidedAt`, the verdict becomes `PASS`.
- **AT-10-16** (R-10-16) Given a hero image whose sha256 is not in the reference library and which carries no C2PA manifest, When provenance runs, Then the result is `fail: unowned_asset` with the asset path.
- **AT-10-17** (R-10-17) Given `builderModel = claude-*` and a configured critic of the same family, When the run starts, Then it refuses with `critic_same_family` and the critic check is `not_run`, verdict `BLOCKED`.
- **AT-10-18** (R-10-17) Given the critic API returns HTTP 503 three times, When the run completes, Then the critic check is `error: critic_unavailable`, the verdict is `BLOCKED`, and the client sees "We're fixing a few things", not a pass count of 11 of 11.
- **AT-10-19** (R-10-19) Given a first run with no approved baseline, When visual regression runs, Then it is `not_run: baseline_missing` and an operator task "Approve baseline" is created.
- **AT-10-20** (R-10-22) Given a `REJECTED` run for buildId `abc123`, When production submits `def456`, Then a new run starts, the old report is marked `superseded`, and an attempt to emit `qa.passed` citing `abc123` is refused.
- **AT-10-21** (R-10-22) Given three consecutive `REJECTED` runs on one `scopeRevision`, When the third completes, Then `qa.escalated` is emitted once with all three report refs.
- **AT-10-22** (R-10-24) Given the organisation's remaining model budget is AUD 0.00, When the critic would run, Then it is `not_run: cost_cap` and no model API call is recorded.
- **AT-10-23** (R-10-25) Given an unauthenticated request to the preview URL, When it is fetched without the signed token, Then HTTP 401 or 403 is returned and no QA evidence object is publicly readable.
- **AT-10-24** (R-10-26) Given `qa.passed`, When any actor attempts the `publish` action, Then `checkFulfilment(taskId, 'delivery')` returns `ok:false` until the client approval event exists.

## Data contract

**Entity: `qa_run`** (stored as a `cc_task_events` stream plus the report artifact; no new table unless the engine slice decides otherwise)

| Field | Type | Required | Source | PII |
|---|---|---|---|---|
| runId | uuid | yes | QA runner | no |
| externalRef | string `sfc:SERVICE:SUBMISSION_ID` | yes | `cc_tasks.external_ref` | no |
| scopeRevision | int | yes | `fulfilment.scope.revision` | no |
| contextRevision | int | yes | `fulfilment.context.revision` | no |
| buildId | string (commit SHA or render sha256) | yes | `production.ready_for_qa` | no |
| profileId / profileVersion | string / int | yes | QA profile catalogue | no |
| previewUrl | url (signed, expiring) | yes for web | production | no (token is a secret; never logged) |
| builderModel / criticModel | string | yes when critic required | runtime | no |
| checks[] | `{checkId, requirementId, required, status: pass\|fail\|not_run\|error, reason, toolName, toolVersion, observed, threshold, evidenceRef, evidenceSha256, startedAt, finishedAt}` | yes | each runner | evidence screenshots may show client staff names: yes |
| claims[] | `{text, type, matchedTo, aclRisk, decision, decidedBy, decidedAt}` | yes for copy | claims extractor, operator | testimonial names: yes |
| provenance[] | `{assetPath, assetSha256, sourceRef, method: hash\|phash\|c2pa, result}` | yes for media | provenance checker | job photos may show people: yes |
| verdict | `PASS \| REJECTED \| BLOCKED \| SUPERSEDED` | yes | verdict function | no |
| costAud | decimal | yes | meter | no |
| reportRef / reportSha256 | string | yes | report writer | no |

**Events**

| Event | Payload | Producer | Consumer |
|---|---|---|---|
| `production.ready_for_qa` (in) | externalRef, scopeRevision, contextRevision, buildId, previewUrl, files[], provenanceManifestRef | Synthex production ([[cj-09-production]]) | QA runner |
| `qa.passed` | runId, externalRef, scopeRevision, buildId, reportRef, reportSha256, passCount, requiredCount | QA runner | Nexus via `sfc.return.v1` (`outcome: draft_ready` with the QA artifact), client review stage |
| `qa.rejected` | runId, buildId, findings[] {module, requirementId, checkId, evidenceRef} | QA runner | production |
| `qa.not_run` | runId, buildId, checks[] not run with reasons | QA runner | operator queue |
| `qa.escalated` | externalRef, scopeRevision, runIds[3] | QA runner | operator |
| `qa.legal_decision` (in) | runId, claimId, decision, decidedBy, decidedAt | operator (human) | QA runner |

**State transitions owned.** Inside SFC v1 the job sits in `handed_off` while QA runs; QA owns only its own run states `queued → running_checks → (passed | rejected | blocked | superseded)`. On `passed`, Synthex returns `sfc.return.v1 {outcome: draft_ready, artifacts[]}` and Nexus moves `fulfilment.state` to `draft_ready`. QA never sets `verified`: that is written only by the founder-session verification route after `checkFulfilment(taskId, 'verification')` re-reads the QA artifact hash. A QA `blocked` maps to the SFC side state `uncertain` with `{reason, owner, attempts, evidenceRefs, nextAction, restartCondition}`.

**Idempotency key.** `externalRef#scopeRevision#buildId` (extends the SFC handoff key `externalRef#scopeRevision` with the build hash, so a new build always gets a new run and an old run can never be replayed for a new build).

## Vendor and API specifics

- **Core Web Vitals thresholds (web.dev, Google)** — "good" is LCP within 2.5 s, INP 200 ms or less, CLS 0.1 or less, measured at the 75th percentile of page loads split by mobile and desktop. Free, no auth. Read 22/10/2026 — https://web.dev/articles/vitals [VERIFIED]
- **INP thresholds (web.dev)** — good at or below 200 ms, needs improvement above 200 ms up to 500 ms, poor above 500 ms. Read 22/10/2026 — https://web.dev/articles/inp [VERIFIED]
- **CLS thresholds (web.dev)** — good 0.1 or less, poor greater than 0.25. Read 22/10/2026 — https://web.dev/articles/cls [VERIFIED]
- **LCP poor threshold (web.dev)** — poor above 4.0 s; on the fetched page this figure appears only in the figure's alt text, not body text, so treat as stated but not re-quotable. Read 22/10/2026 — https://web.dev/articles/lcp [UNCONFIRMED]
- **PageSpeed Insights (Google)** — combines Lighthouse lab data with CrUX field data over the previous 28-day collection period at the 75th percentile; API key recommended for automated use; quota numbers are not on the public docs (see [[sfc-v1-pagespeed-insights-quota-2026-10-22]]). Free. Read 22/10/2026 — https://developers.google.com/speed/docs/insights/v5/about [VERIFIED]
- **Search Console URL Inspection API** — OAuth 2.0 with the client's verified property; quota per site 2,000 queries/day and 600/minute, per project 10,000,000/day and 15,000/minute. Free. Use to confirm Google's indexed canonical and rich-result status after publishing, not before. Read 22/10/2026 — https://developers.google.com/webmaster-tools/limits [VERIFIED]
- **Google Rich Results Test** — tests a publicly accessible page (or code snippet) for which rich results its structured data can produce; web tool, no public API found this run, so automation uses Google's documented required properties plus the Schema validator. Free. Read 22/10/2026 — https://search.google.com/test/rich-results [VERIFIED]
- **Schema Markup Validator (schema.org)** — generic Schema.org syntax validator; the fetched page exposed only its title and a "Run new test" button, so its scope was not read this run. Free — https://validator.schema.org/ [UNCONFIRMED]
- **OpenAI crawlers** — OAI-SearchBot is the search crawler OpenAI recommends allowing for ChatGPT search; GPTBot is for training and disallowing it opts out of training; ChatGPT-User is user-initiated and robots.txt rules may not apply. Read 22/10/2026 — https://developers.openai.com/api/docs/bots [VERIFIED]
- **Google-Extended** — robots.txt-only product token (no separate HTTP user agent) controlling use for Gemini training and grounding; it does not affect inclusion or ranking in Google Search. Read 22/10/2026 — https://developers.google.com/search/docs/crawling-indexing/google-common-crawlers [VERIFIED]
- **PerplexityBot / Perplexity-User** — PerplexityBot surfaces and links sites in Perplexity results (allow it to appear); Perplexity-User is user-triggered and generally ignores robots.txt. Read 22/10/2026 — https://docs.perplexity.ai/guides/bots [VERIFIED]
- **Anthropic crawlers** — ClaudeBot collects content that may be used for training; Claude-SearchBot crawls to improve search result quality; Claude-User fetches for a user's question; all honour robots.txt directives per the page. Read 22/10/2026 — https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler [VERIFIED]
- **robots.txt semantics (Google)** — robots.txt controls crawler access but is not a way to keep a page out of Google; `noindex` is the indexing control, so the SEO-basics check must test both separately. Read 22/10/2026 — https://developers.google.com/search/docs/crawling-indexing/robots/intro [VERIFIED]
- **Google helpful content and E-E-A-T** — trust is the most important aspect; E-E-A-T is not a single ranking factor; Google strongly encourages accurate authorship such as bylines and calls fabricated creator profiles deception; raters use the Search Quality Rater Guidelines but do not control ranking. Read 22/10/2026 — https://developers.google.com/search/docs/fundamentals/creating-helpful-content [VERIFIED]
- **WCAG 2.2 SC 2.5.8 Target Size (Minimum), Level AA** — pointer targets at least 24 by 24 CSS pixels, with five exceptions (spacing, equivalent, inline, user agent control, essential). Read 22/10/2026 — https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html [VERIFIED]
- **C2PA Technical Specification 2.2 (May 2025)** — defines manifests, assertions and ingredient chains for content credentials; QA reads manifests with c2patool rather than implementing the spec. Free, open standard. Read 22/10/2026 — https://spec.c2pa.org/specifications/specifications/2.2/specs/C2PA_Specification.html [VERIFIED]
- **ACCC false or misleading claims guidance** — the ACL bar for advertising claims; returned HTTP 403 to both WebFetch and curl on 22/10/2026, not read — https://www.accc.gov.au/business/advertising-and-promoting-your-business/false-or-misleading-claims [UNCONFIRMED]
- **Semrush pricing (for the Site Audit teardown)** — On 22/10/2026 the prices page showed SEO USD 139/month monthly (USD 117.33/month annual), Starter USD 199, Pro+ USD 299, Advanced custom, and a free tier; the page is geo- and plan-dynamic, so re-check before quoting — https://www.semrush.com/prices/ [UNCONFIRMED]

## Competitor teardowns

- **PageSpeed Insights plus Lighthouse CI (Google)** — The user pastes a URL into PSI and sees a field-data panel (CrUX, 28 days, 75th percentile, "passed/failed" Core Web Vitals assessment) above a Lighthouse lab report with Performance, Accessibility, Best Practices and SEO scores and per-audit opportunities. Lighthouse CI automates the same per commit: `lhci collect` runs Lighthouse several times, `lhci assert` compares results against `lighthouserc` assertions and exits non-zero on an `error`-level failure, and `lhci upload` stores reports for diffing. Price: free (open source; PSI API key free). Copy: assertions as code bound to a commit, with explicit `aggregationMethod`. Avoid: the implicit default (Lighthouse CI adds a `minScore 0.9` assertion when none is set) and wrapping `lhci assert` in `|| true`, which makes it unable to fail — https://pagespeed.web.dev/ [INFERENCE] (from the PSI about page and lighthouse-ci assertions.js, both read 22/10/2026)
- **Semrush Site Audit** — The user sets a project, the crawler audits the site against over 140 traditional SEO checks (now extended to GEO checks) and shows a Site Health score with issues to fix; crawl limits depend on plan (Pro 100,000 pages/month and 20,000 per audit; Guru 300,000/month; Business 1,000,000/month and 100,000 per audit; reset on the 1st of each month). Copy: issue-level drill-down that routes each finding to a fix owner. Avoid: a single blended health score as the gate; a 92% score can hide one blocking failure — https://www.semrush.com/kb/31-site-audit [VERIFIED]
- **Ahrefs Site Audit** — Plans on 22/10/2026: Starter USD 29/month, Lite USD 129 (100,000 crawl credits), Standard USD 249 (500,000), Advanced USD 449 (1,500,000), Enterprise USD 1,499 (annual), plus "Ahrefs Free" for site owners to audit their own verified site. Copy: a free self-verified audit tier is the cheapest way to give a client an independent second opinion. Avoid: crawl-credit billing for a per-build QA gate; reruns on every fix would burn credits — https://ahrefs.com/pricing [UNCONFIRMED]
- **Siteimprove** — A single platform report across accessibility, SEO and content quality, sold by demo; the pricing page lists no plans or prices and offers a demo and a free site check ("Digital Insights Report" within 48 hours). Copy: one client-readable report across disciplines. Avoid: opaque quote-only pricing for a two-person business; it also cannot carry our own claims register or provenance checks — https://www.siteimprove.com/pricing/ [VERIFIED]
- **Deque axe Monitor** — Scans sites and PDFs at volume, shows prioritised issues, scores and progress over time, and produces reports; pricing not published, "Schedule a Demo" only (deque.com/pricing returned 404 on 22/10/2026). Copy: trend reporting per issue across builds. Avoid: depending on a paid monitor for the gate when the same axe-core engine is MPL-2.0 and free to run in Playwright — https://www.deque.com/axe/monitor/ [VERIFIED]

## Reference implementation

- **GoogleChrome/lighthouse-ci** — Apache-2.0, 7,116 stars, last push 19/10/2026, not archived. `packages/utils/src/assertions.js` exports `getAllAssertionResults(options, lhrs)`; `getStandardAssertionResults` handles `minScore`, `maxLength`, `maxNumericValue`, and adds a default `minScore` of 0.9 when no manual assertion is given; `getValueForAggregationMethod` implements `median`, `optimistic` (default) and `pessimistic`. Verdict: adopt for the Core Web Vitals lab check; set `aggregationMethod: 'pessimistic'` or `median` explicitly with at least 3 runs — https://github.com/GoogleChrome/lighthouse-ci/blob/main/packages/utils/src/assertions.js [UNCONFIRMED]
- **dequelabs/axe-core** — MPL-2.0, 7,683 stars, last push 21/10/2026, default branch `develop`. Rules are JSON files under `lib/rules/`; `lib/rules/target-size.json` (WCAG 2.5.8) is tagged `wcag22aa` and ships `"enabled": false`, and `lib/core/utils/rule-should-run.js` `matchTags` runs a disabled rule only when one of its tags is in `runOnly`. So a tag list without `wcag22aa` never checks target size. Verdict: adopt via `@axe-core/playwright`, with `wcag22aa` in the tag list — https://github.com/dequelabs/axe-core/blob/develop/lib/rules/target-size.json [VERIFIED]
- **dequelabs/axe-core rule selection** — `matchTags(rule, runOnly)` in `lib/core/utils/rule-should-run.js` is the function that decides which rules execute for a tag set; read it before trusting any "no violations" result. Verdict: study only — https://github.com/dequelabs/axe-core/blob/develop/lib/core/utils/rule-should-run.js [VERIFIED]
- **pa11y/pa11y** — LGPL-3.0, 4,580 stars, last push 19/10/2026, v10.0.0, bundles `axe-core ~4.13.0` and `@pa11y/html_codesniffer`. `lib/runners/axe.js` `createAxeRunOnlyTags` maps pa11y's `standard` to axe tags `wcag2a, wcag21a, wcag2aa, wcag21aa, best-practice` only, so pa11y's axe runner does not run WCAG 2.2 rules on main. Verdict: adopt as the second runner using the `htmlcs` runner; do not count its axe runner as WCAG 2.2 coverage — https://github.com/pa11y/pa11y/blob/main/lib/runners/axe.js [VERIFIED]
- **pa11y/pa11y-ci** — LGPL-3.0, 642 stars, last push 19/10/2026. `lib/pa11y-ci.js` `pa11yCi(urls, options)` queues URLs with `options.concurrency`, runs `testRunner` per URL, and `processResults` passes a URL when issues are within `threshold`. Verdict: study only; we need per-check `not_run`/`error` typing, which a pass/fail threshold cannot express — https://github.com/pa11y/pa11y-ci/blob/main/lib/pa11y-ci.js [VERIFIED]
- **Synthex (this repo, read-only, commit 3f399d12c)** — existing pieces to reuse and three defects. Reuse: `lib/autopilot/quality-gate.ts` `evaluateContent`/`scoreDimensions`, `lib/quality/humanness-scorer.ts` `scoreHumanness(text, threshold = 60)`, `lib/marketing-agency/campaign-quality-gate.ts` (status type `'pass' | 'blocked'`, no `not_run`), `.claude/agents/design-critic.md` (independent context, but the same model family as the builder). Defects: `.github/workflows/deploy.yml` Lighthouse job is `continue-on-error: true` and runs `lhci assert ... || true`, so it cannot fail; `tests/e2e/card-white-rabbit.spec.ts` uses `.withTags(['wcag2a','wcag2aa','wcag21aa'])` (no `wcag22aa`); `lib/seo/technical-seo-service.ts` `AI_BOTS` and `app/robots.ts` omit `OAI-SearchBot`, `Claude-SearchBot` and `Perplexity-User`. Verdict: extend, do not rebuild [INFERENCE] (from grep and file reads in the Synthex worktree on 22/10/2026; local files, not web pages)
- **contentauth/c2patool** — Apache-2.0, 151 stars, last push 21/10/2026; CLI for displaying and adding C2PA manifests. Verdict: adopt for the optional manifest-read path of R-10-16; hash matching against the owned library stays the primary check — https://github.com/contentauth/c2patool [VERIFIED]
- **promptfoo/promptfoo** — MIT, 26,245 stars, last push 21/10/2026; declarative eval configs with CLI and CI integration, comparing GPT, Claude, Gemini and others. Verdict: adopt as the critic harness so the critic's provider is set in config and can be enforced as a different family from the builder — https://github.com/promptfoo/promptfoo [VERIFIED]

## Failure modes

| Failure | Detection | What the client sees | Recovery | Owner |
|---|---|---|---|---|
| Check wrapped so it cannot fail (shell OR-true suffix, `continue-on-error`) | Red-first test: plant an LCP regression and confirm the run goes `fail` | Nothing (a false pass would reach them) | Remove the swallow; add a planted-defect control per check | Synthex engineering |
| WCAG 2.2 rules silently skipped (tag list stops at 2.1) | Assert `wcag22aa` in recorded tool options; AT-10-06 negative control | Nothing; risk of inaccessible site shipped | Fix tags; re-run all open builds | Synthex engineering |
| Tool crashed or not installed | Result `error` or `not_run` | "We're fixing a few things" | Reinstall pinned version; re-run same buildId | Operator |
| Preview URL unreachable or expired token | HTTP status recorded | "We're fixing a few things" | Production re-issues preview; new run | Production |
| No approved visual baseline | `not_run: baseline_missing` | Nothing new | Operator approves baseline | Operator (human) |
| No CrUX field data | `not_run: no_crux_data` | "Real-visitor speed data is not available yet" | Report lab only; recheck after traffic accrues | QA runner |
| Critic same family as builder | Start-up refusal `critic_same_family` | Nothing new | Configure a different-family critic | Synthex engineering |
| Critic API down or cost cap hit | `error: critic_unavailable` / `not_run: cost_cap` | "We're fixing a few things" | Retry with backoff; raise cap only by human decision | Operator |
| Critic drifts from human judgement | Monthly calibration below 80% (assumed) | Nothing | Freeze auto-pass; re-tune rubric | Operator (human) |
| Unowned image slips in | `fail: unowned_asset` | Nothing new | Replace with owned photo; never bypass | Production |
| Unmatched or ACL-risk claim | `unmatched` / `aclRisk` | Nothing new | Source it, add to register, or remove; human decides risk | Operator or founder (human) |
| robots.txt blocks OAI-SearchBot or PerplexityBot against scope | GEO check `fail` | Nothing new | Fix robots.txt; re-run | Production |
| Stale report reused for a new build | buildId mismatch in `checkFulfilment` | Nothing | Refuse; force new run | Nexus engine |
| Endless reject loop | Third consecutive rejection | "This is taking longer; your manager will call" (assumed copy) | `qa.escalated` to operator | Operator |

## KPIs

| Metric | Definition | Target | Where measured |
|---|---|---|---|
| First-pass QA rate | Runs with verdict PASS on the first build of a scope revision / all first runs | 70% (assumed) | `qa_run` events |
| Escaped defects | Client-reported defects in a QA-passed area within 14 days / QA-passed deliverables | under 5% (assumed) | revision requests tagged `escaped` in CJ-11 |
| Not-run honesty | Reports with any `not_run`/`error` that were shown as fully passed | 0 (hard) | audit query joining report text and check rows |
| Control health | Checks with a planted-defect control that went red in the last 30 days / all checks | 100% (assumed) | CI control job |
| Critic agreement | Critic verdict equal to human label on the calibration set | at least 80% (assumed) | monthly calibration run |
| QA cycle time | `production.ready_for_qa` to verdict, p75 | under 10 minutes deterministic, under 30 minutes total (assumed) | event timestamps |
| Field CWV pass on delivered sites | Share of delivered client sites with all three CWV "good" at p75 in CrUX 28 days after launch | 75% (assumed) | CrUX API |
| Client metric link | Paid enrolment rate (CARSI) or trial sign-up rate (RestoreAssist) on QA-passed landing pages versus the prior version, same traffic source | non-negative change; candidate metric, not decided | client analytics (CARSI enrolments, RestoreAssist trial sign-ups) |

## Australian legal specifics

- **Australian Consumer Law (Competition and Consumer Act 2010, Schedule 2)**: s18 misleading or deceptive conduct and s29 false or misleading representations apply to every marketing claim QA passes. The Act is at https://www.legislation.gov.au/C2004A00109/latest/text (Tier 1; the fetched portion was the table of contents, Schedule 2 text was not reached this run). The ACCC guidance page returned 403 and was not read. Counsel needed: the wording of the approved-claims register, testimonial and review rules, and before-and-after results claims for restoration and training businesses. [UNCONFIRMED] (the page again returned only the contents on 22/10/2026)
- **Disability Discrimination Act 1992**: accessible websites are expected under the DDA; Australian guidance commonly points to WCAG. Which WCAG version and level a client must meet is a counsel question; QA reports measured results only, never "compliant". [UNCONFIRMED] (no source cited; the DDA page read on 22/10/2026 shows the contents only and does not mention websites)
- **Privacy Act 1988 / APPs**: preview pages and QA evidence can contain personal information (testimonial names, job photos with people). Keep evidence in the private bucket, scoped and time-limited (R-10-25), and use third-party scanners only if disclosed (APP 1, APP 8 for overseas disclosure). Counsel needed on whether sending preview HTML to overseas model providers for the critic needs specific notice. [UNCONFIRMED] (no source cited or fetched this run)
- **Spam Act 2003**: email and SMS deliverables must show sender identification and a functional unsubscribe; QA checks both are present before the client review stage. [UNCONFIRMED] (no source cited; the ACMA spam page timed out on 22/10/2026)
- **Copyright Act 1968 and image rights**: the real-images-only provenance check doubles as evidence that each asset is owned or licensed. [INFERENCE] (from the real-images-only provenance rule; no copyright source read)
- AU English reference: the Australian Government Style Manual (https://www.stylemanual.gov.au/) timed out this run; the Vale style must cite it once reachable. [UNCONFIRMED] (timed out again on 22/10/2026)

## Test pack

- **Test site** — a static fixture site on a preview host with one page per planted defect: LCP 3.2 s (large unoptimised hero), CLS 0.3 (late-loading banner), 16x16 CSS px icon button, missing alt text, LocalBusiness JSON-LD with a trailing comma, canonical to a 404, missing byline, US spellings, an unmatched "guaranteed" claim, an image not in the owned library. Plus one clean page that must PASS (positive control). Used by AT-10-03 to AT-10-16.
- **robots.txt variants** — allow-all; OAI-SearchBot disallowed; GPTBot and ClaudeBot disallowed but search bots allowed; unreachable (timeout). Used by AT-10-10, AT-10-11.
- **No-CrUX site** — a new, unindexed hostname with no traffic. AT-10-05.
- **Seeded records** — a `cc_tasks` job `sfc:website-redesign:TEST-0001` with scope revision 3 and `aiCrawlerPolicy`; an approved-claims register with three entries; an owned-asset library with five hashed test photos (photos taken by the team, no people); one C2PA-signed test image made with c2patool. AT-10-01, 14, 16, 20, 21.
- **Model fixtures** — builder and critic config pairs (same family, different family); a stub critic endpoint returning 503; an organisation with AUD 0.00 remaining budget. AT-10-17, 18, 22.
- **Calibration set** — 20 (assumed) human-labelled deliverables, 10 good and 10 bad, labelled by Phill or Rana. **Needs a human.**
- **Test ABN** — use a fictional ABN-format string on fixture pages only; never a real business's ABN.
- **Synthetic personas (fictional)** — "Mara Quill", owner of fictional "Quill Carpet Care", Geelong VIC (website build, local SEO); "Dev Okonkwo-Hart", course coordinator at fictional "Harbourline Training", Newcastle NSW (content, video); "Tilly Brennan", operator at fictional "Brennan Restorations", Toowoomba QLD (claims-heavy copy with testimonials).
- **Tests needing a human** — AT-10-15 (legal decision), AT-10-19 (baseline approval), the manual WCAG criteria in AT-10-07, and the monthly calibration in R-10-18. All others are automatable.
- Related reading: [[cj-05-analysis-initial-review]] (the scan that sets the baseline QA later compares against), [[ree-platform-facts-2025-2026]], [[seo-jesus-doctrine]].

## Sources

1. https://web.dev/articles/vitals
2. https://web.dev/articles/inp
3. https://web.dev/articles/cls
4. https://web.dev/articles/lcp
5. https://developers.google.com/speed/docs/insights/v5/about
6. https://developers.google.com/webmaster-tools/limits
7. https://search.google.com/test/rich-results
8. https://validator.schema.org/
9. https://developers.openai.com/api/docs/bots
10. https://developers.google.com/search/docs/crawling-indexing/google-common-crawlers
11. https://docs.perplexity.ai/guides/bots
12. https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler
13. https://developers.google.com/search/docs/crawling-indexing/robots/intro
14. https://developers.google.com/search/docs/fundamentals/creating-helpful-content
15. https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html
16. https://spec.c2pa.org/specifications/specifications/2.2/specs/C2PA_Specification.html
17. https://www.accc.gov.au/business/advertising-and-promoting-your-business/false-or-misleading-claims
18. https://pagespeed.web.dev/
19. https://www.semrush.com/kb/31-site-audit
20. https://www.semrush.com/prices/
21. https://ahrefs.com/pricing
22. https://www.siteimprove.com/pricing/
23. https://www.deque.com/axe/monitor/
24. https://github.com/GoogleChrome/lighthouse-ci/blob/main/packages/utils/src/assertions.js
25. https://github.com/dequelabs/axe-core/blob/develop/lib/rules/target-size.json
26. https://github.com/dequelabs/axe-core/blob/develop/lib/core/utils/rule-should-run.js
27. https://github.com/pa11y/pa11y/blob/main/lib/runners/axe.js
28. https://github.com/pa11y/pa11y-ci/blob/main/lib/pa11y-ci.js
29. https://github.com/contentauth/c2patool
30. https://github.com/promptfoo/promptfoo
31. https://www.legislation.gov.au/C2004A00109/latest/text
32. https://www.stylemanual.gov.au/

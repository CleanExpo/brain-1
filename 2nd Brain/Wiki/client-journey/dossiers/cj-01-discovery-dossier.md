---
title: "CJ-01 dossier — Discovery"
type: dossier
stage: "01"
owner_system: "Nexus (Unite-Group)"
captured: "2026-10-22"
tags: [client-journey, dossier]
---

# CJ-01 dossier — Discovery

Links: framework [[cj-01-discovery]] · hub [[client-journey-map]] · gaps [[cj-gap-register]]
This dossier turns the CJ-01 framework into build and test material for two things: (1) the free instant check, a public, no-form-first lead magnet that tests a prospect's site and listing for technical SEO, GEO/AEO (AI answer-engine) readiness, E-E-A-T trust signals and Google Business Profile (GBP) presence, and hands its result to CJ-02; and (2) Unite Group's own visibility loop (its own site in Google AI features, ChatGPT search, Bing/Copilot, its own GBP and a referral path). It reconciles the framework's "no form first" with the SFC v1 spec §9.2 rule that the full Layer-1 scan only runs after email verification and ABN validation: the free check is a deliberately cheap probe with a hard cost bound; the full scan stays gated in [[cj-05-analysis-initial-review]] (see also [[cj-05-analysis-initial-review-dossier]]). Engineers build from Requirements and Data contract; testers run Acceptance tests with the Test pack. Platform facts already verified on 16/10/2026 live in [[ree-platform-facts-2025-2026]] and are not repeated.

## Requirements

Free instant check (public, unauthenticated, Nexus):

- **R-01-01 (MUST)** A public page accepts one input (URL or business name) with no email, phone or account required before a result. Observable: `POST /api/discovery/free-check` returns 202 with a `free_check.id` for an anonymous request.
- **R-01-02 (MUST)** The check runs these probes, each returning `{status: ok | failed | not_run, evidence, checked_at}`: (a) mobile PageSpeed/Lighthouse on the homepage; (b) indexability (HTTP status, `noindex` meta and `X-Robots-Tag`, canonical, title, meta description); (c) robots.txt rules for Googlebot, bingbot, OAI-SearchBot, PerplexityBot, ClaudeBot and the Google-Extended token; (d) sitemap presence; (e) structured data present (Organization/LocalBusiness JSON-LD); (f) E-E-A-T trust proxies; (g) GBP presence via Places; (h) AI-answer probe. Observable: the `free_check` row has exactly 8 probe entries.
- **R-01-03 (MUST)** Any probe with `failed` or `not_run` renders as "Could not check" with a reason; it is never scored green and never counted in a total as a pass. Observable: scorecard text and `score.excluded[]`.
- **R-01-04 (MUST)** The GEO/AEO line tests only things that matter by primary-source evidence: AI crawler access in robots.txt, indexable and snippet-eligible text (no blanket `nosnippet`), and whether a probed AI engine mentioned/cited the domain. It MUST NOT score `llms.txt` presence or FAQ rich-result markup as a ranking win (Google: no special AI files or optimisations; FAQ rich results retired, see [[ree-platform-facts-2025-2026]]). Observable: probe catalogue has no `llms_txt` weight > 0.
- **R-01-05 (MUST)** E-E-A-T is reported as "suggested" signals only (named author/byline, About and Contact pages, physical address/phone consistent with GBP, LocalBusiness schema, visible updated date, review count), never as a measured ranking score, because Google states E-E-A-T is not itself a specific ranking factor. Observable: each E-E-A-T line carries `label: "suggested"`.
- **R-01-06 (MUST)** The AI-answer probe uses official APIs with web search/grounding on (OpenAI web search tool, Gemini grounding with Google Search, Perplexity API) and stores the verbatim answer and cited URLs; the scorecard labels it "AI assistant snapshot via API on DD/MM/YYYY, may differ from what you see in the app". No scraping of consumer AI UIs. Observable: `ai_probe.answer_raw`, `ai_probe.citations[]`, `ai_probe.method = "api"`.
- **R-01-07 (MUST)** Cost bound: results are cached per normalised domain for 24 hours (dedup key `free_check:<normalised_host>`, aligned with spec `costBound.dedupKey` style); a global daily cap on paid probes (`FREE_CHECK_DAILY_MAX`, default 100 checks, founder-changeable); prospect probes use a separate PageSpeed key/quota from internal audits (spec §9.2). When the cap is hit the paid probes return `not_run` with reason `daily_cap`. Observable: second check of the same domain within 24 h returns the cached `free_check.id` with `cached: true`; spend row per check.
- **R-01-08 (MUST)** Abuse limits: max 5 checks per IP per hour and 3 distinct domains per IP per day; exceeding returns HTTP 429 with a plain message. Observable: 429 on the 6th request.
- **R-01-09 (MUST)** Places lookup uses Text Search with the lowest-cost field mask first (IDs only), then Place Details for at most 1 chosen place; when more than one place matches, the owner picks from up to 3. GBP API (which needs approved access) is not used in this stage. Observable: Places request field mask logged (no key); `gbp_probe.candidates.length <= 3`.
- **R-01-10 (MUST)** The scorecard renders on a 375 px wide phone in one screen per section, with the date DD/MM/YYYY, and shows one primary action "Talk now" (CJ-02) and one secondary "Email me the full report". Observable: Playwright mobile screenshot contains both buttons and the date.
- **R-01-11 (MUST)** "Talk now" emits `discovery.free_check.completed` carrying `free_check.id` so CJ-02 opens with the result without re-asking. Observable: event row with `free_check_id`, consumed by CJ-02.
- **R-01-12 (MUST)** Contact details are asked only on "Email me the full report" or "Talk now"; marketing consent is a separate unticked box; consent is stored as `{purpose, value, capturedAt, noticeVersion, source}` (spec shape). Observable: `consent_record` row; no email stored for anonymous checks.
- **R-01-13 (MUST)** Every commercial email/SMS sent from a check identifies Unite Group, includes contact details and a working unsubscribe honoured within 5 working days. Observable: rendered email has sender ID, address and unsubscribe link; unsubscribe flips `consent_marketing.value=false` within the job SLA.
- **R-01-14 (MUST)** First-touch attribution stored on the visit: `utm_*`, `document.referrer` host, referral code, and an `ai_referrer` flag when the referrer host is chatgpt.com, perplexity.ai, copilot.microsoft.com, gemini.google.com or bing.com. Observable: `visit.source` populated.
- **R-01-15 (MUST)** Explanatory sentences are written by a small model only from the probe fields passed to it; a deterministic check rejects any sentence mentioning a metric not present in the evidence. Observable: unit test plants a field-free prompt and asserts rejection.
- **R-01-16 (SHOULD)** p50 time to full scorecard ≤ 30 s, p95 ≤ 60 s; partial results stream as each probe completes. Observable: `free_check.completed_at - created_at`.
- **R-01-17 (SHOULD)** Availability of the free-check endpoint ≥ 99.5 % monthly; an upstream outage degrades single lines to "Could not check", never the whole page. Observable: synthetic probe dashboard.
- **R-01-18 (MUST)** Privacy: the free check stores only the domain, public probe evidence and, if given, consented contact data. Prospect records with no contact and no conversion are purged after 90 days (assumed default; founder to set, spec W2 retention item). Observable: purge job log.

Own-visibility loop (Unite Group's own site):

- **R-01-19 (MUST)** Unite Group's own robots.txt allows Googlebot, bingbot and OAI-SearchBot; a CI/cron check fails red if any is disallowed. Observable: weekly job result `own_robots.ok`.
- **R-01-20 (MUST)** Weekly own-AI-visibility run: fixed versioned prompt set (≥ 10 buyer questions, AU-located), engines via API, store mention/citation per prompt; diff vs last week to the operator. Observable: `ai_visibility_run` rows, `visibility.weekly_report.ready` event.
- **R-01-21 (SHOULD)** Unite Group's site submits changed URLs via IndexNow on publish and is verified in Bing Webmaster Tools and Google Search Console; their AI/generative performance reports are read into the weekly report when available. Observable: IndexNow 200/202 response logged per publish.
- **R-01-22 (MUST, human checkpoint)** Content fixes drafted by the loop are never auto-published; publishing in Unite Group's name needs operator/founder approval. Observable: draft status `awaiting_approval`.
- **R-01-23 (MUST, human checkpoint)** Unite Group's own GBP: review requests are sent only to real clients after delivery, with no incentive of any kind tied to a review. Observable: review-request template has no offer text; template approval record.
- **R-01-24 (MUST, human checkpoint)** Referral path: a referral code is attributed on the visit; any reward is recorded as `pending_human` and paid only by a founder decision; a referrer name is displayed only if `referrer.display_consent = true`. Observable: `referral` row state.
- **R-01-25 (MUST, human checkpoint)** Scorecard wording templates (which judge a third party's business) are approved once by an operator and versioned; changing a template re-requires approval. Observable: `template.version`, `approved_by`.
- **R-01-26 (MUST, human checkpoint)** Any paid ads budget or cap change is founder-only; automation may only act inside the cap. Observable: spend-cap change audit row by founder.

## Acceptance tests

- **AT-01-01** (R-01-01, R-01-02) Given an anonymous phone browser, When the user submits `https://fixture-good.test.example`, Then HTTP 202 with `free_check.id`, and within 60 s the row has 8 probes each `ok`.
- **AT-01-02** (R-01-03) Given fixture site that times out (tarpit), When checked, Then the speed line reads "Could not check: the site did not respond in time", `status: failed`, and the overall score shows "7 of 8 checks ran"; no green tick on that line.
- **AT-01-03** (R-01-02c, R-01-04) Given a fixture robots.txt with `User-agent: OAI-SearchBot` / `Disallow: /`, When checked, Then the GEO line reads red "ChatGPT search is blocked from reading your site" with the robots.txt lines quoted as evidence.
- **AT-01-04** (R-01-04) Given a fixture with `llms.txt` and FAQPage markup but `<meta name="robots" content="nosnippet">`, When checked, Then the GEO line is red for snippet eligibility and `llms.txt` contributes 0 to the score.
- **AT-01-05** (R-01-05) Given a fixture with no About page, no author, no address, When checked, Then E-E-A-T lines show "Suggested: add …" labelled `suggested`, and no numeric E-E-A-T score is shown.
- **AT-01-06** (R-01-06) Given the AI probe API returns HTTP 429, When checked, Then the AI line reads "Could not check AI visibility today", `status: failed`, `reason: rate_limited`; no "not mentioned" text appears (a failed read never looks like an empty result).
- **AT-01-07** (R-01-06) Given a seeded fake engine response citing `fixture-good.test.example`, When checked, Then `ai_probe.citations[]` contains that URL and the line says "Mentioned and linked by 1 of 3 assistants (API snapshot DD/MM/YYYY)".
- **AT-01-08** (R-01-07) Given a completed check for `Fixture-Good.test.example/` 2 hours ago, When `fixture-good.test.example` is submitted, Then the same `free_check.id` is returned with `cached: true` and no new spend row.
- **AT-01-09** (R-01-07) Given `FREE_CHECK_DAILY_MAX` reached, When a new domain is checked, Then free probes (robots, indexability) run and paid probes show "Not run today (daily limit)", `reason: daily_cap`.
- **AT-01-10** (R-01-08) Given 5 checks from one IP in an hour, When a 6th is posted, Then HTTP 429 with body code `rate_limited`.
- **AT-01-11** (R-01-09) Given business name "Fixture Plumbing Ipswich" matching 3 seeded places, When checked, Then the page asks "Which one is you?" listing 3 candidates; selecting one completes the GBP line; if 0 match, the line reads "No Google Business Profile found for that name" and offers to retry with suburb (this is a real `ok` result, distinct from `failed`).
- **AT-01-12** (R-01-09) Given the Places API key is unset, When checked, Then the GBP line is "Could not check" with `reason: not_provisioned`, and the server returns no 5xx.
- **AT-01-13** (R-01-10, R-01-11) Given a completed scorecard, When "Talk now" is tapped, Then a `discovery.free_check.completed` event exists and the CJ-02 conversation's first agent turn references a finding from the scorecard.
- **AT-01-14** (R-01-12) Given an anonymous check, When the DB is queried, Then no email/phone exists for it; Given "Email me the full report" with marketing box unticked, Then `consent_record` has `purpose: report_delivery` true and `purpose: marketing` false.
- **AT-01-15** (R-01-13) Given the report email, When rendered, Then it contains "Unite Group", a postal/contact line and an unsubscribe link that, when followed, sets marketing consent false without login.
- **AT-01-16** (R-01-14) Given a visit with `Referer: https://chatgpt.com/` and `?ref=FIXTUREREF`, When the visit is stored, Then `visit.ai_referrer = true` and `visit.referral_code = "FIXTUREREF"`.
- **AT-01-17** (R-01-15) Given probe evidence without a speed metric, When the explainer returns "Your site loads in 2.1 s", Then the guard rejects it and the line falls back to a fixed template.
- **AT-01-18** (R-01-19) Given Unite Group's robots.txt is changed to disallow OAI-SearchBot on a staging copy, When the weekly job runs, Then `own_robots.ok=false` and an operator alert is raised (watch it go red before trusting green).
- **AT-01-19** (R-01-20) Given one engine API errors during the weekly run, When the report is built, Then that engine's column reads "not run" for every prompt and the week-on-week diff excludes it (not reported as "lost visibility").
- **AT-01-20** (R-01-22, R-01-25) Given a drafted content fix, When the job completes, Then status is `awaiting_approval` and nothing is published until an operator approves.
- **AT-01-21** (R-01-24) Given a referral signs up, When the referral is attributed, Then reward state is `pending_human`, no payment API is called, and the landing shows "Recommended by …" only for a referrer with display consent.
- **AT-01-22** (R-01-23) Given the review-request template, When linted, Then it contains no discount/offer/payment wording (lint watched failing on a planted "10% off" template first).
- **AT-01-23** (R-01-16) Given 20 parallel checks on fixtures, When measured, Then p95 completion ≤ 60 s.

## Data contract

**Fields**

| Name | Type | Req | Source | PII |
|---|---|---|---|---|
| `visit.id` | uuid | yes | server | no |
| `visit.landing_path` | text | yes | request | no |
| `visit.utm` | jsonb {source,medium,campaign,term,content} | no | URL | no |
| `visit.referrer_host` | text | no | Referer header (host only) | no |
| `visit.ai_referrer` | bool | yes | derived | no |
| `visit.referral_code` | text | no | URL `ref` | no |
| `visit.ip_hash` | text (salted sha256, rotated daily) | yes | request | yes (pseudonymous) |
| `free_check.id` | uuid | yes | server | no |
| `free_check.input_raw` | text | yes | user | no (domain/business name; may be a sole trader's name, treat as PII if not a URL) |
| `free_check.normalised_host` | text | yes | derived | no |
| `free_check.probes[]` | jsonb [{key, status ok/failed/not_run, reason, evidence, checked_at, tool, tool_version}] | yes | workers | no |
| `free_check.score` | jsonb {ran, total, excluded[]} | yes | derived | no |
| `free_check.cost_aud` | numeric | yes | workers | no |
| `free_check.cached_from` | uuid | no | cache | no |
| `gbp_probe.place_id`, `rating`, `user_rating_count`, `primary_type` | text/num | no | Places API | no |
| `ai_probe[]` | jsonb {engine, model, prompt_id, prompt_version, answer_raw, citations[], mentioned, method:"api", asked_at} | no | engine APIs | no |
| `lead.contact_name`, `lead.email`, `lead.phone` | text | only on report/talk | user | yes |
| `consent_record` | {purpose, value, capturedAt, noticeVersion, source} | with lead | user tick | yes |
| `referral` | {code, referrer_contact_id, display_consent, reward_state: none/pending_human/approved/paid} | no | URL + CRM | yes (referrer) |
| `ai_visibility_run` | {run_id, engine, prompt_id, prompt_version, mentioned, cited_urls[], status, asked_at} | yes | weekly job | no |

Storage: on creation of a `lead`, Nexus writes a `crm_leads` row with `additional_data.discovery = {free_check_id, visit_id, referral_code}` so the spec's Request entity carries discovery provenance; `free_check` itself is not PII-bearing and is not copied into scope.

**Events**

| Event | Payload | Producer | Consumer |
|---|---|---|---|
| `discovery.visit.recorded` | visit_id, source, ai_referrer, referral_code | landing | analytics |
| `discovery.free_check.started` | free_check_id, normalised_host, cached | API | workers |
| `discovery.free_check.completed` | free_check_id, score, probe statuses (no PII) | aggregator | CJ-02, operator |
| `discovery.lead.created` | lead_id, free_check_id, consent purposes | report/talk form | CRM, CJ-02 |
| `discovery.referral.attributed` | referral_code, lead_id | CRM | founder queue |
| `visibility.weekly_report.ready` | run_id, diff summary | weekly job | operator |

**State transitions owned:** `free_check`: `queued → running → completed | partial` (partial = at least one probe `failed`/`not_run`; never relabelled completed). `referral.reward_state`: `none → pending_human` (system); `pending_human → approved → paid` (founder only). This stage writes no `fulfilment.state`; the SFC state machine begins at `requested` when CJ-03 creates the Request.

**Idempotency:** free check `free_check:<normalised_host>:<UTC date-hour bucket of 24 h window>`; events `discovery:<event>:<free_check_id>`; weekly run `ai_visibility:<ISO week>:<prompt_version>:<engine>`.

## Vendor and API specifics

- **Google Search, AI features (AI Overviews, AI Mode)** — no extra requirements or special optimisations; standard SEO and snippet eligibility apply; preview controls (`nosnippet`, `data-nosnippet`, `max-snippet`, `noindex`) limit what is shown; AI feature traffic is reported inside Search Console Performance "Web". Free-check implication: test indexability and snippet controls, not special files — https://developers.google.com/search/docs/appearance/ai-features [VERIFIED]
- **OpenAI crawlers (OAI-SearchBot, GPTBot, ChatGPT-User)** — settings are independent; opting out of OAI-SearchBot removes a site from ChatGPT search answers (navigational links may remain); robots.txt changes take about 24 hours to apply; IP ranges published at openai.com/searchbot.json. Free-check line: parse robots.txt for OAI-SearchBot separately from GPTBot — https://developers.openai.com/api/docs/bots [VERIFIED]
- **OpenAI web search tool (probe)** — responses carry `url_citation` annotations with URL, title and location, which is what the AI probe stores as citations. Per-call pricing not captured from the static page in this run; check the live pricing page before setting `FREE_CHECK_DAILY_MAX` — https://developers.openai.com/api/docs/guides/tools-web-search [VERIFIED]
- **Gemini API grounding with Google Search (probe)** — connects Gemini to real-time web content and returns verifiable sources; used as the Google-side proxy because AI Overviews/AI Mode have no public answer API. Pricing not captured in this run — https://ai.google.dev/gemini-api/docs/google-search [VERIFIED]
- **Perplexity API (probe)** — pricing page reachable but rates rendered client-side; per-request costs not confirmed — https://docs.perplexity.ai/getting-started/pricing [UNCONFIRMED]
- **Google Places API (New), dated 22/10/2026, USD per 1,000 events** — Text Search Essentials (IDs Only) has unlimited free usage; Place Details Essentials 10,000 free events/month then USD 5.00; Text Search Pro 5,000 free then USD 32.00; Place Details Pro 5,000 free then USD 17.00. Use IDs-only search then one Essentials/Pro details call. AU availability: global service — https://developers.google.com/maps/billing-and-pricing/pricing [VERIFIED]
- **Google Business Profile APIs** — require a Google Cloud project, an Organization account, an access request via the GBP API contact form and approval before enabling. Not usable for an anonymous prospect check; reserve for CJ-04 grants and Unite Group's own profile — https://developers.google.com/my-business/content/prereqs [VERIFIED]
- **GBP local ranking** — Google now describes local results as based on relevance, distance and popularity (the framework note's "prominence" wording is out of date); complete and detailed info drives relevance. Scorecard GBP line: completeness, category, review count and rating — https://support.google.com/business/answer/7091 [VERIFIED]
- **PageSpeed Insights API v5** — usable without a key, but a key is recommended for automated queries; returns Lighthouse lab data plus CrUX field data when available. Daily quota not stated on the page fetched; confirm in Cloud console and use a separate prospect key (spec §9.2) — https://developers.google.com/speed/docs/insights/v5/get-started [VERIFIED]
- **Google helpful content / E-E-A-T** — trust is the most important E-E-A-T aspect, and E-E-A-T is not a specific ranking factor; basis for R-01-05 "suggested" labelling — https://developers.google.com/search/docs/fundamentals/creating-helpful-content [VERIFIED]
- **LocalBusiness structured data** — Google uses it for knowledge panel/business details; the free check validates presence and required properties, not rich-result eligibility — https://developers.google.com/search/docs/appearance/structured-data/local-business [VERIFIED]
- **IndexNow (Bing and others)** — a key-authenticated ping (`/indexnow?url=…&key=…`) telling participating engines a URL was added, updated or deleted; key length 8–128 hex chars per the docs; free. Use on Unite Group's own publish path (R-01-21) — https://www.indexnow.org/documentation [VERIFIED]
- **Bing IndexNow page** — Bing's own description of IndexNow as a free, open-source protocol — https://www.bing.com/indexnow [VERIFIED]
- **Bing Webmaster Tools AI Performance** — reports Copilot/Bing AI citations and sampled grounding queries (public preview 10/02/2026); the official blog post did not render in this run (timeout, then a JavaScript-only shell), so this rests on the 16/10/2026 vault note [[ree-platform-facts-2025-2026]] and third-party coverage — https://blogs.bing.com/webmaster/February-2026/Introducing-AI-Performance-in-Bing-Webmaster-Tools-Public-Preview [UNCONFIRMED]
- **Bing Webmaster Guidelines** — page is a JavaScript app; nothing readable in this run — https://www.bing.com/webmasters/help/webmasters-guidelines-30fba23a [UNCONFIRMED]

## Competitor teardowns

- **HubSpot AI Search Grader** — (1) visitor enters company name, location, industry and product/service, no account; (2) HubSpot sends the brand to ChatGPT, Perplexity and Gemini; (3) returns a score out of 100 across five dimensions (sentiment 40 pts, presence quality, brand recognition, share of voice, market position) with written interpretation; (4) upsell to the paid AEO product (page states USD 50/month). It explicitly says results reflect the models' training data and it accepts competitors' brands. Copy: no-account entry and one-screen interpretation. Avoid: a single blended 100-point score built on sentiment from training data; our probe uses live web-grounded answers and shows per-engine evidence, with "could not check" excluded from totals — https://www.hubspot.com/ai-search-grader [VERIFIED]
- **Semrush free tools** — (1) choose a tool (AI Search Visibility Checker, AI Overviews checker, site audit, authority); (2) enter a domain; (3) instant partial result; (4) full data behind sign-up. Copy: "no sign-up first, account later" and splitting AI visibility into its own checker. Avoid: a catalogue of separate tools; we need one scorecard that hands straight into a conversation — https://www.semrush.com/free-tools/ [VERIFIED]
- **Insites lead-generation widget** — (1) agency embeds a branded audit form on its own site; (2) prospect enters a URL; (3) audit runs (SEO/AEO, local grid, AI visibility) and the lead arrives with the audit attached for sales. Copy: the lead record carries the audit, so the first conversation starts from evidence (our `free_check_id` on the lead). Avoid: emailing the report as the main payoff; we show it on screen first and ask for email only for the full report — https://insites.com/blog/how-agencies-use-a-free-white-label-seo-audit-tool-to-generate-leads-on-autopilot/ [VERIFIED]
- **Google review and contribution rules (as the referral/review loop's constraint)** — Google Maps removes reviews paid for directly or in kind and bans offering incentives for reviews or for removing negative reviews; replies should be conversational, not promotional. Copy: ask every delivered client for a review with a plain link. Avoid: any "refer or review for a discount" mechanic; keep referral rewards separate from reviews — https://support.google.com/contributionpolicy/answer/7400114 [VERIFIED]

## Reference implementation

- **GoogleChrome/lighthouse** — Apache-2.0, 30,923 stars, last push 21/10/2026. `core/audits/seo/is-crawlable.js` (`IsCrawlable.determineIfCrawlableForUserAgent`) combines robots meta, `X-Robots-Tag` and robots.txt via the `robots-parser` package, but its `BOT_USER_AGENTS` set is only Googlebot, bingbot, DuckDuckBot and archive.org_bot; `core/audits/seo/robots-txt.js` (`validateRobots`, `parseLine`) validates syntax. Verdict: adopt via the PageSpeed API for speed/SEO basics, and extend the crawlability check with OAI-SearchBot, PerplexityBot, ClaudeBot and Google-Extended in our own probe — https://github.com/GoogleChrome/lighthouse and https://github.com/GoogleChrome/lighthouse/blob/main/core/audits/seo/is-crawlable.js [VERIFIED]
- **samclarke/robots-parser** — MIT, 168 stars, last push 08/10/2026; the parser Lighthouse uses (`isAllowed(url, ua)`). Verdict: adopt for the Node probe's per-agent allow/deny — https://github.com/samclarke/robots-parser [VERIFIED]
- **google/robotstxt** — Apache-2.0, 3,479 stars, last push 01/04/2026; Google's own C++ matcher, `RobotsMatcher::OneAgentAllowedByRobots` in `robots.h`/`robots.cc`. Verdict: study only, use as the test oracle for edge cases (longest-match, Allow vs Disallow) in our parser tests — https://github.com/google/robotstxt and https://github.com/google/robotstxt/blob/master/robots.h [VERIFIED]
- **limelit-co/open** — Apache-2.0, 218 stars, last push 20/10/2026; Go binary. `internal/mentions/mentions.go` (`Matcher.Find`, word-bounded brand matching and `listRanks` for position in a list) and `internal/citations/citations.go` (`Classifier.Classify` sorts cited hosts into own/competitor/informational). Verdict: study for the mention/citation classifier logic of the AI probe and weekly loop; adopt as the weekly own-visibility runner only after a licence and data-flow review — https://github.com/limelit-co/open and https://github.com/limelit-co/open/blob/main/internal/mentions/mentions.go [VERIFIED]
- **harlan-zw/unlighthouse** — MIT, 4,902 stars, last push 21/10/2026; whole-site Lighthouse runs. Verdict: not for the free check (too slow, too costly); adopt for the gated full report in CJ-05 — https://github.com/harlan-zw/unlighthouse [VERIFIED]

## Failure modes

| Failure | Detection | What the client sees | Recovery | Owner |
|---|---|---|---|---|
| Target site times out or blocks our fetcher | probe `failed`, `reason: timeout/blocked` | "Could not check: your site did not respond / blocked our checker" | offer retry; full scan later after sign-up | system |
| PageSpeed quota exhausted | 429 from PSI | speed line "Could not check today" | separate prospect key; cap; retry next day | operator |
| Places key unset or billing off | 403/`REQUEST_DENIED` | GBP line "Could not check" | alert operator; never show "no profile found" | operator |
| Places ambiguous match | >1 candidate | "Which one is you?" (≤3) | owner picks | client |
| AI engine API error/rate limit | non-2xx | "Could not check AI visibility today" | excluded from score; retry in weekly job | system |
| AI API answer differs from consumer app | inherent | label "API snapshot" | wording in template | operator |
| Daily spend cap reached | counter ≥ cap | paid lines "Not run today (daily limit)" | founder may raise cap | founder |
| Bulk competitor checking / scraping abuse | IP/domain rate counters | 429 "Too many checks" | block; review | system |
| Explainer invents a metric | guard mismatch | fixed template sentence | log sample to operator | system |
| Cached result stale after client fixes site | cache hit < 24 h | date shown on scorecard | "Re-check" allowed once after 1 h | client |
| Own robots.txt regression blocks OAI-SearchBot | weekly own check red | none (internal) | revert robots.txt | operator |
| Referral reward promised automatically | `reward_state` changed by non-founder | none | refuse transition; audit | founder |
| Unsubscribe link broken | synthetic unsubscribe test fails | (risk of Spam Act breach) | block sends until fixed | operator |

## KPIs

| Metric | Definition | Target | Where measured |
|---|---|---|---|
| Free-check completion rate | completed or partial ÷ started | ≥ 95 % (assumed) | `free_check` |
| Honest-failure rate | probes `failed`/`not_run` ÷ all probes | tracked, alert if > 15 % (assumed) | `free_check.probes` |
| Check-to-conversation rate | checks followed by CJ-02 start within 24 h | ≥ 10 % (assumed; vendor figures unverified) | events |
| Check-to-lead rate | checks with `discovery.lead.created` | ≥ 15 % (assumed) | events |
| Cost per completed check | sum `cost_aud` ÷ completed | ≤ AUD 0.20 (assumed) | `free_check.cost_aud` |
| p95 time to scorecard | seconds | ≤ 60 s | timings |
| Own AI citation share | prompts where Unite Group is cited ÷ prompts run, per engine | rising 4-week trend (assumed) | `ai_visibility_run` |
| AI-referred visits | visits with `ai_referrer=true` | tracked weekly | `visit` |
| Referral-sourced leads | leads with referral_code | tracked | `referral` |
| Client metric link | trial sign-ups (RestoreAssist) or paid enrolments (CARSI) attributed first-touch to a free check run on that client's own site/campaign, when the same check is offered on their sites | candidate only, not decided | client analytics via CJ-13 |

## Australian legal specifics

- **Spam Act 2003 (ACMA):** commercial electronic messages need consent (express: form tick, website box, phone, face to face; or inferred), must identify the sender with contact details, and need an unsubscribe that is honoured within 5 working days, works for at least 30 days, costs nothing extra and needs no login — https://www.acma.gov.au/avoid-sending-spam [VERIFIED]. Applies to the report email and any follow-up.
- **Privacy Act 1988 / APPs:** APP 5 collection notice at the point email/phone is asked; APP 7 direct marketing; APP 8 if probe data or leads go to overseas processors (OpenAI, Google, Perplexity are offshore) — https://www.oaic.gov.au/privacy/australian-privacy-principles/australian-privacy-principles-quick-reference [VERIFIED]. Small-business exemption (turnover ≤ AUD 3 million) does not apply to a business that trades in personal information, i.e. provides a benefit or service to collect personal information — https://www.oaic.gov.au/privacy/privacy-guidance-for-organisations-and-government-agencies/organisations/small-business [VERIFIED]. **Counsel:** a free report given in exchange for an email may be argued to be such a benefit; treat Unite Group as APP-bound regardless.
- **Australian Consumer Law (ACCC):** the scorecard makes statements about a third party's business and Unite Group's capabilities; misleading or deceptive conduct rules apply to both. ACCC pages returned 403 in this run — **counsel** to approve templates (R-01-25) [UNCONFIRMED].
- **Fake/incentivised reviews:** Google bans incentives for reviews (verified above); ACCC guidance on fake reviews not reachable in this run [UNCONFIRMED].
- **Automated decision-making transparency (APP 1.7–1.9, from 10/12/2026):** law-firm sources only in this run; the free check makes no decision about the person, so likely out of scope — **counsel** to confirm [UNCONFIRMED].
- See [[cj-x4-privacy-consent-cost-dossier]] for the shared consent record. [INFERENCE] (pointer only; the claims are in that dossier)

## Test pack

- **Fixture sites** (served from a test host, e.g. `*.fixtures.test`, never a real business): `fixture-good` (fast, indexable, LocalBusiness JSON-LD, About/Contact/author, sitemap, robots allows all AI bots); `fixture-blocked-oai` (robots disallows OAI-SearchBot only); `fixture-nosnippet` (nosnippet + llms.txt + FAQPage); `fixture-noindex` (X-Robots-Tag noindex); `fixture-slow` (tarpit 40 s); `fixture-403` (blocks non-browser UA); `fixture-no-eeat` (no About, author, address); `fixture-2mb` (content beyond 2 MB to test truncation note).
- **Places:** a mock Places server returning 0, 1 and 3 candidates and `REQUEST_DENIED`; one live smoke against a public, consenting Unite Group-owned listing only. No real third-party listing is used in automated tests.
- **AI engines:** recorded fixture responses (with and without `url_citation` to the fixture domain), plus 429 and 500 replays; one weekly live run against Unite Group's own domain only.
- **Email:** test SMTP sink (e.g. Mailpit) to render report emails and follow unsubscribe links.
- **Synthetic personas (fictional):** "Kylie Testpersona, Fixture Plumbing, Ipswich QLD" (mobile, from Google search); "Raj Examplename, Sample Carpet Care, Gold Coast" (arrives from chatgpt.com referrer); "Morgan Fakeowner" (referred with code `FIXTUREREF`, referrer display consent false).
- **Load:** k6 or Playwright script firing 20 parallel checks across fixtures.
- **Needs a human:** template wording approval (AT-01-20/25 basis), founder approval of a referral reward, visual check of the mobile scorecard, review of the first weekly own-visibility report.

## Sources

1. https://developers.google.com/search/docs/appearance/ai-features
2. https://developers.openai.com/api/docs/bots
3. https://developers.openai.com/api/docs/guides/tools-web-search
4. https://ai.google.dev/gemini-api/docs/google-search
5. https://docs.perplexity.ai/getting-started/pricing
6. https://developers.google.com/maps/billing-and-pricing/pricing
7. https://developers.google.com/my-business/content/prereqs
8. https://support.google.com/business/answer/7091
9. https://developers.google.com/speed/docs/insights/v5/get-started
10. https://developers.google.com/search/docs/fundamentals/creating-helpful-content
11. https://developers.google.com/search/docs/appearance/structured-data/local-business
12. https://www.indexnow.org/documentation
13. https://www.bing.com/indexnow
14. https://blogs.bing.com/webmaster/February-2026/Introducing-AI-Performance-in-Bing-Webmaster-Tools-Public-Preview (did not render)
15. https://www.bing.com/webmasters/help/webmasters-guidelines-30fba23a (JavaScript only)
16. https://www.hubspot.com/ai-search-grader
17. https://www.semrush.com/free-tools/
18. https://insites.com/blog/how-agencies-use-a-free-white-label-seo-audit-tool-to-generate-leads-on-autopilot/
19. https://support.google.com/contributionpolicy/answer/7400114
20. https://www.acma.gov.au/avoid-sending-spam
21. https://www.oaic.gov.au/privacy/australian-privacy-principles/australian-privacy-principles-quick-reference
22. https://www.oaic.gov.au/privacy/privacy-guidance-for-organisations-and-government-agencies/organisations/small-business
23. https://github.com/GoogleChrome/lighthouse
24. https://github.com/GoogleChrome/lighthouse/blob/main/core/audits/seo/is-crawlable.js
25. https://github.com/samclarke/robots-parser
26. https://github.com/google/robotstxt
27. https://github.com/limelit-co/open
28. https://github.com/harlan-zw/unlighthouse

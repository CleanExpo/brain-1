---
title: "CJ-13 dossier — Reporting, support and retention"
type: dossier
stage: "13"
owner_system: "Both"
captured: "2026-10-22"
tags: [client-journey, dossier]
---

# CJ-13 dossier — Reporting, support and retention

Links: framework [[cj-13-reporting-retention]] · hub [[client-journey-map]] · gaps [[cj-gap-register]]

The framework note says what reporting, support and retention look like and who already sells them. This dossier adds what an engineer and a tester need to build the stage: numbered requirements (R-13-xx), Given/When/Then acceptance tests (AT-13-xx), a data contract that plugs into SFC v1 ([[sfc-v1-website-redesign/spec|SFC v1 spec]] §9.1: `cc_tasks`, `fulfilment.state`, `fulfilment.scope`, `checkFulfilment`, `sfc.return.v1`), per-source API facts re-read on 22/10/2026 (GSC Search Analytics, GA4 Data API, GBP Performance, GBP reviews, YouTube Analytics, Bing AI Performance), and a test pack. It builds on the measurement contract in [[ree-measurement-and-unit-economics-2026-10]] (which found that some existing Synthex reports turn missing outcomes into zeros and that GSC collection is hard-coded to `web`) and on Google OAuth verification limits in [[sfc-v1-google-oauth-gsc-ga4-verification-2026-10-22]]. Three design decisions run through it: (1) each monthly report is its own SFC job (`external_ref = "sfc:report:<submission_id>:<YYYY-MM>"`), so it inherits the state machine, checkpoints and separation of duties already specified; (2) the report's headline is the one success metric frozen in the accepted scope, compared with the baseline that CJ-05 measured; (3) a failed or missing pull is a visible `failed`/`not_connected` row, never a zero. Upstream: [[cj-12-delivery-publishing]] (CJ-13 starts on `delivery.verified`), [[cj-06-proposal-scope-agreement]] (scope), [[cj-04-access-connections]] (OAuth grants). Cross-cutting: [[cj-x1-voice-conversational-layer]] ("ask how it's going" by voice), [[cj-x2-client-portal-notifications]] (report delivery), [[cj-x4-privacy-consent-cost]] (consent register before any offer). Use: build against the Data contract, test with the Acceptance tests and Test pack; anything tagged [UNCONFIRMED] must be re-checked before it is relied on.

## Requirements

Human checkpoints are marked **[HUMAN]**. Targets marked (assumed) are starting values, not decisions.

1. **R-13-01 (MUST) Success metric frozen in scope.** Every reporting job MUST read exactly one `successMetric` {name, definition, source, unit, direction, baselineWindow} from the latest accepted `cc_tasks.metadata.fulfilment.scope` revision. This field does not exist in CJ-06 yet and must be added there (proposal). Observable: a report job for a scope with no `successMetric` fails `checkFulfilment(taskId,'admission')` with `{code:'missing_fact', reason:'successMetric'}`.
2. **R-13-02 (MUST) Baseline captured before work.** The baseline value MUST come from the CJ-05 initial review or a pre-launch pull, stored with `measured_at`, `source`, `evidence_class ∈ O|A` and the window. Observable: the report header shows "Baseline: 9 enquiries/week, 01/08–28/08/2026, GA4 key event `generate_lead`".
3. **R-13-03 (MUST) Failure is never zero.** Every source pull MUST write one `metric_snapshot` row per (client, source, metric, date) with `status ∈ ok|partial|failed|not_connected|provisional`. A `failed` or `not_connected` row has `value = null`. Observable: SQL `select count(*) from metric_snapshot where status <> 'ok' and value = 0` returns 0.
4. **R-13-04 (MUST) GSC via Search Analytics.** Pull `searchanalytics.query` daily with `webmasters.readonly` scope only, `type` per configured surface (`web` default; `image`, `video`, `news`, `discover` when relevant), `dataState: all` and paging by `startRow` until a short page. Rows on or after `first_incomplete_date` MUST be stored as `provisional`. Observable: snapshot rows for the last 2–3 days carry `provisional`.
5. **R-13-05 (MUST) GSC totals honesty.** Query-dimension rows MUST NOT be summed into property totals; totals come from a no-dimension (or date-only) request. Observable: report total clicks equal the date-only request, and a footnote says "Query rows are the top rows Google returns, not all queries".
6. **R-13-06 (MUST) GA4 via Data API.** Pull `runReport` with `analytics.readonly`, set `returnPropertyQuota: true`, store remaining tokens, and stop pulling for that property when hourly tokens fall under 20% (assumed). The client metric is a named key event (for example `generate_lead`, `sign_up`, `purchase`). Observable: `connector_health.ga4.tokens_remaining_hour` is recorded each run.
7. **R-13-07 (MUST) AI-assistant traffic as its own line.** GA4 sessions in the "AI Assistant" default channel (introduced 13/05/2026) MUST be reported separately from organic search. Observable: report row "Visits from AI assistants (ChatGPT, Gemini, Claude…)" with source "GA4 default channel group".
8. **R-13-08 (MUST) GBP Performance.** For local-SEO scopes, pull `fetchMultiDailyMetricsTimeSeries` (`business.manage`) for `CALL_CLICKS`, `WEBSITE_CLICKS`, `BUSINESS_DIRECTION_REQUESTS`, `BUSINESS_BOOKINGS`, `MESSAGING_CLICKS` and the four `BUSINESS_IMPRESSIONS_*` metrics. Until Unite Group's Cloud project has GBP API approval (quota above 0 QPM), the source MUST show `not_connected` with reason `gbp_api_not_approved`. Observable: report says "Google Business Profile data unavailable: API access pending".
9. **R-13-09 (MUST) Review trend.** For local scopes, pull GBP reviews (`accounts.locations.reviews.list`, `pageSize` ≤ 50) weekly; store `averageRating`, `totalReviewCount`, new reviews in period and reply rate. Observable: report shows "Reviews: 4.6 average (61 total), 5 new this month, 4 replied".
10. **R-13-10 (MUST) YouTube Analytics.** For video scopes, pull `reports.query` with `ids=channel==MINE` and `yt-analytics.readonly` plus `youtube.readonly`; the end date is the last day all requested metrics are available. Observable: video section shows "Data to 19/10/2026".
11. **R-13-11 (SHOULD) AI-visibility panel.** For GEO/AEO scopes, run a fixed prompt panel weekly (fixed prompts, locale en-AU, engine, three repetitions) through a tracker (bought) or our own probes; record mention and URL-citation separately; attach Bing AI Performance CSV exports (citations, cited pages, grounding queries) uploaded by an operator, because Bing offers no API. Observable: "AI answers: cited in 4 of 20 prompts (ChatGPT 2, Perplexity 1, AI Overviews 1); Bing Copilot citations 37 (CSV 20/10/2026)". Labelled "directional, not market share".
12. **R-13-12 (MUST) E-E-A-T trend from measured signals only.** The E-E-A-T line MUST list measured proxies (author pages with credentials present, About/Contact completeness, review count and rating, citations of the business by third parties) with the CJ-05 rubric version; no single "E-E-A-T score" is invented. Observable: each proxy shows `evidence_class` and date.
13. **R-13-13 (MUST) Every figure cites a snapshot.** Each number in a report MUST carry `snapshotId`s; the narrative generator receives only the report's query results and a numeric cross-check rejects any figure in the text not present in the data (±0 for counts, ±0.1 pp for percentages). Observable: a planted wrong number in the draft yields `figure_not_in_dataset` and the job goes to `uncertain`.
14. **R-13-14 (MUST) Verdict rules.** The headline verdict ∈ {moving, flat, down, withheld} MUST be computed by a versioned rule (`cj13-verdict-v1`), not by the model; `withheld` when the success-metric source is not `ok` for 80% (assumed) of days in the period. Observable: verdict and rule version printed under the headline.
15. **R-13-15 (MUST) [HUMAN] Operator review before send.** A monthly report MUST stop at `draft_ready` → `verified` until an operator approves in Nexus; `down`, `flat` and `withheld` verdicts always need review. Later guard (founder decision): auto-send `moving` when every figure passes R-13-13. Observable: `report.sent` never precedes `report.approved` in `cc_task_events`.
16. **R-13-16 (MUST) Weekly pulse.** A short weekly message (SMS, email or in-portal, via CJ-X2 routing) MUST state the success metric vs baseline, data freshness, and one note; it is a factual service message with no offer. Observable: template lint rejects price, "upgrade", "next step" or discount wording.
17. **R-13-17 (MUST) "Ask how it's going" assistant.** Text and voice questions MUST be answered only through read-only tools over `metric_snapshot` and `report` (never raw provider APIs), with figures, dates and freshness; if the relevant source is not `ok`, the answer says so. Observable: tool registry for this agent contains only `get_metric`, `get_report`, `get_connector_health`, `create_ticket`.
18. **R-13-18 (MUST) Identity before private answers.** The assistant MUST answer client metrics only to a session authenticated to that org (portal session, or CJ-X1 voice identity check). Observable: unauthenticated caller asking "how many enquiries did we get" gets "I can text a secure link to the number on file".
19. **R-13-19 (MUST) Support ticket lifecycle.** Each support request MUST become a ticket with number, class ∈ {how_to, delivered_work_bug, change_request, billing, complaint}, owner and status; `billing` and `complaint` route to a person with no AI resolution; `change_request` routes to CJ-11. Observable: ticket row with `owner_id` not null within 1 minute.
20. **R-13-20 (SHOULD) Scripted checks on bug tickets.** For `delivered_work_bug`, the agent SHOULD run scripted checks (site responds, TLS valid, test form submission reaches inbox) and attach results. Observable: ticket carries `checks[]` with pass/fail and timestamps.
21. **R-13-21 (MUST) Health score.** A versioned rule (`cj13-health-v1`) MUST compute {renew, upsell_candidate, at_risk} from metric trend, report opens, portal logins in 30 days, open ticket count and sentiment, and days to term end. Observable: `client_health` row with inputs and rule version.
22. **R-13-22 (MUST) [HUMAN] At-risk means a person.** `at_risk` MUST create an operator call task, not an automated message. Observable: no outbound `notify.*` with category `retention` for an `at_risk` client.
23. **R-13-23 (MUST) [HUMAN] Offers need consent and approval.** Any renewal or upsell message MUST be a separate commercial message (never inside a report), drawn from the catalogue and price list, sent only when `consent_current` (CJ-X4) shows marketing consent for that contact and channel, suppressed while the verdict is `down` or a complaint is open, and approved by an operator or founder if off-catalogue. Observable: `send.blocked_no_consent` when consent is absent.
24. **R-13-24 (MUST) Connector health.** A daily health check per connector MUST detect expired or revoked tokens and missing permissions; the client sees "Search Console not connected since 12/10/2026 — reconnect" and the operator gets an alert. Observable: `connector.health_failed` event within 26 h of revocation.
25. **R-13-25 (MUST) Quota and cost cap.** Pulls MUST respect published limits (GSC 1,200 QPM per site and per user; GA4 standard 200,000 core tokens/day and 40,000/hour per property; GBP 300 QPM after approval) and the AI-visibility spend cap per client-month from CJ-X4 `budgets`. Observable: a pull that would exceed the cap writes `status = failed, reason = budget_exceeded`.
26. **R-13-26 (MUST) Timeliness.** Weekly pulse delivered by Monday 10:00 AEST/AEDT; monthly report draft by the 3rd business day (assumed). Observable: p95 of `report.draft_ready` timestamps.
27. **R-13-27 (MUST) Privacy.** Support transcripts and voice recordings follow the CJ-X4 retention schedule; client metric data is org-scoped (RLS on `org_id`). Observable: cross-org read returns 0 rows.

## Acceptance tests

- **AT-13-01** (R-13-01) Given a scope revision without `successMetric`, When the monthly report job is admitted, Then `checkFulfilment` returns `{ok:false, code:'missing_fact'}` and a `cc_task_events` row records it; no report is generated.
- **AT-13-02** (R-13-02, R-13-14) Given baseline 9 enquiries/week (O, GA4) and 14/week this month with 100% `ok` days, When the report is built, Then the headline reads "Moving: 14 enquiries a week vs 9 before launch" and shows `cj13-verdict-v1`.
- **AT-13-03** (R-13-03, R-13-24) Given the GSC token was revoked on 12/10/2026, When the daily pull runs, Then a `metric_snapshot` row has `status='failed'`, `value=null`, `reason='invalid_grant'`, the client report shows "Search Console not connected since 12/10/2026", and no chart point is drawn at 0.
- **AT-13-04** (R-13-04) Given GSC returns `first_incomplete_date = 2026-10-20`, When stored, Then rows dated 20/10 and 21/10 are `provisional` and the chart marks them with a dashed segment and "provisional" label.
- **AT-13-05** (R-13-05) Given 25,000 query rows and a date-only total of 1,240 clicks, When the report totals clicks, Then it shows 1,240 and not the sum of query rows.
- **AT-13-06** (R-13-06, R-13-25) Given a GA4 response with hourly tokens remaining at 15%, When the next property pull is scheduled, Then it is deferred to the next hour and `connector_health` records `quota_deferred`.
- **AT-13-07** (R-13-07) Given GA4 sessions with medium `ai-assistant`, When the report renders, Then "Visits from AI assistants" is a separate line and is not counted in "Organic search".
- **AT-13-08** (R-13-08) Given the GBP API quota for the project is 0 QPM, When a local-SEO report runs, Then the GBP section reads "Google Business Profile data unavailable: API access pending" and the verdict uses only the success-metric source.
- **AT-13-09** (R-13-09) Given a location with 61 reviews and pages of 50, When reviews are pulled, Then two pages are fetched using `nextPageToken` and `totalReviewCount = 61` is stored.
- **AT-13-10** (R-13-11) Given a Bing AI Performance CSV uploaded on 20/10/2026, When the AI-visibility panel renders, Then it shows citations with "Source: Bing Webmaster Tools export 20/10/2026 (preview; no clicks reported)".
- **AT-13-11** (R-13-13) Given a draft narrative saying "enquiries doubled" while data shows +55%, When the cross-check runs, Then the job moves to `uncertain` with `figure_not_in_dataset` and the operator queue shows the sentence.
- **AT-13-12** (R-13-14, R-13-15) Given 60% `ok` days for the success-metric source, When the verdict runs, Then it is `withheld` ("Can't measure enquiries reliably yet") and the report requires operator approval.
- **AT-13-13** (R-13-15) Given a `moving` report at `draft_ready`, When no operator approves, Then no `report.sent` event exists after 72 h and the operator gets a reminder.
- **AT-13-14** (R-13-16) Given a weekly template containing "upgrade to monthly SEO for $990", When the template is saved, Then lint fails with `commercial_content_in_service_message`.
- **AT-13-15** (R-13-17, R-13-18) Given an authenticated portal session, When the client asks "How's my site doing?", Then the reply contains the success metric, period, baseline and "Google numbers up to 19/10/2026"; Given an unauthenticated phone caller, Then it offers a secure link and reveals no figures.
- **AT-13-16** (R-13-17) Given GA4 status `failed` for 5 days, When asked "How many enquiries this week?", Then the answer is "I can't see enquiries since 17/10/2026 because Google Analytics isn't connected" and a ticket is offered.
- **AT-13-17** (R-13-19, R-13-20) Given "the form on my site isn't sending emails", When the ticket is created, Then class `delivered_work_bug`, a number is read back, scripted form test runs and `checks[]` records the result.
- **AT-13-18** (R-13-19) Given "I want a refund", When classified, Then class `billing`, owner = operator, and the AI response is only acknowledgement plus ticket number.
- **AT-13-19** (R-13-21, R-13-22) Given no report opens for 60 days and verdict `flat`, When health runs, Then `at_risk` and an operator call task exists; no retention email is queued.
- **AT-13-20** (R-13-23) Given `upsell_candidate` and no marketing consent row for the contact, When an offer is queued, Then `send.blocked_no_consent` is recorded and nothing is sent.
- **AT-13-21** (R-13-23) Given consent present but an open complaint ticket, When an offer is queued, Then it is suppressed with `suppressed_open_complaint`.
- **AT-13-22** (R-13-27) Given client A's session, When it requests client B's `metric_snapshot`, Then 0 rows (RLS) and an audit event.
- **AT-13-23** (R-13-26) Given 10 seeded clients, When the Monday job runs, Then all 10 pulses are sent or explicitly `failed` with reason by 10:00 local.

## Data contract

**Reporting job (reuses SFC v1).** One `cc_tasks` row per client per period: `external_ref = "sfc:report:<submission_id>:<YYYY-MM>"` (monthly) or `...:<YYYY-Www>` (weekly). `fulfilment.state` path: `requested` → `admitted` → `handed_off` (Synthex builds) → `draft_ready` → `verified` (operator, R-13-15) → `delivered` (sent). Side states as in §9.1; `uncertain` for a cross-check failure; `paused` when the success-metric source is `not_connected`. Synthex returns drafts in `sfc.return.v1` with `artifacts[] = [{ref:'report.pdf', sha256}, {ref:'report.json', sha256}]`. Separation of duties: the generator never writes `verified`.

**Idempotency keys.** Report job: `externalRef#scopeRevision#periodStart`. Snapshot: `(org_id, source, property_id, metric, dimension_hash, date)` upsert where a later `ok` replaces `provisional` or `failed`, never the reverse. Ticket: `channel#provider_message_id`. Offer: `contact_id#offer_code#yyyymm`.

| Field | Type | Req | Source | PII |
|---|---|---|---|---|
| `fulfilment.scope.successMetric` {name, definition, source, unit, direction, baselineWindow} | object | yes | CJ-06 accepted scope (new field) | no |
| `baseline` {value, window, measured_at, source, evidence_class} | object | yes | CJ-05 review or pre-launch pull | no |
| `metric_snapshot.org_id` | uuid | yes | Nexus org | no |
| `metric_snapshot.source` | enum gsc, ga4, gbp_perf, gbp_reviews, yt_analytics, bing_ai_csv, ai_panel, nexus_events | yes | connector | no |
| `metric_snapshot.property_id` | text (GSC siteUrl, GA4 property, GBP location, YT channel) | yes | CJ-04 grant | no |
| `metric_snapshot.metric`, `dimension_hash`, `date` | text, text, date | yes | connector | no |
| `metric_snapshot.value` | numeric, null when not ok | no | connector | no |
| `metric_snapshot.status` | enum ok, partial, failed, not_connected, provisional | yes | connector | no |
| `metric_snapshot.reason`, `pulled_at`, `api_version` | text, timestamptz, text | yes | connector | no |
| `report` {id, job_id, period, verdict, verdict_rule, figures[{label, value, snapshotIds[]}], narrative, approved_by, sent_at, opened_at} | row | yes | Synthex draft, Nexus approval | no (approved_by is staff) |
| `ai_panel_run` {prompt_id, engine, locale, rep, mentioned, cited_url, captured_at, tool} | row | for GEO scopes | tracker or probe | no |
| `ticket` {id, org_id, contact_id, channel, class, owner_id, status, checks[], transcript_ref} | row | yes | Nexus support | yes (contact, transcript) |
| `client_health` {org_id, score, label, inputs{}, rule_version, computed_at} | row | yes | Nexus | no |
| `offer` {contact_id, offer_code, catalogue_version, consent_check_id, approved_by, sent_at} | row | when offering | Nexus | yes |

**Events.** In: `delivery.verified` (CJ-12, Synthex → Nexus) starts measuring; `scope.revision.accepted` (CJ-06) changes `successMetric`; `consent.granted`/`consent.withdrawn`/`unsubscribe.received` (CJ-X4). Out: `metric.pull.completed` {source, property, rows, status}; `connector.health_failed` {source, reason} (Synthex → Nexus operator queue); `report.draft_ready` {jobId, verdict, artifacts[]} (Synthex → Nexus via `sfc.return.v1`); `report.approved` {jobId, approver} and `report.sent` {jobId, channel} (Nexus); `report.opened` {jobId, at} (portal/email pixel-free link click, Nexus); `assistant.answered` {sessionId, toolCalls[], freshness} (Nexus); `ticket.created`/`ticket.resolved` (Nexus); `health.computed` {label} (Nexus); `offer.queued`, `send.blocked_no_consent`, `offer.sent` (Nexus).

## Vendor and API specifics

Prices are as displayed on 22/10/2026; USD unless stated.

- **Google Search Console API — limits** — per site 1,200 QPM, per user 1,200 QPM across sites, per project 40,000 QPM and 30,000,000 QPD; separate load quota in 10-minute and daily windows that grows with date range and page/query grouping; page last updated 28/08/2025. Free. Design: pull yesterday plus a 3-day overlap daily, never full-history re-pulls — https://developers.google.com/webmaster-tools/limits [VERIFIED]
- **Search Analytics `searchanalytics.query`** — scopes `webmasters.readonly` or `webmasters`; `rowLimit` 1–25,000 (default 1,000) with `startRow` paging; `dataState` `final` (default), `all`, `hourly_all`; `type` values web, discover, googleNews, news, image, video (no AI-feature type); `first_incomplete_date` metadata when `dataState=all` and grouped by date. AI Overviews/AI Mode impressions are inside `web` totals, not a separate API type — https://developers.google.com/webmaster-tools/v1/searchanalytics/query [VERIFIED]
- **Google Search docs — AI features** — AI Overviews and AI Mode traffic is reported within the Performance report's "Web" search type; no separate filter is described on this page (updated 10/12/2025) — https://developers.google.com/search/docs/appearance/ai-features [VERIFIED]
- **Search Console generative-AI performance report (June 2026)** — announced on the Search Central blog; only the title loaded in this run, so contents and any API support are not confirmed; treat as UI-only until an API type appears — https://developers.google.com/search/blog/2026/06/gen-ai-performance-reports [UNCONFIRMED]
- **GA4 Data API quotas** — standard property: 200,000 core tokens/day, 40,000/hour, 10 concurrent core requests (360: 2,000,000 / 400,000 / 50); daily quotas reset at midnight Pacific; page updated 20/10/2026. Free — https://developers.google.com/analytics/devguides/reporting/data/v1/quotas [VERIFIED]
- **GA4 AI Assistant channel** — changelog 13/05/2026: referrers matching a recognised AI assistant get medium `ai-assistant` and the "AI Assistant" default channel group — https://support.google.com/analytics/answer/9164320?hl=en [VERIFIED]
- **GBP API access gate** — profile verified and active 60+ days, business has a website, apply via the "Application for Basic API Access" form from an owner/manager email with the Cloud project number; quota 0 QPM = not approved, 300 QPM = approved (updated 28/08/2026). This is a founder-run, one-off gate — https://developers.google.com/my-business/content/prereqs [VERIFIED]
- **GBP Performance API `fetchMultiDailyMetricsTimeSeries` / DailyMetric** — scope `business.manage`; daily values per metric; metrics include `BUSINESS_IMPRESSIONS_DESKTOP_MAPS/SEARCH`, `BUSINESS_IMPRESSIONS_MOBILE_MAPS/SEARCH`, `BUSINESS_DIRECTION_REQUESTS`, `CALL_CLICKS`, `WEBSITE_CLICKS`, `MESSAGING_CLICKS`, `BUSINESS_BOOKINGS`, `BUSINESS_FOOD_MENU_CLICKS` (`BUSINESS_CONVERSATIONS` and `BUSINESS_FOOD_ORDERS` deprecated). `CALL_CLICKS` is a tap on "call", not an answered call — https://developers.google.com/my-business/reference/performance/rest/v1/DailyMetric [VERIFIED]
- **GBP reviews `accounts.locations.reviews.list` (v4)** — returns `reviews[]`, `averageRating`, `totalReviewCount`, `nextPageToken`; `pageSize` max 50; scope `business.manage` (updated 07/04/2026) — https://developers.google.com/my-business/reference/rest/v4/accounts.locations.reviews/list [VERIFIED]
- **YouTube Analytics `reports.query`** — scopes `yt-analytics.readonly` (plus `youtube.readonly` now required for this method); `ids=channel==MINE`; required `startDate`, `endDate`, `metrics`; data only to the last day all requested metrics are available; quota not stated on this page (updated 15/10/2026) — https://developers.google.com/youtube/analytics/reference/reports/query [VERIFIED]
- **Bing Webmaster Tools AI Performance (public preview, 10/02/2026)** — citations, average cited pages per day, per-URL citations and sampled grounding queries across Copilot, Bing AI summaries and select partners; the announcement mentions neither API nor export — https://blogs.bing.com/webmaster/2026/2/Introducing-AI-Performance-in-Bing-Webmaster-Tools-Public-Preview/ [VERIFIED]
- **Bing AI Performance, later coverage** — Practical Ecommerce (22/06/2026): grounding queries with intent/topic and citation share, pages view, sortable and exportable; no clicks or views for cited pages. Plan an operator CSV upload — https://www.practicalecommerce.com/bings-improved-ai-performance-section [VERIFIED]
- **OpenAI crawlers** — OAI-SearchBot surfaces sites in ChatGPT search (opting out removes a site from ChatGPT search answers); GPTBot is training; ChatGPT-User is user-initiated. The CJ-05/CJ-13 robots check must report OAI-SearchBot access separately from GPTBot. The page does not mention `utm_source=chatgpt.com` — https://developers.openai.com/api/docs/bots [VERIFIED]
- **Otterly.AI (AI-visibility tracker)** — Lite USD 29/month for 15 prompts, Standard 189 for 100, Premium 489 for 400; tracks ChatGPT, Google AI Overviews, Perplexity and Copilot daily; Claude, AI Mode and Gemini are add-ons; the page also showed a second, lower price set (25/160/422), so confirm before buying — https://otterly.ai/pricing [VERIFIED]
- **Peec AI** — plans Starter/Pro/Advanced/Enterprise but no prices on the public page at fetch; names ChatGPT, Perplexity and Gemini — https://peec.ai/pricing [UNCONFIRMED]

## Competitor teardowns

- **AgencyAnalytics** — Agency connects each client's sources once; reports and dashboards refresh automatically; the client logs into a white-labelled portal on the agency's custom domain with unlimited client users and custom permissions; AgencyAI adds insights, "Ask AI", AI summaries and metric insights, plus MCP access for ChatGPT and Claude; AI Tracker (AI-visibility, beta) is an add-on at USD 20.83/month per 250 credits and rank tracking USD 41.67 per 500 keywords (annual billing). Core plan USD 20 per client per month billed annually; AUD billing offered; 14-day trial. Copy: per-client price makes cost scale with clients, and the client portal plus "Ask AI" is exactly our report-plus-assistant pairing. Avoid: AI summaries that are not checked against the numbers; our R-13-13 cross-check is the difference — https://agencyanalytics.com/pricing [VERIFIED]
- **Databox** — User connects sources (Free: 3; Analyst: 5; Team Core: 10; Team Scale: 30), builds goal-tracked dashboards, and asks "Genie" (AI analyst) questions in-app or in Slack; credits are shared monthly; paid plans sync hourly at most, 15-minute sync is an add-on; Agency from USD 79/month annual plus account packs (USD 20 each), white-label an extra USD 80/month. The FAQ on the same page shows higher prices (Team Core 249, Agency 99) than the price table, so quote neither without checking. Copy: the "ask your data" interface sitting on a governed metric layer. Avoid: per-credit AI pricing for a client-facing assistant, which makes a chatty client a cost risk; we cap per client-month instead — https://databox.com/pricing [VERIFIED]
- **Whatagraph** — Credits = connected data accounts (Max starts at 50 credits from EUR 999/month annual); "IQ Agents" set up sources, build blends and ship reports; white-label reports, KPI overviews with alerts; unlimited users and reports. Copy: "define each metric once" (blends) so the weekly pulse, monthly report and assistant all read the same figure. Avoid: entry price far above our scale (two-person business, a handful of clients) — https://whatagraph.com/pricing [VERIFIED]
- **Otterly.AI** — The user enters prompts that matter (for example "best carpet cleaner Brisbane"); Otterly runs them daily on four engines and reports brand mentions, URL citations and share against competitors. Copy: fixed prompt panel with daily runs, and separate "mentioned" vs "cited URL". Avoid: treating a panel of 15–100 prompts as market share; we label it directional (R-13-11) — https://otterly.ai/pricing [VERIFIED]

## Reference implementation

- **googleanalytics/google-analytics-mcp** — Apache-2.0, 3,530 stars, last push 21/10/2026. `analytics_mcp/tools/reporting/core.py` `run_report()` builds a `data_v1beta.RunReportRequest` and exposes `return_property_quota` so the caller sees token use (our R-13-06); `analytics_mcp/tools/client.py` defaults to the `analytics.readonly` scope and only asks for edit scope when `set_allow_write(True)` is called — the right default for a read-only "ask my data" tool. Files: https://github.com/googleanalytics/google-analytics-mcp/blob/main/analytics_mcp/tools/reporting/core.py. Verdict: adopt the read-only pattern and quota handling; study for tool schemas — https://github.com/googleanalytics/google-analytics-mcp [VERIFIED]
- **AminForou/mcp-gsc** — MIT, 2,007 stars, last push 15/09/2026. `gsc_server.py` `get_advanced_search_analytics()` caps `rowLimit` at 25,000, passes a configurable `dataState`, and returns `next_start_row` for paging; `get_performance_overview()` does a date-only request for totals. But `SCOPES = ["https://www.googleapis.com/auth/webmasters"]` (write) and it ships `add_site`/`delete_site` tools. File: https://github.com/AminForou/mcp-gsc/blob/main/gsc_server.py. Verdict: study only (paging and totals logic); never expose its write tools to a client-facing agent — https://github.com/AminForou/mcp-gsc [VERIFIED]
- **chatwoot/chatwoot** — licence NOASSERTION (MIT core, separate licence for `enterprise/`), 38,070 stars, last push 21/10/2026, default branch `develop`. The Captain AI agent's human hand-off is `enterprise/lib/captain/tools/handoff_tool.rb`, and its tools live under `enterprise/app/services/captain/tools/` (for example `search_documentation_service.rb`) — so the AI-agent parts are not MIT. File: https://github.com/chatwoot/chatwoot/blob/develop/enterprise/lib/captain/tools/handoff_tool.rb. Verdict: study only for the hand-off pattern; if adopted as the support desk, use the MIT core and keep our own agent — https://github.com/chatwoot/chatwoot [VERIFIED]
- **evidence-dev/evidence** — MIT, 7,045 stars, last push 21/10/2026; reports as SQL plus markdown. Source files were not opened in this run; listed as a candidate renderer for versioned, source-cited reports. Verdict: study only — https://github.com/evidence-dev/evidence [VERIFIED]

## Failure modes

| Failure | Detection | What the client sees | Recovery | Owner |
|---|---|---|---|---|
| OAuth token revoked/expired (incl. 7-day Testing-mode refresh tokens) | `invalid_grant` on pull; daily health check | "Search Console not connected since 12/10/2026 — reconnect" | One-tap reconnect link (CJ-04); back-fill on reconnect | Client reconnects; operator alerted |
| GBP API not approved (0 QPM) | quota read at startup | "Google Business Profile data unavailable: API access pending" | Founder submits access application | Founder |
| Fake zero from a failed pull | R-13-03 SQL check in CI and nightly | Nothing wrong (blocked before send) | Fix connector; re-run | Synthex engineer |
| GSC recent days change | `first_incomplete_date` | Dashed "provisional" segment | Overwrite with `final` later | Automatic |
| Summing query rows as totals | AT-13-05 | Wrong totals (if undetected) | Use date-only totals | Synthex engineer |
| GA4 quota exhausted | `propertyQuota` remaining | "Data to 20/10, refreshing" | Defer to next hour/day | Automatic |
| GA4 key event missing or renamed | 0 events and event absent from metadata | Verdict withheld: "can't measure enquiries yet" | Operator fixes tagging (scope change if outside scope) | Operator |
| Narrative cites a figure not in data | R-13-13 cross-check | Nothing (held) | Regenerate or operator edits | Operator |
| Wrong verdict sent | Complaint or operator review | Correction notice with reason | Retract, re-issue, log | Founder |
| AI panel engine changes UI/API | Run error rate above 20% | "AI answers: not measured this week" | Switch tracker or probe | Operator |
| Assistant asked by unverified caller | No session/identity | Offer of secure link | CJ-X1 verification | Automatic |
| Offer sent without consent | `send.blocked_no_consent` absent in audit | Unwanted marketing (if undetected) | Stop sends, apologise, review | Founder |
| Ticket unowned | `owner_id` null after 1 min | "We've got it, ticket 1042" but no follow-up | Auto-assign operator; SLA alert | Operator |

## KPIs

| Metric | Definition | Target | Where measured |
|---|---|---|---|
| Client metric vs baseline | success metric this period ÷ baseline (for CARSI candidate: paid enrolments; RestoreAssist candidate: trial sign-ups; not decided) | above 1.0 by month 3 (assumed) | `metric_snapshot` (source per `successMetric`, for example the business's own enrolment/trial counter as `nexus_events`) |
| Report traceability | figures with ≥1 `snapshotId` ÷ all figures | 100% | `report.figures` |
| Fake-zero count | rows with `status <> 'ok'` and `value = 0` | 0 | SQL check |
| Data coverage | `ok` source-days ÷ expected source-days per report | at least 90% (assumed) | `metric_snapshot` |
| Report open rate | `report.opened` within 7 days ÷ `report.sent` | at least 60% (assumed) | portal/link events |
| Verdict accuracy | operator edits to verdict ÷ reports reviewed | under 5% (assumed) | `report.approved` diffs |
| Assistant grounded-answer rate | answers whose figures all match a snapshot ÷ answers | 100% on eval set | `assistant.answered` + eval |
| Ticket first response | median time to first reply | under 5 min (assumed) | `ticket` |
| Ticket resolution | median time to resolved, by class | how-to under 1 h; bug under 1 business day (assumed) | `ticket` |
| Net revenue retention | renewals + upsells ÷ starting recurring revenue | at least 100% (assumed) | Nexus billing |
| At-risk call coverage | `at_risk` clients called within 5 business days | 100% | operator tasks |

## Australian legal specifics

Not legal advice; items marked "counsel" need a lawyer's view.

- **Spam Act 2003 and Spam Regulations (ACMA).** Commercial electronic messages need consent (express preferred; inferred only within a provable, related relationship), accurate sender identification (legal name or name plus ABN, valid 30 days), and a functional unsubscribe that is honoured within 5 working days, costs nothing extra, and does not require logging in — https://www.acma.gov.au/avoid-sending-spam. ACMA notes alphanumeric SMS headers generally cannot receive replies, so "Reply STOP" does not work from a branded sender ID. A message is commercial if any purpose is to offer or promote goods or services (s 6). The "designated commercial electronic message" exemption covers messages of "no more than factual information" plus the authoriser's name, logo and contact details (Sch 1 cl 2; read from a 2016 compilation: https://www.legislation.gov.au/C2004A01214/2016-03-10/2016-03-10/text/original/epub/OEBPS/document_1/document_1.html). Design rule: reports and weekly pulses carry no offer; any "next step … here's the cost" goes as a separate consented message (R-13-16, R-13-23). Search results describe ACMA treating largely factual messages with a marketing purpose as commercial (Commonwealth Bank, Ticketek reports) but those reports were not opened in this run: counsel to confirm the boundary for "what we'll do next" wording. [UNCONFIRMED] (ACMA page timed out on 22/10/2026; the Act was read from a 2016 compilation, not the current one)
- **Australian Consumer Law (Competition and Consumer Act 2010, Sch 2) s 18 misleading or deceptive conduct.** A results claim ("your enquiries doubled") is a representation; R-13-13/14/15 exist for this. accc.gov.au refused scripted fetches in prior research ([[sfc-v1-au-privacy-spam-acl-obligations-2026-10-22]]); counsel to confirm. [UNCONFIRMED] (no primary source read)
- **Privacy Act 1988 / APPs.** Support tickets, call recordings and contact details are personal information; APP 11 security and destruction, APP 6 use limited to purpose, APP 8 for overseas AI processors (OpenAI/Anthropic/Google are offshore). From 10/12/2026 the privacy policy must describe automated decisions that use personal information (the health score feeds which clients are offered what — classify it in the CJ-X4 `automated_decisions` inventory). See [[sfc-v1-au-privacy-spam-acl-obligations-2026-10-22]] and [[cj-x4-privacy-consent-cost]]. [UNCONFIRMED] (no source fetched this run; relies on the linked vault notes)
- **Platform terms.** Google API Services User Data Policy and the GBP API access terms govern use of client data pulled via OAuth (counsel/founder to read before production; not fetched in this run). [UNCONFIRMED] (not fetched)

## Test pack

- **Environments.** Nexus staging with seeded org A and org B; Synthex staging worker; a Google Cloud project in OAuth "Testing" status (refresh tokens expire in 7 days, which itself exercises AT-13-03) with Unite Group staff accounts as test users.
- **Test site.** A Unite-Group-owned test domain verified in GSC (Domain property), with GA4 property (standard), key event `generate_lead` firing from a test form, and at least 4 weeks of synthetic traffic generated by staff visits (no bought traffic). Must contain a contact form whose submissions reach a test inbox (AT-13-17).
- **Test GBP.** A Unite Group-owned profile verified 60+ days with a website (prerequisite for API access); if not approved, AT-13-08 runs in its "pending" branch only. Reviews: none can be faked; AT-13-09 uses a recorded fixture of a `reviews.list` response with 61 reviews across two pages.
- **Test YouTube channel.** Unite Group-owned channel with at least 3 uploaded videos (real owned footage only) and 28 days of history.
- **AI panel fixtures.** 20 fixed prompts in en-AU about the fictional test business; recorded tracker outputs for regression; a Bing AI Performance CSV export from the test site (or a schema-faithful synthetic CSV labelled synthetic).
- **Seeded records.** `fulfilment.scope` revisions with and without `successMetric`; baseline rows (O and A); `metric_snapshot` series covering ok, provisional, failed (`invalid_grant`), not_connected (`gbp_api_not_approved`), budget_exceeded; `consent_records` (granted; granted then withdrawn; none); one open complaint ticket; client_health inputs for each label.
- **Phone.** A test Australian number on the CJ-X1 voice stack for AT-13-15 (unauthenticated branch).
- **Synthetic personas (fictional).** "Harbourside Carpet Co" (Brisbane, local SEO, success metric = website enquiries; owner persona "Mia Tran", test mobile from the provider's test range); "Southern Cross Training Academy" (online course, success metric = paid enrolments, mirrors the CARSI candidate); "FloodFix Pro" (SaaS trial, success metric = trial sign-ups, mirrors the RestoreAssist candidate).
- **Needs a human.** AT-13-12/13 (operator approval), AT-13-18 (refund routing judgement), AT-13-19 (operator call), GBP API application (founder), any verdict wording review.

## Sources

1. https://developers.google.com/webmaster-tools/limits
2. https://developers.google.com/webmaster-tools/v1/searchanalytics/query
3. https://developers.google.com/search/docs/appearance/ai-features
4. https://developers.google.com/search/blog/2026/06/gen-ai-performance-reports
5. https://developers.google.com/analytics/devguides/reporting/data/v1/quotas
6. https://support.google.com/analytics/answer/9164320?hl=en
7. https://developers.google.com/my-business/content/prereqs
8. https://developers.google.com/my-business/reference/performance/rest/v1/locations/fetchMultiDailyMetricsTimeSeries
9. https://developers.google.com/my-business/reference/performance/rest/v1/DailyMetric
10. https://developers.google.com/my-business/reference/rest/v4/accounts.locations.reviews/list
11. https://developers.google.com/youtube/analytics/reference/reports/query
12. https://blogs.bing.com/webmaster/2026/2/Introducing-AI-Performance-in-Bing-Webmaster-Tools-Public-Preview/
13. https://www.practicalecommerce.com/bings-improved-ai-performance-section
14. https://developers.openai.com/api/docs/bots
15. https://otterly.ai/pricing
16. https://peec.ai/pricing
17. https://agencyanalytics.com/pricing
18. https://databox.com/pricing
19. https://whatagraph.com/pricing
20. https://github.com/googleanalytics/google-analytics-mcp
21. https://github.com/AminForou/mcp-gsc
22. https://github.com/chatwoot/chatwoot
23. https://github.com/evidence-dev/evidence
24. https://www.acma.gov.au/avoid-sending-spam
25. https://www.legislation.gov.au/C2004A01214/2016-03-10/2016-03-10/text/original/epub/OEBPS/document_1/document_1.html
26. https://github.com/googleanalytics/google-analytics-mcp/blob/main/analytics_mcp/tools/reporting/core.py
27. https://github.com/AminForou/mcp-gsc/blob/main/gsc_server.py
28. https://github.com/chatwoot/chatwoot/blob/develop/enterprise/lib/captain/tools/handoff_tool.rb

---
title: "SL-14 — Analytics and attribution"
type: service
service: "analytics-attribution"
captured: "2026-10-22"
tags: [service-library, analytics-attribution]
---

# SL-14 — Analytics and attribution

Links: [[service-library]] · [[client-journey-map]] · related services [[sl-01-technical-seo]] · [[sl-06-geo-aeo-ai-search]] · [[sl-11-paid-media]] · [[sl-13-cro-landing-pages]] · [[sl-16-website-design-build]]

Analytics and attribution is the measurement layer under every other service: GA4 with the right key events, consent mode v2, Search Console, consistent UTMs, call tracking for phone-led businesses, a way to see referrals from AI answers, and one dashboard per business. Without it no other service can prove it moved anything, and the "honest status" rule (a failed read never looks like zero) has nothing to stand on. Candidate client metrics: CARSI paid enrolments (GA4 `purchase` or enrolment key event), RestoreAssist trial sign-ups (`sign_up`), phone calls and bookings for DR, NRPG and CCW (call-tracking and `generate_lead` events). Prior vault leads (Tier 3, not proof): [[aeo-guide-zapier-growth-nextnewthing-2026-10-22-ingest]] recommends adding "an AI tool" to "how did you hear about us?" and baselining AI mentions.

## What good looks like
- **Recommended events, not invented names.** GA4 recommends predefined events (`sign_up`, `purchase`, `generate_lead`, `qualify_lead`, `begin_checkout`) that "require additional context to be meaningful"; use them with their prescribed parameters and mark the business outcome as the key event. In practice: CARSI enrolment = `purchase`, RestoreAssist trial = `sign_up`, quote form = `generate_lead` — https://support.google.com/analytics/answer/9267735 [VERIFIED]
- **Consent mode v2 is implemented, not just a banner.** v2 adds `ad_user_data` and `ad_personalization` alongside `ad_storage` and `analytics_storage`; defaults are set before tags fire and updated on the user's choice. Basic vs advanced is a documented choice per business — https://developers.google.com/tag-platform/security/guides/consent [VERIFIED]
- **Attribution uses GA4's current models.** GA4 offers data-driven, paid and organic last click, and Google paid channels last click; first click, linear, time decay and position-based "are no longer available as of November 2023". Synthex reports use data-driven and always state the model used — https://support.google.com/analytics/answer/10596866 [VERIFIED]
- **One UTM convention, lower-case, applied everywhere.** Google says consistent tagging "prevents traffic from being categorized incorrectly" in Default Channel Groups; good = a written source/medium/campaign dictionary that maps every Synthex channel to a GA4 default channel — https://support.google.com/analytics/answer/10917952 [VERIFIED]
- **Search Console verified for every domain** and linked to GA4; its Performance report "shows how much traffic you're getting from Google Search" by query, page and country — https://developers.google.com/search/docs/monitor-debug/search-console-start [VERIFIED]
- **AI Overviews / AI Mode traffic is read from Search Console**, where it is "included in the overall search traffic" under the Web search type; there is no separate AI filter, so AI-feature impact is inferred from query and page trends, never claimed as an isolated number — https://developers.google.com/search/docs/appearance/ai-features [VERIFIED]
- **ChatGPT referrals are segmented** using `utm_source=chatgpt.com` and the chatgpt.com referrer, plus perplexity.ai, claude.ai, copilot.microsoft.com and gemini.google.com referrers in a custom "AI assistants" channel group. OpenAI's publisher FAQ reportedly says the parameter is added automatically; the page returned 403 this run, and in-app clicks can still arrive as direct — https://help.openai.com/en/articles/12627856-publishers-and-developers-faq [UNCONFIRMED]
- **Server-side tagging only where it earns its cost.** A server container lets you "measure user activity wherever it happens" and keeps data on a server you control, hosted on a first-party subdomain (Cloud Run recommended); it is hosting you pay for and maintain — https://developers.google.com/tag-platform/tag-manager/server-side/intro [VERIFIED]
- **Calls are conversions.** Google Ads counts calls from ads and website calls (number shown on site or click-to-call) above a minimum duration; GBP call history can feed "Calls from ads". Call recording-based quality scoring applies only to US/Canada calls, so AU uses duration — https://support.google.com/google-ads/answer/6095882 [VERIFIED]
- **Australian call tracking is per-session** (dynamic number insertion) with GA4/Google Ads integration, so a call can be tied to a source — e.g. Jet Interactive sells "Dynamic numbers (session tracking)" and 1300/1800/local/mobile numbers — https://jetinteractive.com.au/inbound-numbers-pricing/ [VERIFIED]
- **Personal information is handled under the APPs.** "There are 13 Australian Privacy Principles"; analytics user IDs, call recordings and CRM joins are personal information for organisations covered by the Privacy Act — https://www.oaic.gov.au/privacy/australian-privacy-principles [VERIFIED]
- **Dashboards are no-cost and sourced.** Google says "Data Studio is a no-cost tool" (the product formerly Looker Studio); each tile names its source and shows "not connected" rather than zero when a feed fails — https://docs.cloud.google.com/looker/docs/studio [VERIFIED]
- **API reads stay inside quota.** GA4 Data API: 200,000 core tokens per property per day and 40,000 per hour on standard properties, "refreshed at midnight Pacific Standard Time"; Search Console Search Analytics is "limited by short-term (10 minutes) and long-term (1 day) load quota" — https://developers.google.com/analytics/devguides/reporting/data/v1/quotas [VERIFIED]

## How Synthex produces it
1. **Intake ([[cj-04-access-connections]]):** client grants GA4, GSC, GBP and Google Ads access from one link. Agent records property IDs, measurement IDs and which consent platform is live.
2. **Audit ([[cj-05-analysis-initial-review]]):** agent crawls the site and the GA4 Admin API: are key events defined, is consent mode v2 sending the four parameters (check `gcs`/`gcd` on hits), are UTMs consistent (list of distinct `utm_source` values in the last 90 days), is GSC linked, is there a call-tracking number. Output: a measurement gap list with each item PASS / FAIL / NOT-READ.
3. **Measurement plan:** the `marketing-analytics-attribution` skill (~/.claude/skills) writes the UTM dictionary, key-event map and dashboard spec before any campaign. Synthex skills `performance-attribution-lead` (structured metric blocks, gate-state per metric) and `analytics-lead` (narrative "do X because Y") consume it. `google-search-console` skill handles GSC pulls.
4. **Build ([[cj-09-production]]):** GTM container changes or code tags (Next.js sites built under [[sl-16-website-design-build]] get `gtag` + consent defaults in the layout), custom "AI assistants" channel group, call-tracking DNI snippet, GA4 ↔ Google Ads linking.
5. **QA ([[cj-10-quality-assurance]]):** headless browser fires each key event in GA4 DebugView/Realtime; consent denied path is tested.
6. **Reporting ([[cj-13-reporting-retention]]):** Synthex code in `lib/attribution/`, `lib/analytics/` and `lib/agency/tier1-snapshot.ts` feeds the agency snapshot; Data Studio or the Synthex dashboard renders it.

## Automation and agents
- **Unattended:** audits, GA4/GSC data pulls (inside quota), UTM link generation from the dictionary, anomaly detection on key events, weekly report drafts, AI-referral segment counts.
- **Human:** choosing basic vs advanced consent mode and the consent banner wording (legal/privacy), any paid tool (call tracking numbers ~A$10/number/month, server-side hosting), publishing tag changes to a live site (client approval in [[cj-11-client-review-revisions]]), deciding the metric of record per business.
- **Cadence:** daily key-event health check; weekly report; monthly attribution review; quarterly UTM dictionary audit.

## Tools and APIs
- **Google Analytics Data API v1** — reports for dashboards; OAuth or service account; 200k core tokens/property/day, 40k/hour (standard); free — https://developers.google.com/analytics/devguides/reporting/data/v1/quotas [VERIFIED]
- **Search Console API** — Search Analytics and URL Inspection; OAuth; URL inspection 2,000/site/day; free — https://developers.google.com/webmaster-tools/limits [VERIFIED]
- **Google Tag Manager server-side** — first-party collection on Cloud Run; GCP billing applies (no price on the page) — https://developers.google.com/tag-platform/tag-manager/server-side/intro [VERIFIED]
- **Google Ads call conversions** — calls from ads, website calls, GBP call history; country-eligibility list applies; free with Ads — https://support.google.com/google-ads/answer/6095882 [VERIFIED]
- **Jet Interactive call tracking (AU-owned)** — A$10/month per tracking number, 6c/min, GA4 add-on A$50/month, dynamic numbers A$50/month or bundled from A$25/month, ex GST, priced 22/10/2026 — https://jetinteractive.com.au/inbound-numbers-pricing/ [VERIFIED]
- **CallRail** — DNI call tracking; AU reportedly among four supported countries; pricing not checked — https://dupple.com/reviews/callrail [UNCONFIRMED]
- **Data Studio (formerly Looker Studio)** — no-cost dashboards with Google connectors — https://docs.cloud.google.com/looker/docs/studio [VERIFIED]

## Open-source candidates
- **plausible/analytics** — cookieless analytics; CE is "free to self-host" but funnels and sites API are cloud-only — AGPL-3.0, 29,593 stars, pushed 2026-10-21 — https://github.com/plausible/analytics [VERIFIED]
- **umami-software/umami** — privacy-first analytics with campaigns and conversions, no cookies — MIT, 39,515 stars, pushed 2026-10-20 — https://github.com/umami-software/umami [VERIFIED]
- **PostHog/posthog** — product analytics, session replay, flags, experiments; self-hosted hobby deploy is MIT and "officially unsupported" — GitHub SPDX NOASSERTION (mixed licence, `ee` code differs), 40,378 stars, pushed 2026-10-21 — https://github.com/PostHog/posthog [VERIFIED]
- **matomo-org/matomo** — full GA alternative with self-hosting — GPL-3.0, 21,967 stars, pushed 2026-10-21 — https://github.com/matomo-org/matomo [VERIFIED]

Licence note: AGPL-3.0 (Plausible) obliges source release if Synthex modifies it and serves it over a network; MIT (Umami) does not. Self-hosted analytics still needs GA4 for Google Ads conversion import; treat these as a privacy-first second source, not a replacement.

## What we have
- GSC OAuth used by crons and analytics routes; attribution engine partly wired; anomaly detector; UTM builder. [UNCONFIRMED]
- No GA4 Data API (`runReport|analyticsdata`: 0 hits in lib and app/api) and no call tracking (`callrail|calltrackingmetrics`: 0). [VERIFIED]

Inventory of Synthex `3f399d12c` and Unite-Group `origin/main` `e4d92d8ff` (22/10/2026, read-only agent). "Wired" means a route or cron imports it, not that it works with live credentials.

## Gap
No GA4 Data API and no call tracking, so reports cannot yet show the client's conversions; GSC is the only wired source. [INFERENCE] (from What we have and this note's research)

## KPIs and tests
KPIs:
- **Key-event volume per business** (GA4 Data API, daily): CARSI `purchase`, RestoreAssist `sign_up`, `generate_lead`, tracked calls.
- **Cost or effort per key event by channel** (GA4 data-driven model, monthly).
- **Organic clicks and impressions** (GSC, weekly), and **AI-assistant sessions** (custom channel group, weekly).
- **Tracked-call share** = tracked calls / total calls on the business line (call tracking, monthly).

Automated QA tests (pass/fail):
1. Every business-outcome event exists and is marked key in GA4 Admin API — FAIL if missing (source: GA4 recommended events doc).
2. Headless visit with consent denied sends hits with `analytics_storage` denied and no `_ga` cookie set; consent granted sets it — FAIL otherwise (consent mode doc).
3. All four consent parameters present on the default command — FAIL if `ad_user_data` or `ad_personalization` absent.
4. UTM lint: 100% of Synthex-generated links use lower-case values from the dictionary; FAIL on any unknown `utm_medium` (channel grouping doc).
5. GSC property verified and returning rows for the last 7 days — a zero-row response is NOT-READ, not "zero traffic".
6. Data API calls stay under 50% of hourly token quota (quotas doc).
7. Call-tracking number swaps on a test session with `utm_source=test` — FAIL if static number shown.
8. Dashboard tiles show "not connected" on a forced auth failure (positive control) — FAIL if they show 0.

## Where it plugs into the journey
- [[cj-04-access-connections]] collects GA4, GSC, Ads and GBP access.
- [[cj-05-analysis-initial-review]] runs the measurement audit and baselines AI-assistant referrals.
- [[cj-06-proposal-scope-agreement]] freezes the metric of record and the KPI definitions.
- [[cj-09-production]] implements tags, consent, UTMs and call tracking.
- [[cj-10-quality-assurance]] runs tests 1–8.
- [[cj-12-delivery-publishing]] confirms every published asset carries dictionary UTMs.
- [[cj-13-reporting-retention]] reports against the agreed metric.
- [[cj-x4-privacy-consent-cost]] governs consent, APP handling and tool spend.

## Compliance and risks
- **Privacy Act / APPs:** user IDs, call recordings and CRM joins are personal information; collection notice and purpose limits apply — https://www.oaic.gov.au/privacy/australian-privacy-principles
- **Consent mode is not consent.** It changes tag behaviour; the banner and privacy policy must still be accurate. Advanced mode sends cookieless pings when denied, so the privacy policy must say so.
- **Call recording:** recording consent rules differ by state and the Telecommunications (Interception and Access) Act; do not enable recording without legal review. Google's AI call scoring is US/Canada only.
- **Honest numbers:** never present GA4 modelled or thresholded data as exact; never attribute a CARSI enrolment or RestoreAssist trial to AI search without a referral or UTM signal.
- **Licence traps:** AGPL (Plausible) network clause; PostHog mixed licence; n8n-style fair-code licences are not OSI open source.
- **Spend:** server-side tagging hosting and call-tracking numbers are recurring costs — founder decides (X4).

## Sources
1. https://support.google.com/analytics/answer/9267735
2. https://developers.google.com/tag-platform/security/guides/consent
3. https://support.google.com/analytics/answer/10596866
4. https://support.google.com/analytics/answer/10917952
5. https://developers.google.com/search/docs/monitor-debug/search-console-start
6. https://developers.google.com/search/docs/appearance/ai-features
7. https://help.openai.com/en/articles/12627856-publishers-and-developers-faq
8. https://developers.google.com/tag-platform/tag-manager/server-side/intro
9. https://support.google.com/google-ads/answer/6095882
10. https://jetinteractive.com.au/inbound-numbers-pricing/
11. https://www.oaic.gov.au/privacy/australian-privacy-principles
12. https://docs.cloud.google.com/looker/docs/studio
13. https://developers.google.com/analytics/devguides/reporting/data/v1/quotas
14. https://developers.google.com/webmaster-tools/limits
15. https://dupple.com/reviews/callrail
16. https://github.com/plausible/analytics
17. https://github.com/umami-software/umami
18. https://github.com/PostHog/posthog
19. https://github.com/matomo-org/matomo
20. https://posthog.com/docs/self-host
21. https://plausible.io/self-hosted-web-analytics

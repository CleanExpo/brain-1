---
title: "CJ-13 — Reporting, support and retention"
type: framework
stage: "13"
owner_system: "Both"
captured: "2026-10-22"
tags: [client-journey, framework]
---

# CJ-13 — Reporting, support and retention

After delivery, the client needs to know, without asking, whether the work moved the number they care about (enquiries, calls, bookings, sales, enrolments, trial sign-ups), and to get help or ask questions at any time, including by voice. This stage produces automatic performance reports from the client's own data (Google Search Console, GA4, YouTube Analytics, social insights), a plain-English "did it work" verdict tied to the baseline captured before the work started, a support channel that resolves routine questions itself and hands real problems to a person, and a well-timed offer of the next useful service. Done means: the client receives a report they actually open, every number in it is traceable to a source pull with a timestamp (a failed pull is shown as "data unavailable", never as zero), support requests have an owner and a status, and renewal or upsell offers go only to clients who have consented to them. Synthex produces analysis and reports; Nexus owns the client relationship, the support desk, consent and any offer.

## What it looks like

1. At hand-over (CJ-12) the client sees "Here's how we'll measure success": the one metric agreed at intake (for example, website enquiries per month), its baseline from before the work, and when the first report will arrive.
2. Weekly, a short phone-friendly message: "Week 3 since launch: 14 enquiries (baseline 9 a week). Google clicks up 22%. One thing we noticed: your contact page is slow on mobile; we're fixing it." One tap opens the live report.
3. Monthly, a one-page report: headline verdict (moving / flat / down, with confidence), the client metric against baseline, three supporting charts, what we did, what we'll do next. Each number links to its source and pull date. Missing sources show "Search Console not connected since 12/10/2026", not a blank.
4. Any time, the client asks: "How's my site doing?" by voice or chat. The agent answers from the latest data: "Last 28 days you had 1,240 Google clicks, up from 980. Most came from 'carpet cleaning Brisbane'. Enquiries: 41." It says when data is stale or partial.
5. Support: "The form on my site isn't sending emails" becomes a ticket with a number, an immediate check by the agent (form test submission), and a reply: "Confirmed broken; fixed in 20 minutes; we re-tested." Anything it cannot fix goes to a person with full context.
6. Retention: around the end of the project or retainer term, if results are good, the client sees "Your site is bringing in 40% more enquiries. Next step that usually helps: monthly SEO content. Here's what it would cover and cost." If results are flat, the agent says so and proposes a fix before anything else.
7. If the client goes quiet (reports unopened, no logins), the operator gets a "check in" prompt rather than another automated email.

## How to build it

Components:
- Connectors (Synthex, read-only): GSC `searchanalytics.query`, GA4 Data API `runReport`, YouTube Analytics API, Meta/LinkedIn/TikTok insights, plus Nexus's own enquiry and booking events. OAuth tokens per client in the secret store; a daily health check per connector.
- Metric store: daily snapshots per client per source in Postgres (`metric_snapshot`: client, source, metric, date, value, pulled_at, status `ok|partial|failed|not_connected`). A failed pull writes a `failed` row, never a zero.
- Baseline and attribution: baseline window captured at intake (Stage B of the existing plan); post-launch comparison with seasonality caveats; annotations at each delivery event from CJ-12 so changes line up with work done.
- Report builder: a templated report (Evidence.dev-style SQL plus markdown, or our own Next.js pages) rendered to a web page and PDF; the AI writes the narrative only from the numbers in that report's query results and cites each figure.
- "Ask my data" agent: tool-calling model with read-only tools over the metric store (not raw API access), answering with figures, dates and data freshness. Refuses to guess when data is missing.
- Support desk (Nexus): ticketing with AI first response (Chatwoot with its AI agent, or Intercom Fin / Zendesk AI agents if bought), knowledge base from the client's own hand-over pack, routing to operator with full history. Ticket classes: how-to, bug on delivered work, change request (back to CJ-11), billing (Nexus, human), complaint (human).
- Health score and next-best-offer (Nexus): signals = metric trend, report opens, logins, ticket volume and sentiment, days to term end. Output = "renew", "upsell X", "at risk: human call". Offers draw only from the existing service catalogue and price list.
- Consent ledger (Nexus): marketing-message consent and unsubscribe per contact, checked before any upsell email or SMS (Spam Act 2003); service reports are transactional and separate.

Data read: metric snapshots, delivery events, tickets, consent, contract term. Data written: `report` (version, figures, sources, sent_at, opened_at), `ticket`, `health_score`, `offer` (shown, accepted, declined).

Events: in `delivery.verified` (CJ-12 starts tracking), `connector.failed`, `ticket.created`. Out `report.sent`, `report.opened`, `ticket.escalated`, `client.at_risk`, `offer.presented`, `offer.accepted` (starts a new CJ cycle at intake/scoping).

Which AI does what: a small model writes the weekly message from structured figures; a stronger model writes the monthly narrative and the "did it work" verdict with explicit confidence; the support agent resolves how-tos and runs scripted checks; a classifier scores ticket sentiment; anomaly detection (simple statistical thresholds first) flags drops for the operator.

Failure states: connector token expired (report shows the gap, client asked to reconnect, operator alerted); GSC returns only top rows and recent data is provisional (label "provisional" until final); GA4 not installed or misconfigured (verdict withheld: "can't measure enquiries yet"); AI narrative cites a figure not in the dataset (blocked by a numeric cross-check before send); support agent unsure (hand off, never invent a fix).

## Who already does it

- **AgencyAnalytics** — white-labelled automated client reports from 85+ marketing platforms, branded client portal, and AgencyAI that flags trends and drafts commentary; copy anomaly detection plus AI-drafted commentary that an operator reviews — https://agencyanalytics.com/ [VERIFIED]
- **DashThis** — auto-refreshing dashboards from 30+ sources with ready-made SEO, social, PPC and ecommerce templates; copy template-per-service so each Synthex service has a default report — https://dashthis.com/ [VERIFIED]
- **Whatagraph** — one governed data layer with metric and blend rules set once; agents draft recurring client reports for the team to check, and send Slack/email alerts; copy "define each metric once" so every report and the voice agent use the same numbers — https://whatagraph.com/ [VERIFIED]
- **Databox** — goal tracking and an AI analyst that answers plain-language questions from live data; copy the ask-your-data interface for the client voice agent — https://databox.com/ [VERIFIED]
- **Swydo** — scheduled personalised reports, cross-client KPI overview, data-source health checks and alerts when KPIs move off target; copy data-source health checks as a first-class report element — https://www.swydo.com/ [VERIFIED]
- **NinjaCat** — agents that run reporting, QA and pacing per client from 150+ connectors, with team review; copy agent-per-client with human review of outputs — https://www.ninjacat.io/ [VERIFIED]
- **Looker Studio (Google)** — free dashboards on Google data sources; page fetch returned only a title, so features not confirmed here — https://cloud.google.com/looker-studio [UNCONFIRMED]
- **Intercom Fin** — AI support agent across chat and voice with outcome-based pricing and hand-off to humans with full context; copy outcome-priced AI as a benchmark if we buy rather than build — https://fin.ai/ [VERIFIED]
- **Zendesk AI agents** — autonomous resolution across messaging, email and voice with context-preserving hand-off, priced on automated resolutions within plan allowances — https://www.zendesk.com/service/ai/ai-agents/ [VERIFIED]
- **Google Analytics Data API (GA4)** — programmatic access to GA4 report data for custom dashboards and automated reports — https://developers.google.com/analytics/devguides/reporting/data/v1 [VERIFIED]
- **Search Console API searchanalytics.query** — clicks, impressions, CTR, position by dimension; up to 25,000 rows per call, returns top rows only, recent data provisional; copy the `first_incomplete_date` flag into our "provisional" label — https://developers.google.com/webmaster-tools/v1/searchanalytics/query [VERIFIED]
- **YouTube Analytics and Reporting APIs** — viewing statistics and custom reports for channels and videos — https://developers.google.com/youtube/analytics [VERIFIED]

## Open-source candidates

- **evidence-dev/evidence** — reports as code (SQL plus markdown) rendering to a static site; a good fit for versioned, source-cited client reports — MIT, 7,045 stars, last push 2026-10-21 — https://github.com/evidence-dev/evidence [VERIFIED]
- **apache/superset** — self-hosted BI and dashboards for internal operator views — Apache-2.0, 75,246 stars, last push 2026-10-21 — https://github.com/apache/superset [VERIFIED]
- **metabase/metabase** — easy BI and embedded analytics — AGPL outside the `enterprise` folder plus a commercial licence inside it (GitHub reports NOASSERTION); embedding for clients needs care — 49,787 stars, last push 2026-10-21 — https://github.com/metabase/metabase [VERIFIED]
- **umami-software/umami** — cookie-free, self-hostable web analytics as a privacy-light alternative where a client has no GA4 — MIT, 39,515 stars, last push 2026-10-20 — https://github.com/umami-software/umami [VERIFIED]
- **plausible/analytics** — cookie-free web analytics — AGPL-3.0 (risk if modified and offered over a network), 29,593 stars, last push 2026-10-21 — https://github.com/plausible/analytics [VERIFIED]
- **chatwoot/chatwoot** — open-source omnichannel support desk (chat, email, social, WhatsApp) with help centre and the Captain AI agent — MIT for core, separate licence for the `enterprise/` folder (GitHub reports NOASSERTION), 38,069 stars, last push 2026-10-21 — https://github.com/chatwoot/chatwoot [VERIFIED]
- **papercups-io/papercups** — open-source live chat — MIT, 6,116 stars, last push 2024-02-15 (inactive: do not adopt) — https://github.com/papercups-io/papercups [VERIFIED]
- **Chatwoot product site** — confirms self-hosting so conversations and customer data stay where we decide, useful for Privacy Act custody — https://www.chatwoot.com/ [VERIFIED]

## Community signals

- On the Chatwoot 4.0 Show HN thread, the Captain AI agent is described as opt-in and OpenAI-based; a commenter objected that it lacked support for self-hosted models (Ollama), meaning prompts go to OpenAI — https://news.ycombinator.com/item?id=43840012 [VERIFIED]
- Vendor and industry articles say unread reports are a churn signal; one cites roughly 18% annual client loss for retainer agencies vs about 42% for project-based shops, and a vendor study claims 9% vs 31% churn for clients who engage with narrative reports; all vendor-sourced and directional — https://www.tapclicks.com/blog/why-your-marketing-dashboard-is-losing-you-clients-in-2026-and-how-to-fix-it [UNCONFIRMED]
- AgencyAnalytics frames unread reports as a retention risk and recommends summaries, reminders and async reporting — https://agencyanalytics.com/blog/unread-client-reports [UNCONFIRMED]
- Swydo recommends tracking report open and click rates per client to spot disengagement — https://swydo.com/blog/why-your-client-reports-fail/ [UNCONFIRMED]
- Inferred from the three items above: the report open rate is a cheap, early churn signal and belongs in the health score — https://agencyanalytics.com/blog/unread-client-reports [INFERENCE]
- Reddit could not be searched in this run (blocked to the research agent); practitioner views on retainer churn and report formats are missing.

## What we have

- S report generator with PDF output and scheduled report emails. [UNCONFIRMED]
- S retention crons: agency tier-1/tier-2 reports, hypercare, churn scorer, health score, weekly digest. [UNCONFIRMED]
- S `lib/client-journey/journey-events.ts` exists but nothing imports it. U `analytics-sync` and `engagement-monitor` crons. [UNCONFIRMED]

Read from Synthex `3f399d12c` and Unite-Group `origin/main` `e4d92d8ff` on 22/10/2026 by a read-only inventory agent; lines marked [VERIFIED] were re-checked by the coordinator with grep, the rest are [UNCONFIRMED]. Full list: [[cj-gap-register]].

## Gap

Reporting exists in Synthex but is not tied to the client metric agreed at scope. No client-facing "ask how my site is doing" assistant. [INFERENCE] (from the What we have list above and this note's research)

## Voice angle

- "How's my site doing?" The client calls or taps the mic in the Nexus app. The voice agent (Vapi, Retell AI or ElevenLabs Agents over Twilio; or OpenAI Realtime in-app) calls read-only tools over the metric store and answers in two sentences with the client metric first, then offers "want me to text you the full report?". It states data freshness ("Google's numbers are up to Sunday").
- "Something's broken." Voice creates a ticket, reads back the ticket number, runs any scripted checks (site up, form submits, SSL valid) during the call, and texts the outcome.
- "What should we do next?" The agent explains the health score in plain words and, only if the contact has consented to offers, describes one recommended next service from the catalogue; booking a call or a quote goes through Nexus, never a verbal price commitment.
- Proactive: a weekly voice note or SMS summary for clients who prefer listening (opt-in).

## Human checkpoint

- **"Did it work" verdict on a monthly report: operator review before send** until the numeric cross-check and narrative have a track record. Claims to the client about results are representations under the Australian Consumer Law; a wrong "your enquiries doubled" is misleading. Later guard: automatic send when every figure passes the cross-check and the verdict confidence is high; human review for "down" or "flat".
- **Upsell and renewal offers: operator or founder** for anything outside the standard price list. Pricing is a business decision; marketing messages need consent and unsubscribe under the Spam Act 2003. Later guard: catalogue-only offers to consenting contacts, capped frequency, auto-suppressed when results are down or a complaint is open.
- **Complaints, refunds, billing disputes: founder or operator.** Money and the relationship; never AI-resolved.
- **At-risk clients: operator call.** A human conversation retains clients better than another automated message (vendor evidence above is directional only).
- **Connecting data sources: client** grants GSC, GA4, YouTube and social insights access; identity and authority.
- **Personal information in support tickets and voice recordings: operator-defined retention policy** consistent with the Australian Privacy Principles (Privacy Act 1988), which apply to organisations the Act covers — https://www.oaic.gov.au/privacy/australian-privacy-principles
- Safe to automate now: data pulls, snapshots, weekly summaries with source citations, "ask my data" answers, ticket creation and triage, scripted health checks, anomaly alerts to operators.

## Sources

1. https://agencyanalytics.com/
2. https://dashthis.com/
3. https://whatagraph.com/
4. https://databox.com/
5. https://www.swydo.com/
6. https://www.ninjacat.io/
7. https://cloud.google.com/looker-studio (title only at fetch)
8. https://fin.ai/
9. https://www.zendesk.com/service/ai/ai-agents/
10. https://developers.google.com/analytics/devguides/reporting/data/v1
11. https://developers.google.com/webmaster-tools/v1/searchanalytics/query
12. https://developers.google.com/youtube/analytics
13. https://github.com/evidence-dev/evidence
14. https://github.com/apache/superset
15. https://github.com/metabase/metabase
16. https://github.com/umami-software/umami
17. https://github.com/plausible/analytics
18. https://github.com/chatwoot/chatwoot
19. https://github.com/papercups-io/papercups
20. https://www.chatwoot.com/
21. https://news.ycombinator.com/item?id=43840012
22. https://www.tapclicks.com/blog/why-your-marketing-dashboard-is-losing-you-clients-in-2026-and-how-to-fix-it
23. https://agencyanalytics.com/blog/unread-client-reports
24. https://swydo.com/blog/why-your-client-reports-fail/
25. https://www.oaic.gov.au/privacy/australian-privacy-principles

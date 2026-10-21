---
title: "SL-11 — Paid media (Google, Meta, LinkedIn ads)"
type: service
service: "paid-media"
captured: "2026-10-22"
tags: [service-library, paid-media]
---

# SL-11 — Paid media (Google, Meta, LinkedIn ads)

Links: [[service-library]] · [[client-journey-map]] · related services [[sl-13-cro-landing-pages]] · [[sl-14-analytics-attribution]] · [[sl-12-email-sms]] · [[sl-09-social-media]] · [[sl-03-local-seo-gbp]]

Paid media is search, Performance Max, social and B2B advertising bought on Google, Meta (Facebook and Instagram) and LinkedIn for the group's own businesses. It matters because it is the only lever that buys demand on a date, which organic work cannot. That makes it the fastest way to test whether a landing page or offer converts at all. It is also the easiest place to lose money and break advertising law, so in Synthex paid media is a designed, measured test with a hard cap. **Spend is always a founder decision.** Agents design, build, monitor and report. They never commit money, raise a budget or launch a campaign on their own authority ([[cj-x4-privacy-consent-cost]]; journey map human checkpoint 6, "Spend above a cap"). Candidate client metrics: CARSI paid enrolments (Search plus Meta retargeting to course pages), RestoreAssist trial sign-ups (Search on job-intent terms), and calls and bookings for DR, NRPG and CCW (Search and call assets). Prior vault lead, not proof: [[facebook-ads-ai-agent-schneider-2026-08-03-ingest]] (Tier 3).

## What good looks like
- **Ads and landing pages are honest and complete.** Google's Misrepresentation policy "strives to ensure that ads are clear, honest, and provide information that users need to make informed decisions". In practice, every claim in an ad must also appear on the landing page and be backed up there — https://support.google.com/adspolicy/answer/6020955 [VERIFIED]
- **No improbable outcomes.** Under Google's "Unreliable claims", "claims that entice the user with an improbable result" are not allowed, even when the result is possible. For CARSI, "get certified and earn $X" or "job-ready in a weekend" copy fails. Describe what the course covers and the credential it leads to, and nothing more — https://support.google.com/adspolicy/answer/6020955 [VERIFIED]
- **Full cost up front.** Google's "Dishonest pricing practices" bans failing to "clearly and conspicuously disclose the payment model or full expense". CARSI fees and RestoreAssist trial-to-paid terms must be clear before the click converts — https://support.google.com/adspolicy/answer/6020955 [VERIFIED]
- **Australian law is the higher bar.** The ACCC says any claim "must be accurate, truthful and based on reasonable grounds" and that this covers advertising, social media and testimonials. It "makes no difference whether a business intends to mislead or not". The ACCC "can require businesses to back up claims", so every ad claim needs a stored evidence link before it ships — https://www.accc.gov.au/consumers/advertising-and-promotions/false-or-misleading-claims [UNCONFIRMED]
- **Meta reviews every ad and keeps reviewing.** Per Meta's Advertising Standards, "each ad is reviewed against our policies". Ads "remain subject to review and re-review at all times", and the policies prohibit "deceptive or misleading practices". So an approval is not a compliance pass, and QA cannot rely on platform approval — https://transparency.meta.com/policies/ad-standards/ [UNCONFIRMED]
- **LinkedIn needs factual support for every claim.** LinkedIn's Advertising Policies say "Any claims in your ad must have factual support" and "Ads must not be fraudulent or deceptive". This is the bar for CARSI and NRPG B2B ads aimed at restoration business owners — https://www.linkedin.com/legal/ads-policy [VERIFIED]
- **Performance Max is used when there is a real conversion goal.** Google calls PMax "a goal-based campaign type" that serves across YouTube, Display, Search, Discover, Gmail and Maps from one campaign. It recommends PMax when the business "has specific conversion goals", and as a complement to keyword Search campaigns rather than a replacement. In practice: no PMax until conversion tracking is proven, and Search runs first — https://support.google.com/google-ads/answer/10724817 [VERIFIED]
- **Conversion tracking is server-grade.** Enhanced conversions sends "hashed first party conversion data" (SHA256) to Google, and *enhanced conversions for leads* covers sales that close off-site, such as a RestoreAssist trial that converts later. Meta's Conversions API connects server or CRM events, and setup must confirm events "are deduplicated and matched correctly" alongside the Pixel. Good means both are live and deduplicated before any optimisation-based bidding — https://support.google.com/google-ads/answer/9888656 · https://developers.facebook.com/docs/marketing-api/conversions-api [VERIFIED]
- **Budgets are read as caps with known overshoot.** A Google campaign "might spend up to twice your average daily budget" on a given day, but no more than "30.4 times your average daily budget" in a month. The founder-approved cap must therefore be set as monthly maximum ÷ 30.4, and never as a daily figure the founder assumes is hard — https://support.google.com/google-ads/answer/1704443 [VERIFIED]
- **Local Services Ads (pay-per-lead, "Google Verified") are probably not available in Australia.** Google's AU-localised LSA product page returned 404 on 22/10/2026, and third-party country lists (Semrush, Embryo) omit Australia. Until Google's own help page lists AU, plan trades lead generation on Search, call assets and the Business Profile ([[sl-03-local-seo-gbp]]) — https://support.google.com/localservices/answer/6224841 [UNCONFIRMED]
- **Australian Consumer Law reform on unfair trading practices.** A law firm reports that the Unfair Trading Practices amendments passed, with commencement on 1 July 2027 and examples such as "misleading countdown timers or low stock cues". Ad and landing copy should already avoid false urgency. Parliament's bills register was not checked — https://www.allens.com.au/insights-news/insights/2026/07/australias-new-unfair-trading-practices-regime-what-businesses-need-to-know/ [INFERENCE]

## How Synthex produces it
1. **Inputs** from [[cj-05-analysis-initial-review]]: current Search Console queries, Analytics conversion events, Business Profile call data and existing ad accounts (read-only via [[cj-04-access-connections]]). From [[cj-06-proposal-scope-agreement]]: the founder-approved test brief, meaning objective, monthly cap, kill threshold and attribution window.
2. **Test design**: the `paid-performance-marketer` skill (Synthex `.claude/skills/paid-performance-marketer/SKILL.md`) writes a single-variable paid test with a locked attribution window, kill threshold and re-allocation rule. It already encodes pilot ceilings per brand (for example "$500 RA cold-search", "CARSI feed-only"). Those ceilings are its own text and need founder re-confirmation before use.
3. **Measurement precondition**: `performance-attribution-lead` and [[sl-14-analytics-attribution]] confirm that the conversion is firing, that enhanced conversions or CAPI is deduplicated, and that the event appears in the platform. If any check fails, no campaign is built.
4. **Creative and copy**: `senior-copywriter` / `nexus-copywriter` drafts headlines and descriptions. Every claim is tagged to an evidence source, and the `brand-voice-enforce` skill applies. Visuals go only through `lib/services/ai/image-generation.ts` (real-images-only). The landing page comes from [[sl-13-cro-landing-pages]].
5. **Build as draft**: the campaign structure is generated as a paused or draft build (Google Ads API or editor CSV, Meta draft). Native ad-data storage is **reserved, not wired**: `lib/attribution/reserved-ad-shape.ts` documents a v2 seam, with no tables and no API calls (founder decision §14-1).
6. **Review**: the policy-lint checks run, then the founder approves spend and launch.
7. **Run and report**: daily read-only pulls (Google Ads MCP server is read-only), a kill-threshold check, and a weekly report into [[cj-13-reporting-retention]].

## Automation and agents
- **Unattended**: keyword and query mining from Search Console, the competitor ad library scan, draft creative variants, claim-to-evidence linting, policy pre-checks, read-only performance pulls, anomaly and kill-threshold alerts, and the weekly report. Cadence: daily pull, weekly report, monthly test review.
- **Human required**: any spend commitment, budget increase or campaign enable; the advertiser verification and billing setup (founder-only credentials); claims about outcomes, credentials or accreditation (CARSI); publishing ads in a business's name; and any appeal of a policy disapproval.
- **Fail-closed rule**: if spend data cannot be read, report "spend UNKNOWN". Never report "$0".

## Tools and APIs
- **Google Ads API** — campaign build, reporting and keyword planning. Access is now per Google Cloud project: the page states "Developer tokens were sunset on September 9, 2026". The levels are Test (test accounts only); Explorer (automated approval in most cases, 2,880 production operations a day, with no account creation, billing or keyword planning); Basic (15,000 a day, needs brand verification first); and Standard (unlimited, about 10 business days). API use itself is free (checked 22/10/2026); ad spend is separate — https://developers.google.com/google-ads/api/docs/api-policy/access-levels [VERIFIED]
- **Google Ads MCP server** — official. Gives an AI client "read-only access to live account data", authenticates with OAuth 2.0 or a service account, and runs over stdio or Streamable HTTP. A good fit for the monitoring agent because it cannot spend — https://developers.google.com/google-ads/api/docs/developer-toolkit/mcp-server [VERIFIED]
- **Meta Marketing API** — Standard access covers your own ad accounts. Managing other businesses' accounts needs Advanced access to `ads_management` through App Review. The Marketing API tier "Limited access" is "Heavily rate-limited per ad account", while Full access is "Lightly rate limited". Group-owned accounts under one Business Manager probably fit Standard access (inferred from the page's own-account rule) — https://developers.facebook.com/docs/marketing-api/overview/authorization [UNCONFIRMED]
- **Meta Conversions API** — server-side events from site, app or CRM, deduplicated with the Pixel. Free to use — https://developers.facebook.com/docs/marketing-api/conversions-api [UNCONFIRMED]
- **LinkedIn Marketing APIs** — the Advertising API (scopes `rw_ads`, `r_ads_reporting`) and the Conversions API are "open to all approved developers", via an application per product. Audience Insights and Media Planning are restricted — https://learn.microsoft.com/en-us/linkedin/marketing/increasing-access [VERIFIED]
- **Google enhanced conversions (web and leads)** — hashed first-party data improves measurement and bidding. Free — https://support.google.com/google-ads/answer/9888656 [VERIFIED]
- **Meta Ad Library** — public, read-only competitor creative research. AU coverage for non-political ads was not checked this run — https://www.facebook.com/ads/library/ [UNCONFIRMED]

## Open-source candidates
- **googleads/google-ads-mcp** — the official read-only Google Ads MCP server (Python) — Apache-2.0, 1,059 stars, last push 09/10/2026 — https://github.com/googleads/google-ads-mcp [UNCONFIRMED]
- **googleads/google-ads-python** — the official Google Ads API client library — Apache-2.0, 760 stars, last push 21/10/2026 — https://github.com/googleads/google-ads-python [UNCONFIRMED]
- **facebook/facebook-python-business-sdk** — the official Marketing API and Conversions API SDK. GitHub reports NOASSERTION; the LICENSE text is a custom Meta grant ("non-exclusive, worldwide, royalty-free license"), not OSI SPDX. 1,613 stars, last push 21/09/2026 — https://github.com/facebook/facebook-python-business-sdk [UNCONFIRMED]

## What we have
- No ad-platform API client: the only hits for Google Ads / Meta ads patterns are `app/api/marketing/paid-pilot` (design only, "never places spend") and `lib/attribution/reserved-ad-shape.ts` (reserved types). [VERIFIED]

Inventory of Synthex `3f399d12c` and Unite-Group `origin/main` `e4d92d8ff` (22/10/2026, read-only agent). "Wired" means a route or cron imports it, not that it works with live credentials.

## Gap
No ads integration at all. Any build starts with read-only reporting; spend stays a founder decision. [INFERENCE] (from What we have and this note's research)

## KPIs and tests
**KPIs**
- Cost per qualified conversion (CARSI enrolment, RestoreAssist trial, tracked call), measured per platform and blended, from the platform plus first-party CRM. Weekly.
- Conversion-rate-to-paid for paid traffic versus organic, from Analytics or PostHog. Monthly.
- Spend against the approved cap, from the platform billing read. Daily.
- Policy disapprovals and their reasons, from the platform. Weekly.

**Automated QA checks (pass/fail)**
1. **Cap check.** Pass if the campaign daily budget × 30.4 is less than or equal to the founder-approved monthly cap. Source: Google budget rule.
2. **Conversion precondition.** Pass if the primary conversion recorded at least 1 test event in the last 7 days and the enhanced conversions or CAPI deduplication status is OK. Otherwise block the build.
3. **Claim-evidence lint.** Pass if every numeric, outcome or credential claim in ad copy maps to an evidence URL on the landing page. Source: ACCC "back up claims".
4. **Improbable-result lint.** Fail on income, job-guarantee, "guaranteed", "certified in X days" or similar patterns unless the claim carries a sourced exception. Source: Google Unreliable claims.
5. **Price disclosure.** Pass if the landing page shows the total price or trial terms above the conversion action. Source: Google Dishonest pricing and ACCC drip pricing.
6. **Draft-only.** Pass if no campaign status is ENABLED without a founder approval record id.

## Where it plugs into the journey
- [[cj-05-analysis-initial-review]] reads existing ad accounts and the search demand gap.
- [[cj-06-proposal-scope-agreement]] freezes the test brief and **monthly cap**, which the founder signs.
- [[cj-08-creative-direction]] picks ad angles from real photos.
- [[cj-09-production]] builds paused campaigns and creative.
- [[cj-10-quality-assurance]] runs the six checks above.
- [[cj-11-client-review-revisions]] covers approval of copy in the business's name.
- [[cj-12-delivery-publishing]] enables campaigns only with a founder approval id.
- [[cj-13-reporting-retention]] reports cost per conversion and kill or continue.
- [[cj-x4-privacy-consent-cost]] owns the spend cap and hashed-PII handling.
- [[cj-x3-orchestration-exceptions]] routes disapprovals and cap breaches to a human.

## Compliance and risks
- **ACL misleading claims**: intent is irrelevant, and silence or omission can mislead (ACCC, Tier 1). CARSI must not imply accreditation, licensing outcomes or job or income results it cannot evidence.
- **Platform policies**: Google Misrepresentation (Unacceptable business practices is treated as "egregious"), Meta Advertising Standards, and LinkedIn Advertising Policies. A disapproval or suspension on one brand's account can affect linked accounts. Keep one account per brand under a manager account [INFERENCE].
- **Privacy**: enhanced conversions and CAPI send hashed personal information offshore, so the APP privacy policy must disclose this ([[sfc-v1-au-privacy-spam-acl-obligations-2026-10-22]]).
- **Unfair trading practices**: per Allens (law firm, Tier 3), the regime starts 1 July 2027 and covers fake urgency and drip pricing. Design to it now.
- **Real images only**: ad creative uses `generateImage()` grounded on owned references. No stock imagery.
- **Money**: no auto-enable, no auto-budget-raise, and no "Auto-apply recommendations" (which can raise budgets). Turning auto-apply off is an [INFERENCE] safeguard; confirm in the account settings.

## Sources
1. https://support.google.com/adspolicy/answer/6020955
2. https://www.accc.gov.au/consumers/advertising-and-promotions/false-or-misleading-claims
3. https://transparency.meta.com/policies/ad-standards/
4. https://www.linkedin.com/legal/ads-policy
5. https://support.google.com/google-ads/answer/10724817
6. https://support.google.com/google-ads/answer/9888656
7. https://developers.facebook.com/docs/marketing-api/conversions-api
8. https://support.google.com/google-ads/answer/1704443
9. https://support.google.com/localservices/answer/6224841
10. https://www.allens.com.au/insights-news/insights/2026/07/australias-new-unfair-trading-practices-regime-what-businesses-need-to-know/
11. https://developers.google.com/google-ads/api/docs/api-policy/access-levels
12. https://developers.google.com/google-ads/api/docs/developer-toolkit/mcp-server
13. https://developers.facebook.com/docs/marketing-api/overview/authorization
14. https://learn.microsoft.com/en-us/linkedin/marketing/increasing-access
15. https://www.facebook.com/ads/library/
16. https://github.com/googleads/google-ads-mcp
17. https://github.com/googleads/google-ads-python
18. https://github.com/facebook/facebook-python-business-sdk

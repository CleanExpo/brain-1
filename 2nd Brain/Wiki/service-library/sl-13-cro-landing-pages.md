---
title: "SL-13 — Conversion rate optimisation and landing pages"
type: service
service: "cro-landing-pages"
captured: "2026-10-22"
tags: [service-library, cro-landing-pages]
---

# SL-13 — Conversion rate optimisation and landing pages

Links: [[service-library]] · [[client-journey-map]] · related services [[sl-11-paid-media]] · [[sl-12-email-sms]] · [[sl-14-analytics-attribution]] · [[sl-16-website-design-build]] · [[sl-15-reputation-reviews]] · [[sl-01-technical-seo]]

Conversion rate optimisation (CRO) turns visitors who already arrived into enrolments, trial sign-ups, calls and bookings. It works through focused landing pages, short forms, honest trust signals, fast pages, and controlled experiments that show whether a change actually helped. For the group's businesses it multiplies every other service. If the CARSI course page or the RestoreAssist trial page converts at twice the rate, SEO, email and ads all return double without extra spend. Done badly, it produces false wins from peeked tests and fake-urgency tactics that Australian law is moving to ban. Candidate client metrics: CARSI paid enrolments per course-page visitor; RestoreAssist trial sign-ups per landing visitor; calls and bookings per service-page visitor for DR, NRPG and CCW.

## What good looks like
- **Speed affects conversion.** web.dev states "Performance is about improving conversions" and "Slow sites have a negative impact on revenue". Every landing page variant must keep its Core Web Vitals, so a test cannot "win" on copy while losing on speed — https://web.dev/articles/why-speed-matters [VERIFIED]
- **Core Web Vitals thresholds.** "LCP should occur within 2.5 seconds", pages should have "a INP of 200 milliseconds or less", and they should "maintain a CLS of 0.1. or less", all measured at the 75th percentile of real users. These are the QA thresholds for every landing page — https://web.dev/articles/vitals [VERIFIED]
- **Google's page experience questions.** "Do your pages have good Core Web Vitals?" Secure? Mobile? Avoiding "an excessive amount of ads"? A landing page that converts but fails these hurts the organic traffic that feeds it — https://developers.google.com/search/docs/appearance/page-experience [VERIFIED]
- **A/B tests must not harm search.** Google says showing one version to Googlebot and another to humans "is called cloaking", which is against spam policy "whether you're running a test or not". Redirect tests must "use a 302 (temporary) redirect" and use `rel=canonical` to the original, and the test should run only as long as needed — https://developers.google.com/search/docs/crawling-indexing/website-testing [VERIFIED]
- **Fix the sample size before starting; peeking inflates false wins.** Evan Miller shows that "if you peek at an ongoing experiment ten times, then what you think is 1% significance is actually just 5% significance". The rule is "Decide on a sample size in advance". Low-traffic group pages often cannot reach significance, so they need larger effect sizes, longer tests or qualitative methods instead — https://www.evanmiller.org/how-not-to-run-an-ab-test.html [VERIFIED]
- **If you must look early, use sequential testing.** GrowthBook describes sequential testing as "the frequentist solution to the peeking problem in AB testing". It also offers Bayesian and frequentist engines. Synthex fixes one engine per experiment before launch — https://docs.growthbook.io/statistics/sequential · https://docs.growthbook.io/statistics/overview [VERIFIED]
- **Forms are short, labelled and forgiving.** NN/g: "Keep it short". Labels sit "immediately above the field for mobile". Avoid placeholder-as-label ("placeholder text causes many usability problems") and destructive Clear buttons. For RestoreAssist trials, ask only for what is needed to start the trial — https://www.nngroup.com/articles/web-form-design/ [VERIFIED]
- **Trust signals must be true.** The ACCC rule that claims must be "accurate, truthful and based on reasonable grounds" explicitly covers "testimonials" and "websites". Reviews, logos, accreditations, student numbers and "as seen in" badges need a stored source. Fabricated or cherry-picked testimonials are misleading — https://www.accc.gov.au/consumers/advertising-and-promotions/false-or-misleading-claims [UNCONFIRMED]
- **No drip pricing.** ACCC: "'Drip pricing' is when a price is advertised at the beginning of an online purchase, but then extra fees and charges ... are gradually added". Businesses "must be upfront and clearly disclose ... at the start of a purchasing process the types of fees that will apply and when". CARSI course fees, materials fees and any card surcharges must show on the landing page — https://www.accc.gov.au/business/pricing/price-displays [UNCONFIRMED]
- **No fake urgency or scarcity.** Allens reports the ACL unfair-trading-practices amendments passed, commencing 1 July 2027. It lists "misleading countdown timers or low stock cues to create false urgency" and "confirm shaming" as targeted dark patterns, with "no materiality threshold". Countdowns only for real deadlines, such as an actual course intake closing date. This was not confirmed on the Parliament register; Treasury's release returned 503 — https://www.allens.com.au/insights-news/insights/2026/07/australias-new-unfair-trading-practices-regime-what-businesses-need-to-know/ [INFERENCE]
- **One page, one goal, message match with the ad.** Google's Misrepresentation policy bans offers "unavailable or aren't easily found from the destination". The landing page must show the offer, price and terms the ad promised, above the fold — https://support.google.com/adspolicy/answer/6020955 [VERIFIED]

## How Synthex produces it
1. **Inputs**: the funnel data and current conversion rate from [[sl-14-analytics-attribution]]; session recordings and heatmaps; the traffic source and ad copy from [[sl-11-paid-media]]; the brand's approved facts, prices and real photos.
2. **Diagnose**: the `cro-specialist` skill (Synthex `.claude/skills/cro-specialist/SKILL.md`) only proposes fixes for frictions a gap audit has verified. Each fix is a single-variable test with an explicit kill threshold and rollback plan.
3. **Pre-register**: write the hypothesis, primary metric, minimum detectable effect, sample size per arm and end date before launch. If the page's traffic cannot reach the sample within about 6 weeks, ship as a before/after with a holdout, or use qualitative evidence, and label the result "directional".
4. **Build**: page variants follow [[sl-16-website-design-build]] patterns, using `mobbin-ui-patterns` for reference and grounded images only. Copy comes from `senior-copywriter` with every claim evidence-tagged.
5. **Run**: existing Synthex experiment code is `lib/ab-testing.ts`, `lib/experiments/`, `app/api/ab-testing` and `app/api/experiments`, with `posthog-js` in `package.json`. Whether these are wired to a stats engine is for the coordinator to inventory.
6. **Read out**: at the pre-set end date only, report the effect, confidence interval and guardrails (CWV, bounce, refunds). Then decide ship, kill or extend, and the founder approves anything shipped in a business's name.

## Automation and agents
- **Unattended**: CWV and Lighthouse runs, form-field audits, the claim-to-evidence lint, the price-disclosure and urgency lint, heatmap and session summarisation (an agent reads Clarity or PostHog exports), sample-size calculation, experiment health checks (sample ratio mismatch, broken variants), and the final readout at the end date. Cadence: CWV weekly, experiment health daily, readout at pre-registered end.
- **Human required**: choosing which hypothesis to test (taste and brand); publishing a winning variant in the business's name; any price, offer or guarantee change; and whether a real deadline exists before any countdown is used.
- **Fail-closed rule**: no early "winner" announcements. A test with a sample ratio mismatch or broken tracking is reported INVALID, never "no difference".

## Tools and APIs
- **GrowthBook** — feature flags plus experiment analysis (Bayesian, frequentist, sequential, CUPED, multiple-testing corrections). Warehouse-native, so it reads events Synthex already stores. Cloud or self-host; pricing not extracted this run — https://docs.growthbook.io/statistics/overview [VERIFIED]
- **PostHog** — product analytics, session replay, feature flags and experiments in one tool. The pricing page states "97% of companies use PostHog for free"; paid limits were not extracted (checked 22/10/2026). `posthog-js` is already a Synthex dependency — https://posthog.com/pricing [VERIFIED]
- **PostHog Experiments** — docs cover creating experiments, metrics and launching, plus a PostHog MCP for agents — https://posthog.com/docs/experiments [VERIFIED]
- **Microsoft Clarity** — free heatmaps, session recordings and funnels: "Clarity is a free service forever". JS tag; data handling must be in the privacy policy — https://learn.microsoft.com/en-us/clarity/setup-and-installation/about-clarity [VERIFIED]
- **PageSpeed Insights / CrUX** — real-user CWV at the 75th percentile, per the web.dev thresholds; API quota not checked this run — https://web.dev/articles/vitals [INFERENCE] (from the web.dev CWV methodology)

## Open-source candidates
- **growthbook/growthbook** — experimentation and feature-flag platform. GitHub reports NOASSERTION; the LICENSE file says content outside `enterprise/` directories is "MIT Expat", with the enterprise directories under the GrowthBook Enterprise License. 8,521 stars, last push 21/10/2026 — https://github.com/growthbook/growthbook [UNCONFIRMED]
- **PostHog/posthog** — analytics, replay, flags and experiments. GitHub reports NOASSERTION; the LICENSE says content outside `ee/` is "MIT Expat" and `ee/` is under its own licence. 40,378 stars, last push 21/10/2026 — https://github.com/PostHog/posthog [VERIFIED]
- **microsoft/clarity** — the open-source Clarity client library (the hosted service is closed). MIT, 2,755 stars, last push 21/10/2026 — https://github.com/microsoft/clarity [UNCONFIRMED]

## What we have
- A/B tests on `ABTest` models with results routes and the `ab-rollout` cron (present) that promotes winners; experiment designer; landing-page builder flag-gated. [VERIFIED] (cron)

Inventory of Synthex `3f399d12c` and Unite-Group `origin/main` `e4d92d8ff` (22/10/2026, read-only agent). "Wired" means a route or cron imports it, not that it works with live credentials.

## Gap
A/B infrastructure exists; missing is sample-size/peeking guards and tying experiments to the client metric. [INFERENCE] (from What we have and this note's research)

## KPIs and tests
**KPIs**
- Landing conversion rate (goal completions ÷ unique visitors) per page and source, from Analytics or PostHog. Weekly.
- Form completion rate (submits ÷ form starts). Weekly.
- Experiment win rate and cumulative measured lift. Quarterly.
- CWV pass rate (share of landing URLs passing all three at p75), from CrUX or PSI. Weekly.

**Automated QA checks (pass/fail)**
1. **CWV.** Pass if LCP is 2.5 s or less, INP 200 ms or less and CLS 0.1 or less (lab plus field where available) for each variant. Source: web.dev.
2. **Test SEO safety.** Pass if redirect-based variants return 302 (not 301), variant URLs carry `rel=canonical` to the control, and the variant served to a Googlebot user-agent is the same as a user's. Source: Google website-testing.
3. **Pre-registration.** Pass if the experiment record has hypothesis, primary metric, MDE, sample size per arm and end date timestamped before the start.
4. **No-peek readout.** Fail if a ship decision is logged before the end date, unless the engine is sequential.
5. **Sample ratio mismatch.** Fail if the chi-square p-value is below 0.001 on the arm allocation.
6. **Price disclosure.** Pass if total price, mandatory fees and trial terms appear on the first screen of the purchase or sign-up path. Source: ACCC drip pricing.
7. **Urgency lint.** Fail on countdown, "only N left" or "offer ends" elements unless they are bound to a dated real deadline in the brand facts file. Source: the ACL UTP regime and ACCC misleading claims.
8. **Trust-signal provenance.** Pass if every testimonial, rating, logo or statistic has a source record (review URL, consent for name or photo).
9. **Form length.** Warn if the sign-up form has more than the field set agreed in scope, and fail if it asks for anything not used downstream.

## Where it plugs into the journey
- [[cj-05-analysis-initial-review]] runs CWV, a form audit and a funnel snapshot of current pages.
- [[cj-06-proposal-scope-agreement]] fixes the primary conversion and test plan.
- [[cj-08-creative-direction]] picks page direction from real photos.
- [[cj-09-production]] builds variants.
- [[cj-10-quality-assurance]] runs the nine checks.
- [[cj-11-client-review-revisions]] covers approval of variants in the business's name.
- [[cj-12-delivery-publishing]] launches the experiment or ships the winner.
- [[cj-13-reporting-retention]] reports lift and the next hypothesis.
- [[cj-x4-privacy-consent-cost]] covers session-replay and heatmap consent and privacy-policy disclosure.

## Compliance and risks
- **ACL misleading conduct (ACCC)**: testimonials, ratings, prices and outcome claims on landing pages are advertising.
- **Drip pricing**: ACCC current guidance, plus the specific obligations in the UTP amendments (Allens, Tier 3).
- **Fake urgency and confirm shaming**: targeted by the UTP regime from 1 July 2027 per Allens. Avoid both now.
- **Google spam policy**: cloaking during tests can get a site demoted or removed.
- **Privacy**: session replay can capture personal information typed into forms. Mask inputs and disclose Clarity and PostHog in the APP privacy policy ([[sfc-v1-au-privacy-spam-acl-obligations-2026-10-22]]).
- **Real images only**: hero and trust imagery comes from owned photos via `generateImage()`. Stock or invented "student" or "customer" photos alongside testimonials would be misleading as well as against the rule.
- **Licence traps**: GrowthBook and PostHog are open-core. Using their `enterprise/` or `ee/` code needs a commercial licence.

## Sources
1. https://web.dev/articles/why-speed-matters
2. https://web.dev/articles/vitals
3. https://developers.google.com/search/docs/appearance/page-experience
4. https://developers.google.com/search/docs/crawling-indexing/website-testing
5. https://www.evanmiller.org/how-not-to-run-an-ab-test.html
6. https://docs.growthbook.io/statistics/sequential
7. https://docs.growthbook.io/statistics/overview
8. https://www.nngroup.com/articles/web-form-design/
9. https://www.accc.gov.au/consumers/advertising-and-promotions/false-or-misleading-claims
10. https://www.accc.gov.au/business/pricing/price-displays
11. https://www.allens.com.au/insights-news/insights/2026/07/australias-new-unfair-trading-practices-regime-what-businesses-need-to-know/
12. https://support.google.com/adspolicy/answer/6020955
13. https://posthog.com/pricing
14. https://posthog.com/docs/experiments
15. https://learn.microsoft.com/en-us/clarity/setup-and-installation/about-clarity
16. https://github.com/growthbook/growthbook
17. https://github.com/PostHog/posthog
18. https://github.com/microsoft/clarity

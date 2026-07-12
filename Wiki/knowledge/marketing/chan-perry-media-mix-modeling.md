---
title: "Challenges and Opportunities in Media Mix Modeling (Chan & Perry, Google Research)"
slug: chan-perry-media-mix-modeling
domain: marketing
subtopic: attribution-measurement
source_type: paper
institution: "Google Research"
authors: ["David Chan", "Michael Perry"]
url: "https://research.google.com/pubs/archive/2d0395bc7d4d13ddedef54d744ba7748e8ba8dd1.pdf"
published: 2017
retrieved: 2026-07-12
evidence_grade: A2
grounds: [synthex, nexus, carsi]
tags: [mmm, media-mix-modeling, attribution, mta, causal-inference, measurement]
status: verified
---

# Challenges and Opportunities in Media Mix Modeling (Chan & Perry, Google Research)

> **Source:** Google Research · technical/statistics paper · [link](https://research.google.com/pubs/archive/2d0395bc7d4d13ddedef54d744ba7748e8ba8dd1.pdf) · retrieved 2026-07-12
> **Evidence grade:** A2 — Published by Google's internal research organisation, widely cited in the marketing-measurement literature (basis for Google's later open-source LightweightMMM/Meridian tooling), methodologically rigorous but not an independently peer-reviewed academic journal article, hence A2 not A1.

## Why this matters
This paper is a foundational technical reference for Marketing Mix Modeling (MMM) — the aggregate, causal-inference-based alternative to multi-touch attribution (MTA) — and explains why, in a privacy-constrained/cookie-limited world, MMM has become the dominant approach for cross-channel measurement at brands with substantial offline or long-cycle spend.

## Key claims
- **Media Mix Modeling is a statistical (regression/causal-inference) analysis of historical data used to measure ROI on advertising and marketing activities in aggregate**, as opposed to tracking individual user-level touchpoints.
- **MMM operates on aggregated (e.g., geo- or channel-level) data rather than device/user-level data**, making it robust to the loss of individual tracking signals (cookies, device IDs) that multi-touch attribution depends on.
- **A geo-level Bayesian hierarchical media mix model (GBHMMM) approach produces tighter, more reliable credible intervals than models restricted to national-level data alone**, by exploiting geographic variation in spend as a natural experiment.
- **MMM faces core methodological challenges** including collinearity between correlated media channels, correctly specifying adstock/carryover and saturation (diminishing-returns) effects, and separating causal media effect from confounding factors like seasonality and macroeconomic conditions.
- **The paper frames MMM and granular attribution methods as complementary, not competing** — each answers a different measurement question at a different level of granularity.

## Durable principles (the teaching)
1. Choose MMM (aggregate, geo/time-series causal modeling) when channels include offline/long-cycle spend, privacy constraints limit user-level tracking, or the decision is strategic budget allocation across channels.
2. Choose multi-touch/user-level attribution when the need is tactical, short-cycle, high-frequency optimization within digital channels with reliable tracking.
3. Explicitly model adstock (carryover) and saturation (diminishing returns) — treating media response as linear and instantaneous produces biased ROI estimates.
4. Use geographic or time variation in spend as a natural experiment to strengthen causal identification, rather than relying on correlation alone.
5. Treat MMM and MTA as complementary layers of a measurement stack, not a single either/or choice.

## Applicability
- **Synthex / Nexus** — Should anchor how `marketing-analytics-attribution` recommends a measurement stack across the portfolio: MMM for cross-brand/cross-channel strategic budget allocation, lighter-weight attribution for in-channel digital optimization, avoiding over-reliance on last-click or single-touch models.
- **CARSI (SEO/GEO/AEO)** — Long CARSI enrolment/franchise cycles and mixed online/offline touchpoints (roadshows, referrals) make MMM-style aggregate causal measurement more appropriate than pure click-based attribution for judging content and campaign ROI.

## Links & further reading
- [Challenges and Opportunities in Media Mix Modeling — Google Research](https://research.google.com/pubs/archive/2d0395bc7d4d13ddedef54d744ba7748e8ba8dd1.pdf)
- [Google Meridian (MMM) — References](https://developers.google.com/meridian/docs/basics/reference-list)

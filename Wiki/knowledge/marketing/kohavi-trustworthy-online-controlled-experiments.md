---
title: "Trustworthy Online Controlled Experiments: Five Puzzling Outcomes Explained"
slug: kohavi-trustworthy-online-controlled-experiments
domain: marketing
subtopic: performance
source_type: paper
institution: "ACM SIGKDD / Microsoft (KDD 2012)"
authors: ["Ron Kohavi", "Alex Deng", "Brian Frasca", "Roger Longbotham", "Toby Walker", "Ya Xu"]
url: "https://dl.acm.org/doi/10.1145/2339530.2339653"
published: 2012
retrieved: 2026-07-12
evidence_grade: A2
grounds: [synthex, nexus, carsi]
tags: [performance-marketing, cro, ab-testing, controlled-experiments, statistics, online-experimentation]
status: verified
---

# Trustworthy Online Controlled Experiments: Five Puzzling Outcomes Explained

> **Source:** ACM SIGKDD (Proceedings of the 18th ACM SIGKDD International Conference on Knowledge Discovery and Data Mining, KDD 2012) · peer-reviewed paper · [link](https://dl.acm.org/doi/10.1145/2339530.2339653) · retrieved 2026-07-12
> **Evidence grade:** A2 — Peer-reviewed paper at a top-tier ACM data-mining conference, authored by Microsoft's online-experimentation team (led by Ron Kohavi, the field's most-cited practitioner-researcher on A/B testing); grounded in real large-scale experiment data from Bing and other Microsoft properties. Graded A2 (completely reliable source, probably true) rather than A1 because individual "puzzling outcome" case studies are drawn from one company's experiment platform rather than independently replicated across multiple organizations.

## Why this matters
Every CRO/A-B-testing effort across Synthex (feature rollouts), CARSI (landing page and enrolment-flow tests), and RestoreAssist runs the same statistical risk this paper documents: experiments that look like clean wins or losses often hide confounds (novelty effects, ratio metrics, segment interaction, carryover from prior tests) that invalidate the naive read. This is the canonical, most-cited reference for why "just ship the A/B test and read the p-value" produces wrong decisions at scale.

## Key claims
- **A statistically significant result is not automatically a trustworthy one** — several of the "puzzling" cases documented were significant but wrong, caused by measurement or design flaws rather than a real treatment effect.
- **The Overall Evaluation Criterion (OEC) must be a single deliberately-chosen metric**, because optimizing multiple metrics or letting the reported metric drift between analyses produces misleading conclusions.
- **Ratio metrics and per-user metric definitions are a common source of Simpson's-paradox-style reversals** — segment-level results can contradict the aggregate result if the ratio's denominator changes across the population.
- **Novelty and primacy effects distort early experiment reads** — a treatment can look artificially strong (novelty) or artificially weak (primacy/adaptation) in the first days and only reach its true effect after users adapt.
- **Carryover effects from prior experiments contaminate later ones** when the same users are re-randomized into new tests without adequate cooldown, biasing subsequent results.
- **Experiment duration and power must be planned in advance** — stopping early on an apparently significant result ("peeking") inflates false-positive rates substantially.

## Durable principles (the teaching)
1. Define a single Overall Evaluation Criterion before running the test — don't let the "winning" metric be chosen after the fact.
2. Distrust early significant results — check for novelty/primacy effects by letting the test run its pre-planned duration.
3. Watch for ratio-metric reversals (Simpson's paradox) between aggregate and segment-level results before declaring a winner.
4. Isolate experiments from carryover contamination — re-randomize or cool down between sequential tests on the same population.
5. Compute required sample size and duration up front; never stop early purely because a result looks significant ("peeking" inflates false positives).

## Applicability
- **Synthex / Nexus** — Apply pre-registered OECs and fixed test durations to Synthex feature/UI experiments and Nexus campaign A/B tests; audit for novelty effects before declaring a content or posting-time test a winner.
- **CARSI** — CARSI landing-page and enrolment-flow CRO tests should define a single OEC (e.g., completed enrolment, not clicks) in advance and guard against peeking, given the platform's relatively low weekly traffic where false positives from early stopping are especially likely.

## Links & further reading
- [Trustworthy Online Controlled Experiments (ACM DL)](https://dl.acm.org/doi/10.1145/2339530.2339653)
- [exp-platform.com — Ron Kohavi's experimentation research page](https://exp-platform.com/)

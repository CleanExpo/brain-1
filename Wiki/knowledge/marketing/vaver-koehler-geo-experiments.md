---
title: "Measuring Ad Effectiveness Using Geo Experiments"
slug: vaver-koehler-geo-experiments
domain: marketing
subtopic: measurement
source_type: paper
institution: "Google Inc."
authors: ["Jon Vaver", "Jim Koehler"]
url: "https://research.google/pubs/measuring-ad-effectiveness-using-geo-experiments/"
published: 2011
retrieved: 2026-07-12
evidence_grade: B2
grounds: [synthex, nexus, carsi]
tags: [incrementality, geo-experiments, lift-testing, randomized-experiments, google-research]
status: verified
---

# Measuring Ad Effectiveness Using Geo Experiments

> **Source:** Google Inc. · paper · [link](https://research.google/pubs/measuring-ad-effectiveness-using-geo-experiments/) · retrieved 2026-07-12
> **Evidence grade:** B2 — usually reliable primary-source industrial research; methodologically rigorous and widely cited as the origin paper for geo-based incrementality testing (later commercialized as "GeoLift"-style methods), but not independently peer-reviewed in an academic journal.

## Why this matters
This is the foundational methodology behind geo-based incrementality/lift testing — randomizing non-overlapping geographic regions into treatment/control to measure the true causal effect of advertising, independent of attribution-model or MMM assumptions. It is the rigorous complement to the MMM sources already in the corpus: MMM estimates lift statistically from observational spend data, geo experiments estimate it via actual randomized intervention.

## Key claims
- **Randomization at the geo level solves the fundamental attribution problem.** Non-overlapping geographic regions are randomly assigned to control or treatment (ad-exposed) conditions, giving a causal estimate of incremental effect rather than a correlational one.
- **Geo experiments are conceptually simple and results are easy to interpret**, in contrast to black-box multi-touch attribution models.
- **A systematic design process exists** for selecting geos, sizing the test, and choosing spend levels to detect a target lift with acceptable statistical power.
- **The response model relates incremental outcome (e.g., conversions, revenue) to incremental spend** in each treated geo relative to matched control geos, allowing an implied ROI/iROAS estimate.
- **Geo experiments can validate or calibrate other measurement approaches** (e.g., MMM coefficients, last-click attribution) by providing a ground-truth causal benchmark.
- **Care is required in geo selection and matching** — regions must be large enough to avoid cross-border leakage/spillover and similar enough in baseline behavior to serve as valid controls.

## Durable principles (the teaching)
1. Only randomized (or quasi-randomized, well-matched) intervention establishes causal incrementality — observational attribution and correlation-based models cannot.
2. Geography is a practical randomization unit when individual-level randomization is infeasible or blocked by privacy constraints.
3. Simplicity and interpretability of a measurement method matter for organizational trust and adoption, not just statistical elegance.
4. Any indirect measurement method (MMM, multi-touch attribution) should periodically be validated against a randomized "gold standard" like a geo experiment.

## Applicability
- **Synthex / Nexus** — When claiming a campaign or channel "drove" growth for a Nexus brand, prefer a geo/holdout experiment over attribution-tool output; use it to calibrate or sanity-check MMM-derived channel coefficients already in the marketing corpus.
- **CARSI** — Not customer-facing; internally useful if CARSI ever runs paid-lead-gen experiments across regions/franchise territories to prove incremental enrollment lift.

## Links & further reading
- [Measuring Ad Effectiveness Using Geo Experiments (Google Research)](https://research.google/pubs/measuring-ad-effectiveness-using-geo-experiments/)
- [PDF version](https://services.google.com/fh/files/blogs/geo_experiments_final_version.pdf)

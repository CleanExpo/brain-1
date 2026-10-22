---
title: "Analyzing the Expressive Range of a Level Generator"
slug: smith-whitehead-expressive-range
domain: game-development
subtopic: evaluating-generated-content
source_type: paper
institution: "University of California Santa Cruz, Expressive Intelligence Studio"
authors: ["Gillian Smith", "Jim Whitehead"]
url: "https://www.pcgworkshop.com/archive/smith2010analyzing.pdf"
published: 2010
retrieved: 2026-10-22
evidence_grade: B1
jurisdiction: [AU, NZ]
game: [scenario, decision]
apprentice_year: 2
grounds: [restoration-world]
tags: [expressive-range, evaluation, pcg, level-generator, histograms]
status: draft
---
# Analyzing the Expressive Range of a Level Generator

> **Source:** UC Santa Cruz · paper · [Smith and Whitehead 2010](https://www.pcgworkshop.com/archive/smith2010analyzing.pdf) · retrieved 2026-10-22
> **Evidence grade:** B1 — peer-reviewed workshop paper (Workshop on Procedural Content Generation in Games, 2010, copyright 2010 ACM) read in full text.

## Why this matters
A generator that makes thousands of houses is useless if they are all alike or all easy. This is the standard method for measuring how varied a generator really is, so we can test our scenario and house generators before players meet them.

## Key claims
- Abstract: instead of counting levels or time to generate, the method examines the variety of generated levels and the effect of changing input parameters, and can expose unexpected biases and holes in the range.
- Section 1: a generator that makes tens of thousands of levels in minutes is useless if many are effectively identical; worth is judged by the style and range of levels.
- The method is applied to Launchpad, a 2D platformer level generator; all graphs in the paper use 10,000 generated levels.
- Section 4.2: two metrics are defined, linearity and leniency, chosen because they are global, emergent qualities of a level rather than the generator's own input parameters.
- Linearity is measured by linear regression over the level's profile and normalised to 0 (highly linear) to 1 (highly non-linear); the authors note levels rarely scored above 0.7, itself a finding about the generator's bias.
- The range is viewed as 2D histograms whose axes are such metrics, and generators or parameter settings are compared by differencing the graphs.
- Jurisdiction note: US university work on platformers; the method, not the metrics, transfers.

## Durable principles
1. Measure outputs on metrics the generator did not directly optimise.
2. Sample thousands, then look at the histogram, not at a few hand-picked examples.
3. Holes in the range are findings: they show what the generator can never produce.

## In the game
- **Scenario range report, build team year 2 (our design):** for every generator release, sample 10,000 scenarios and plot two or three emergent metrics (decision count, total drying time, cost, number of rooms affected, difficulty rating) as histograms before release.
- **Bias alarms (our design):** fail the build if a difficulty tier or a damage class (for example category 3 water) is missing from the range.
- **Fairness for assessment (our design):** use the same range report to show that assessment houses are of equal difficulty across candidates.

## Links
- Source: [paper PDF](https://www.pcgworkshop.com/archive/smith2010analyzing.pdf)
- Related: [[togelius-search-based-pcg-survey]], [[summerville-pcgml-survey]], [[zheng-llm-as-a-judge]]

---
title: "WaveFunctionCollapse (reference implementation README)"
slug: gumin-wavefunctioncollapse-readme
domain: game-development
subtopic: procedural-generation
source_type: guidance
institution: "Maxim Gumin (GitHub user mxgmn)"
authors: ["mxgmn"]
url: "https://github.com/mxgmn/WaveFunctionCollapse"
published: undated
retrieved: 2026-10-22
evidence_grade: B2
jurisdiction: [AU, NZ]
game: [building-model]
apprentice_year: 1
grounds: [restoration-world]
tags: [wave-function-collapse, tiled-model, overlapping-model, constraint-propagation]
status: draft
---
# WaveFunctionCollapse (reference implementation README)

> **Source:** Maxim Gumin · guidance · [mxgmn/WaveFunctionCollapse](https://github.com/mxgmn/WaveFunctionCollapse) · retrieved 2026-10-22
> **Evidence grade:** B2 — the originating author's own documentation, but a README with no date shown and no peer review (see [[karth-smith-wfc-constraint-solving]] for the reviewed analysis).

## Why this matters
This is the algorithm the build team would run to lay out room and fitting tiles. The README says what the two modes need as input, so we can plan the art and rule data.

## Key claims
- The README describes WFC as bitmap and tilemap generation from a single example, and says it does not do real quantum mechanics (it uses real-valued coefficients).
- Goal stated on the page: output contains only NxN patterns found in the input (C1), and pattern frequencies roughly match the input (weak C2).
- Overlapping model: counts NxN patterns (N typically 3) from a sample bitmap, optionally with rotations and reflections; each output cell starts as a superposition of patterns.
- Simple tiled model: tiles plus adjacency rules instead of a sample bitmap; the README derives it from the NxN=1x2 case by storing probabilities of single colours/tiles, with adjacency data in place of a sample bitmap.
- Loop: start fully unobserved; observe (collapse) the lowest nonzero-entropy element; propagate constraints; repeat until all are observed or none with nonzero entropy remain.
- A contradiction (all coefficients of an element zero) stops the run without output; the README says this is rare in practice even though the underlying problem is NP-hard.
- The README says WFC turns texture synthesis into constraint satisfaction, currently with AC-4, and that constraints can be added so manually started levels can be completed.
- Jurisdiction note: US-authored open-source code; the licence text was not read on the page, so check the LICENSE file before shipping any of it.

## Durable principles
1. Choose the tiled model when designers can name tiles and which edges join; choose overlapping when only example art exists.
2. Pre-placed constraints let a designer fix what matters (the burst pipe location) and let the generator fill the rest.
3. Read the licence before copying code; the algorithm idea is separate from the implementation.

## In the game
- **Hazard-first layouts, build team year 1 (our design):** pin the damage source (a failed hose, a roof leak point) as a constraint and let WFC build the house around it so every scenario starts from a known cause.
- **Tile sets per house style (our design):** the tiled model needs hand-made tiles and adjacency rules, so the house-style library is an art and data task before it is a code task.
- **Failure handling (our design):** on contradiction, re-seed and log the seed; never ship a partial house.

## Links
- Source: [GitHub README](https://github.com/mxgmn/WaveFunctionCollapse)
- Related: [[karth-smith-wfc-constraint-solving]], [[merrell-computer-generated-residential-layouts]]

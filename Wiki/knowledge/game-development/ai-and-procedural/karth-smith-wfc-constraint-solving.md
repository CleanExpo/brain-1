---
title: "WaveFunctionCollapse is Constraint Solving in the Wild"
slug: karth-smith-wfc-constraint-solving
domain: game-development
subtopic: procedural-generation
source_type: paper
institution: "University of California Santa Cruz (FDG 2017)"
authors: ["Isaac Karth", "Adam M. Smith"]
url: "https://adamsmith.as/papers/wfc_is_constraint_solving_in_the_wild.pdf"
published: 2017
retrieved: 2026-10-22
evidence_grade: B1
jurisdiction: [AU, NZ]
game: [building-model, scenario]
apprentice_year: 1
grounds: [restoration-world]
tags: [wave-function-collapse, constraint-solving, procedural-generation, fdg]
status: draft
---
# WaveFunctionCollapse is Constraint Solving in the Wild

> **Source:** University of California Santa Cruz · paper · [WaveFunctionCollapse is Constraint Solving in the Wild](https://adamsmith.as/papers/wfc_is_constraint_solving_in_the_wild.pdf) · retrieved 2026-10-22
> **Evidence grade:** B1 — peer-reviewed conference paper (FDG'17, Hyannis, 14-17 August 2017) read in full text; author-hosted copy.

## Why this matters
Restoration World needs houses, rooms and damage layouts that differ every run but are never impossible (a door into a wall, a bath in a hallway). This paper explains why WFC does that and where it fails, which tells the build team when to use it and when a real solver is needed.

## Key claims
- Abstract: WFC (by Maxim Gumin) generates new images in the style of given examples by ensuring every local window of the output occurs somewhere in the input.
- Abstract: operationally, WFC is a non-backtracking, greedy search method; the paper reads it as an instance of constraint solving.
- Section 4 pseudocode: on a contradiction the algorithm throws an error and quits, and the text says Gumin's algorithm does not implement local backtracking. A failed run is discarded and restarted, not repaired.
- Cell choice: the lowest-entropy cell is picked first, which the paper equates with the minimum remaining values heuristic (most constrained variable first). A cell with one valid pattern has entropy 0; a cell with none is a contradiction.
- The authors build a surrogate WFC in answer set programming using Clingo to probe the algorithm's strengths against a complete solver (Section 2.4 onward).
- Section 1: WFC spread through the indie and hobby game community in 2016 and 2017 via social media animations; Gumin is quoted noting that humans drawing often follow a minimal-entropy heuristic themselves.
- Jurisdiction note: US research; the algorithm is jurisdiction-neutral and applies unchanged to AU and NZ house types.

## Durable principles
1. Local rules only guarantee local plausibility; whole-house rules (a wet area must have a drain, a house needs one kitchen) need a separate check or a solver.
2. A generator that can fail needs a retry budget and a fallback, because contradiction is a normal outcome.
3. Fast and greedy suits runtime; complete and slow suits authored showcase scenarios.

## In the game
- **House skeleton generator, build team year 1 (our design):** run WFC on a tile grid for room adjacency and fittings, with a hard post-check (one kitchen, a drain per wet area, an exit path) and re-seed on failure.
- **Seeded scenarios (our design):** store the WFC seed with each generated house so a trainer or assessor can replay the same house for every player in an assessment.
- **Authoring tools (our design):** use a Clingo/answer-set pass for must-have layouts (assessment houses) where a guarantee beats speed.

## Links
- Source: [paper PDF](https://adamsmith.as/papers/wfc_is_constraint_solving_in_the_wild.pdf)
- Related: [[gumin-wavefunctioncollapse-readme]], [[merrell-computer-generated-residential-layouts]], [[smith-whitehead-expressive-range]]

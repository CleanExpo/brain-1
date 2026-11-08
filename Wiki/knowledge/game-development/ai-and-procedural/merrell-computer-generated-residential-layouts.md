---
title: "Computer-Generated Residential Building Layouts"
slug: merrell-computer-generated-residential-layouts
domain: game-development
subtopic: procedural-houses
source_type: paper
institution: "Stanford University"
authors: ["Paul Merrell", "Eric Schkufza", "Vladlen Koltun"]
url: "https://www.cs.princeton.edu/courses/archive/spring11/cos598A/pdfs/Merrell10a.pdf"
published: undated
retrieved: 2026-10-22
evidence_grade: B1
jurisdiction: [AU, NZ]
game: [building-model, scenario]
apprentice_year: 1
grounds: [restoration-world]
tags: [floor-plans, bayesian-network, stochastic-optimization, residential, procedural-houses]
status: draft
---
# Computer-Generated Residential Building Layouts

> **Source:** Stanford University · paper · [Merrell, Schkufza, Koltun](https://www.cs.princeton.edu/courses/archive/spring11/cos598A/pdfs/Merrell10a.pdf) · retrieved 2026-10-22
> **Evidence grade:** B1 — computer graphics research paper read in full text; copy hosted on a Princeton course site; the venue line was not visible in the extracted text.

## Why this matters
The game needs believable houses with the right rooms next to each other (wet areas, laundry, roof space). This paper is the closest published method for generating residential floor plans from a short brief such as "3 bed, 2 bath, 180 square metres".

## Key claims
- Abstract: given high-level requirements, an architectural program is synthesised with a Bayesian network trained on real-world data, realised as floor plans by stochastic optimisation, then built into a 3D building with internal structure.
- Introduction: inputs are a concise, possibly incomplete list such as bedrooms, bathrooms and approximate square footage; they are expanded into a program listing rooms, adjacencies and desired sizes.
- Section 4: the training sets for the three networks were 40, 50 and 30 real-world architectural programs, so the model's range is tied to a small corpus.
- Section 5: floor plans are found with the Metropolis algorithm, starting from a canonical high-cost grid of equal rooms, with annealing; one illustrated optimisation took 35 seconds.
- Section 7: models shown in the paper took a few seconds to 7 minutes on a single-threaded implementation.
- Section 8: the authors say the procedure is idealised and ignores site-specific and client-specific factors that architects weigh, such as climate, views and the client's personality.
- Jurisdiction note: layouts were learned from the authors' own (non-Australian) corpus; AU and NZ houses (slab-on-ground, wet-area rules, subfloor and roof-space access) are not represented.

## Durable principles
1. A brief becomes a program (rooms, adjacency, size), then a plan; keep those layers separate in our pipeline.
2. Learned layouts inherit the bias of a small training set.
3. Client and site factors are outside the method, which is where a restoration scenario's story lives.

## In the game
- **Scenario briefs, build team year 1 (our design):** a scenario card (house type, bedrooms, storeys, era) feeds an adjacency program, then the layout; the player sees only the house.
- **Our own AU corpus (our design):** author 30-50 AU and NZ adjacency programs by hand per house type (the paper's own scale of training data) rather than rely on US-derived layouts.
- **Damage overlay (our design):** place water, fire or mould sources after the layout is fixed, using the adjacency graph to decide where damage spreads (wet wall to adjacent room).

## Links
- Source: [paper PDF](https://www.cs.princeton.edu/courses/archive/spring11/cos598A/pdfs/Merrell10a.pdf)
- Related: [[mueller-procedural-modeling-of-buildings]], [[karth-smith-wfc-constraint-solving]], [[smith-whitehead-expressive-range]]

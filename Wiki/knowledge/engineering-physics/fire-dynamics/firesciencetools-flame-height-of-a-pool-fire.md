---
title: "Flame Height of a Pool Fire - Fire Protection Engineering (FPE) Teaching Tool"
slug: firesciencetools-flame-height-of-a-pool-fire
domain: engineering-physics
subtopic: fire-dynamics
source_type: video
institution: "firesciencetools.com (independent fire protection engineering teaching aids)"
authors: ["presenter not named in the captions or description"]
url: "https://www.youtube.com/watch?v=7MSij7-kt5g"
published: 2011-03-10
retrieved: 2026-10-23
evidence_grade: B2
jurisdiction: [global]
game: [hazard, building-model]
apprentice_year: 3
grounds: [restoration-world, restoreassist, carsi]
tags: [video, flame-height, heskestad, heat-release-rate, sfpe-handbook, test-vector]
status: draft
---
# Flame Height of a Pool Fire (FPE Teaching Tool)

> **Source:** firesciencetools.com YouTube channel · short video, 2 min 3 s · [YouTube 7MSij7-kt5g](https://www.youtube.com/watch?v=7MSij7-kt5g) · upload date 2011-03-10 per YouTube metadata (yt-dlp) · retrieved 2026-10-23
> **Evidence grade:** B2 — a worked example of a handbook equation by a fire protection engineering educator; the presenter is unnamed and the equation is cited to the SFPE Handbook (4th edition) but the handbook was not opened. Read: the full description and the full caption text (1,154 characters). The result was recomputed by us and agrees.

**Timestamps:** a stamp in square brackets is the start of the caption block (about 20 seconds long) in which the words are spoken; about m:ss marks a time located word by word in the caption track. In a range, the last stamp is the start of the last block, so the words can run up to 20 seconds past it.

## Why this matters
It gives one clear equation and one numeric example for flame height from heat release rate and fire diameter, a check value for any flame-height or plume code in the fire model.

## Key claims
- **Source of equation.** The description says it uses equation 8 from section 2-3, chapter 1 of the 4th edition of the SFPE handbook, to give the 50 percent average flame height from diameter and heat release rate.
- **Equation.** [0:25-1:08] Flame height = 0.235 x Q^(2/5) - 1.02 x D, with Q the heat release rate in kW and D the fire diameter in metres.
- **Meaning.** [0:25] The 50 percent flame height is the average flame height, the height seen by eye.
- **Worked example.** [0:01-1:28] A pool fire of 1.7 m diameter and 1,000 kW gives 1.99 m. Our check: 0.235 x 1000^0.4 = 3.725; minus 1.02 x 1.7 = 1.734; result 1.99 m.
- **Assumptions.** The description says there are assumptions such as normal atmospheric conditions, and refers the viewer to the handbook section.
- **Hard input.** [1:28-1:49] The heat release rate is the difficult term to obtain unless the fire is burned under a hood with oxygen calorimetry; the speaker defers estimation to another video.
- **Disclaimer.** The description says the videos are guides for educational purposes only and need verification by qualified personnel.

## Durable principles
1. Flame height scales with the two-fifths power of heat release rate, less a term in the fire diameter.
2. Heat release rate is the quantity that is hardest to know; get it from calorimetry or from fuel type and area.

## Key quotes (fair use, short)
None kept; the content is an equation and is stated above.

## In the game
- **fire: flame height visual and ignition of ceiling (our design):** flame height from heat release rate drives whether flames reach the ceiling in a room of given height (2.4 m): at 1,000 kW and 1.7 m diameter the flame is about 2.0 m, below a 2.4 m ceiling. The equation is for a pool fire; sofas and rooms differ, and it is not in the research brief's M6, so this is an extension.
- **test vector (our design):** (D = 1.7 m, Q = 1000 kW, H = 1.99 m) with tolerance 0.02 m, usable if the game adopts this correlation.

## Links
- Source: [YouTube 7MSij7-kt5g](https://www.youtube.com/watch?v=7MSij7-kt5g)
- Related: [[istructe-fundamentals-of-structural-fire-engineering-walls]]

---
title: "What is Wood (11): Isotherms (Aalto University Wood Science, Callum Hill)"
slug: aalto-what-is-wood-11-sorption-isotherms
domain: engineering-physics
subtopic: moisture-in-materials
source_type: lecture-series
institution: "Aalto University, Wood Material Science and Technology research group (Finland)"
authors: ["Callum Hill (named as the series lecturer in the description)"]
url: "https://www.youtube.com/watch?v=HnoyRKn8E7s"
published: 2021-01-14
retrieved: 2026-10-23
evidence_grade: B2
jurisdiction: [global]
game: [building-model, hazard]
apprentice_year: 2
grounds: [restoration-world, restoreassist, carsi]
tags: [video, wood, sorption-isotherm, adsorption, desorption, scanning-curve, equilibrium-moisture-content, hysteresis]
status: draft
---
# What is Wood (11): Isotherms (Aalto University)

> **Source:** Aalto University - Wood Science YouTube channel · short lecture, 2 min 33 s · [YouTube HnoyRKn8E7s](https://www.youtube.com/watch?v=HnoyRKn8E7s) · upload date 2021-01-14 per YouTube metadata (yt-dlp) · retrieved 2026-10-23
> **Evidence grade:** B2 — a university research group's short lecture by a named wood-science professor (credentials in the description); qualitative only, no numbers beyond the 95 percent humidity limit. Read: the description and the whole caption text. Auto-captions; the lecture refers to curves drawn on screen that are not in the text.

**Timestamps:** a stamp in square brackets is the start of the caption block (about 20 seconds long) in which the words are spoken; about m:ss marks a time located word by word in the caption track. In a range, the last stamp is the start of the last block, so the words can run up to 20 seconds past it.

## Why this matters
Wet timber does not dry to a single fixed moisture content for a given humidity. This short lecture states the vocabulary the game's wood model needs: adsorption and desorption curves, boundary curves and scanning curves.

## Key claims
- **Two curves.** [0:09] The adsorption curve and the desorption curve are plotted against relative humidity, with an experimental limit of 95 percent relative humidity.
- **Why "isotherm".** [0:29-0:49] Such curves are called sorption isotherms because they are measured at constant temperature; a different temperature gives different data, and temperature must not vary during the experiment or it invalidates it.
- **Real conditions.** [1:11] In real life wood is seldom at equilibrium because atmospheric humidity moves constantly; the speaker says it is most often between about 30 and 60 percent, depending on place and environment.
- **Boundary curves.** [1:31] The curves from the experiment represent extreme situations and are called boundary curves.
- **Scanning curves.** [1:51] With fluctuating humidity, wood's moisture content follows paths inside the boundary curves, called scanning curves; the speaker cannot draw them exactly because they depend on the history of the sample.
- **Rarity of equilibrium.** [2:13] A true equilibrium moisture content is, in his words, the sort of thing you only get in experiments.

## Durable principles
1. Equilibrium moisture content depends on the path taken (wetting or drying) and on history, not on humidity alone.
2. The measured wetting and drying curves are the outer limits; real wood sits between them.
3. Sorption data are only comparable at a fixed temperature.

## Key quotes (fair use, short)
None kept; auto-caption text.

## In the game
- **building-model: timber EMC (our design):** model wood moisture with two boundary curves (wetting, drying) and a state that moves between them, rather than one lookup of EMC against relative humidity. How wide the gap is for the species the game uses is not given here; that needs a data source (open gap, see the domain file).
- **scenario: why drying a joist to "50 percent room humidity" does not give one answer (our design):** the player's reading depends on whether the timber was wetted or dried last.
- **limit:** no numbers beyond the 95 percent limit; do not hard-code curve values from this note.

## Links
- Source: [YouTube HnoyRKn8E7s](https://www.youtube.com/watch?v=HnoyRKn8E7s)
- Related: [[tudelft-pbfd1x-temperature-and-humidity-facade-moisture]], [[nptel-iitm-downstream-processing-lec-36-drying]]

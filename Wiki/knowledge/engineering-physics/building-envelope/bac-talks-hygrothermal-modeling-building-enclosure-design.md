---
title: "BAC Talks: Hygrothermal Modeling and Building Enclosure Design (Boston Architectural College)"
slug: bac-talks-hygrothermal-modeling-building-enclosure-design
domain: engineering-physics
subtopic: building-envelope
source_type: talk
institution: "Boston Architectural College (BAC Talks series)"
authors: ["Charles Pellini", "second speaker's name garbled in the captions"]
url: "https://www.youtube.com/watch?v=58beFlgjB4c"
published: 2021-06-16
retrieved: 2026-10-23
evidence_grade: B3
jurisdiction: [global]
game: [building-model, hazard, decision]
apprentice_year: 3
grounds: [restoration-world, restoreassist, carsi]
tags: [video, wufi, dew-point-method, mould-index, climate-dependence, vapour-barrier, air-barrier]
status: draft
---
# BAC Talks: Hygrothermal Modeling and Building Enclosure Design

> **Source:** Boston Architectural College YouTube channel · talk, 55 min · [YouTube 58beFlgjB4c](https://www.youtube.com/watch?v=58beFlgjB4c) · upload date 2021-06-16 per YouTube metadata (yt-dlp) · retrieved 2026-10-23
> **Evidence grade:** B3 — two practising speakers (one names Houston and the other Fairbanks as where they work) presenting simulation results without showing inputs; auto-generated captions with name errors ("lyle axolaris"). Read: the YouTube captions (50,929 characters); passages [17:21-20:50] and [38:55-44:46] in full, the rest skimmed at about one chunk in seven. The description is empty. Claims limited to the passages read.

**Timestamps:** a stamp in square brackets is the start of the caption block (about 20 seconds long) in which the words are spoken; about m:ss marks a time located word by word in the caption track. In a range, the last stamp is the start of the last block, so the words can run up to 20 seconds past it.

## Why this matters
It shows the same wall behaving safely in one climate and failing in another, with mould-index results from a hygrothermal simulation, and explains why the old dew-point snapshot method misleads. That is the reasoning behind the game's climate-dependent wall outcomes.

## Key claims
- **Dew point method.** [17:21-19:27] For a code-compliant Boston wall (2x4 frame, batts, plywood, 2 in of faced EPS), plotting the winter temperature gradient with 70 F inside, 26.5 F outside and 60 percent RH inside gives a dew point of 51 F (as spoken at about 18:36) falling in the fibreglass; DERIVED: the dew point of air at 70 F and 60 percent RH is 55.5 F (13.05 C), so the spoken 51 F is about 4.5 F low (CAPTION-UNCERTAIN: the speaker may have used different inputs; the location of the dew-point plane in the wall depends on the exact value); the traditional step was to put a vapour barrier on the warm side of that plane.
- **Why that is too simple.** [19:27-20:50] It uses one hour of the 8,760 in a year; the summer dew-point position falls at the outer plywood, so condensation is expected there; and it centres on vapour diffusion when exfiltrating air through gaps and holes carries much more moisture, especially in cold climates.
- **Case wall A and B.** [39:15-39:55] A "Fairbanks wall": gypsum with interior polyethylene, 2x6 studs, fibreglass, plywood, a vapour-open water barrier, 3 in of mineral wool and a rain screen. A "Houston wall": metal studs, no interior vapour barrier, 2 in of mineral wool.
- **Fairbanks wall in Fairbanks.** [40:16-40:56] The sheathing wets in winter and dries each summer, staying below its safe storage capacity, with no mould growth.
- **Fairbanks wall in Houston.** [40:56-41:58] Humid, rainy late summer loads moisture that "backs up" at the interior vapour barrier; the OSB storage capacity is overloaded, and the simulation gives a mould index of 3.7, called unacceptable by the speaker.
- **Houston wall in Houston.** [41:58-42:41] With vapour-open layers, moisture flows through to the dehumidified, air-conditioned interior (95 percent RH outside, 40 to 60 percent inside); mould index 0.0.
- **Houston wall in Fairbanks.** [42:41-44:04] Winter wetting is too high to dry out in summer; mould index 5.0. The speaker attributes the condensation to the thin (2 in) exterior insulation keeping the plywood colder than the dew point for more hours, and says the air barrier does most of the work of stopping vapour entering by air leakage.
- **Insulation placement.** [44:04-44:26] If all insulation were outside the plywood it would stay warm and dry and never see condensation (the speaker's statement for extreme cold climates).

## Durable principles
1. A wall is safe only for the climate it was designed for; moisture sources (inside exfiltration in cold, outside humidity and rain in hot-humid) differ.
2. The speaker prefers an hourly hygrothermal simulation to a single-condition dew-point calculation, because the latter uses one of 8,760 hours.
3. Air leakage, not diffusion, carries most of the moisture in cold climates (speaker's claim).

## Key quotes (fair use, short)
None kept; auto-caption text.

## In the game
- **hazard/model: climate-specific wall outcomes (our design):** the pairs above (3.7, 0.0, 5.0) are simulation outputs on a 0 to 6 mould index scale and can serve as plausibility targets for the game's wall-by-climate results; the speakers give no material inputs, so they are not test vectors.
- **cross-check of M4:** the mould-index scale and the use of index 3 as a limit agree with the VTT scale in the spec and the NCC target in [[abcb-ncc-2022-webinar-condensation-management]].
- **decision: wrong-climate fix (our design):** repair work that copies a cold-climate detail (interior vapour barrier) into a hot-humid, air-conditioned home reproduces the Fairbanks-in-Houston case; flag it. Matches [[lstiburek-2nd-law-wufi-vapor-pressure]].

## Links
- Source: [YouTube 58beFlgjB4c](https://www.youtube.com/watch?v=58beFlgjB4c)
- Related: [[lstiburek-cup-of-joe-flow-through-assemblies]], [[bcit-tariku-hygrothermal-wall-systems-marine-climates]]

---
title: "Steel in Fire: Worked Example, heat transfer and column design (FireSUN, Stellenbosch University)"
slug: firesun-steel-in-fire-worked-example-column-heat-transfer
domain: engineering-physics
subtopic: structures-and-materials
source_type: lecture-series
institution: "Stellenbosch University, structural fire engineering postgraduate module (FireSUN channel)"
authors: ["lecturer not named in the captions or description"]
url: "https://www.youtube.com/watch?v=JxgiKobguEo"
published: 2019-07-25
retrieved: 2026-10-23
evidence_grade: B2
jurisdiction: [global]
game: [building-model, hazard]
apprentice_year: 4
grounds: [restoration-world, restoreassist, carsi]
tags: [video, steel, fire, eurocode, standard-fire, gypsum-protection, section-factor, column-capacity]
status: draft
---
# Steel in Fire: Worked Example (FireSUN, Stellenbosch University)

> **Source:** FireSUN YouTube channel, part of a Stellenbosch University structural fire engineering postgraduate module · lecture, 26 min · [YouTube JxgiKobguEo](https://www.youtube.com/watch?v=JxgiKobguEo) · upload date 2019-07-25 per YouTube metadata (yt-dlp) · retrieved 2026-10-23
> **Evidence grade:** B2 — a university module with a worked calculation following the Eurocode method; the speaker is not named and captions are automatic. Read: the description and the YouTube captions (24,369 characters) at passages [0:03-2:09], [7:06-10:15], [14:06-16:36] and [22:44-23:24]; the middle (section-factor geometry, capacity formula) was skimmed. The calculation sheet the lecturer refers to was not available to us, so no calculation was reproduced.

**Timestamps:** a stamp in square brackets is the start of the caption block (about 20 seconds long) in which the words are spoken; about m:ss marks a time located word by word in the caption track. In a range, the last stamp is the start of the last block, so the words can run up to 20 seconds past it.

## Why this matters
It shows, step by step, how fast an unprotected steel column heats in a standard fire and how much a gypsum board box slows that. It is the physics behind why the game should treat unprotected steel as quickly failing and plasterboard lining as real fire protection, including the lecturer's remark on moisture in the board.

## Key claims
- **Problem.** [1:05] A steel column (grade 355 as heard in the captions, partly garbled) in the middle of a room, exposed to a 30-minute standard fire, unprotected and then with a box of gypsum board, with a compressive capacity check for a 5 m effective length.
- **Standard fire.** [7:27] The gas temperature at the end of 30 minutes in the standard fire is 842 C. (Our check against the ISO 834 curve 345 x log10(8t + 1) + 20 with t = 30 min: 841.8 C.)
- **Method.** [8:09-9:52] A step-by-step heat balance with a 5-second time step as in the Eurocode guidance (360 steps for 30 minutes); convective and radiative heat transfer from the gas; the first step raises the steel by 0.32 C.
- **Radiation takes over.** [8:51] Convection governs at first; later the radiation term (fourth power of temperature, in kelvin) dominates.
- **Section factor.** [5:41] The heated perimeter over area (Hp/A) is the section factor that controls how fast a section heats; [7:06] a correction accounts for shadowing of flanges.
- **Unprotected result.** [14:06] The unprotected steel temperature approaches the gas temperature near the end of the fire; the lecturer says the strength has dropped to about 10 percent of its original value.
- **Protected result.** [14:27] With gypsum board box protection the temperature roughly halves, from about 800 C to about 400 C, and the remaining yield strength is much higher. [22:44] The capacity increases by more than nine times; the unprotected column is very unlikely to be adequate while the protected one has a good chance.
- **Moisture note.** [23:04] More advanced analyses can include the moisture in the gypsum board, which would lower the temperature further because energy goes into evaporating the water; this example did not include it.
- **Specific heat.** [14:51] Using a constant specific heat gives a final temperature in the 809 to 828 C range against a variable value, and is the simpler conservative choice for the course.

## Durable principles
1. Heating rate of steel depends on its section factor and any insulation; thin, exposed sections heat fastest.
2. Gypsum board box protection roughly halves the final steel temperature in the example (about 800 C to about 400 C); the lecturer remarks that moisture in the board would lower it further, which the example did not include.
3. The lecturer says unprotected steel at about 800 C has dropped to about 10 percent of its original strength.

## Key quotes (fair use, short)
None kept; paraphrased with timestamps.

## In the game
- **fire/structure: steel member temperature (our design):** a lumped heat balance for steel members under the fire model's gas temperature, with protection as a parameter. The 842 C at 30 minutes and the 0.32 C first step are check values for an implementation of the same method; the lecture's section properties were not captured, so the 0.32 C figure cannot be reproduced without the sheet.
- **building-model: wet plasterboard in a fire (our design, hypothesis):** the lecturer's remark suggests damp lining boards change fire protection; we do not know the direction for board already water-damaged (it may be degraded or have lost chemically bound water), and this source does not cover it.
- **Spec cross-check:** the spec's M6 covers hot-gas layer temperature, not member temperature; this is an extension, not a check of a spec value.

## Links
- Source: [YouTube JxgiKobguEo](https://www.youtube.com/watch?v=JxgiKobguEo)
- Related: [[nptel-iitkgp-rac-lesson-34-heat-transfer-through-buildings]]

---
title: "Ceiling Jet Temperature and Velocity (Alpert's correlation) - FPE teaching tool"
slug: firesciencetools-ceiling-jet-temperature-velocity-alpert
domain: engineering-physics
subtopic: fire-dynamics
source_type: video
institution: "firesciencetools.com (independent fire protection engineering teaching aids)"
authors: ["presenter not named in the captions or description"]
url: "https://www.youtube.com/watch?v=csJfjEtWIcE"
published: 2011-04-16
retrieved: 2026-10-23
evidence_grade: B2
jurisdiction: [global]
game: [hazard, equipment, building-model]
apprentice_year: 3
grounds: [restoration-world, restoreassist, carsi]
tags: [video, ceiling-jet, alpert, detector-activation, sprinkler, heat-release-rate, test-vector]
status: draft
---
# Ceiling Jet Temperature and Velocity (Alpert's correlation)

> **Source:** firesciencetools.com YouTube channel · short video, 4 min 39 s · [YouTube csJfjEtWIcE](https://www.youtube.com/watch?v=csJfjEtWIcE) · upload date 2011-04-16 per YouTube metadata (yt-dlp) · retrieved 2026-10-23
> **Evidence grade:** B2 — a worked example of a handbook correlation by a fire protection engineering educator, presenter unnamed; the equations are cited to the SFPE Handbook 4th edition (Section 2, Chapter 2, p. 2-22, eqs. 2-5) which was not opened. Read: the full description and the full caption text (3,497 characters). The captions give the coefficients inconsistently (5.35, 0.195, 0.197); we recomputed to find which values reproduce the stated answers.

**Timestamps:** a stamp in square brackets is the start of the caption block (about 20 seconds long) in which the words are spoken; about m:ss marks a time located word by word in the caption track. In a range, the last stamp is the start of the last block, so the words can run up to 20 seconds past it.

## Why this matters
The ceiling jet sets when a smoke or heat detector or sprinkler sees a fire. The video gives a worked example with answers, usable as a test case for detector activation timing in the game's fire model.

## Key claims
- **Use.** [0:01-1:20] Alpert's correlation estimates temperature and velocity in the hot layer under a ceiling at a distance from the fire's centreline; the stated use is predicting activation of a sprinkler, smoke detector or heat detector.
- **Setting.** [0:01-0:40] An infinitely large flat ceiling, a fire away from walls and corners.
- **Example inputs.** [0:21-1:01] Fire 250 kW; ambient gas 298 K; point 2 m from the centreline; ceiling 3 m above the fire base.
- **Which equation, and an edition aside.** [1:23-2:25] r/H = 2/3 = 0.667, greater than both 0.15 and 0.18, so he uses the outer-region temperature and velocity equations (SFPE Handbook, 4th edition, page 2-22, equations 2 to 5, section 2, chapter 2). At about 2:04-2:25, while introducing the velocity equation, he says its coefficient in the third version of the handbook was 0.195 and that he assumes the new version is correct. The captions render the handbook as "SVP"; CAPTION-UNCERTAIN.
- **Temperature result.** [2:25-3:30] T = 298 + 5.35 x (a term in the heat release rate and radius) / 3, an empirical constant that requires kilowatts and metres; the result is 342.8 K (spoken as "3" then "42.8 Kelvin", at about 3:10). DERIVED check: 298 + 5.38 x (250/2)^(2/3) / 3 = 342.83 K; with the caption's 5.35 it is 342.58 K, which would be spoken as about 342.6 K. CAPTION-UNCERTAIN: the caption's 5.35 does not reproduce the spoken 342.8 K; 5.38 does.
- **Reasonableness of the temperature.** [3:10-3:50] He says a 250 kW fire at 3 m above and 2 m from the centreline is not hot enough to boil water but is relatively warm. He gives no temperature-rise figure; the rise of 44.8 K (342.8 - 298) is our subtraction.
- **Velocity result.** [3:30-4:35] V = coefficient x 250^(1/3) x H^(1/2) x r^(-5/6); the spoken coefficient is 0.197 and the spoken result is 1.19 m/s. DERIVED check: with 0.197 the result is 1.206 m/s; with 0.195 it is 1.194 m/s. CAPTION-UNCERTAIN: the spoken answer 1.19 m/s matches 0.195, not the spoken 0.197. He says a velocity close to 1 m/s from buoyancy is pretty reasonable in the literature he has read [about 4:14-4:30].

## Durable principles
1. Detector or sprinkler response depends on temperature and velocity at the device, which fall with distance from the plume.
2. Empirical constants are unit-specific; check the units.
3. Sanity-check outputs against intuition.

## Key quotes (fair use, short)
None kept; the content is equations and stated above.

## In the game
- **equipment: smoke and heat detector activation (our design):** use the ceiling-jet temperature rise (44.8 K, our subtraction, at 2 m radius, 3 m ceiling, 250 kW) for a heat detector alarm threshold and the velocity for smoke entry timing. The detector response model itself (thermal lag) is not in this video.
- **test vector (our design):** inputs (250 kW, r = 2 m, H = 3 m, 298 K) give 342.83 K (5.38 constant) and 1.194 m/s (0.195 coefficient) or 1.206 m/s (0.197 coefficient); the video states 342.8 K and 1.19 m/s. Pick one coefficient before setting a tolerance (0.5 K on temperature is reasonable), if the game adopts the correlation.
- **limit:** the correlation assumes a large flat unobstructed ceiling and a steady fire; the spec's rooms are small with beams and openings.

## Links
- Source: [YouTube csJfjEtWIcE](https://www.youtube.com/watch?v=csJfjEtWIcE)
- Related: [[firesciencetools-flame-height-of-a-pool-fire]]

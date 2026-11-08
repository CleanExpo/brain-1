---
title: "Understanding Humidity and Mold Growth, LGR vs Desiccant Dehumidifiers (Cold Air Rentals)"
slug: cold-air-rentals-humidity-mold-lgr-vs-desiccant
domain: engineering-physics
subtopic: psychrometrics-and-drying
source_type: video
institution: "Cold Air Rentals (equipment rental company, vendor)"
authors: ["narrator not named (company video)"]
url: "https://www.youtube.com/watch?v=cmrbUMpJZo8"
published: 2026-04-25
retrieved: 2026-10-23
evidence_grade: B3
jurisdiction: [US]
game: [equipment, hazard]
apprentice_year: 1
grounds: [restoration-world, restoreassist, carsi]
tags: [video, vendor-source, grains, saturation, relative-humidity, lgr, desiccant, dehumidifier]
status: draft
---
# Understanding Humidity and Mold Growth, LGR vs Desiccant (Cold Air Rentals)

> **Source:** Cold Air Rentals YouTube channel · company explainer, 4 min 32 s · [YouTube cmrbUMpJZo8](https://www.youtube.com/watch?v=cmrbUMpJZo8) · upload date 2026-04-25 per YouTube metadata (read with yt-dlp on the Mac Mini, 2026-10-23) · retrieved 2026-10-23
> **Evidence grade:** B3 — a rental company's own explainer, so a vendor source (never A); the humidity arithmetic is standard and checks out, the mould threshold and equipment limits are the company's statements. Read: the description and the whole caption track (about 3,000 characters).

**Timestamps:** a stamp in square brackets is the start of the caption block (about 20 seconds long) in which the words are spoken; about m:ss marks a time located word by word in the caption track. In a range, the last stamp is the start of the last block, so the words can run up to 20 seconds past it.

## Why this matters
It states relative humidity as a ratio of actual to saturation water content in grains, with a worked example, and gives the working principle and stated limits of the two common dehumidifier types.

## Key claims
- **Variables.** [0:00-0:21] The variables are temperature and the amount of water in the air, measured in grains; the narrator says 7,000 grains equal 1 lb. The caption does not say "per pound of dry air"; that basis is our reading.
- **Saturation.** [0:21-0:42] Air holds less water at lower temperature and more at higher; relative humidity is the actual amount as a percentage of the saturation amount at that temperature.
- **Mould threshold (vendor claim).** [1:04] The narrator says mould grows at 60 percent relative humidity. This differs from the roughly 80 percent surface criterion in other notes (see Links); the 60 percent figure is not sourced in the video.
- **Saturation chart.** [1:04-1:29] The chart covers 70 to 85 F; at 70 F saturation is stated as 110 grains. DERIVED check: Hyland-Wexler at 101.325 kPa gives 110.3 grains per lb of dry air at 70 F and 131.2 at 75 F, so the stated 110 and 131 are correct to the whole grain.
- **Worked example.** [1:49-2:12] At 75 F, 100 grains measured against saturation 131: the narrator says "75.3" percent and then rounds to 76. DERIVED: 100 / 131 = 76.3 percent; the spoken 75.3 is a slip (the rounded 76 is right), kept as spoken here.
- **LGR dehumidifier (vendor claim).** [2:12-3:15] It works as an air conditioner, with a cold coil that condenses water and a hot coil; the narrator says it freezes up at low temperature and "can never get below 35% relative humidity".
- **Desiccant dehumidifier (vendor claim).** [3:15-3:57] Air passes through a silica wheel about 4 ft across, which the narrator says captures up to 50 percent of the grains per pass; hot air regenerates the wheel and is vented outside, with no condensate, and relative humidity "can approach 0%".

## Durable principles
1. Relative humidity is a ratio, so the same grains read differently at each temperature.
2. A refrigerant dehumidifier is limited by coil temperature and frost; a desiccant unit is not.
3. Rental-company limits are one vendor's figures, not equipment standards.

## Key quotes (fair use, short)
> "relative humidity is relative to temperature" — narrator, [0:42] (auto-caption text)

## In the game
- **equipment: dehumidifier types (our design):** LGR (condensing, loses capacity as air cools and dries, frost risk) versus desiccant (works cold and dry, adds heat and needs ducting); the game can use the 35 percent LGR floor as an example parameter, labelled as one rental company's claim.
- **hazard: mould threshold (our design):** the player should not be given a single RH number as a rule; the 60 percent claim here and the 80 percent surface criterion in [[tudelft-pbfd1x-temperature-and-humidity-facade-moisture]] are different statements and the game should say which it uses.
- **limit:** no equipment model numbers, capacities or test data are given.

## Links
- Source: [YouTube cmrbUMpJZo8](https://www.youtube.com/watch?v=cmrbUMpJZo8)
- Related: [[nptel-iitkgp-rac-lesson-27-psychrometry]], [[singh-dryer-design-heat-and-mass-energy-balance]]

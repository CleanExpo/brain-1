---
title: "TU Delft ECObuild 4x Week 2.3: Dew point, cooling and dehumidification, density of humid air"
slug: tudelft-ecobuild-4x-dew-point-cooling-dehumidification
domain: engineering-physics
subtopic: psychrometrics-and-drying
source_type: video
institution: "TU Delft, online course Efficient HVAC Systems (ECObuild 4x)"
authors: ["lecturer not named in the captions or description"]
url: "https://www.youtube.com/watch?v=NfM5l6_qQG8"
published: 2021-10-09
retrieved: 2026-10-23
evidence_grade: A2
jurisdiction: [global]
game: [building-model, equipment, decision]
apprentice_year: 1
grounds: [restoration-world, restoreassist, carsi]
tags: [video, tu-delft, dew-point, dehumidification, psychrometric-chart, humid-air-density, test-vector]
status: draft
---
# TU Delft ECObuild 4x Week 2.3: Dew point, cooling and dehumidification

> **Source:** TU Delft online course "Efficient HVAC Systems" · lecture video, 8 min 34 s · [YouTube NfM5l6_qQG8](https://www.youtube.com/watch?v=NfM5l6_qQG8) · upload date 2021-10-09 per YouTube metadata (yt-dlp) · retrieved 2026-10-23
> **Evidence grade:** A2 — a university course video (CC BY-NC-SA per the description) giving worked numbers that can be checked. Read: the full English subtitle track (about 6,300 characters, whole video), which the video metadata lists as an uploaded "English" track, not an automatic one; it reads cleanly. The numbers were re-computed by us (see Key claims). The lecturer is not named in the captions or description.

**Timestamps:** a stamp in square brackets is the start of the caption block (about 20 seconds long) in which the words are spoken; about m:ss marks a time located word by word in the caption track. In a range, the last stamp is the start of the last block, so the words can run up to 20 seconds past it.

## Why this matters
It is the clearest short statement that cooling follows a line of constant moisture content until the dew point, then dehumidifies, and it gives one worked example with numbers a test can reproduce.

## Key claims
- **Dew point definition.** [0:05-0:30] The temperature at which the water vapour in the air starts to condense when the air is cooled; a point on the saturation line.
- **Worked state.** [0:39-0:46] Air at 24 C with 9.5 g per kg humidity, corresponding to a partial vapour pressure of 1.5 kPa.
- **Cooling path.** [1:13-1:47] By conservation of mass, cooling follows a line of constant absolute humidity (horizontal on the chart); the other directions would make vapour appear or vanish.
- **Dew point of the example.** [about 2:06 and 4:00] 13 C. [2:13-2:18] Every point on the same constant-humidity line has the same dew point whatever its starting temperature.
- **Dehumidification.** [2:33-3:22] Cooling past the dew point condenses vapour out; in the example, cooling to 3 C leaves about 5 g per kg (about 3:00 and 4:17), 4.5 g per kg less than the start (about 3:09). This is why chillers have a drain [about 3:17-3:22].
- **Equation.** [4:22-6:14] Setting the saturation pressure at the dew point equal to the partial pressure gives a dew-point formula of the form Td = 17.6 times ln of a ratio; with x = 9.5 and P = 101 kPa he gets, at about 6:02-6:14, 17.6 times "log" of 2.099, which he writes as 17.6 times 0.742, giving 13.06 C. Units: T in C, x in g per kg dry air, P in kPa [5:36-6:02]. DERIVED: 0.742 is the natural logarithm of 2.099 (ln 2.099 = 0.7415), so "log" means ln; 17.6 x 0.7415 = 13.05 C and 17.6 x 0.742 = 13.06 C.
- **Density.** [6:14-7:52] Humid air is less dense than dry air at the same temperature; at 21 C dry air is about 1.2 kg/m3; at 24 C air at 2 g/kg is almost 1.19 and at 12 g/kg is 1.18 (chart readings as spoken).

## Our recomputation against the research brief's equations (DERIVED, not from the video)
Using the Hyland-Wexler saturation formula of the spec at sea-level pressure: humidity ratio 9.5 g/kg gives vapour pressure 1.524 kPa and a dew point of 13.27 C at 101.325 kPa (13.22 C at the video's 101 kPa; the video rounds to 13 C, difference 0.27 C or 0.22 C); air saturated at 3 C holds 4.69 g/kg (video: 5, a chart reading). So the video's numbers sit within chart-reading error of the spec's equations.

## Durable principles
1. Cooling without condensation keeps moisture content constant.
2. Dew point depends only on moisture content (and pressure), not on dry-bulb temperature.
3. Dehumidification is cooling below the dew point and draining the condensate.

## Key quotes (fair use, short)
> "cooling can only happen following a line of constant absolute humidity" — course lecturer, [about 1:40] (subtitle text)

## In the game
- **physics/psychrometrics: dew point check.** Test vector for the dew-point function: 24 C, 9.5 g/kg, 101 kPa gives about 13 C within 0.3 C. The video's value is a chart reading, so use a tolerance of 0.5 C, not an exact match; it is not an independent SOURCE vector of the same strength as ASHRAE tables.
- **equipment: dehumidifier explanation (our design):** show the player's air state moving left along the constant-humidity line, then down the saturation line.
- **Unit trap:** the video warns that P is in kPa in the formula (101, not 1); keep unit checks in the game's code.

## Links
- Source: [YouTube NfM5l6_qQG8](https://www.youtube.com/watch?v=NfM5l6_qQG8); course https://online-learning.tudelft.nl
- Related: [[nptel-iitkgp-rac-lesson-27-psychrometry]], [[nptel-iitkgp-rac-lesson-28-psychrometric-processes]], [[mit-3-020-lecture-12-saturation-vapor-pressure-dew-point]]

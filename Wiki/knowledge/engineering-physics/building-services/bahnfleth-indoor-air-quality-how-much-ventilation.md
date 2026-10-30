---
title: "Indoor Air Quality: How Much Ventilation? (William Bahnfleth, 2025 Westford Symposium)"
slug: bahnfleth-indoor-air-quality-how-much-ventilation
domain: engineering-physics
subtopic: building-services
source_type: talk
institution: "Building Science Corporation Westford Symposium 2025; speaker affiliated with Penn State and ASHRAE per the description"
authors: ["William Bahnfleth"]
url: "https://www.youtube.com/watch?v=C5zNNX7AlV8"
published: 2025-08-20
retrieved: 2026-10-23
evidence_grade: B2
jurisdiction: [global]
game: [equipment, building-model, decision]
apprentice_year: 3
grounds: [restoration-world, restoreassist, carsi]
tags: [video, ventilation-rate, air-changes, ashrae-62-2, humidity-range, clean-air-delivery, air-distribution]
status: draft
---
# Indoor Air Quality: How Much Ventilation? (William Bahnfleth)

> **Source:** BuildingScience-com Corporation YouTube channel · symposium talk with Q&A, about 99 min · [YouTube C5zNNX7AlV8](https://www.youtube.com/watch?v=C5zNNX7AlV8) · upload date 2025-08-20 per YouTube metadata (yt-dlp) · retrieved 2026-10-23
> **Evidence grade:** B2 — the description states the speaker is a past president of ASHRAE and a Penn State professor who chaired the ASHRAE Epidemic Task Force; a standards-literate summary, auto-captions only. Read: YouTube captions (83,949 characters); passages [18:00-20:24], [24:51-26:33], [29:38-30:41], [70:00-70:21] and [83:30-88:47] read; the infection-control and standard 241 sections were searched by keyword only (they bear on COVID-era clean-air targets, not water or fire damage). Numbers below were cross-checked where marked.

**Timestamps:** a stamp in square brackets is the start of the caption block (about 20 seconds long) in which the words are spoken; about m:ss marks a time located word by word in the caption track. In a range, the last stamp is the start of the last block, so the words can run up to 20 seconds past it.

## Why this matters
It gives the ventilation rates used in standards, the exponential way air changes dilute a contaminant, and the recommended indoor humidity band, all of which set the targets for post-loss air management and drying.

## Key claims
- **History of rates.** [18:00-20:24] Recommended ventilation went from about 4 CFM per person to 30 in the late 19th century on health grounds, 30 CFM was a standard in 22 US states by 1922, then fell back to about 10 once odour control was the goal, and is about 15 CFM per person today in ASHRAE 62.1 after smoking spaces were removed. His lesson: the industry has never settled on what ventilation is for.
- **Perceived air quality.** [24:51] If the goal is 80 percent or more of people not dissatisfied, the rate is about 7 to 12 L/s per person, about 15 CFM. DERIVED: 15 CFM is 7.1 L/s and 12 L/s is 25.4 CFM, so "about 15 CFM" matches the lower end of the L/s range only.
- **Non-residential method.** [25:12] ASHRAE 62.1's prescriptive ventilation rate procedure covers over 100 space types with outdoor-air rates per person and per unit floor area.
- **Residential formula.** [29:38-30:41] The dwelling total is 0.03 CFM per square foot plus 7.5 CFM times (bedrooms + 1); his 1,400 sq ft, three-bedroom house comes to about 75 CFM. The captions read ".3" and ".03"; our check: 0.03 x 1400 + 7.5 x 4 = 72, which matches the roughly 75 he states. The total should be distributed uniformly.
- **Air changes dilute exponentially.** [70:00-70:21] Each air change reduces the concentration by 63 percent; three air changes per hour clears faster than one. (Our check: 1 - e^-1 = 0.632.)
- **Air change targets.** [52:17-53:40, 67:54] The CDC recommended five air changes per hour of clean air; ASHRAE 241's per-person values run 30 to 60 against 10 to 17 for 62.1 defaults; absolute rates in CFM per person or per floor area are the basis of the standards.
- **Distribution.** [55:27-57:36] Delivering the right CFM does not guarantee it reaches people in corners; airflow patterns matter and CFD is often not trusted.
- **Humidity range.** [84:35] He points to the ASHRAE Handbook humidification chapter: 30 to 60 percent RH, 40 better; at home he keeps above 40 in winter and about 50 in summer using humidifiers and dehumidifiers.
- **Mould.** [88:26] Controlling humidity and stopping water entering through the enclosure come first; those are not ventilation problems.

## Durable principles
1. Air change dilution is exponential; the first air change removes about 63 percent of a contaminant, and removal slows after.
2. A well-mixed assumption can fail in corners; check distribution.
3. The speaker points to an ASHRAE humidity range of 30 to 60 percent, with 40 better, and keeps his own home above 40 percent in winter and about 50 percent in summer.

## Key quotes (fair use, short)
None kept; auto-caption text is imprecise.

## In the game
- **equipment: air scrubbers and air changes (our design):** a decay model C(t) = C0 e^(-ACH t) for airborne contaminants (smoke particles, mould spores after disturbance); the 63 percent per air change figure is a unit test for it. The talk is not about restoration equipment, so the particle removal efficiency of real units is not covered.
- **building-model: ventilation target (our design):** a residential default ventilation requirement from the 62.2 formula as a reference for occupant-ready conditions; Australian rules differ (see the NCC notes); this is the US standard.
- **decision: humidity target for sign-off (our design):** 30 to 60 percent RH, with 40 better per the speaker, as an occupied-space comfort band; this is not a materials drying goal.

## Links
- Source: [YouTube C5zNNX7AlV8](https://www.youtube.com/watch?v=C5zNNX7AlV8)
- Related: [[mit-res-10-s95-video-5-2-natural-convection-indoor-air]], [[abcb-ncc-2022-webinar-condensation-management]]

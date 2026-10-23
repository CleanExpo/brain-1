---
title: "Dryer Design: Heat and Mass Energy Balance (R. Paul Singh)"
slug: singh-dryer-design-heat-and-mass-energy-balance
domain: engineering-physics
subtopic: psychrometrics-and-drying
source_type: lecture-series
institution: "R. Paul Singh (food engineering tutorial series; institution not named in the captions or description)"
authors: ["R. Paul Singh (channel name)"]
url: "https://www.youtube.com/watch?v=6FtIn8nW_dc"
published: 2014-04-15
retrieved: 2026-10-23
evidence_grade: B2
jurisdiction: [global]
game: [equipment, building-model]
apprentice_year: 3
grounds: [restoration-world, restoreassist, carsi]
tags: [video, dryer, mass-balance, energy-balance, humidity-ratio, enthalpy, humid-heat, system-boundary]
status: draft
---
# Dryer Design: Heat and Mass Energy Balance (Singh)

> **Source:** R. Paul Singh YouTube channel · tutorial, 7 min 27 s · [YouTube 6FtIn8nW_dc](https://www.youtube.com/watch?v=6FtIn8nW_dc) · upload date 2014-04-15 per YouTube metadata (read with yt-dlp on the Mac Mini, 2026-10-23) · retrieved 2026-10-23
> **Evidence grade:** B2 — a named food-engineering instructor's tutorial on a standard balance; graded B because the transcript is the auto-generated caption track and the diagram is not in the text. Read: the description and the whole caption track (4,492 characters). The description says only "Heat and mass energy balances in designing a dryer for food applications".

**Timestamps:** a stamp in square brackets is the start of the caption block (about 20 seconds long) in which the words are spoken; about m:ss marks a time located word by word in the caption track. In a range, the last stamp is the start of the last block, so the words can run up to 20 seconds past it.

## Why this matters
It writes the two balances (water and energy) around a dryer in the notation the game's dehumidifier and drying components would use, with units fixed on a dry-air and dry-solids basis.

## Key claims
- **Purpose.** [0:01-0:23] The balances answer questions such as the required airflow rate, the change in moisture content of the sample and the energy requirement of a dryer.
- **Symbols and units.** [0:44-2:33] Product flow m_p in kg dry solids per hour at moisture w (kg water per kg dry solids, dry basis); air flow m_a in kg dry air per hour at humidity ratio W (kg water per kg dry air); the air enters at one side and the product at the other.
- **Mass balance.** [2:36-3:41] m_a W2 + m_p w1 = m_a W1 + m_p w2, as read from the spoken terms, with a system boundary drawn around the dryer.
- **Energy balance.** [3:48-5:30] Energy in with air (m_a h_a2) and product (m_p h_p1) equals energy out with air and product plus a heat loss term Q for an uninsulated dryer; everything is on a dry-air or dry-solids basis.
- **Enthalpy relations.** [5:30-7:02] Air enthalpy h_a = C_s (T - T0) + W h_L with the humid heat C_s; product enthalpy h_p = c_p,p (T_p - T0) + w c_w (T_p - T0); reference T0 = 0 C. CAPTION-UNCERTAIN: the captions read the humid heat as "1.5 plus 1.88 times the humidity ratio" at about 6:14; DERIVED correction: the standard dry-air value is 1.005 kJ/kg K, as in the enthalpy equation of [[nptel-iitkgp-rac-lesson-27-psychrometry]] (h = 1.005 t + W (2501 + 1.88 t)). With C_s = 1.005 + 1.88 W and h_L = 2501 kJ/kg (not stated in the caption), 50 C and W = 0.010 give 76.20 kJ/kg, equal to the lesson-27 equation.

## Durable principles
1. Write the water balance first on a dry basis; the energy balance then fixes the heat and airflow needed.
2. A heat-loss term belongs in any real dryer balance.
3. Reference temperature and basis must be stated with every enthalpy.

## Key quotes (fair use, short)
None kept; auto-caption text.

## In the game
- **equipment: dryer and dehumidifier energy (our design):** use the same two balances in the component model so that litres removed, airflow and power are linked and unit-consistent.
- **building-model: dry basis (our design):** store product moisture on a dry basis, as in [[iufost-mercer-sample-drying-calculations-mass-balance]].
- **limit:** no numbers are worked in the video; the humid-heat caption error means any coefficient should come from the NPTEL lesson, not this caption.

## Links
- Source: [YouTube 6FtIn8nW_dc](https://www.youtube.com/watch?v=6FtIn8nW_dc)
- Related: [[iufost-mercer-sample-drying-calculations-mass-balance]], [[nptel-iitkgp-rac-lesson-28-psychrometric-processes]]

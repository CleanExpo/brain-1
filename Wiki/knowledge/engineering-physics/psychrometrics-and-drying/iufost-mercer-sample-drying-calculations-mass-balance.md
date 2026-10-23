---
title: "Sample Drying Calculations (Donald Mercer, University of Guelph, IUFoST)"
slug: iufost-mercer-sample-drying-calculations-mass-balance
domain: engineering-physics
subtopic: psychrometrics-and-drying
source_type: lecture-series
institution: "IUFoST (International Union of Food Science and Technology) video series; University of Guelph, Ontario Agricultural College"
authors: ["Donald G. Mercer (named in the description and by himself)"]
url: "https://www.youtube.com/watch?v=nC0HsheeV6M"
published: 2017-08-21
retrieved: 2026-10-23
evidence_grade: B2
jurisdiction: [global]
game: [building-model, equipment, staff-skill]
apprentice_year: 2
grounds: [restoration-world, restoreassist, carsi]
tags: [video, drying, mass-balance, wet-basis, dry-basis, moisture-content, worked-example, test-vector]
status: draft
---
# Sample Drying Calculations (Mercer, IUFoST)

> **Source:** IUFoST YouTube channel · lecture video, 24 min 20 s · [YouTube nC0HsheeV6M](https://www.youtube.com/watch?v=nC0HsheeV6M) · upload date 2017-08-21 per YouTube metadata (read with yt-dlp on the Mac Mini, 2026-10-23) · retrieved 2026-10-23
> **Evidence grade:** B2 — a university professor's worked examples on a standard mass balance, with arithmetic that we recomputed and that agrees; graded B because the transcript is the auto-generated caption track. Read: the description and the whole caption track (18,862 characters). The setting is food drying, not building drying; the mass-balance logic transfers (our reading).

**Timestamps:** a stamp in square brackets is the start of the caption block (about 20 seconds long) in which the words are spoken; about m:ss marks a time located word by word in the caption track. In a range, the last stamp is the start of the last block, so the words can run up to 20 seconds past it.

## Why this matters
It shows the arithmetic of how much water must leave a material to reach a target moisture, and why wet-basis percentages mislead. Any drying log or meter reading that reports moisture in percent depends on which basis is meant.

## Key claims
- **Solids are conserved.** [about 3:53-4:39] In drying only moisture (and perhaps other volatiles) is removed; the weight of solids entering equals the weight leaving, a step he calls pivotal and easily forgotten.
- **Example 1.** [1:31-8:33] 3.5 kg of carrot slices at 89 percent wet basis dried to 10 percent: 3.115 kg water and 0.385 kg solids in the feed; the product is 0.385 / 0.90 = 0.428 kg; water in the product 0.043 kg; water removed 3.07 kg, found two ways. DERIVED check: product 0.4278 kg, water removed 3.0722 kg.
- **Shortcut.** [9:22-10:09] Product weight = weight of solids divided by (1 minus the final moisture as a decimal).
- **Example 2.** [10:56-20:58] A dryer on apple slices at 250 kg/h, fed at 83.0 percent and delivering 10 percent (acceptable 8 to 12 percent): 207.5 kg water and 42.5 kg solids per hour in; product 47.22 kg per hour; water removed 202.78 kg per hour. When the feed rises to 84.5 percent, the water in is 211.25 kg per hour and solids 38.75 kg; with the dryer still removing 202.78 kg per hour, the product contains 8.47 kg water in 47.22 kg, a wet-basis moisture of 17.94 percent. DERIVED check: 8.4722 / 47.2222 = 17.94 percent.
- **The operator's error.** [12:31, 20:58-21:46] The operator expected the product moisture to rise by the same 1.5 points as the feed (to 11.5 percent); Mercer says wet-basis moistures are not linear, so a 1.5 point change at high moisture is a much larger change in water per kg of solids. DERIVED: on a dry basis the feed rose from 4.88 to 5.45 kg water per kg solids, and 10 percent wet basis is 0.111 kg/kg while 17.94 percent is 0.219 kg/kg.
- **Traps.** [21:46-23:19] Taking "73 percent" (83 minus 10) of the feed weight or of the water as the water removed is wrong (182.5 kg or 151.5 kg).
- **Basis for calculations.** [23:19-24:05] Dry-basis moistures are needed for performing the calculations on amounts of moisture lost.

## Durable principles
1. Count solids, not total weight, because only water leaves.
2. A fixed evaporation capacity gives a final moisture that is non-linear in the feed moisture on a wet basis.
3. State the basis (wet or dry) whenever quoting a moisture percent.

## Key quotes (fair use, short)
None kept; auto-caption text.

## In the game
- **building-model: moisture content basis (our design):** store material moisture as kg water per kg dry solids and show wet-basis percentages only as a derived display; a "percent points" change must never be used to scale water to be removed.
- **equipment: drying capacity (our design):** a dehumidifier or dryer with a fixed removal rate (kg/h) leaves the product wetter when the load rises; the 202.78 kg/h and 17.94 percent case is a test vector for a mass-balance helper (tolerance 0.01), if the game adopts the same method.
- **staff-skill: moisture arithmetic (our design):** the "73 percent of the feed" error is a scoreable mistake in an estimate of litres to remove.
- **limit:** the examples are food-drying and give no building-material values; the fixed-capacity assumption is the lecturer's.

## Links
- Source: [YouTube nC0HsheeV6M](https://www.youtube.com/watch?v=nC0HsheeV6M)
- Related: [[singh-dryer-design-heat-and-mass-energy-balance]], [[nptel-iitm-downstream-processing-lec-36-drying]]

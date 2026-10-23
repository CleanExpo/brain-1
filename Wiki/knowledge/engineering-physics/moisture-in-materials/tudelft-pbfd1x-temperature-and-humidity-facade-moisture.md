---
title: "TU Delft PBFD1x Module 3.2: Temperature and humidity (water sources, diffusion resistance, mould)"
slug: tudelft-pbfd1x-temperature-and-humidity-facade-moisture
domain: engineering-physics
subtopic: moisture-in-materials
source_type: video
institution: "TU Delft Learning for Life, online course Performance-based façade design (PBFD1x)"
authors: ["lecturer not named in the captions or description"]
url: "https://www.youtube.com/watch?v=yDdiQSdvVt4"
published: 2025-07-12
retrieved: 2026-10-23
evidence_grade: B3
jurisdiction: [global]
game: [hazard, building-model]
apprentice_year: 2
grounds: [restoration-world, restoreassist, carsi]
tags: [video, tu-delft, facade, vapour-diffusion, sd-value, mould, capillary-water, subtitle-errors]
status: draft
---
# TU Delft PBFD1x Module 3.2: Temperature and humidity

> **Source:** TU Delft online course "Performance-based façade design" · lecture video, 6 min 33 s · [YouTube yDdiQSdvVt4](https://www.youtube.com/watch?v=yDdiQSdvVt4) · upload date 2025-07-12 per YouTube metadata (yt-dlp) · retrieved 2026-10-23
> **Evidence grade:** B3 — university course content, but the English subtitle track (listed as an uploaded "English" track, not an automatic one, in the video metadata) has transcription errors in places: it reads "80 degree" where percent is meant, and "mould growth happens" is attached to an unclear sentence. Read: the full subtitle track (about 5,400 characters, whole video). Claims below are limited to passages that are clear; where a word or number is unclear it is marked CAPTION-UNCERTAIN. Lecturer not named.

**Timestamps:** a stamp in square brackets is the start of the caption block (about 20 seconds long) in which the words are spoken; about m:ss marks a time located word by word in the caption track. In a range, the last stamp is the start of the last block, so the words can run up to 20 seconds past it.

## Why this matters
It lists the ways water reaches a building and the two material properties used to handle it (water absorption and vapour diffusion resistance). The mould criterion and the sd-value scale are the two numbers a game can use.

## Key claims
- **Water sources.** [0:09-0:25] Driving rain, vapour, splash water, surface water, "black water" and capillary water from groundwater all affect a building and must be designed for. CAPTION-UNCERTAIN: "black water" is as captioned; the term usually means sewage-contaminated water, and whether he means that, or a different phrase, cannot be told from the text. It is not used in the game notes.
- **Water absorption differs by material.** [1:04-1:43] Solid brick absorbs much more water than solid sand-lime brick; cellular concrete much more than concrete; gypsum takes a lot of water; paint is resistant to absorption.
- **Diffusion resistance factor.** [1:43-2:15] Air is defined as 1; metal is infinite; bitumen is good, insulation not perfect, concrete somewhat better; ranges depend on the insulation type.
- **sd value.** [2:15-2:52] The diffusion resistance of a layer is expressed as the water-vapour-diffusion-equivalent air layer thickness (the sd value). He says an air layer of 1500 m is called "watertight", less than 1500 m means some diffusion happens, and a layer of 0.5 m is an open layer (the 1500 m and 0.5 m figures are as written in the subtitle track). DERIVED: sd measures resistance to water vapour, not liquid water, so "watertight" here means vapour-tight.
- **Mould criterion.** [2:58-3:36] Mould grows when a certain humidity and temperature are reached; with a constant humidity of 80 (the track reads "80 degree"; percent is our reading, CAPTION-UNCERTAIN) at a surface temperature of 20 degrees, mould growth happens. He calls this quite humid.
- **Worked room.** [3:36-4:14] The critical parameter for engineers is 50 percent humidity inside and a critical surface temperature of 12.6 degrees (3:36-3:45). For a 20 degree room at 50 percent he says 50 percent means 8.6 gram, "not a lot" (unit not stated in the track; per m3 is our reading, CAPTION-UNCERTAIN), and the dew point is 9.2 (3:57-4:08). He says the dew point must never be reached so that there is no more growth at the inside [4:08-4:14]; the track does not state why the 12.6 degrees and the 9.2 degree dew point differ (see the recomputation).
- **Other moisture routes.** [4:31-5:20] Rising humidity from the soil where the structure sits directly on the soil with no barrier, rain forced by wind through the façade, and hygroscopic humidity caused by salt in the stone; the track then reads "salt default at the inside of the façade" (CAPTION-UNCERTAIN; efflorescence is our reading).
- **Constructions.** [5:20-6:14] Single-shell, external insulation, internal insulation and rear-ventilated constructions; in the rear-ventilated wall, moisture that gets in is drained at the bottom.

## Our recomputation (DERIVED, not from the video)
With the spec's Hyland-Wexler formula: 20 C at 50 percent RH has a vapour pressure of 1169 Pa, a dew point of 9.27 C and about 8.64 g/m3, so the video's 9.2 C and 8.6 match. The surface temperature at which the same air gives 80 percent surface RH is the temperature whose saturation pressure is 1169/0.8 = 1461 Pa, which is 12.6 C, matching the video's critical temperature. So the video's "12.6 C" corresponds to the 80 percent surface-RH criterion; the video does not say this itself.

## Durable principles
1. A surface colder than about 12.6 C in a 20 C / 50 percent room is at 80 percent surface RH, the level the video links to mould growth.
2. Material choice decides absorption (liquid water) and sd (vapour) separately.
3. Salts make walls hygroscopic and bring moisture back after drying.

## Key quotes (fair use, short)
None kept; the subtitle track has transcription errors.

## In the game
- **hazard: surface-RH mould trigger (cross-check of M4):** the 80 percent surface RH over 12.6 C example supports the ISO 13788 style criterion mentioned in the brief (80 percent critical surface RH); the video does not name the standard. The brief marks that criterion UNVERIFIED, so this is a second, informal source of the same number.
- **building-model: material table (our design):** store per material both a liquid water absorption and an sd value; sd 0.5 m (open) and 1500 m (tight) are the end-points this video quotes.
- **hazard: salts (our design):** a hygroscopic-salt flag on old masonry: wall re-wets at high humidity even after drying. The video names the effect but gives no rate.

## Links
- Source: [YouTube yDdiQSdvVt4](https://www.youtube.com/watch?v=yDdiQSdvVt4); course https://online-learning.tudelft.nl
- Related: [[tudelft-ecobuild-4x-dew-point-cooling-dehumidification]], [[abcb-ncc-2022-webinar-condensation-management]]

---
title: "EBU R128: Loudness Normalisation and Permitted Maximum Level of Audio Signals"
slug: ebu-r128-loudness-normalisation
domain: video-editing
subtopic: audio-mixing
source_type: standard
institution: "European Broadcasting Union (EBU)"
authors: ["EBU Technical Committee"]
url: "https://tech.ebu.ch/docs/r/r128.pdf"
published: 2020
retrieved: 2026-07-12
evidence_grade: A1
grounds: [synthex, nexus]
tags: [loudness, ebu-r128, lufs, broadcast-standard, dialogue-mixing, true-peak]
status: verified
---

# EBU R128: Loudness Normalisation and Permitted Maximum Level of Audio Signals

> **Source:** European Broadcasting Union (EBU) · standard/recommendation · [link](https://tech.ebu.ch/docs/r/r128.pdf) · retrieved 2026-07-12
> **Evidence grade:** A1 — primary standards-body publication (EBU Recommendation, v4.0, Geneva, August 2020); completely reliable, confirmed by independent industry reporting and adopted globally as the de facto loudness standard.

## Why this matters
Nearly every broadcaster, streaming platform, and delivery spec (Netflix, YouTube, EBU members, many national broadcasters) references R128-derived loudness targets; any Synthex or Nexus video pipeline that auto-mixes dialogue/music/SFX needs to hit a defensible loudness target to avoid rejected deliverables or listener-fatigue complaints.

## Key claims
- Programme Loudness shall be normalised to a Target Level of **-23.0 LUFS**, measured per ITU-R BS.1770 (integrated loudness).
- A tolerance of **±1.0 LU** is permitted where hitting the exact target isn't practically achievable (e.g., live programmes).
- The **Maximum True Peak Level** is capped at **-1 dBTP** across the whole programme, to prevent inter-sample clipping/distortion on downstream lossy encoders.
- **Loudness Range (LRA)** is introduced as a supplementary descriptor of dynamic range, distinct from the single integrated-loudness target.
- The recommendation is deliberately platform/venue-agnostic at the core spec, with supplements (R128 s1–s4) tailoring targets for short-form ads, streaming, radio, and cinematic content specifically.

## Durable principles (the teaching)
1. Loudness normalisation must target *perceived* integrated loudness (LUFS), not peak or RMS level — peak-only normalisation is not loudness-compliant.
2. A programme-level loudness target plus a true-peak ceiling together prevent both "loudness war" mixing and clipping on distribution codecs.
3. Different delivery contexts (broadcast, streaming, cinema, short-form ad) legitimately need different loudness targets off the same base standard — one-size-fits-all mixing is wrong.
4. Loudness Range (LRA) matters independently of the target level — a mix can hit -23 LUFS integrated and still have unusable dynamic range for its context.

## Key quotes
> "The relevant Programme Loudness Level... shall be normalised to a Target Level of -23.0 LUFS." — EBU R128, Section 2 (Target Level)

## Applicability
- **Synthex** — Sets the numeric target (-23 LUFS, -1 dBTP) an automated audio-mastering/dialogue-mix stage should hit before export, and justifies per-channel target overrides (streaming vs. short-form social cut) rather than a single hardcoded loudness value.
- **Nexus** — Client-delivered video assets (training, franchise, marketing) should be QA-checked against R128 or its regional equivalents (ATSC A/85 in the US) before delivery, protecting Unite-Group from broadcaster/platform rejection on loudness grounds.

## Links & further reading
- [EBU R128 PDF (v4.0, Geneva 2020)](https://tech.ebu.ch/docs/r/r128.pdf)
- [EBU R128 publication landing page](https://tech.ebu.ch/publications/r128)
- [TECH 3343 — Guidelines for production of programmes in accordance with EBU R128](https://tech.ebu.ch/docs/tech/tech3343.pdf)

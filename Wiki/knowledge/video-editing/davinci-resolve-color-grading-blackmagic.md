---
title: "DaVinci Resolve 15 — The Art of Color Grading"
slug: davinci-resolve-color-grading-blackmagic
domain: video-editing
subtopic: colour-grading
source_type: video
institution: "Blackmagic Design"
authors: ["Blackmagic Design"]
url: "https://www.youtube.com/watch?v=jo0YcNRlrNA"
published: 2018
retrieved: 2026-07-12
evidence_grade: A2
grounds: [synthex, nexus]
tags: [colour-grading, davinci-resolve, colour-theory, official, youtube]
status: verified
---

# DaVinci Resolve 15 — The Art of Color Grading

> **Source:** Blackmagic Design (official channel) · video training · [link](https://www.youtube.com/watch?v=jo0YcNRlrNA) · retrieved 2026-07-12
> **Evidence grade:** A2 — completely reliable source (published by Blackmagic Design, the manufacturer of DaVinci Resolve, on its official YouTube channel — primary-source documentation of the tool's own color pipeline); probably true, single-source (not independently corroborated by a third party, hence A2 rather than A1).

## Why this matters
AI-generated or auto-graded footage frequently produces technically "balanced" but perceptually flat or inconsistent color — correct scope readings that still don't match shot-to-shot or serve the story's mood. This is the manufacturer's own grounding in primary/secondary grading tools and scope-reading discipline that underlies any legitimate human color pass, AI-assisted or not.

## Key claims
- **Primary grading (global color/contrast/saturation via Lift-Gamma-Gain and RGB curves) is the foundation**, applied before any secondary/targeted correction.
- **Scopes (waveform, vectorscope, parade) are the objective reference for balancing shots** — trusting an uncalibrated monitor alone produces grades that don't hold up across delivery formats.
- **Secondary grading (power windows, qualifiers/keys) isolates specific regions or color ranges** for targeted correction without affecting the whole frame — the tool used to fix or stylize a specific problem area (e.g., a blown sky or a skin tone) after primary balance is set.
- **Shot matching across a scene is a distinct skill from grading a single shot** — the goal is perceptual continuity cut-to-cut, not identical scope readings, since different framings/lighting need different corrections to *look* the same.
- **Color management (color space handling from camera-native through delivery) must be set correctly before grading begins**, or all downstream grading decisions are built on an unstable base.

## Durable principles (the teaching)
1. Always grade with scopes visible — perceptual judgment on an uncalibrated display is unreliable and doesn't transfer across viewing conditions.
2. Establish primary balance (exposure, white balance, contrast) before reaching for secondary/targeted tools; fixing global problems locally wastes effort and compounds errors.
3. Grade for shot-to-shot continuity within a scene, not just individual-shot "correctness" — the viewer's eye judges the sequence, not isolated frames.
4. Lock color management/working color space first — grading decisions made on an incorrect pipeline don't survive a color-space fix.

## Applicability
- **Synthex** — Any AI color-graded or auto-corrected video output (ad creative, social content) should pass through a scope-verified primary+secondary human check before publish, per this reference workflow — flat "AI-safe" grades often need explicit mood/contrast intent added back in.
- **Nexus** — Multi-camera or multi-clip training/marketing footage (RestoreAssist, CARSI, roadshow content) needs shot-matching discipline across cuts; this is the canonical, manufacturer-verified process for that continuity pass in the actual NLE the portfolio uses.

## Links & further reading
- [Blackmagic Design DaVinci Resolve official training hub](https://www.blackmagicdesign.com/products/davinciresolve/training)

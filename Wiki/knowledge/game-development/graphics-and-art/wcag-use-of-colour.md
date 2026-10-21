---
title: "WCAG 2.2 Understanding SC 1.4.1 Use of Color"
slug: wcag-use-of-colour
domain: game-development
subtopic: graphics-and-art
source_type: standard
institution: "W3C Web Accessibility Initiative"
authors: ["W3C Web Accessibility Initiative"]
url: "https://www.w3.org/WAI/WCAG22/Understanding/use-of-color.html"
published: undated
retrieved: 2026-10-22
evidence_grade: A1
jurisdiction: [AU, NZ]
game: [decision, hazard]
apprentice_year: 1
grounds: [restoration-world]
tags: [wcag, colour, accessibility, hud]
status: draft
---
# WCAG 2.2 Understanding SC 1.4.1 Use of Color

> **Source:** W3C Web Accessibility Initiative · standard · [WCAG 2.2 Understanding SC 1.4.1 Use of Color](https://www.w3.org/WAI/WCAG22/Understanding/use-of-color.html) · retrieved 2026-10-22
> **Evidence grade:** A1 — Standards body's own explanatory page, read in full; this note quotes nothing.

## Why this matters
Damage maps, moisture heat maps and status colours must not depend on colour alone, or colour-blind players and students miss the hazard.

## Key claims
- Success Criterion 1.4.1 is Level A.
- Colour must not be the only visual means of conveying information, indicating an action, prompting a response or distinguishing an element.
- Beneficiaries named include people with partial sight, older users, people with colour vision deficiency and users of limited-colour or monochrome displays.
- Sufficient techniques include G14, G205, G182 and G183 for colour used in text (G183 covers inline links), and G111 for colour within images; common failures are F13, F73 and F81.
- The page states no percentage of colour-blind people, so none is used here.
- Jurisdiction note: W3C guidance for web content, not games; applied to a game HUD by analogy. AU government digital services reference WCAG, but that was not checked here.

## Durable principles
1. Pair colour with shape, pattern, icon or text.
2. Test in a colour-blindness filter.

## In the game
- **Moisture map (our design), year 1:** the dampness overlay uses pattern hatching and numeric labels as well as colour so a red-green deficient student reads the same map.
- **Hazard icons (our design):** every red or amber status in the HUD carries a shape and a word.

## Links
- Source: [WCAG 2.2 Understanding SC 1.4.1 Use of Color](https://www.w3.org/WAI/WCAG22/Understanding/use-of-color.html)
- Related: [[wcag-non-text-contrast]], [[game-accessibility-guidelines]], [[godot-volumetric-fog]]

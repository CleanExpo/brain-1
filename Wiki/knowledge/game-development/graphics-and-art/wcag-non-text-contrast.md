---
title: "WCAG 2.2 Understanding SC 1.4.11 Non-text Contrast"
slug: wcag-non-text-contrast
domain: game-development
subtopic: graphics-and-art
source_type: standard
institution: "W3C Web Accessibility Initiative"
authors: ["W3C Web Accessibility Initiative"]
url: "https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html"
published: undated
retrieved: 2026-10-22
evidence_grade: A1
jurisdiction: [AU, NZ]
game: [decision]
apprentice_year: 1
grounds: [restoration-world]
tags: [wcag, contrast, ui, hud]
status: draft
---
# WCAG 2.2 Understanding SC 1.4.11 Non-text Contrast

> **Source:** W3C Web Accessibility Initiative · standard · [WCAG 2.2 Understanding SC 1.4.11 Non-text Contrast](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html) · retrieved 2026-10-22
> **Evidence grade:** A1 — Standards body's own explanatory page, read in full; this note quotes nothing.

## Why this matters
Icons, bars and button outlines in a management HUD need enough contrast against the scene behind them.

## Key claims
- Success Criterion 1.4.11 is Level AA.
- Parts of a user interface component needed to identify it and its states, and graphics needed to understand content, need at least 3:1 contrast against adjacent colours.
- The threshold is strict: 2.999:1 fails.
- Exceptions include inactive components, essential graphics such as logos and photos of real scenes, decorative graphics and hover effects.
- Author-styled focus indicators must still meet 3:1.
- Jurisdiction note: W3C guidance for web content; used here for game UI by analogy.

## Durable principles
1. Test contrast against the busiest background, not the empty one.
2. Disabled looks may be low contrast; active ones may not.

## In the game
- **HUD contrast test (our design), year 1:** each HUD icon is checked at 3:1 against a bright window, a dark loft and a smoke-fog scene.
- **Selection outline (our design):** a selected room or item uses a 3:1 outline plus a label, not a faint tint.

## Links
- Source: [WCAG 2.2 Understanding SC 1.4.11 Non-text Contrast](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html)
- Related: [[wcag-use-of-colour]], [[game-accessibility-guidelines]]

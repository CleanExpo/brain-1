---
title: "XAG 102: Contrast"
slug: xag-102-contrast
domain: game-development
subtopic: ux-accessibility
source_type: guidance
institution: "Microsoft (Microsoft Game Dev, Microsoft Learn)"
authors: ["Microsoft Game Dev"]
url: "https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/102"
published: 2023-06-08
retrieved: 2026-10-22
evidence_grade: B2
jurisdiction: [AU, NZ]
game: [curriculum, decision, equipment]
apprentice_year: 1
grounds: [restoration-world, carsi]
tags: [contrast, high-contrast-mode, hud, low-vision, ui-readability]
status: draft
---
# XAG 102: Contrast

> **Source:** Microsoft · guidance · [Xbox Accessibility Guideline 102](https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/102) · retrieved 2026-10-22
> **Evidence grade:** B2 — platform owner guidance with numeric thresholds; design standard, not law.

## Why this matters
Moisture maps, drying charts and dashboards use colour and thin lines. If contrast is weak, a restorer on a dim site or in sunlight cannot read the numbers the job depends on.

## Key claims
- Standard-size text and important visual elements need at least 4.5:1 contrast against their background; large-scale text and elements need 3:1.
- "Large" is defined as 52 px at 1080p and 104 px at 4K on console, and 36 px at 1080p and 72 px at 4K on PC/VR.
- Text on inactive elements needs 3:1; placeholder and input-field text needs 4.5:1 (3:1 if large).
- A high-contrast mode (light, dark or both) should reach 7:1 for all UI elements against their background.
- Over a non-solid background, measure against the lowest-contrast area behind the text.
- If the platform has a high-contrast setting on, the game should start in its high-contrast mode where it can read that setting.
- Foreground and background text colours should be configurable by the player; avoid relying on colour alone, and if unavoidable let players choose the colours of key elements.
- Images should not contain text except logotypes; logos and purely decorative elements have no contrast requirement.
- Suggested aids: solid or opacity-adjustable text backgrounds, borders or outlines, colour options. Named tools include Accessibility Insights for Windows and Color Contrast Analyzer.
- Jurisdiction note: US company guidance; the numbers mirror common web practice but the page does not cite an AU or NZ rule.

## Durable principles
1. Set numeric contrast thresholds and measure them with a tool, not by eye.
2. A high-contrast mode exists to separate important elements from unimportant ones, not just to go black and white.
3. Text belongs in the UI layer, not baked into images, so it can be restyled.

## In the game
- **Moisture-map legend (year 1, build team):** wet/dry bands use shape or pattern plus colour, with each band at 3:1 against its neighbour and labels at 4.5:1. (our design)
- **High-contrast theme toggle:** a Godot theme variant at 7:1 for all UI text and controls, defaulted on when the OS high-contrast flag is set. (our design)
- **Dark site mode:** a low-glare theme that still meets 4.5:1, for players testing in a dim shed or ute. (our design)

## Links
- Source: [XAG 102](https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/102)
- Related: [[xag-101-text-display]], [[xag-103-additional-channels-and-colour]], [[wcag-22-recommendation]], [[almustanyir-colour-vision-deficiency-2025]]

---
title: "XAG 101: Text display"
slug: xag-101-text-display
domain: game-development
subtopic: ux-accessibility
source_type: guidance
institution: "Microsoft (Microsoft Game Dev, Microsoft Learn)"
authors: ["Microsoft Game Dev"]
url: "https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/101"
published: 2022-05-09
retrieved: 2026-10-22
evidence_grade: B2
jurisdiction: [AU, NZ]
game: [curriculum, decision, equipment]
apprentice_year: 1
grounds: [restoration-world, carsi]
tags: [text-size, font, line-spacing, text-scaling, readability, low-vision]
status: draft
---
# XAG 101: Text display

> **Source:** Microsoft · guidance · [Xbox Accessibility Guideline 101](https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/101) · retrieved 2026-10-22
> **Evidence grade:** B2 — platform owner guidance with exact pixel numbers; a design standard, not law.

## Why this matters
A management game is mostly text: staff cards, job sheets, quotes, regulations. If it cannot be read at arm's length on a site laptop, the player leaves before the first job.

## Key claims
- Minimum default text sizes, measured as body height (ascender to descender): console 26 px at 1080p and 52 px at 4K; PC/VR 18 px at 1080p and 36 px at 4K; mobile 18 px at 100 DPI, 36 px at 200 DPI, 72 px at 400 DPI, scaling linearly (Text size section).
- Players must be able to scale text up to 200 percent of those minimums without losing content, function or meaning, and should not need to scroll both horizontally and vertically in one UI.
- The platform's own screen magnifier is stated not to be an acceptable fix for small text.
- Include at least one sans serif typeface; if stylised fonts are used, offer a plain one; fonts must cover the character sets of all supported languages.
- Where players cannot configure spacing, the fall-back minimums for blocks over two lines are: line width no more than 80 characters (40 for Chinese, Japanese, Korean), line spacing at least 1.5, paragraph spacing at least twice the line spacing, letter spacing at least 0.12 times font size, word spacing at least 0.16 times font size.
- Offer sentence case rather than all caps for lines of text (one or two word labels are exempt); align text by language direction, not centred or fully justified, or let the player adjust.
- Text inside icons and glyphs must meet the same minimum and scale with text up to 200 percent.
- Measuring method: skim the text for the highest ascender and lowest descender and count pixel height; a pixel counts only if its contrast to the background is above 2:1.
- Jurisdiction note: US company guidance; no AU or NZ standard is cited on the page.

## Durable principles
1. Set a floor for default size, then let players scale above it.
2. Settings that change text must carry through to dialogs, errors and tooltips.
3. Text and its container are one design problem: glyphs and icons must fit when text grows.

## In the game
- **Text scale slider (year 1, build team):** Godot theme sets 18 px PC minimum at 1080p with a 100 to 200 percent scale, applied to every dialog, tooltip and staff card. (our design)
- **Job-sheet layout rule:** long regulation text is capped near 80 characters a line with 1.5 line spacing, so a clause reads like a printed work order. (our design)
- **Test case:** a QA scenario opens the insurance quote screen at 200 percent on a 1366 x 768 laptop and fails the build if any figure is clipped or needs two-axis scrolling. (our design)

## Links
- Source: [XAG 101](https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/101)
- Related: [[xag-102-contrast]], [[xbox-accessibility-guidelines-overview]], [[game-accessibility-guidelines-full-list]], [[wcag-22-recommendation]]

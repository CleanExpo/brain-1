---
title: "XAG 107: Input"
slug: xag-107-input
domain: game-development
subtopic: ux-accessibility
source_type: guidance
institution: "Microsoft (Microsoft Game Dev, Microsoft Learn)"
authors: ["Microsoft Game Dev"]
url: "https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/107"
published: 2022-05-09
retrieved: 2026-10-22
evidence_grade: B2
jurisdiction: [AU, NZ]
game: [curriculum, decision, equipment]
apprentice_year: 1
grounds: [restoration-world, carsi]
tags: [input, remapping, keyboard, touch-targets, mobile, quick-time-events]
status: draft
---
# XAG 107: Input

> **Source:** Microsoft · guidance · [Xbox Accessibility Guideline 107](https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/107) · retrieved 2026-10-22
> **Evidence grade:** B2 — platform owner guidance with concrete input rules and touch-target sizes; a design standard, not law.

## Why this matters
Tradespeople play with gloved or sore hands, on a trackpad, a phone in a ute or a shared office PC. Input rules decide whether the game works for them at all.

## Key claims
- Remapping alone is not enough: the page names three further barriers, speed, complexity and duration of inputs.
- A UI should be navigable using single, non-simultaneous key presses, and should support digital and analog navigation.
- Players should be able to remap all controls in-game, including inverting each axis, whatever the platform offers.
- Avoid mechanics that need rapid repeated presses (quick-time events), long holds, or two simultaneous buttons; where unavoidable, provide a less demanding alternative or let the player bypass them.
- For keyboard games, players must be able to start, adjust settings, play and exit using a keyboard alone.
- Sensitivity of analog controls should be adjustable, by at least 50 percent of the default in each direction (the page words it as increase or decrease by at least 50 percent).
- Pointer activation should happen on the up event (release), with a way to cancel by moving away, or else an undo; exceptions are allowed where down-activation is essential.
- Mobile touch targets: suggested minimum 15 mm square for phones (59 px at 100 DPI, 236 px at 400 DPI) and 24 mm for tablets (94 px at 100 DPI, 378 px at 400 DPI); space them to prevent accidental taps.
- Mobile games should work in portrait and landscape and let players resize and reposition touch targets.
- Remapping should let a player assign an action to any input, not only swap button assignments.
- Jurisdiction note: US company guidance, no AU or NZ rule cited.

## Durable principles
1. Offer an alternative to every timing-heavy, hold-heavy or multi-button input.
2. Make every action cancellable or undoable before it commits.
3. Customisation screens must themselves be accessible.

## In the game
- **No timed inputs in core trade tasks (year 1):** placing equipment, reading meters and filling out the scope are point-and-click with no timers; any timed drill is optional and has a skip. (our design)
- **Undo on commit:** equipment placement and invoice sending use release-to-confirm and a visible Undo, matching the up-event rule. (our design)
- **Keyboard-only route through CleanExpo247:** a visitor can find a booth, open a meeting room and book a demo with keyboard alone; mobile target sizes follow the 15 mm phone minimum. (our design)

## Links
- Source: [XAG 107](https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/107)
- Related: [[wcag-22-target-size-minimum]], [[xbox-accessibility-guidelines-overview]], [[game-accessibility-guidelines-full-list]]

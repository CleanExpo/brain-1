---
title: "XAG 103: Additional channels for visual and audio cues"
slug: xag-103-additional-channels-and-colour
domain: game-development
subtopic: ux-accessibility
source_type: guidance
institution: "Microsoft (Microsoft Game Dev, Microsoft Learn)"
authors: ["Microsoft Game Dev"]
url: "https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/103"
published: 2022-05-09
retrieved: 2026-10-22
evidence_grade: B2
jurisdiction: [AU, NZ]
game: [hazard, decision, curriculum]
apprentice_year: 1
grounds: [restoration-world, carsi]
tags: [colour-blind, multisensory, audio-cues, haptics, icons, signifiers]
status: draft
---
# XAG 103: Additional channels for visual and audio cues

> **Source:** Microsoft · guidance · [Xbox Accessibility Guideline 103](https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/103) · retrieved 2026-10-22
> **Evidence grade:** B2 — platform owner guidance; the rules are specific and checkable, but it is a design standard, not law.

## Why this matters
In restoration, a missed warning is a real hazard: the colour of a moisture reading, a gas alarm, a contaminated-water flag. The game should teach players to trust more than one signal.

## Key claims
- Any visual content critical to gameplay or the story must also be given by at least one other sense (for example spatial audio or haptics).
- Any audio content critical to gameplay must also be given visually or by haptics.
- Content carried by colour must also carry at least one other signifier: shape, pattern, iconography or text label. The page states colour alone should never represent information.
- If colour is the main way to tell things apart (for example rarity tiers), let the player pick the colours, through presets or free choice.
- When a control is greyed out to show it is unavailable, another method must also be used (the page shows lock icons and a "Not available" label).
- Haptics should come with at least one other cue, because players may disable haptics or lack a device that has them.
- The page states simulation filters are not a replacement for testing with real colour-blind players, and are for internal checks during development.
- For text-only dialogue, show the speaker's name and where the speaker is in relation to the player.
- Where menus are narrated, use images with text alternatives rather than Unicode glyphs, since screen readers read each glyph's official name (the page's example reads "Bust in silhouette").
- Jurisdiction note: US company guidance; no AU or NZ rule is cited.

## Durable principles
1. Redundant coding: every critical signal gets two channels.
2. Colour is decoration plus meaning, never meaning alone.
3. Test colour-blind support with people, using filters only as a development aid.

## In the game
- **Water category tags (year 1, hazard):** Category 1, 2 and 3 water show a number, an icon and a colour, and a sound cue on first detection. A colour-blind player never has to tell grey from black water by hue. (our design)
- **Hazard alarms:** a gas, electrical or asbestos warning plays an audio alert, shows an icon and text, and triggers a controller or phone vibration where available. (our design)
- **Recruit a colour-blind test panel (build team):** playtest sessions include players with colour vision deficiency, and filter simulation runs only as a pre-check. (our design)
- **Locked pathway nodes:** a locked advanced area on the pathway map shows a lock icon and the unlock requirement, not just a greyed card. (our design)

## Links
- Source: [XAG 103](https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/103)
- Related: [[xag-102-contrast]], [[almustanyir-colour-vision-deficiency-2025]], [[game-accessibility-guidelines-full-list]], [[denisova-playtesting-indie-gur-2024]]

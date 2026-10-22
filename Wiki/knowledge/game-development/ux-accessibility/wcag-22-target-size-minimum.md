---
title: "WCAG 2.2 Understanding 2.5.8: Target Size (Minimum)"
slug: wcag-22-target-size-minimum
domain: game-development
subtopic: ux-accessibility
source_type: standard
institution: "World Wide Web Consortium (W3C)"
authors: ["W3C Web Accessibility Initiative"]
url: "https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html"
published: undated
retrieved: 2026-10-22
evidence_grade: A2
jurisdiction: [AU, NZ]
game: [regulation, equipment, decision]
apprentice_year: 3
grounds: [restoration-world, carsi]
tags: [wcag-2-2, target-size, touch, pointer, mobile, 2-5-8]
status: draft
---
# WCAG 2.2 Understanding 2.5.8: Target Size (Minimum)

> **Source:** World Wide Web Consortium (W3C) · standard · [Understanding SC 2.5.8](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html) · retrieved 2026-10-22
> **Evidence grade:** A2 — the standards body's own explanatory document for a Level AA criterion; Understanding documents explain the criterion and are not the normative text.

## Why this matters
Small buttons on a phone or a trackpad cause mis-taps. Site staff using a phone in the field are the main users of CleanExpo247 mobile pages and any RestoreAssist-linked web screens.

## Key claims
- Success criterion 2.5.8 is Level AA.
- The default requirement is a target at least 24 by 24 CSS pixels; a 24 px square must fit entirely inside the target.
- The size does not change with zoom, because CSS pixels stay the same.
- Spacing exception: an undersized target passes if a 24 px diameter circle centred on it does not touch another target or that target's circle.
- Equivalent exception: another control on the same page does the same job and meets the size.
- Inline exception: targets inside a sentence or limited by line height are exempt.
- User-agent exception: browser controls the author has not changed. Essential exception: the size or spacing is fundamental to the information (the page's example is dense map pins) or required by law.
- The intent is to help people with tremors, limited dexterity or imprecise input devices, and touchscreen users generally.
- Jurisdiction note: international W3C document; the XAG 107 touch-target numbers are larger (15 mm on phones), so a game screen can meet both.

## Durable principles
1. 24 px is the web floor; bigger is kinder.
2. Spacing can replace size, so dense layouts must be checked for both.
3. Map-like interfaces are the classic "essential" exception, and need an alternative list view.

## In the game
- **Floor plan hotspots (year 3, build team):** clickable rooms and equipment on the property map are at least 24 CSS px or spaced by the circle rule, with a list view of the same items for dense jobs. (our design)
- **CleanExpo247 hall map:** booth tiles on the hall floor plan are at least 24 px with spacing, with a text directory as the alternative. (our design)

## Links
- Source: [Understanding SC 2.5.8](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html)
- Related: [[wcag-22-recommendation]], [[xag-107-input]], [[wcag-22-accessible-authentication-minimum]]

---
title: "Xbox Accessibility Guidelines (XAG): overview and structure"
slug: xbox-accessibility-guidelines-overview
domain: game-development
subtopic: ux-accessibility
source_type: guidance
institution: "Microsoft (Microsoft Game Dev, Microsoft Learn)"
authors: ["Microsoft Game Dev"]
url: "https://learn.microsoft.com/en-us/gaming/accessibility/guidelines"
published: 2023-06-08
retrieved: 2026-10-22
evidence_grade: B2
jurisdiction: [AU, NZ]
game: [curriculum, decision, business-rule]
apprentice_year: 1
grounds: [restoration-world, carsi]
tags: [xag, xbox, accessibility, checklist, playtesting]
status: draft
---
# Xbox Accessibility Guidelines (XAG): overview and structure

> **Source:** Microsoft · guidance · [Xbox Accessibility Guidelines](https://learn.microsoft.com/en-us/gaming/accessibility/guidelines) · retrieved 2026-10-22
> **Evidence grade:** B2 — a platform owner's own published guidance, built with industry experts and disabled gamers; a best-practice set, and Microsoft says it is not a legal checklist.

## Why this matters
The XAGs give the team a repeatable per-feature review: scoping questions, implementation rules and a list of who is affected. That makes accessibility a gate, not a vibe.

## Key claims
- The page states version 3.2 was published on 8 June 2023 and points to a version history page. The page metadata shows it was updated in August 2026.
- The guidelines were developed with industry experts and members of the Gaming & Disability Community.
- Intended uses: designers use them to generate ideas, developers as guardrails, and test teams as a checklist.
- Microsoft states the XAGs are not intended as a checklist to validate any legal or compliance requirement.
- Each XAG has these parts: Goal, Overview, Scoping questions, Background, Key areas to target, Implementation guidelines, Example content, Potential player impact, Resources and tools.
- Scoping questions ask which game elements and mechanics relate to the XAG and whether the title contains them.
- Examples in the XAGs are chosen to show one point; other elements in the same screenshot may not meet other guidelines.
- Jurisdiction note: US company, international best practice. It does not state that it satisfies the Disability Discrimination Act 1992 (Cth).

## Durable principles
1. Run scoping questions first, then the implementation list; a guideline that does not apply is recorded as not applicable, not skipped.
2. Treat "potential player impact" as the user-research brief: who is blocked if this fails.
3. Guidelines are minimums; they do not replace testing with real players.

## In the game
- **Per-screen accessibility card (year 1, build team):** every Restoration World screen gets a card holding its XAG scoping answers (our design). A screen is not signed off while a relevant XAG item is open.
- **Test-team checklist:** the XAG implementation lists become the QA script for the Godot client, one pass per release candidate. (our design)
- **Legal framing:** the game and CleanExpo247 rely on the XAGs for design quality and on Australian law for obligations; the two are tracked separately because Microsoft disclaims legal use (see [[dda-1992-goods-services-facilities]]). (our design)

## Links
- Source: [Xbox Accessibility Guidelines](https://learn.microsoft.com/en-us/gaming/accessibility/guidelines)
- Related: [[xag-101-text-display]], [[xag-102-contrast]], [[xag-103-additional-channels-and-colour]], [[xag-107-input]], [[game-accessibility-guidelines-full-list]]

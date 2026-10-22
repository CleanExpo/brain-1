---
title: "Classify once: classification of computer games"
slug: australian-classification-classify-once
domain: game-development
subtopic: classification-law
source_type: regulator
institution: "Australian Classification (Classification Board and Department)"
authors: ["Australian Classification"]
url: "https://classification.gov.au/for-industry/classify-once"
published: undated
retrieved: 2026-10-22
evidence_grade: A1
jurisdiction: [AU]
game: [regulation, business-rule, decision]
apprentice_year: 4
grounds: [restoration-world]
tags: [classification, iarc, national-classification-database, computer-games, storefront]
status: draft
---
# Classify once: classification of computer games

> **Source:** Australian Classification · regulator · [Classify once](https://classification.gov.au/for-industry/classify-once) · retrieved 2026-10-22
> **Evidence grade:** A1 — the regulator's industry page under the Classification (Publications, Films and Computer Games) Act 1995. The page carries no date.

## Why this matters
A game sold to Australians needs a valid classification decision, and the route most developers use is the IARC questionnaire on a storefront. A late content change can quietly void the decision.

## Key claims
- The "classify once" principle applies to decisions under the Classification (Publications, Films and Computer Games) Act 1995 made by the Classification Board, the Classification Review Board, an approved classification tool, or an accredited classifier.
- A decision for a computer game applies to all formats of that game (online, mobile or physical) provided they are identical or the modifications are exempt from classification.
- If a developer or publisher in any region completes the IARC questionnaire, the IARC Global Rating Tool produces a classification decision shown on IARC-participating digital storefronts.
- In Australia an IARC decision takes effect when it is published on the National Classification Database (NCD).
- You may reuse an existing decision only if the version you make available is identical to the classified version or its modifications are exempt. The NCD is searchable from the page.
- If a modified game has modifications that are not exempt, the old decision does not apply and the game must be classified again by applying to the Classification Board, using an authorised assessor scheme, an approved tool or an accredited classifier.
- Jurisdiction note: the page is Australian federal. New Zealand classification is a separate system that this source does not cover.

## Durable principles
1. A rating attaches to a version of the game, not to the title.
2. Check whether a content change is exempt before shipping it.
3. Classification cost and upkeep count as eligible spend under the Digital Games Tax Offset (see [[dgto-factsheet-2023]]).

## In the game
- **Content-change checkpoint (our design):** each release branch carries a "rating impact" flag. A new scenario with graphic injury or distressing content triggers a recheck of the rating before it goes to a storefront. Build team, from the first public build.
- **Scenario content tiers (our design):** keep trauma and clandestine-lab scenarios as separately flagged modules, so the main game's rating does not depend on them and they can be gated.
- **Year 4 business rule (our design):** the player-studio must hold a valid classification for each shipped version; the wrong option is to assume a rating covers a later expansion.

## Links
- Source: [Classify once](https://classification.gov.au/for-industry/classify-once)
- Related: [[classification-gambling-like-games-content-2023]], [[steam-direct-onboarding-and-fee]], [[apple-app-review-guidelines-business-rules]], [[dgto-factsheet-2023]]

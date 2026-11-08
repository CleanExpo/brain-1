---
title: "Office of the Privacy Commissioner NZ: Privacy principles"
slug: nz-information-privacy-principles
domain: game-development
subtopic: telemetry-privacy
source_type: regulator
institution: "Office of the Privacy Commissioner (New Zealand)"
authors: ["Office of the Privacy Commissioner (New Zealand)"]
url: "https://www.privacy.org.nz/privacy-principles/"
published: undated
retrieved: 2026-10-22
evidence_grade: A2
jurisdiction: [NZ]
game: [regulation, business-rule]
apprentice_year: 1
grounds: [restoration-world, restoreassist, carsi]
tags: [privacy, nz, ipp, telemetry]
status: draft
---
# Office of the Privacy Commissioner NZ: Privacy principles

> **Source:** Office of the Privacy Commissioner (New Zealand) · regulator · [Privacy principles](https://www.privacy.org.nz/privacy-principles/) · retrieved 2026-10-22
> **Evidence grade:** A2 — Statutory regulator page read on the live site; the page lists the principles by title and links to a detail page for each, which were not read.

## Why this matters
New Zealand players are covered by their own principles, which differ in number and wording from the Australian set.

## Key claims
- The page lists the information privacy principles by title: principles 1 to 13 plus Principle 3A (collection of information from another source, what to tell the individual), 14 entries in all.
- Principle 1 is purpose for collection of personal information; principle 2 is source, collecting it from the individual; principle 3 is what to tell the individual when collecting directly.
- Principle 3A, listed between principles 3 and 4, covers what to tell the individual when information is collected from another source.
- Principle 4 is manner of collection and principle 5 is storage and security.
- Principles 6 and 7 are access to and correction of personal information; principle 8 is accuracy.
- Principle 9 is retention (not keeping personal information longer than needed), principle 10 is limits on use, and principle 11 is disclosure.
- Principle 12 is disclosure outside New Zealand and principle 13 is unique identifiers.
- The page gives titles only; the detail of each principle, including the overseas-disclosure test, was not read.

## Durable principles
1. Set a retention period for every field you store.
2. Overseas hosting of NZ player data is its own principle.

## In the game
- **Retention rule (our design), build team year 1:** telemetry events carry an expiry and a scheduled purge, intended to address Principle 9; the principle text was not read, so compliance is unchecked.
- **Third-party-sourced data (open gap):** any telemetry or identity data obtained from another source needs a check against Principle 3A before launch.
- **Region flag (our design):** a player's region decides which privacy notice text they see.
- **Overseas analytics host:** needs a check against principle 12 before launch (open gap).

## Links
- Source: [Privacy principles](https://www.privacy.org.nz/privacy-principles/)
- Related: [[knowledge/game-development/engine-and-architecture/oaic-australian-privacy-principles]]

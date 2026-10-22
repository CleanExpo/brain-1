---
title: "OAIC: Australian Privacy Principles quick reference"
slug: oaic-australian-privacy-principles
domain: game-development
subtopic: telemetry-privacy
source_type: regulator
institution: "Office of the Australian Information Commissioner (OAIC)"
authors: ["Office of the Australian Information Commissioner (OAIC)"]
url: "https://www.oaic.gov.au/privacy/australian-privacy-principles/australian-privacy-principles-quick-reference"
published: undated
retrieved: 2026-10-22
evidence_grade: A1
jurisdiction: [AU]
game: [regulation, business-rule]
apprentice_year: 1
grounds: [restoration-world, restoreassist, carsi]
tags: [privacy, telemetry, app, oaic]
status: draft
---
# OAIC: Australian Privacy Principles quick reference

> **Source:** Office of the Australian Information Commissioner (OAIC) · regulator · [APP quick reference](https://www.oaic.gov.au/privacy/australian-privacy-principles/australian-privacy-principles-quick-reference) · retrieved 2026-10-22
> **Evidence grade:** A1 — Statutory regulator page read on the live site; the page is a quick reference and not the full principle text.

## Why this matters
A game that records player progress, certificates and behaviour holds personal information, so these 13 principles shape what telemetry may collect.

## Key claims
- There are 13 Australian Privacy Principles (APPs) on the page.
- APP 1 is open and transparent management, which includes keeping a current privacy policy; APP 2 allows anonymity and pseudonymity with limited exceptions.
- APP 3 sets when information may be collected, with stricter rules for sensitive information; APP 5 covers telling people about collection at the time it happens.
- APP 6 sets when information may be used or disclosed; APP 7 covers direct marketing.
- APP 8 covers cross-border disclosure and requires protective steps before information is sent overseas.
- APP 9 restricts government related identifiers, APP 10 covers quality, and APP 11 requires reasonable protection against misuse, loss and unauthorised access.
- APP 12 gives access to personal information and APP 13 covers correction.
- Which organisations the APPs cover (the small-business threshold) was not read; see Open gaps.

## Durable principles
1. Collect the minimum, tell players what and why when you collect it, and keep it secure.
2. Telemetry sent to an overseas analytics host is a cross-border disclosure.

## In the game
- **Telemetry design (our design), build team year 1:** default to pseudonymous player IDs, an opt-in screen that states each field collected, and no personal data in event payloads.
- **Certificates and RPL records (our design):** identity documents are the sensitive part; they would be stored on a server with access limits and a delete-on-request path.
- **Hall analytics (our design):** exhibitor dashboards show aggregate visitor counts and not named visitors unless the visitor consented.

## Links
- Source: [APP quick reference](https://www.oaic.gov.au/privacy/australian-privacy-principles/australian-privacy-principles-quick-reference)
- Related: [[knowledge/game-development/engine-and-architecture/nz-information-privacy-principles]], [[knowledge/game-development/engine-and-architecture/godot-saving-games-persistence]]

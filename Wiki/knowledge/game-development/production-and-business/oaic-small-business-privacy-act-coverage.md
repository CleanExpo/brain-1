---
title: "Small business and the Privacy Act (OAIC)"
slug: oaic-small-business-privacy-act-coverage
domain: game-development
subtopic: privacy-law
source_type: regulator
institution: "Office of the Australian Information Commissioner (OAIC)"
authors: ["OAIC"]
url: "https://www.oaic.gov.au/privacy/privacy-guidance-for-organisations-and-government-agencies/organisations/small-business"
published: undated
retrieved: 2026-10-22
evidence_grade: A1
jurisdiction: [AU]
game: [regulation, business-rule, decision]
apprentice_year: 4
grounds: [restoration-world, restoreassist, carsi]
tags: [privacy-act, app-entity, small-business-exemption, player-data, turnover]
status: draft
---
# Small business and the Privacy Act (OAIC)

> **Source:** OAIC · regulator · [Small business](https://www.oaic.gov.au/privacy/privacy-guidance-for-organisations-and-government-agencies/organisations/small-business) · retrieved 2026-10-22
> **Evidence grade:** A1 — the regulator's guidance page and checklist. The page carries no date, and the checklist is not legal advice.

## Why this matters
A small studio may think the Privacy Act does not apply to its player data. The exemption has many exceptions, and a studio inside a larger group is likely to be covered.

## Key claims
- Most small businesses are not covered by the Privacy Act 1988. A small business has an annual turnover of $3 million or less, counting all income from all sources but not assets held, capital gains or proceeds of capital sales.
- Regardless of turnover the Act covers a business that is a health service provider, trades in personal information, is a contractor under a Commonwealth contract, operates a residential tenancy database, or is a credit reporting body.
- Also covered regardless of turnover: a reporting entity under the AML/CTF Act 2006, a business accredited under the Consumer Data Right, a business related to a business the Act covers, a business prescribed by the Privacy Regulation 2013, and a business that has opted in.
- A covered small business must comply with the Australian Privacy Principles (APPs).
- The checklist question 2 asks whether turnover has been more than $3,000,000 in any financial year since 2002; if yes, the APPs apply.
- Selling a customer list, or giving it in return for another list, counts as trading in personal information. A small business that trades without the individual's consent and without being required or authorised by law must comply with the APPs (checklist questions 3 and 4).
- An individual may complain to the OAIC, which can investigate, conciliate and make determinations, and may start its own investigation.
- Jurisdiction note: Australian federal law. New Zealand's Privacy Act 2020 was not read.

## Durable principles
1. Assume the APPs apply. Meeting them costs less than proving an exemption.
2. Group structure matters: a related covered entity pulls the studio in.
3. Do not sell or swap player lists without consent.

## In the game
- **Privacy design baseline (our design):** build to the APPs from the first build, whatever the studio's turnover, so that enterprise buyers and registered training partners can accept it. Build team, at project start.
- **Exhibitor data in the CleanExpo247 hall (our design):** if a supplier offers to buy the attendee list as a booth feature, the right option is to refuse unless attendees consented, because trading in personal information without consent is a named trigger for coverage. Player-founder decision, year 4.
- **Studio-business scenario (our design):** the player crosses $3 million turnover mid-game and a compliance event fires if no privacy policy or breach process exists.

## Links
- Source: [Small business](https://www.oaic.gov.au/privacy/privacy-guidance-for-organisations-and-government-agencies/organisations/small-business)
- Related: [[oaic-childrens-online-privacy-code]], [[acma-avoid-sending-spam]], [[accc-sony-playstation-penalty-digital-games]]

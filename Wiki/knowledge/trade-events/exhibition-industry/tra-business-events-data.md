---
title: "Tourism Research Australia: business events data"
slug: tra-business-events-data
domain: trade-events
subtopic: market-size
source_type: regulator
institution: "Tourism Research Australia (Austrade)"
authors: ["Tourism Research Australia"]
url: "https://www.tra.gov.au/en/economic-analysis/business-events-data.html"
published: undated
retrieved: 2026-10-22
evidence_grade: A2
jurisdiction: [AU]
game: [business-rule, building-model]
apprentice_year: 4
grounds: [restoration-world, cleanexpo247]
tags: [tra, business-events, visitor-spend, official-statistics, exhibitions-and-trade-fairs]
status: draft
---
# Tourism Research Australia: business events data

> **Source:** Tourism Research Australia · regulator · [Business events data](https://www.tra.gov.au/en/economic-analysis/business-events-data.html) · retrieved 2026-10-22
> **Evidence grade:** A2 — official government statistics page; strong on method and scope, but the page gives no separate figure for exhibitions and trade shows and no publication date.

## Why this matters
This is the only official, current Australian count of business events spending. It covers exhibitions and trade fairs inside one total, so it cannot size the trade-show market alone and it must not be confused with the EY economic-contribution figures.

## Key claims
- Business events data is now part of TRA's official statistics, drawn from the Domestic Tourism Statistics survey and the International Visitor Survey. The page covers 1 January to 31 December 2025.
- Business event visitors spent $17.2 billion in Australia: $2.3 billion from international visitors and $14.9 billion domestic ($12.0 billion overnight trips and $2.9 billion daytrips).
- Adding $1.6 billion spent overseas (for example international airfares) gives total trip spend of $18.8 billion. The page's listed parts sum to $18.9 billion; the $0.1 billion gap is unexplained and probably rounding.
- Business events include business meetings, corporate events, conventions or conferences, seminars, and exhibitions and trade fairs, counted when the respondent attended or accompanied someone to attend.
- Figures exclude exhibitor and organiser spending beyond delegate fees and local delegates (the page says they are the majority of attendees), so the visitor-economy figure is "substantially smaller" than the overall economic contribution (page scope note).
- The page names its survey inconsistently: DoTS in the body, NVS in the methodology section.
- The page publishes no breakdown by event type, so no figure for exhibitions alone, and no visitor counts.
- TRA says it plans to expand the data and to check the page quarterly; the work supports THRIVE 2030 and involves ABEA.
- Warning from the arithmetic: $17.2 billion here is visitor spend, while $17.2 billion in the EY FY19 update is direct value added. Same number, different measures ([[beca-ey-value-of-business-events-fy19]]).

## Durable principles
1. Name the measure: visitor spend, direct expenditure, value added and GDP contribution are four different things.
2. Official statistics exclude exhibitor spend, which is the part of a trade show that exhibitors pay for.
3. A missing breakdown is a gap to flag, not a zero.

## In the game
- **Business rule (our design):** the CleanExpo247 market dashboard labels every number with its measure and source. A TRA visitor-spend tile and an EY value-added tile cannot share a unit label. Taught to the build team first; year 4 for players reading market reports (judgement call).
- **Decision, year 4 (our design):** a player reads two reports quoting the same dollar figure and must pick which measure answers "what will visitors spend in my city".
- **Building model (our design):** the hall's revenue model ignores TRA visitor spend and uses exhibitor spend per stand instead, because TRA excludes it.

## Links
- Source: [TRA business events data](https://www.tra.gov.au/en/economic-analysis/business-events-data.html)
- Related: [[beca-ey-value-of-business-events-fy19]], [[abea-formation-eeaa-merger]]

---
title: "From vault note to in-game content (design proposal)"
slug: rw-knowledge-to-content-pipeline
domain: game-design
subtopic: design-synthesis
source_type: report
institution: "Restoration World design synthesis"
authors: ["Restoration World"]
url: "https://www.mcvuk.com/business-news/everton-to-use-football-manager-for-scouting/"
published: 2026-10-22
retrieved: 2026-10-22
evidence_grade: F6
jurisdiction: [AU, NZ]
game: [curriculum, decision, hazard, staff-skill]
apprentice_year: 4
grounds: [restoreassist, carsi, restoration-world]
tags: [design, pipeline, cards, content, vault]
status: draft
---
# From vault note to in-game content (design proposal)

> **Source:** Restoration World design synthesis; the url is the report of a real-world data credibility case the pipeline aims to match · report · retrieved 2026-10-22
> **Evidence grade:** F6 — a proposal built on the vault note schema; not implemented or tested.

## Why this matters
Each library note carries an `apprentice_year`, `game` kinds and evidence grade. Those fields can drive content directly, so what the game teaches is what the sources say.

## Key claims
- Every note has frontmatter fields `game` (hazard, decision, staff-skill, scenario, insurance-rule, client-trait, curriculum, equipment, regulation, business-rule, building-model) and `apprentice_year` 1-4 (library brief).
- Every note has a Key claims section of checkable facts and an In the game section of mechanics (library brief).
- A real club found the Football Manager database credible enough to scout with ([[everton-football-manager-scouting-2008]]).
- Retrieval prompts at spaced intervals are the best-supported study method ([[dunlosky-effective-learning-techniques]]).
- Staff and clients are bundles of attributes with hidden traits ([[rw-attribute-model]]).

## Durable principles
1. One claim, one atom of content, always traceable to its source.
2. The source grade controls how strongly the game states it.
3. Unsourced content does not ship.

## In the game
- **Key claim to retrieval card:** each Key claim becomes a card (question and checkable answer) with its note slug and grade; cards are scheduled by spacing, filtered by `apprentice_year`.
- **Hazard and `game: hazard` to scenario trigger:** a hazard note becomes an environment object the player can miss; Anticipation attribute raises the chance it is flagged.
- **`decision` to branching event:** the right and wrong option text comes from the note's In the game bullet; consequences use the insurance and tenancy rules.
- **`staff-skill` to attribute and licence gates:** attribute names and credentials come from notes like [[iicrc-certification-catalogue]].
- **`client-trait` to person generator:** tenants and owners are generated with traits from the note (health, pets, culture).
- **Grade controls tone:** A-grade rules are shown as rules; C-grade guidance as advice with a "check with your insurer" prompt.
- **Provenance panel:** pressing "why?" on any card or hazard opens the note title, source, grade and retrieval date.
- **Gaps list:** the vault's open gaps feed the content backlog.

## Links
- Source: [MCV](https://www.mcvuk.com/business-news/everton-to-use-football-manager-for-scouting/)
- Related: [[rw-attribute-model]], [[rw-four-year-progression]], [[rw-assessment-mechanics]]

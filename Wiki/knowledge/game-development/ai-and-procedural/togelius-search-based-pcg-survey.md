---
title: "Search-based Procedural Content Generation: A Taxonomy and Survey"
slug: togelius-search-based-pcg-survey
domain: game-development
subtopic: procedural-generation
source_type: paper
institution: "Authors' universities (affiliations not read on the page)"
authors: ["Julian Togelius", "Georgios N. Yannakakis", "Kenneth O. Stanley", "Cameron Browne"]
url: "http://julian.togelius.com/Togelius2011Searchbased.pdf"
published: undated
retrieved: 2026-10-22
evidence_grade: B2
jurisdiction: [AU, NZ]
game: [scenario, decision]
apprentice_year: 1
grounds: [restoration-world]
tags: [pcg, taxonomy, search-based, generate-and-test, constructive]
status: draft
---
# Search-based Procedural Content Generation: A Taxonomy and Survey

> **Source:** Togelius, Yannakakis, Stanley, Browne · paper · [Search-based PCG: A Taxonomy and Survey](http://julian.togelius.com/Togelius2011Searchbased.pdf) · retrieved 2026-10-22
> **Evidence grade:** B2 — survey by the field's main authors, read in full text from the first author's site; venue not shown in the PDF text (no journal name, volume or date found), so peer review is not shown.

## Why this matters
It gives the build team a vocabulary for choosing how each part of the game is generated: when, how controlled, and how checked.

## Key claims
- Introduction: the paper defines game content as everything affecting gameplay except NPC behaviour and the engine, listing terrain, maps, levels, stories, dialogue, quests, characters, rulesets and weapons.
- Section II-A: online generation happens during play; offline generation happens during development and is edited by a human designer; online PCG needs to be very fast, to have predictable runtime and, depending on context, predictable quality.
- Section II-B: necessary content (what the player must pass) must always be valid, while optional content may be of variable quality.
- Section II-C: generators take either a random seed or a parameter vector; a vector gives designers more control over the output.
- Section II-E: constructive algorithms generate content once and stop; generate-and-test algorithms generate, test against criteria and regenerate; search-based PCG adds a fitness value that guides the next candidates.
- The abstract says the taxonomy centres on what kind of content is generated, how it is represented and how its quality (fitness) is evaluated.
- Jurisdiction note: academic survey with no jurisdiction dependency.

## Durable principles
1. Decide per content type: necessary or optional, online or offline, seed or parameters.
2. A fitness function is a written-down design goal; if you cannot state it, you cannot search for it.
3. Necessary content gets a generate-and-test loop with a validator.

## In the game
- **Scenario generation rules, build team year 1 (our design):** treat the house layout and the damage cause as necessary content (generate and test), and furniture, clutter and client chatter as optional content (constructive).
- **Parameter vector per scenario (our design):** expose water category, source, affected rooms, age of house and client type as designer-set parameters so a trainer can ask for "category 2, two-storey, elderly client".
- **Fitness for training value (our design):** score candidate scenarios on how many decision points they create, and reject those with none.

## Links
- Source: [paper PDF](http://julian.togelius.com/Togelius2011Searchbased.pdf)
- Related: [[summerville-pcgml-survey]], [[smith-whitehead-expressive-range]], [[karth-smith-wfc-constraint-solving]]

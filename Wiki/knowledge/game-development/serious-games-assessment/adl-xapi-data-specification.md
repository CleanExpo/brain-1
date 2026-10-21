---
title: "Experience API (xAPI) specification: About and Data"
slug: adl-xapi-data-specification
domain: game-development
subtopic: learning-analytics
source_type: standard
institution: "Advanced Distributed Learning (ADL) Initiative, US Department of Defense"
authors: ["Experience API Working Group (ADL Co-Laboratories)"]
url: "https://github.com/adlnet/xAPI-Spec/blob/master/xAPI-Data.md"
published: 2016-09-21
retrieved: 2026-10-22
evidence_grade: A2
jurisdiction: [AU, NZ]
game: [business-rule, curriculum, equipment]
apprentice_year: 2
grounds: [restoration-world, restoreassist, carsi]
tags: [xapi, learning-record-store, learning-analytics, statements, tin-can, interoperability]
status: draft
---
# Experience API (xAPI) specification: About and Data

> **Source:** ADL Initiative, US Department of Defense · standard (open specification, Apache 2.0) · [xAPI-Data.md, version 1.0.3 line](https://github.com/adlnet/xAPI-Spec/blob/master/xAPI-Data.md) · retrieved 2026-10-22
> **Evidence grade:** A2 — Official specification text read from the maintainers' repository (Data part in full, About part for the revision table). Authoritative for the format; says nothing about whether the data is good evidence.
> **Jurisdiction note:** US defence-funded open specification. It is a data format, used internationally, with no AU or NZ regulatory standing.

## Why this matters
xAPI is the usual way to record "who did what in a learning experience" so a learning record store, an LMS or an RTO assessor can read it. Logging Restoration World play this way makes the game's evidence portable.

## Key claims
- xAPI is a specification for describing learning experiences and exchanging them over HTTP. It was previously called the Tin Can API. The About document's revision history runs from 0.9 (31 March 2012) through 1.0.0 (26 April 2013) to 1.0.3 (21 September 2016) (About, Appendix A).
- A Statement is the unit of evidence. In plain terms it says an actor did a verb to an object. Statements are meant to be aggregated for meaning beyond the sum of parts (Data 2.1).
- Statements are expected to be permanent and immutable. The only way to undo one is to void it, which marks the evidence to be disregarded without destroying it (Data 2.3, 2.3.1).
- A Statement's properties are id, actor, verb, object, result, context, timestamp, stored, authority, version and attachments (Data 2.4.1 to 2.4.11).
- The optional Result carries score, success, completion, response and duration. The score object should include a scaled value when a percent-style score is known, and should not be used for progress or completion (Data 2.4.5, 2.4.5.1).
- Attachments may carry a completion certificate, and the spec says an IRI for that usage must be coined (Data 2.4.11).
- A Learning Record Store (LRS) receives, stores and serves records. Providers send, consumers read. Profiles are shared rule sets for using xAPI in a given community (About 4.0, 7.0).

## Durable principles
1. Log facts as past-tense statements and never edit them; correct by voiding.
2. The format is neutral. Meaning comes from the verb and activity vocabulary you choose, so publish them as a profile.
3. Keep progress, completion and score separate fields so audit does not mix them.

## In the game
- **Event stream (our design):** every logged decision in Restoration World becomes a statement (player, "classified", water category, with the scenario version and rubric version in context). Build team meets it in year 2 (our judgement), when the first assessable water scenarios ship.
- **Immutable audit log (our design):** corrections to a score are void-and-replace statements, so an RTO partner or auditor can see the original and the change, which answers falsification concerns.
- **Restoration World xAPI profile (our design):** publish verbs and activity types for hazard spotted, dispose-versus-dry call and equipment placed, so partners and the CleanExpo247 hall can read each other's records.
- **Portable record (our design):** the player owns an export of their statements, which also serves recognition-of-prior-learning conversations.

## Links
- Source: [xAPI-Data.md](https://github.com/adlnet/xAPI-Spec/blob/master/xAPI-Data.md); About part: [xAPI-About.md](https://github.com/adlnet/xAPI-Spec/blob/master/xAPI-About.md)
- Related: [[rahimi-shute-2023-stealth-assessment-method]], [[mislevy-ecd-brief-introduction]], [[faa-14-cfr-part-60-fstd-qualification]], [[asqa-assessment-practice-guide]]

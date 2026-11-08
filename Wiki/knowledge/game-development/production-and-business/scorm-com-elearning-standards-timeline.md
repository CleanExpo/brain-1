---
title: "SCORM Versions: the Evolution of eLearning Standards"
slug: scorm-com-elearning-standards-timeline
domain: game-development
subtopic: lms-delivery
source_type: guidance
institution: "Rustici Software (SCORM.com)"
authors: ["Rustici Software"]
url: "https://scorm.com/scorm-explained/business-of-scorm/scorm-versions/"
published: undated
retrieved: 2026-10-22
evidence_grade: B3
jurisdiction: [AU, NZ]
game: [business-rule, equipment, decision]
apprentice_year: 3
grounds: [restoration-world, carsi]
tags: [scorm, scorm-1-2, scorm-2004, xapi, aicc, lms, interoperability]
status: draft
---
# SCORM Versions: the Evolution of eLearning Standards

> **Source:** Rustici Software · vendor explainer · [Evolution of SCORM](https://scorm.com/scorm-explained/business-of-scorm/scorm-versions/) · retrieved 2026-10-22
> **Evidence grade:** B3 — a specialist vendor that sells SCORM tooling and says so; the page is undated, calls xAPI the newest standard, and its adoption statements may be stale.

## Why this matters
Many Australian employers and training providers still run SCORM 1.2 LMS content. Knowing which version to target decides whether a Restoration World module loads at all.

## Key claims
- SCORM 1.2 was released in October 2001, is described as "VERY widely adopted" and still the industry workhorse; the page says every eLearning vendor should make products compatible with it.
- SCORM 2004 had editions in January 2004, July 2004, October 2006 (3rd) and March 2009 (4th). The page calls the 3rd edition the most widely used of the 2004 editions and recommends supporting the 4th.
- SCORM 2004 added a Sequencing and Navigation specification, described as very complicated.
- SCORM's script-based communication cannot talk across domains for browser security reasons, so content on one domain cannot reach an LMS on another. AICC HACP, being HTTP-based, is less restricted.
- xAPI was released on 26 April 2013. Content sends actor-verb-object statements to a Learning Record Store, and the page lists simulations and serious games among things that become easier.
- cmi5 was released on 1 June 2016 as a companion to xAPI, using it as the data format and adding LMS launch and course structure rules.
- IMS Common Cartridge targets higher education; IMS LTI is a plug-in method common in education that returns a score only.
- Jurisdiction note: a US vendor page; no Australian or New Zealand adoption data is given.

## Durable principles
1. Ship the oldest widely supported format first, then add the modern one.
2. Cross-domain hosting is the main SCORM trap for web games.
3. Vendor guidance ages; recheck before committing.

## In the game
- **Export targets (our design):** the lite web module is packaged as SCORM 1.2 for legacy employer LMS use and as cmi5 for modern LMS, from one build. Build team, year 3 of the build.
- **Customer-onboarding scenario (our design):** the player-studio meets a client whose LMS accepts only SCORM 1.2; the right option is to offer a 1.2 package with a small score set, the wrong one is to promise full telemetry.
- **Scoring fields (our design):** SCORM 1.2 gets score, status and time only; richer decision logs go via cmi5 or a separate evidence export.

## Links
- Source: [Evolution of SCORM](https://scorm.com/scorm-explained/business-of-scorm/scorm-versions/)
- Related: [[cmi5-project-overview]], [[godot-exporting-for-the-web]], [[ijsg-business-models-serious-games]]

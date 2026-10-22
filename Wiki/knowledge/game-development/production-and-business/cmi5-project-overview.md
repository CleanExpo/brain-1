---
title: "The cmi5 Project"
slug: cmi5-project-overview
domain: game-development
subtopic: lms-delivery
source_type: standard
institution: "cmi5 working group (originated in the AICC, now stewarded by ADL)"
authors: ["cmi5 working group"]
url: "https://aicc.github.io/CMI-5_Spec_Current/"
published: undated
retrieved: 2026-10-22
evidence_grade: B1
jurisdiction: [AU, NZ]
game: [business-rule, equipment, curriculum]
apprentice_year: 3
grounds: [restoration-world, carsi]
tags: [cmi5, xapi, lms, scorm, learning-record-store, tracking]
status: draft
---
# The cmi5 Project

> **Source:** cmi5 working group · standard (project overview page) · [The cmi5 Project](https://aicc.github.io/CMI-5_Spec_Current/) · retrieved 2026-10-22
> **Evidence grade:** B1 — the specification project's own overview page. The specification text itself was not read, so only its stated purpose and history are used here.

## Why this matters
Enterprise customers and registered training bodies want a game to launch from their LMS and report results back. cmi5 is the modern route that builds on xAPI.

## Key claims
- cmi5 is a profile of the xAPI specification for the case where a learner launches learning content from a learning management system user interface.
- It defines interoperability rules for content launch, authentication, session management, reporting and course structure.
- Its goals include a simplified tracking data model, recording and retrieving content-defined data, support for content as a service stored on other domains, device, OS and browser independence, and sharing data between learning activities.
- It states a mission to provide a better alternative to AICC and SCORM, whose data models it calls complicated with many unused optional elements.
- The project began in the AICC in 2010. In 2014 the AICC dissolved and transferred the project to ADL.
- Sandstone (May 2015) was a developer release not meant for implementation. Quartz (June 2016) is the first production release.
- Jurisdiction note: an international (US-originated) specification; nothing here confirms that Australian LMS products implement it.

## Durable principles
1. Send results to the system of record, not to the browser.
2. Pick the tracking standard the customer's LMS actually supports, then adapt.
3. Content as a service means the game can live on the studio's servers while the LMS tracks the learner.

## In the game
- **Evidence export (our design):** each completed scenario sends a statement with scenario id, rubric version, score and time, so a partner training body or employer has an audit trail. This feeds the founder's goal of certificates and prior-learning evidence. Taught to the build team in year 3 of the build.
- **Launch from LMS (our design):** an employer's LMS launches the lite web edition; sign-in uses the LMS-supplied identity, not a separate account.
- **Open check:** which AU and NZ LMS products accept cmi5 versus SCORM 1.2 was not established.

## Links
- Source: [The cmi5 Project](https://aicc.github.io/CMI-5_Spec_Current/)
- Related: [[scorm-com-elearning-standards-timeline]], [[godot-exporting-for-the-web]], [[oaic-childrens-online-privacy-code]]

---
title: "Open Badges Specification v3.0"
slug: open-badges-3-0-specification-1edtech
domain: game-development
subtopic: progression-and-rewards
source_type: standard
institution: "1EdTech Consortium (IMS Global Learning Consortium)"
authors: ["1EdTech Consortium"]
url: "https://www.imsglobal.org/spec/ob/v3p0/"
published: undated
retrieved: 2026-10-22
evidence_grade: A2
jurisdiction: [AU, NZ]
game: [curriculum, business-rule, decision]
apprentice_year: 3
grounds: [restoration-world, restoreassist, carsi]
tags: [open-badges, 1edtech, verifiable-credentials, digital-credentials, recognition, rpl]
status: draft
---
# Open Badges Specification v3.0

> **Source:** 1EdTech Consortium (IMS Global Learning Consortium) · standard · [Open Badges Specification v3.0 (1EdTech)](https://www.imsglobal.org/spec/ob/v3p0/) · retrieved 2026-10-22
> **Evidence grade:** A2 — The standards body's own final-release specification. Only the first 100,000 characters of a very long page were read (front matter, abstract, conceptual model, verification sections); Appendix B property definitions were not read. Cover date is shown as 29 June 2026 but is not used as a publication date.

## Why this matters
Open Badges is the common format for a digital badge that can be checked by anyone. It is the likely wrapper for any in-game rank or certificate that the game wants to be portable and verifiable.

## Key claims
- Specification version 3.0, document version 1.4.5, Final Release (cover page). The cover date reads June 29, 2026.
- Version 3.0 aligns with the W3C Verifiable Credentials Data Model v2.0 for Defined Achievement Claims and Skill Claims, can be bundled into Comprehensive Learner Records and Verifiable Presentations, and improves portability and privacy through cryptographic proofs (Abstract).
- An Assertion is also a Verifiable Credential (section 1.5, Conceptual Model); the AchievementCredential schema is based on VC DM v2.0, with a v1.1-compatible variant (section 1.2.3).
- The Achievement data object (Appendix B.1.1) describes the credential content such as name, description and skill alignment; it has Criteria (B.1.6), an AchievementType vocabulary (B.1.28) and Alignment to another achievement definition (B.1.5).
- Evidence (B.1.9) is information supporting a claim, for example a link to an artifact the learner produced; ResultDescription (B.1.17) describes a possible result and may include a rubric (section 1.4).
- Endorsement is supported as its own credential type (B.1.7, section 3.9, verification in section 9.2).
- Proof formats: JSON Web Token proofs (section 8.2) and Linked Data proofs (section 8.3); OpenBadgeCredential verification is section 9.1 and recipient verification by identifier is section 9.3.
- Jurisdiction note: an international standard, not Australian or New Zealand law; no AU/NZ recognition of Open Badges as a qualification is claimed in what was read.

## Durable principles
1. A badge is a signed claim about an achievement, with criteria, evidence and an issuer anyone can check.
2. Evidence and alignment fields connect a badge to the real standard it relates to.
3. A badge shows what the issuer says; recognition by a regulator, RTO or industry body is a separate decision.

## In the game
- **Rank as OpenBadgeCredential (our design):** each in-game rank (for example Apprentice Restorer Year 2) is issued as a badge with criteria text, an Evidence link to the scenario log, and an Alignment field naming the related training unit code (for example CPPCLO4104). The badge states it is game-issued evidence, not an RTO qualification. Year 3 for the build.
- **Real certificate to unlock (our design):** the player uploads a real certificate; the game verifies it at the issuer (see [[asqa-rpl-credit-transfer-practice-guide]] and [[iicrc-faq-certification-and-cec-rules]]) and only then unlocks the matching advanced area, like recognition of prior learning. An unverified upload unlocks nothing.
- **Endorsement (our design):** training bodies brought into the game endorse specific badges, so a badge carries a body's endorsement as a credential of its own.
- **Rubric (our design):** ResultDescription holds the scoring rubric so a partner assessor can see how a scenario was marked.

## Links
- Source: [Open Badges Specification v3.0 (1EdTech)](https://www.imsglobal.org/spec/ob/v3p0/)
- Related: [[w3c-verifiable-credentials-data-model-2-0]], [[national-microcredentials-framework-2021]], [[asqa-rpl-credit-transfer-practice-guide]], [[cppclo4104-restore-water-damaged-structures]]

---
title: "Verifiable Credentials Data Model v2.0"
slug: w3c-verifiable-credentials-data-model-2-0
domain: game-development
subtopic: progression-and-rewards
source_type: standard
institution: "World Wide Web Consortium (W3C)"
authors: ["W3C Verifiable Credentials Working Group"]
url: "https://www.w3.org/TR/vc-data-model-2.0/"
published: 2025-05-15
retrieved: 2026-10-22
evidence_grade: A2
jurisdiction: [AU, NZ]
game: [business-rule, curriculum, decision]
apprentice_year: 3
grounds: [restoration-world, restoreassist, carsi]
tags: [verifiable-credentials, w3c, issuer, holder, verifier, privacy, digital-credentials]
status: draft
---
# Verifiable Credentials Data Model v2.0

> **Source:** World Wide Web Consortium (W3C) · standard · [Verifiable Credentials Data Model v2.0 (W3C Recommendation)](https://www.w3.org/TR/vc-data-model-2.0/) · retrieved 2026-10-22
> **Evidence grade:** A2 — Standards body's own Recommendation. Only the first 100,000 of about 552,000 characters were read (abstract, roles, section map); the securing mechanisms and privacy text were not read in full.

## Why this matters
This is the base standard under Open Badges 3.0. It defines who issues, holds and checks a digital credential, which is the model for linking a game rank to a real certificate without exposing more than needed.

## Key claims
- Status: W3C Recommendation, 15 May 2025, titled Verifiable Credentials Data Model v2.0.
- A verifiable credential is described as a specific way to express a set of claims made by an issuer (Abstract).
- It defines a three-party ecosystem of issuers, holders and verifiers (section 1.2).
- The issuer asserts claims about subjects, creates a verifiable credential and sends it to a holder; the holder possesses credentials and generates verifiable presentations from them; the verifier receives and processes credentials, optionally inside a presentation (section 1.2).
- Section map: credentials in 3.2 and 4.2; presentations in 3.3 and 4.13; securing mechanisms in 4.12; privacy considerations in section 8, from 8.1 Spectrum of Privacy to 8.21 Issuer Cooperation Impacts on Privacy.
- The specification also covers security, internationalization and accessibility considerations (Abstract).
- Jurisdiction note: an international standard; Australian and New Zealand privacy law was not read here.

## Durable principles
1. Separate the three roles: who issues, who holds, who checks.
2. The holder presents only what is needed, so a player can prove a rank without sharing a full record.
3. Securing and privacy are part of the data model, not an add-on.

## In the game
- **Roles in the game (our design):** the game and partner bodies are issuers, the player's wallet or profile is the holder, and an RTO, employer or the CleanExpo247 hall is the verifier. Year 3.
- **Selective presentation (our design):** a supplier booth in CleanExpo247 can ask a player to present only 'holds water-damage rank, verified', not their whole record. Privacy review against AU and NZ law is a prerequisite (open gap).
- **Verification rule (our design):** a certificate counts for an unlock only if its signature checks or its issuer confirms it; a screenshot unlocks nothing.

## Links
- Source: [Verifiable Credentials Data Model v2.0 (W3C Recommendation)](https://www.w3.org/TR/vc-data-model-2.0/)
- Related: [[open-badges-3-0-specification-1edtech]], [[national-microcredentials-framework-2021]]

---
title: "Avoid sending spam (Spam Act 2003 guidance)"
slug: acma-avoid-sending-spam
domain: game-development
subtopic: marketing-law
source_type: regulator
institution: "Australian Communications and Media Authority (ACMA)"
authors: ["ACMA"]
url: "https://www.acma.gov.au/avoid-sending-spam"
published: 2019-05-03
updated: 2024-11-29
retrieved: 2026-10-22
evidence_grade: A1
jurisdiction: [AU]
game: [regulation, business-rule]
apprentice_year: 4
grounds: [restoration-world, restoreassist, carsi]
tags: [spam-act, consent, unsubscribe, email, sms, marketing]
status: draft
---
# Avoid sending spam (Spam Act 2003 guidance)

> **Source:** ACMA · regulator · [Avoid sending spam](https://www.acma.gov.au/avoid-sending-spam) · retrieved 2026-10-22
> **Evidence grade:** A1 — the regulator's own compliance page, last updated 29 November 2024. The Act text and penalty amounts were not read.

## Why this matters
Every game email, in-app push-to-email and SMS reminder that markets something needs consent, a sender identity and a working unsubscribe. A player mailing list built from a trade-show scan is the usual failure.

## Key claims
- The Spam Act 2003 and the Spam Regulations set the responsibilities. The three rules are consent, identification and unsubscribe.
- Consent is express or inferred. Express consent is best practice and can be given by a form, a ticked box, by phone or face to face. You cannot send an electronic message asking for consent, because that is itself a marketing message.
- The sender must keep a record of who consented, when and how, and under the Act it is up to the sender to prove consent.
- Inferred consent needs a knowingly and directly given address and a reasonable expectation of marketing, usually from a provable ongoing relationship. The page says it does not cover sending messages after someone has just bought something.
- Messages must accurately identify the sender (legal business name, or name and ABN) with correct contact details, and that information must stay correct for at least 30 days after sending.
- Every commercial message needs an unsubscribe option that is clearly presented, honoured within 5 working days, free, works for at least 30 days after sending, and does not require extra personal information or a login.
- Using or supplying a list made with address-harvesting software is prohibited, and a business remains responsible for consent on any bought list.
- Jurisdiction note: this is Australian law. New Zealand's rules are separate and are not covered by this page.

## Durable principles
1. Consent is evidence you must be able to produce, not a feeling.
2. A purchase does not by itself license marketing.
3. Unsubscribe must be easier than signing up.

## In the game
- **Opt-in at account creation (our design):** a separate, unticked marketing checkbox on the player account and on each trade-show booth lead capture in the CleanExpo247 hall. The consent log stores who, when and how, matching the page's evidence requirement. Build team, from the first account system.
- **Hall exhibitor leads (our design):** a supplier booth that exports "visitor leads" only exports contacts who ticked the box on that booth, never the whole attendee list.
- **Year 4 business rule (our design):** the player-studio's newsletter scenario fails the player if it mails buyers who never opted in.

## Links
- Source: [Avoid sending spam](https://www.acma.gov.au/avoid-sending-spam)
- Related: [[oaic-small-business-privacy-act-coverage]], [[oaic-childrens-online-privacy-code]]

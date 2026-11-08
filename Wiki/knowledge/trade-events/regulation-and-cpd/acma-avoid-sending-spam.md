---
title: "Avoid sending spam (ACMA)"
slug: acma-avoid-sending-spam
domain: trade-events
subtopic: regulation
source_type: regulator
institution: "Australian Communications and Media Authority"
authors: ["Australian Communications and Media Authority"]
url: "https://www.acma.gov.au/avoid-sending-spam"
published: 2024-11-29
retrieved: 2026-10-22
evidence_grade: A1
jurisdiction: [AU]
game: [regulation, business-rule, decision]
apprentice_year: 4
grounds: [restoration-world, restoreassist, carsi]
tags: [spam-act, email, sms, consent, unsubscribe, follow-up]
status: draft
---
# Avoid sending spam (ACMA)

> **Source:** Australian Communications and Media Authority · regulator · [Avoid sending spam (ACMA)](https://www.acma.gov.au/avoid-sending-spam) · retrieved 2026-10-22
> **Evidence grade:** A1 — Regulator page read in full, last updated 29 November 2024; it summarises the Spam Act 2003 and Spam Regulations.

## Why this matters
Following up a lead by email or SMS is a commercial message. The Spam Act sets consent, sender identity and unsubscribe rules the sender must prove.

## Key claims
- Last updated 29 November 2024; the Spam Act 2003 and the Spam Regulations set the responsibilities.
- You must have consent from each recipient before sending marketing messages, even if someone else sends them for you.
- Express consent can be given by form, website tick box, phone or face to face; you cannot send a message asking for consent, and you must keep a record of who, when and how.
- Under the Spam Act it is up to the sender to prove consent.
- Inferred consent can arise from a provable ongoing relationship where marketing is directly related, and does not cover messages after a one-off purchase.
- Messages must identify the sender accurately, and the details must stay correct for at least 30 days after sending.
- Every commercial message needs an unsubscribe option that is honoured within 5 working days, free, working for at least 30 days, and not needing a login.
- Using address-harvesting software or lists made with it is prohibited; bought lists are still the sender's consent problem.

## Durable principles
1. Keep the consent record, since you must prove it.
2. Make unsubscribe easy and fast.
3. A third-party sender does not take the duty away.

## In the game
- **Follow-up engine, year 4 (our design):** CleanExpo247 sends exhibitor follow-ups only where a stored consent record exists; the log shows who, when and how.
- **Scenario (our design):** a booth team emails a purchased list; the player sees the complaint and the missing-unsubscribe flag.
- **Business rule (our design):** unsubscribe handling has a 5-working-day timer in the simulation.

## Links
- Source: [Avoid sending spam (ACMA)](https://www.acma.gov.au/avoid-sending-spam)
- Related: [[oaic-app-7-direct-marketing]], [[nz-unsolicited-electronic-messages-act-2007]]

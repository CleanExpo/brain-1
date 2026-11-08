---
title: "Ronin Network - REKT (Axie Infinity bridge hack write-up)"
slug: ronin-bridge-hack-rekt-2022
domain: digital-collectibles
subtopic: games-and-brands
source_type: news
institution: "Rekt News (crypto security publication)"
authors: ["Rekt News"]
url: "https://rekt.news/ronin-rekt"
published: 2022-03-29
retrieved: 2026-10-23
evidence_grade: C3
jurisdiction: [global]
game: [business-rule, decision]
apprentice_year: 1
grounds: [restoration-world, restoreassist, nrpg]
tags: [axie-infinity, ronin, bridge-hack, custody, security]
status: draft
---
# Ronin Network - REKT (Axie Infinity bridge hack write-up)

> **Source:** Rekt News · news · [rekt.news/ronin-rekt](https://rekt.news/ronin-rekt) · retrieved 2026-10-23
> **Evidence grade:** C3 - Specialist crypto-security outlet that publishes anonymous authors and disclaims responsibility for their content, written within days of the event. I compared its figures with other reports in a search but did not record them, so treat it as one source. It is not Sky Mavis's own postmortem. I tried the official Ronin postmortem and blog URLs and both returned HTTP 404, so the official account was not read.

## Why this matters
This is a Rekt News account of how the bridge behind Axie Infinity lost about $624M. The report does not say how much belonged to players and how much to the company. It describes a bridge with nine validators, five signatures needed, and Sky Mavis running four. It bears on any plan where Restoration World would hold value that players can move out (our reading).

## Key claims
- The page is dated 29 March 2022. It does not state the attack date, but says the bridge was drained "nearly a week earlier" than discovery.
- Total stolen is given as about $624M: 173,600 ETH in a first withdrawal and 25.5M USDC in a second.
- Ronin was an Ethereum sidechain using Proof of Authority with nine validators. Five signatures were needed to approve withdrawals.
- Sky Mavis ran four of the nine validators. The attacker needed one more signature.
- The fifth signature came through a November 2021 arrangement. Axie DAO had approved Sky Mavis validators to sign on its behalf for a gas-free RPC node. The whitelist access was never revoked after the arrangement ended.
- The attack went unnoticed for six days. The team found it only after a user reported being unable to withdraw 5k ETH.
- 6,250 ETH moved out of the attacker's wallet, some sent to FTX and Crypto.com. The rest stayed in the attacker's address.
- Sky Mavis later said the threshold would become eight of nine. The article notes this change took effect almost 11 hours before the incident was announced.

## Durable principles
1. In this account the attacker got the fifth signature through whitelist access from a November 2021 arrangement that was never revoked. That signer sets and access clean-up are part of what a custody layer depends on is our reading.
2. The attack went unnoticed for six days and was found after a user reported being unable to withdraw 5k ETH (as reported). Treating monitoring as part of the design is our reading.
3. Moving real value across a boundary we control creates a target (our reading). Keeping items in one system we run would mean no bridge to attack, though other risks remain (our reading).

## In the game
- **No bridge, no chain (our design):** if Nexus items exist at all, keep them as rows in our own database so there is no bridge to drain. Nothing here proves a chain is needed.
- **Permission expiry (our design):** any delegated access for staff or partner apps gets an end date and an owner, and a monthly review lists live grants.
- **Outflow alarm (our design):** if items can ever be exported, alert a human on unusual volume the same day.

## Links
- Source: [Ronin Network - REKT](https://rekt.news/ronin-rekt)
- Not read: official Ronin postmortem (HTTP 404 on the URLs tried).
- Related: [[axie-naavik-earnings-below-minimum-wage-2021]], [[axie-filipino-players-losses-2023]], [[axie-cornell-playing-earning-crashing-2025]]

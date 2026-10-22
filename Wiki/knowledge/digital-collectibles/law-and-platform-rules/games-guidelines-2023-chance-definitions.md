---
title: "Guidelines for the Classification of Computer Games 2023: the definitions (chance purchases, paid loot box, real world currency, simulated gambling)"
slug: games-guidelines-2023-chance-definitions
domain: digital-collectibles
subtopic: law-and-platform-rules
source_type: legislation
institution: "Australian Government, Federal Register of Legislation"
authors: ["Minister for Communications (Michelle Rowland)"]
url: "https://www.legislation.gov.au/F2023L01424/asmade/text"
published: "registered 2023-10-27"
retrieved: 2026-10-23
evidence_grade: A1
jurisdiction: [AU]
game: [regulation, business-rule, decision]
apprentice_year: 1
grounds: [restoration-world, restoreassist, carsi, nrpg]
tags: [classification, loot-boxes, simulated-gambling, real-world-currency, cryptocurrency, definitions]
status: draft
---
# Guidelines for the Classification of Computer Games 2023: the definitions

> **Source:** Australian Government · legislative instrument · [F2023L01424, Authorised Version registered 27/10/2023](https://www.legislation.gov.au/F2023L01424/asmade/text) · retrieved 2026-10-23
> **Evidence grade:** A1 — the instrument's own text, the Schedule 1 List of Terms and Schedule 1 Themes lines read from the PDF in this session. Amendments since October 2023 were not checked. The explanatory statement is covered in [[au-games-guidelines-2023-gambling-like-content]]; this note adds the operative definitions that note did not read.

## Why this matters
These definitions set how in-game purchases linked to chance and simulated gambling are treated in the classification guidelines. As quoted, a chance purchase involves real world currency (which includes cryptocurrency) or in-game currency that can be purchased with it (Key claims). Research, not legal advice.

## Key claims
- **Chance purchases.** "In-game purchases linked to elements of chance: Digital goods or services determined by chance, including Paid Loot Boxes, that can be acquired within a game: a) using real world currency; or b) using in-game virtual currency, items or credits that can be purchased using real-world currency." — *Schedule 1, List of Terms*
- **Paid loot box.** "A virtual container, however described: a) that can be purchased or unlocked using real world currency or using in-game virtual currency, items or credits that can be purchased using real world currency; and b) that rewards players with an in-game digital item or items, where the exact reward the player is to receive is not disclosed to the player prior to purchase." Note: may be known as "prize crates and card packs". — *Schedule 1, List of Terms*
- **Real world currency.** "Real world physical and digital currency, including cryptocurrency." Note: "This does not include tokens, credits or other in-game items and currencies that cannot readily be redeemed or exchanged for value outside the game environment." — *Schedule 1, List of Terms*
- **Simulated gambling.** "Interactive activity within a game that: a) resembles or functions like a real world age restricted betting or gambling service; and b) does not provide rewards that can be redeemed for real world currency or traded to other players in-game for real world currency." Examples given: "real world commercial casinos, slot machines, lotteries, sports betting services". — *Schedule 1, List of Terms*
- **Effect by rating.** G and PG: "In-game purchases linked to elements of chance and simulated gambling are not permitted." M and MA 15+: chance purchases "are permitted"; simulated gambling "is not permitted". R 18+: both "are permitted". — *Schedule 1, Themes*

## Durable principles
1. The chance-purchase definition covers digital goods determined by chance that can be acquired using real world currency, or in-game currency, items or credits that can be purchased using real world currency (Key claims).
2. The definition of real world currency includes cryptocurrency. Paying crypto for a mystery item may therefore be a chance purchase (our reading).
3. An in-game item or currency that "cannot readily be redeemed or exchanged for value outside the game" is not real world currency under the note to that definition. An item that can be so redeemed or exchanged may not get that note's benefit (our reading).
4. The simulated gambling definition includes a limb (b) that the activity "does not provide rewards that can be redeemed for real world currency". We read a game that does pay out as outside that definition (our reading). Whether it is a gambling service is a separate test under the Interactive Gambling Act ([[interactive-gambling-act-2001-gambling-service]]).

## In the game
- **(a) Internal serial-numbered items, no blockchain.** Fixed-price items with disclosed contents would not be "determined by chance" (our reading). (our design)
- **(b) On-chain NFTs.** An NFT that can be sold on an outside market may be an item that can be "redeemed or exchanged for value outside the game environment" (our reading). Random NFT packs sold for money may be Paid Loot Boxes (our reading). (our design: no random sale of on-chain items)
- **(c) Earned rare finds.** A hidden item found by exploring, with no purchase route, may match neither definition (our reading). One risk is the "indirect" route: if the currency or tokens used to unlock it can be bought, the item moves into the chance-purchase definition. (our design: earned-only currency, never sold, never sold-for-IAP)
- **Rating (our design):** aim to keep the whole game free of chance purchases so that the chance-purchase minimum classification of M is not triggered; the rating outcome is for the classifier.
- **Not confirmed:** whether a $29 subscription that includes in-game currency counts as "in-game virtual currency ... purchased using real world currency". It may, if that currency opened random items (our reading). Keep subscription perks fixed and visible.

## Links
- Source: [Guidelines for the Classification of Computer Games 2023](https://www.legislation.gov.au/F2023L01424/asmade/text)
- Related: [[au-games-guidelines-2023-gambling-like-content]], [[classification-gambling-like-content-fact-sheet]], [[aifs-loot-box-simulated-gambling-harms-review-2022]]

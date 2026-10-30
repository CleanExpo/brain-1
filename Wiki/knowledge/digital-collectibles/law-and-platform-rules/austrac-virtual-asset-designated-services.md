---
title: "AUSTRAC: virtual asset designated services (what is and is not a virtual asset)"
slug: austrac-virtual-asset-designated-services
domain: digital-collectibles
subtopic: law-and-platform-rules
source_type: regulator-guidance
institution: "AUSTRAC (Australian Transaction Reports and Analysis Centre)"
authors: ["AUSTRAC"]
url: "https://www.austrac.gov.au/new-austrac/designated-services-newly-regulated-entities/virtual-asset-designated-services"
published: "last updated 2026-10-16"
retrieved: 2026-10-23
evidence_grade: A2
jurisdiction: [AU]
game: [regulation, business-rule, decision]
apprentice_year: 1
grounds: [restoration-world, restoreassist, carsi, nrpg]
tags: [austrac, aml-ctf, virtual-assets, in-game-currency, nft, vasp]
status: draft
---
# AUSTRAC: virtual asset designated services

> **Source:** AUSTRAC · regulator guidance · [Virtual asset designated services](https://www.austrac.gov.au/new-austrac/designated-services-newly-regulated-entities/virtual-asset-designated-services) · retrieved 2026-10-23
> **Evidence grade:** A2 — regulator's own page, key terms and exchange sections read in this session. Page shows "Last updated: 16 Oct 2026". It is guidance on the AML/CTF Act 2006, and "Australian courts are ultimately responsible for interpreting these" laws.

## Why this matters
AUSTRAC is the answer to "if anything becomes exchangeable for money". The page lists value "used exclusively within an electronic game", loyalty points and NFTs that do not function as a medium of exchange, store of economic value or an investment as excluded from "virtual asset", each with conditions (Key claims). It also lists exchange of a virtual asset for money as a regulated service. Whether our items fit an exclusion is a question for the legal sign-off. Research, not legal advice.

## Key claims
- **Core service.** "The exchange of virtual assets for money (and vice versa) has been regulated under the Anti-Money Laundering and Counter-Terrorism Financing Act 2006 (the Act) since 2018."
- **Definition.** "The term virtual asset refers to digital representations of value that both:" "may be transferred, stored or traded electronically" and "aren't issued by or under the authority of a government body." It must also work as a medium of exchange, a store of economic value, a unit of account or an investment, or give governance votes.
- **NFTs that count.** "Non-fungible tokens that function as a store of economic value, unit of account or medium of exchange. For example, non-fungible tokens that represent value denominated by weight in gold".
- **Excluded: in-game value.** "Digital representations of value used exclusively within an electronic game", example "Candy Crush gold bars or other in-game currency".
- **Excluded: loyalty points.** "Customer loyalty or reward points", examples Flybuys, Qantas Frequent Flyer and Virgin Velocity points.
- **Excluded: value not intended to be convertible.** "Similar digital representations of value that aren't intended by the issuer to be convertible into another similar digital representation of value or money". The page's example for this row (a separate row of its excluded-item table, checked 23/10/2026): "Non-fungible tokens that don't function as a medium of exchange, store of economic value or an investment. Such as purely collectible non-fungible tokens and social media avatars".
- **Exchange services.** Item 50A is "exchanging, or making arrangements for the exchange of: (a) a virtual asset for money (whether Australian or not); or (b) money (whether Australian or not) for a virtual asset ... in the course of carrying on a business as a virtual asset service provider". "making arrangements" "may include operating a platform for peer-to-peer exchange of virtual assets".
- **One-off still counts for sales.** Item 50C (financial services connected with the offer or sale of a virtual asset) applies "irrespective of whether it's provided as a one-off service".
- **Terminology.** "The terms 'virtual asset' and 'virtual asset service provider' have replaced the previous terms 'digital currency' and 'digital currency exchange provider'."

## Durable principles
1. The exclusions are worded by use ("used exclusively within an electronic game"), by the issuer's intent on convertibility ("aren't intended by the issuer to be convertible"), and by function (medium of exchange, store of economic value, investment). Each has its own condition (Key claims).
2. The page says "making arrangements" for exchange "may include operating a platform for peer-to-peer exchange of virtual assets". A game-run player market that settles in money, or in a token that can be sold for money, may raise that question (our reading).
3. Collectible NFTs appear only as the example of the row for value the issuer does not intend to be convertible into other digital value or money. So the issuer's intent is part of that exclusion, not just the NFT's function, and an NFT that functions as a store of value or investment may not be excluded (our reading).

## In the game
- **(a) Internal serial-numbered items, no blockchain.** The "used exclusively within an electronic game" exclusion requires use exclusively within one electronic game. The proposed items are meant to be usable across several Nexus apps, and the page does not say whether several apps count as one game, so the exclusion may not apply. Absence of a cash-out does not by itself establish it. This is a question for the legal sign-off. (our reading) (our design: write "no cash-out, no conversion" into the terms and the code)
- **(b) On-chain NFTs.** The page gives NFTs that do not function as a medium of exchange, store of economic value or an investment, such as "purely collectible" NFTs, as the example of value the issuer does not intend to be convertible into other digital value or money. Whether an NFT with game function (boots, uniform, tool) usable across apps fits depends on the issuer's intent and on its function and use, and is a question for the legal sign-off (our reading). If it trades on an open marketplace for money, the marketplace operator may be in scope. If the game itself runs or arranges that market, the game may be in scope (our reading). (our design: no first-party marketplace)
- **(c) Earned rare finds.** Same as (a), including the several-apps question. A rare "White Rabbit" item with no cash route is not shown to be excluded by this page: the exclusions depend on use exclusively within a game, or on the issuer not intending the item to be convertible into other digital value or money (with the item not functioning as a store of economic value or an investment, per the page's example). (our reading)
- **Not confirmed:** whether a seasonal "swap" between players, with no money, counts as exchanging virtual assets for virtual assets (item 50B). This page does not decide it.

## Links
- Source: [Virtual asset designated services](https://www.austrac.gov.au/new-austrac/designated-services-newly-regulated-entities/virtual-asset-designated-services)
- Related: [[asic-info-225-membership-nft-prepaid-and-payment-facilities]], [[digital-assets-framework-act-2026-digital-token]], [[interactive-gambling-act-2001-gambling-service]]

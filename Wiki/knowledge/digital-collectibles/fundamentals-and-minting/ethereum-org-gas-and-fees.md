---
title: "ethereum.org: Gas and fees"
slug: ethereum-org-gas-and-fees
domain: digital-collectibles
subtopic: fundamentals-and-minting
source_type: project-docs
institution: "ethereum.org developer documentation"
authors: ["not shown on the page"]
url: "https://ethereum.org/en/developers/docs/gas/"
published: "updated 2026-06-24"
retrieved: 2026-10-23
evidence_grade: B2
jurisdiction: [global]
game: [business-rule, decision]
apprentice_year: 1
grounds: [restoration-world, restoreassist, carsi, nrpg]
tags: [gas, fees, base-fee, priority-fee, minting-cost, ethereum]
status: draft
---
# ethereum.org: Gas and fees

> **Source:** ethereum.org developer docs · documentation · [Gas and fees](https://ethereum.org/en/developers/docs/gas/) · retrieved 2026-10-23
> **Evidence grade:** B2 — foundation documentation, reliable on the formula. It gives no live prices, so any dollar cost needs a fresh check.

## Why this matters
The page describes gas as the fee for operations on Ethereum's main chain. This page gives the formula, so the team can work out a cost per item once someone supplies the current gas price and ETH price.

## Key claims
- The gas fee is "the amount of gas used to do some operation, multiplied by the cost per unit gas". Fees are paid in ETH, usually quoted in gwei (1 gwei = 10^-9 ETH).
- The cost has two parts: a base fee set by the protocol, which is burned, and a priority fee (tip) to validators. The formula given is "units of gas used * (base fee + priority fee)".
- "A standard ETH transfer requires a gas limit of 21,000 units of gas." Smart contract interactions need more. Unused gas is refunded.
- Worked example on the page: 10 gwei base fee, 2 gwei tip: "21,000 * (10 + 2) = 252,000 gwei" (0.000252 ETH). The base fee part (0.00021 ETH) is burned and the tip is 0.000042 ETH.
- The page does not give a gas figure for minting an NFT.

## Durable principles
1. Per the page, cost = gas units used x (base fee + priority fee). Smart contract interactions need more than the 21,000 for a plain transfer; the page does not say how much more for a mint.
2. A mint budget written as a formula with a live input, not a fixed dollar figure, is our design.
3. Layer 2 fees and sponsored fees (see [[base-docs-network-fees-layer-2]], [[erc-4337-eip-account-abstraction]]) are two ways to change who pays or how much; this page does not say why they exist.

## In the game
- **Cost gate (our design):** before any item goes on a chain, run the formula on a test mint with the day's live gas and ETH price, and record the result with the date. Not done here, since no live price was fetched.
- **Who pays (our design):** the game, not the player, should pay or the item should not be minted on a chain. A player who needs ETH to get a pair of boots is a drop-off point.

## Links
- Source: [ethereum.org gas and fees](https://ethereum.org/en/developers/docs/gas/)
- Related: [[alchemy-lazy-minting-overview]], [[base-docs-network-fees-layer-2]], [[erc-4337-eip-account-abstraction]], [[ethereum-org-energy-consumption-after-the-merge]]

---
title: "Base docs: network fees on an Ethereum layer 2"
slug: base-docs-network-fees-layer-2
domain: digital-collectibles
subtopic: fundamentals-and-minting
source_type: vendor-docs
institution: "Base (layer 2 network) developer documentation"
authors: ["not shown on the page"]
url: "https://docs.base.org/base-chain/network-information/network-fees"
published: "updated 2026-09-01 (page metadata dateModified)"
retrieved: 2026-10-23
evidence_grade: B3
jurisdiction: [global]
game: [business-rule, decision]
apprentice_year: 1
grounds: [restoration-world, restoreassist, carsi, nrpg]
tags: [layer-2, base, fees, l1-data-fee, rollups, ethereum-org]
status: draft
---
# Base docs: network fees on an Ethereum layer 2

> **Source:** Base docs · technical documentation · [Network fees](https://docs.base.org/base-chain/network-information/network-fees); also [ethereum.org Layer 2](https://ethereum.org/en/layer-2/) · retrieved 2026-10-23
> **Evidence grade:** B3 — the network operator's own docs, so reliable on how fees work. The dollar example is a vendor illustration at an assumed ETH price. The ethereum.org layer 2 page was fetched as context and is cited for its averages only.

## Why this matters
Layer 2 networks are one possible way for a game to mint at lower fees (our reading). Base is one of the two chains the team named. This page shows the fee has two parts and that the second part is not always small.

## Key claims
- "Every Base transaction consists of two costs: an L2 (execution) fee and an L1 (security) fee."
- The L1 fee covers publishing the transaction to Ethereum. "Typically the L1 security fee is higher than the L2 execution fee."
- The L1 data fee varies with Ethereum activity. The L2 execution fee moves with demand.
- Base Mainnet sets a minimum L2 base fee of "5,000,000 wei (0.005 gwei)".
- The docs' example: the minimum base fee comes to about "$0.002" for a typical 200,000 gas transaction when ETH is $2,000. The docs give no typical L1 fee figure.
- Base's EIP-1559 settings: elasticity 6, denominator 125. The base fee can rise at most 4% per block.
- Context from ethereum.org's Layer 2 page: average transaction cost on Ethereum $0.043 versus $0.0017 on Ethereum-backed networks. The FAQ says "their safety depends on the underlying technology, smart contract security, and maturity of the network" and advises users to "perform due diligence, starting with small transactions". The page gives no date for the averages. Its site-wide footer date changes with each site build, so it does not date them either.

## Durable principles
1. The ethereum.org figures quoted show lower average costs on layer 2 networks than on Ethereum, but every Base transaction still has two fee parts. The quoted $0.002 is the minimum base fee for the L2 part, not the total.
2. The ethereum.org FAQ says safety depends on the underlying technology, smart contract security and network maturity. Treating the choice as a risk decision as well as a cost decision is our reading.
3. The page says the L1 data fee varies with Ethereum activity and the L2 fee moves with demand; the dollar example assumes ETH at $2,000. Recording the date with any cost figure is our design.

## In the game
- **Cost test (our design):** price a real 3-item starter-kit mint on a test network and, later, mainnet, record the L1 part and L2 part separately, and file the result with the date.
- **Free to the player (our design):** the game sponsors fees (see [[erc-4337-eip-account-abstraction]]). The cost per mint is not known: the docs give only a $0.002 floor for the L2 part of a generic 200,000 gas transaction and say the L1 part is typically higher. The cost scales with the number of items minted, so a cap on mints per player may be needed. Not checked: a priced mint or real mint volumes.

## Links
- Source: [Base network fees](https://docs.base.org/base-chain/network-information/network-fees)
- Context: [ethereum.org Layer 2](https://ethereum.org/en/layer-2/)
- Related: [[ethereum-org-gas-and-fees]], [[erc-4337-eip-account-abstraction]], [[metaplex-core-solana-nft-standard]]
- Polygon, also read: the docs page [meta transactions](https://docs.polygon.technology/pos/concepts/transactions/meta-transactions) says "Meta transactions enable users to interact with the blockchain without holding tokens to cover gas fees": the user signs, a relayer pays. No Polygon fee figure was confirmed from a primary page.

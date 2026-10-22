---
title: "Heterogeneous rarity patterns drive price dynamics in NFT collections"
slug: arxiv-2204-10243-rarity-patterns-nft-price-dynamics
domain: digital-collectibles
subtopic: fundamentals-and-minting
source_type: paper
institution: "arXiv preprint"
authors: ["Amin Mekacher", "Alberto Bracci", "Matthieu Nadini", "Mauro Martino", "Laura Alessandretti", "Luca Maria Aiello", "Andrea Baronchelli"]
url: "https://arxiv.org/abs/2204.10243"
published: 2022
retrieved: 2026-10-23
evidence_grade: B3
jurisdiction: [global]
game: [equipment, business-rule, decision]
apprentice_year: 1
grounds: [restoration-world, restoreassist, carsi, nrpg]
tags: [rarity, scarcity, trait-rarity, price, collections]
status: draft
---
# Heterogeneous rarity patterns drive price dynamics in NFT collections

> **Source:** arXiv preprint · study · [arXiv:2204.10243](https://arxiv.org/abs/2204.10243) · retrieved 2026-10-23
> **Evidence grade:** B3 — a research paper on a large dataset, but only the abstract page was read, and it covers market behaviour in the 2018 to mid-2022 period. It does not cover game items or supply caps.

## Why this matters
The founder wants rare items as hidden finds. This is the only rarity source read: its abstract reports that rarity is uneven in most collections and that, on average, rarer NFTs sold higher in its dataset. It covers market collections, not game items.

## Key claims
- Data: "a dataset of 3.7M transactions collected between January 2018 and June 2022, involving 1.4M NFTs distributed across 410 collections" (abstract). Submitted 21 April 2022; current version v4, 31 August 2022.
- The authors measure an NFT's rarity by the set of human-readable attributes it has.
- Most collections have uneven rarity: "with few rare NFTs and a large number of more common ones".
- On average, rarer NFTs sell for higher prices, trade less often, offer higher return on investment and are less likely to produce negative returns.
- The abstract gives no effect sizes.
- A search summary (not fetched as a page; secondary) described the paper's method: trait rarity as the inverse of a trait's share in the collection, summed across traits. A second search summary named arXiv:2210.07393 as finding a negative correlation between rarity and price. The fact-check fetched that abstract and found no such result, so that claim is removed.

## Durable principles
1. The paper measures rarity by uneven attribute sets across a collection. A hard cap on copies is another way to make an item scarce (our reading, from the standards, not this paper).
2. Our reading, not the paper's: a buyer could judge rarity only if shown how many exist. A private ledger could show this on a public page. A chain shows how many were minted so far, not a cap or trait spread, unless the contract publishes them.
3. The abstract says rarer NFTs traded less often in its dataset. It does not show that owners hold them longer, or that players would keep and display hidden finds. Whether hidden finds are kept and displayed is a hypothesis, not tested.
4. Any rarity claim in our marketing would need the actual count shown (our design).

## In the game
- **Rarity tiers (our design):** common (large editions), uncommon (small editions), rare (very small), unique (1 of 1). Each tier shows "n of N" on the item. This is a data design only; the founder's White Rabbit Hidden Gem idea is not described anywhere in the sources read, so how finds are discovered is for the founder to define.
- **Chance and money (our design):** a rare drop that depends on chance must not be bought. The wider estate rule on loot boxes applies; see the game-development domain note on loot box rules rather than this one.
- **Hard cap, published (our design):** publish the total supply of each rare item before it can be found, so scarcity can be checked.

## Links
- Source: [arXiv:2204.10243](https://arxiv.org/abs/2204.10243)
- Related: [[erc-1155-eip-multi-token-standard]], [[erc-721-eip-non-fungible-token-standard]], [[nist-ir-8202-blockchain-technology-overview]]

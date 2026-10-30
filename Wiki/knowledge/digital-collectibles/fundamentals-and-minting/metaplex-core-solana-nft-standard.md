---
title: "Metaplex Core: the Solana NFT standard (vendor documentation)"
slug: metaplex-core-solana-nft-standard
domain: digital-collectibles
subtopic: fundamentals-and-minting
source_type: vendor-docs
institution: "Metaplex Foundation (Solana NFT tooling)"
authors: ["not stated on the page fetched"]
url: "https://metaplex.com/docs/core"
published: "updated 2026-09-03"
retrieved: 2026-10-23
evidence_grade: B3
jurisdiction: [global]
game: [equipment, business-rule, decision]
apprentice_year: 1
grounds: [restoration-world, restoreassist, carsi, nrpg]
tags: [nft, solana, metaplex, core, plugins, mint-cost]
status: draft
---
# Metaplex Core: the Solana NFT standard (vendor documentation)

> **Source:** Metaplex · technical documentation · [Metaplex Core docs](https://metaplex.com/docs/core) (the older URL developers.metaplex.com/core redirects here) · retrieved 2026-10-23
> **Evidence grade:** B3 — the maintainer's own docs, so reliable on how the product works. The cost figures are self-reported by the vendor and carry no date of their own (the page shows "Last updated September 3, 2026"), so credibility is only "probably true".

## Why this matters
This is the non-EVM example the team asked for. It shows a very different design: one account per NFT, rules added by plugins, and a mint cost of about 0.003 SOL on the cited page. No dollar figure was checked. If the game ever minted on a chain, Solana is an option to price on the day.

## Key claims
- Metaplex Core is described as "the next-generation NFT standard on Solana" and "the recommended NFT standard for new projects on Solana" (Introduction).
- An Asset is "a single on-chain account representing an NFT". Ownership, metadata URI and plugin data live in that one account. Token Metadata, the older design, uses three or more accounts.
- Plugins are "modular extensions that add behavior to Assets or Collections". They hook into create, transfer and burn events. Examples listed: Freeze Delegate, Burn Delegate, Attributes, Transfer Delegate (overview) and Royalties (FAQ, "Royalties (creator payments)").
- Cost table on the page: Metaplex Core ~0.003 SOL and ~17,000 CU; Token Metadata ~0.022 SOL and ~205,000 CU; Token Extensions ~0.0046 SOL and ~85,000 CU.
- The page says Core "reduces minting costs by 80%+ compared to alternatives" and the FAQ says "This makes Core ~80% cheaper for minting." The listed figures (0.003 vs 0.022) imply about 86%, which is the fetch tool's own arithmetic, not the page's wording.
- Core's Royalties plugin enforces creator royalties by default, with allowlist and denylist controls. This differs from the voluntary EVM royalty standard in [[erc-2981-eip-nft-royalty-standard]].
- The FAQ says Token Metadata "is considered legacy for new projects". There is no automatic migration.

## Durable principles
1. The page describes an Asset as one on-chain account, unlike the contract-and-ID record in ERC-721 (our reading of the two notes).
2. Plugins (freeze, burn, attributes) might map onto game needs such as locking an item while equipped or removing a worn-out one (hypothesis, not tested).
3. The page gives costs in SOL, not dollars. SOL's price moves, so a dollar cost needs a live price check on the day.

## In the game
- **Fallback chain option (our design):** if the team ever moves items to a chain, test Solana (Core) and an Ethereum layer 2 (see [[base-docs-network-fees-layer-2]]) side by side. The decision needs a live cost check, a wallet plan and an app-store check (see [[apple-app-store-review-guidelines-nfts]]).
- **Attributes plugin (our design):** item wear or upgrade level (for example a boot upgrade tier) could sit in attributes. Not checked: whether on-chain attributes are free to change at game speed. The page summary does not say.

## Links
- Source: [Metaplex Core docs](https://metaplex.com/docs/core)
- Related: [[erc-721-eip-non-fungible-token-standard]], [[base-docs-network-fees-layer-2]], [[ipfs-docs-best-practices-for-nft-data]]
- Also read, no separate note (16-note cap): [Flow NFT guide](https://developers.flow.com/build/guides/nft). It says Flow NFTs are Cadence resources that "ensure that they can only exist in one place at a time", created through a collection that can hold multiple NFTs ("create a collection that can hold multiple NFTs"), and that "only the contract account will have the ability to mint new NFTs".

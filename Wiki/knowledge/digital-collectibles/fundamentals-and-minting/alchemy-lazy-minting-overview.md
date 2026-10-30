---
title: "Alchemy overview: lazy minting"
slug: alchemy-lazy-minting-overview
domain: digital-collectibles
subtopic: fundamentals-and-minting
source_type: vendor-docs
institution: "Alchemy (blockchain developer platform)"
authors: ["Alchemy (byline \"Written by Alchemy\")"]
url: "https://www.alchemy.com/overviews/lazy-minting"
published: 2022-07-14
retrieved: 2026-10-23
evidence_grade: C3
jurisdiction: [global]
game: [equipment, business-rule, decision]
apprentice_year: 1
grounds: [restoration-world, restoreassist, carsi, nrpg]
tags: [lazy-minting, minting, voucher, gas, signature]
status: draft
---
# Alchemy overview: lazy minting

> **Source:** Alchemy · vendor explainer · [Lazy minting overview](https://www.alchemy.com/overviews/lazy-minting) · retrieved 2026-10-23
> **Evidence grade:** C3 — a vendor overview (the page shows "Written by Alchemy" and "Published on July 14, 2022", confirmed in the raw page HTML), not a standard or marketplace document. It was the best reachable source on lazy minting itself. OpenSea's own guide was read on 23/10/2026 only for its October 2023 change (see Key claims). Treat as a plain description, not a specification.

## Why this matters
Alchemy describes lazy minting for sales: the creator signs an authorisation, and the NFT is minted when a buyer purchases it and pays the gas. Using a similar idea for items earned in a game, minted only when claimed, is our proposed adaptation and needs technical checking. (our design)

## Key claims
- Lazy minting lets creators sell NFTs without paying the minting cost up front. It defers minting "until _right before_ the NFT is sold".
- Until then the NFTs are off chain: they "are not officially on the blockchain until someone buys the NFT."
- The creator signs "minting authorizations" (plural on the page). The page says this "guarantees no NFTs can be minted without prior approval". The signature covers a wallet and "NFT details (e.g. token ID, price, etc.)".
- When a buyer purchases, the NFT is minted on chain and transferred to the buyer's wallet.
- The buyer pays: the "gas costs to mint the NFT is covered by the buyer and not the seller."
- The page said major platforms "like OpenSea and Rarible offer lazy minting as an option". That is historical: OpenSea's own guide ([How to create an NFT](https://learn.opensea.io/learn/nft/how-to-create-an-nft), checked 23/10/2026) says "Effective October 3rd, 2023, users won't be able to create new items using the lazy minting tool." The Alchemy page says there are "no lazy minting options for Solana NFT marketplaces" because Solana gas fees are "extremely low and predictable" ("since gas fees are not an issue").
- The page does not discuss drawbacks. A separate search snippet from Rarible's help centre (not fetched as a full page) says lazy-minted items don't appear on other marketplaces until a sale mints them; treat that as unconfirmed.

## Durable principles
1. Per the page, the buyer pays the mint gas in a sale. If a game sponsored the gas for players, the cost would sit with the game (our reading).
2. The page describes a signed authorisation that becomes a mint on purchase. It does not describe a private ledger or turning an existing ledger entry into a token. Using lazy minting as a bridge from a private ledger to a chain is a proposed design that needs technical support (hypothesis, not tested).
3. The explainer does not say what happens if the signing key is lost or misused (our reading: that risk would sit with whoever holds the signing key).

## In the game
- **Ledger first, chain on claim (our design):** items would start as serial-numbered rows in our database. Only if a player asks to "take it onchain" (if that is ever offered) would a signed voucher be issued and turned into a mint; whether a ledger row can be mapped to such a voucher is untested (hypothesis, not tested).
- **Key custody (our design):** the signing key for vouchers would need care comparable to a payment key. Not covered by this source.

## Links
- Source: [Alchemy lazy minting overview](https://www.alchemy.com/overviews/lazy-minting); OpenSea's October 2023 change: [OpenSea, How to create an NFT](https://learn.opensea.io/learn/nft/how-to-create-an-nft)
- Related: [[ethereum-org-gas-and-fees]], [[erc-4337-eip-account-abstraction]], [[nist-ir-8202-blockchain-technology-overview]], [[erc-721-eip-non-fungible-token-standard]]

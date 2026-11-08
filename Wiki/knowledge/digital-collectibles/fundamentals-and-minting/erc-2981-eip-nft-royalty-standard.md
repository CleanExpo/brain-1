---
title: "ERC-2981: NFT Royalty Standard (EIP-2981)"
slug: erc-2981-eip-nft-royalty-standard
domain: digital-collectibles
subtopic: fundamentals-and-minting
source_type: standard
institution: "Ethereum Improvement Proposals (ethereum.org community standards process)"
authors: ["Zach Burks", "James Morgan", "Blaine Malone", "James Seibel"]
url: "https://eips.ethereum.org/EIPS/eip-2981"
published: "created 2020-09-15"
retrieved: 2026-10-23
evidence_grade: A1
jurisdiction: [global]
game: [business-rule, decision]
apprentice_year: 1
grounds: [restoration-world, restoreassist, carsi, nrpg]
tags: [nft, erc-2981, royalties, resale, marketplaces]
status: draft
---
# ERC-2981: NFT Royalty Standard (EIP-2981)

> **Source:** Ethereum Improvement Proposals · standard · [EIP-2981](https://eips.ethereum.org/EIPS/eip-2981) · retrieved 2026-10-23
> **Evidence grade:** A1 — the specification itself. Read through a summarising fetch tool; the short quotes are as reported by that tool.

## Why this matters
Resale royalties are one money argument for NFTs over a private ledger (our reading). This standard says the royalty payment "must be voluntary", so the business could not rely on it being paid.

## Key claims
- The standard lets NFT contracts, such as ERC-721 and ERC-1155 ones, signal a royalty owed to the creator or rights holder on sales and resales (Abstract).
- Marketplaces read it through `royaltyInfo()`. The page calls it "a minimal, gas-efficient building block for further innovation in NFT royalty payments".
- Per the interface comment, `royaltyInfo` is "Called with the sale price to determine how much royalty is owed and to whom." It takes a token ID and a sale price and returns a receiver address and a royalty amount.
- The royalty is a share of the price: implementers "MUST calculate a percentage of the _salePrice", and how money is paid is left open: "The exact mechanism for paying and notifying the recipient will be defined in future EIPs" (Specification, Abstract).
- "The royalty payment must be voluntary, as transfer mechanisms such as `transferFrom()` include NFT transfers between wallets, and executing them does not always imply a sale occurred" (Abstract). "If a marketplace chooses not to implement this EIP, then no funds will be paid for secondary sales" (Motivation). "Marketplaces that support this standard MUST pay royalties no matter where the sale occurred or in what currency, including on-chain sales, over-the-counter (OTC) sales and off-chain sales such as at auction houses" (EIP text, checked 23/10/2026).

## Durable principles
1. On-chain royalties tell marketplaces what is asked. A marketplace may choose not to adopt the standard, and then nothing is paid; one that supports it "MUST pay royalties" (Key claims).
2. If the business wants to be paid on resale, one route is to be the only place the item can be traded (a closed marketplace), which is a private-ledger feature rather than an NFT feature (our reading).
3. The standard says to calculate a percentage of the sale price and gives no guidance on what rate is fair. The rate is a business choice (our reading), and any legal question is for the legal sign-off.

## In the game
- **Closed trading first (our design):** if items are tradable between players at all, do it inside our own marketplace so any fee is automatic. A later chain version could add `royaltyInfo` so outside marketplaces see the ask, with no promise of payment.
- **Open question for the founder (our design):** whether player-to-player trading should exist at all. The founder's current wording is "internal" NFTs, which implies no outside resale.

## Links
- Source: [EIP-2981](https://eips.ethereum.org/EIPS/eip-2981)
- Related: [[erc-721-eip-non-fungible-token-standard]], [[erc-1155-eip-multi-token-standard]], [[nist-ir-8202-blockchain-technology-overview]]

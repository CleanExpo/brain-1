---
title: "Arweave docs: the storage endowment and prepaid permanent storage"
slug: arweave-docs-storage-endowment
domain: digital-collectibles
subtopic: fundamentals-and-minting
source_type: project-docs
institution: "Arweave project documentation"
authors: ["Arweave project (no individual author shown)"]
url: "https://docs.arweave.org/developers/development/overview"
published: "updated 2025-12-03 (page shows 'Last updated 10 months ago')"
retrieved: 2026-10-23
evidence_grade: B3
jurisdiction: [global]
game: [business-rule, decision]
apprentice_year: 1
grounds: [restoration-world, restoreassist, carsi, nrpg]
tags: [arweave, permanent-storage, endowment, nft-storage]
status: draft
---
# Arweave docs: the storage endowment and prepaid permanent storage

> **Source:** Arweave project docs · technical documentation · [Arweave developer overview](https://docs.arweave.org/developers/development/overview) · retrieved 2026-10-23
> **Evidence grade:** B3 — project's own docs, reliable on the design. The "200 years" and "0.5%" figures are the project's modelling assumptions, not a guarantee. One earlier fetch of the docs.arweave.org/developers page returned a miner setup guide with nothing on storage; a fetch of arweave.org returned only a one-line "permanent storage" claim and no mention of NFTs or fees.

## Why this matters
Arweave is the main alternative to IPFS for NFT files. It sells storage as a one-off payment instead of an ongoing pinning bill. The team needs to know what that promise rests on before relying on "permanent".

## Key claims
- The storage endowment is a reserve that pays miners over time to keep data. Uploaders fund it, and the endowment "removes tokens from circulation every time data is uploaded" (Section 6).
- Uploaders pay "a small transaction placement fee and provide an upfront contribution, denominated in AR" (Section 5). "The rest of the fee goes to the endowment" (Section 6).
- The endowment is "a faucet through which miners are paid out over time" as they provide proofs of replication (Section 5).
- "Users pay for 200 years' worth of replicated storage at present prices" (Section 6).
- "Only a 0.5% Kryder+ rate is sufficient to sustain the endowment" (Section 6). Kryder+ is the page's term for the rate of decline in storage costs. Section 6 states the condition: "in the absence of token price changes".
- The page says the cost decline over "the last 50 years has been, on average, ≈38.5% per year" (Section 6).
- The arweave.org home page (separate fetch) says "Permanent information storage." under "Meet Arweave:" and "The Arweave network is like Bitcoin, but for data".

## Durable principles
1. The page frames "permanent" as prepaid storage paid out to miners over time, and states a condition: sustaining the endowment at a 0.5% Kryder+ rate is "in the absence of token price changes". It does not guarantee permanence.
2. A one-off payment may suit fixed art better than item data that changes, such as wear on a boot (our reading).
3. An NFT's link depends on the host of the file it points to, whether IPFS, Arweave or our own servers (our reading).

## In the game
- **Which files go permanent (our design):** only the final, never-changing art for a rare item would be worth a permanent store. Working data such as upgrade levels stays in our own database.
- **Not checked:** current upload prices in AUD, and how many NFT marketplaces read Arweave links reliably. Both need a live check before any decision.

## Links
- Source: [Arweave developer overview](https://docs.arweave.org/developers/development/overview)
- Also read: [arweave.org](https://www.arweave.org/)
- Related: [[ipfs-docs-best-practices-for-nft-data]], [[acm-ccs-2022-understanding-security-issues-nft-ecosystem]]

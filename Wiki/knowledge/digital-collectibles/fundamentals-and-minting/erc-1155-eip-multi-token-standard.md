---
title: "ERC-1155: Multi Token Standard (EIP-1155)"
slug: erc-1155-eip-multi-token-standard
domain: digital-collectibles
subtopic: fundamentals-and-minting
source_type: standard
institution: "Ethereum Improvement Proposals (ethereum.org community standards process)"
authors: ["Witek Radomski", "Andrew Cooke", "Philippe Castonguay", "James Therien", "Eric Binet", "Ronan Sandford"]
url: "https://eips.ethereum.org/EIPS/eip-1155"
published: "created 2018-06-17"
retrieved: 2026-10-23
evidence_grade: A1
jurisdiction: [global]
game: [equipment, business-rule, decision]
apprentice_year: 1
grounds: [restoration-world, restoreassist, carsi, nrpg]
tags: [nft, erc-1155, multi-token, batch-transfer, editions]
status: draft
---
# ERC-1155: Multi Token Standard (EIP-1155)

> **Source:** Ethereum Improvement Proposals · standard · [EIP-1155](https://eips.ethereum.org/EIPS/eip-1155) · retrieved 2026-10-23
> **Evidence grade:** A1 — the specification itself. Read through a summarising fetch tool, so quotes are as reported by that tool.

## Why this matters
ERC-1155 lets one contract define many token types, which may suit many copies of the same item, such as boots in several sizes or tools in editions (our reading). Which standard a game would pick is not settled by the source.

## Key claims
- "This standard outlines a smart contract interface that can represent any number of fungible and non-fungible token types." (Abstract)
- "Existing standards such as ERC-20 require deployment of separate contracts per token type" (Abstract). ERC-1155 lets one contract define many token types.
- "The ERC-721 standard's token ID is a single non-fungible index." In contrast, "the ERC-1155 Multi Token Standard allows for each token ID to represent a new configurable token type" (Abstract). The page has no section titled "Difference from ERC-721".
- So in ERC-721 the ID picks out one item. In ERC-1155 the ID names a type that can have its own metadata and supply.
- "The `safeBatchTransferFrom` function allows for batch transfers of multiple token IDs and values." The page says batching "reduces gas costs when more than one token type is included in a batch transfer".
- "Both fungible and non-fungible tokens can be stored in the same smart-contract." Two approaches are described: split the ID bits into a base ID and an index, or cap each non-fungible at a quantity of 1. The Usage section says the standard "does NOT mandate how an implementation must do this".
- If the URI string contains `{id}`, clients "MUST replace this with the actual token ID in hexadecimal form". The substituted ID must be lowercase `[0-9a-f]`, with no 0x prefix, leading-zero padded to 64 hex characters. One template can serve many tokens.

## Durable principles
1. ERC-721 gives each token ID one item; ERC-1155 lets an ID name a type with its own supply (per the Abstract). Matching one-of-one items to ERC-721 and editions to ERC-1155 is our reading.
2. The page says both fungible and non-fungible tokens can be stored in the same contract. That could suit a catalogue with a few rare finds (our reading).
3. The Key claims above do not mention supply caps; whether supply and rarity rules fall to the contract author is our reading (see [[arxiv-2204-10243-rarity-patterns-nft-price-dynamics]]).

## In the game
- **Edition model (our design):** common items (standard work uniform, basic boots) as editions with a supply count. Rare items (a hidden find) as a type with a supply of 1 or a small cap. This is the founder's idea of rare items as hidden finds, restated as a data shape. Nothing about the White Rabbit Hidden Gem game is read here; this note only says how such a rare item could be recorded.
- **Batch grants (our design):** a starter kit (uniform, boots, tools) granted in one action. The same batch idea could be built in a private ledger.

## Links
- Source: [EIP-1155](https://eips.ethereum.org/EIPS/eip-1155)
- Related: [[erc-721-eip-non-fungible-token-standard]], [[erc-2981-eip-nft-royalty-standard]], [[arxiv-2204-10243-rarity-patterns-nft-price-dynamics]], [[ethereum-org-gas-and-fees]]

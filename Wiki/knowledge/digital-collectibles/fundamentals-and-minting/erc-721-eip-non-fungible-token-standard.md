---
title: "ERC-721: Non-Fungible Token Standard (EIP-721)"
slug: erc-721-eip-non-fungible-token-standard
domain: digital-collectibles
subtopic: fundamentals-and-minting
source_type: standard
institution: "Ethereum Improvement Proposals (ethereum.org community standards process)"
authors: ["William Entriken", "Dieter Shirley", "Jacob Evans", "Nastassia Sachs"]
url: "https://eips.ethereum.org/EIPS/eip-721"
published: "created 2018-01-24"
retrieved: 2026-10-23
evidence_grade: A1
jurisdiction: [global]
game: [equipment, business-rule, decision]
apprentice_year: 1
grounds: [restoration-world, restoreassist, carsi, nrpg]
tags: [nft, erc-721, token-standard, metadata, tokenuri]
status: draft
---
# ERC-721: Non-Fungible Token Standard (EIP-721)

> **Source:** Ethereum Improvement Proposals · standard · [EIP-721](https://eips.ethereum.org/EIPS/eip-721) · retrieved 2026-10-23
> **Evidence grade:** A1 — this is the specification itself, the primary source for what an ERC-721 NFT is. The page was read through a summarising fetch tool, so exact wording below is as reported by that tool, not checked line by line against the raw page.

## Why this matters
This is one NFT standard on Ethereum and chains that copy it; ERC-1155 also represents non-fungible token types ([[erc-1155-eip-multi-token-standard]]). It shows what an NFT record must hold: an owner and an ID. The standard does not require it to hold the picture, the rules of a game item or a guarantee of scarcity. That shapes every decision about how Restoration World items could use NFTs.

## Key claims
- The standard "allows for the implementation of a standard API for NFTs within smart contracts" and "provides basic functionality to track and transfer NFTs" (Abstract).
- Its stated uses include physical property (houses, unique artwork), virtual collectibles (unique pictures of kittens, collectible cards) and "negative value" assets (loans, burdens and other responsibilities) (Abstract).
- A shared interface lets wallet, broker and auction applications work with any NFT. "EIP-20 is insufficient for tracking NFTs because each asset is distinct (non-fungible)", whereas each of a quantity of tokens is identical (Motivation).
- Required functions include `balanceOf`, `ownerOf`, `safeTransferFrom`, `transferFrom`, `approve`, `setApprovalForAll`, `getApproved`, `isApprovedForAll` and `supportsInterface`. Required events are `Transfer`, `Approval` and `ApprovalForAll`.
- Each NFT has a unique `uint256` ID. "This identifying number SHALL NOT change for the life of the contract." The pair (contract address, uint256 tokenId) is "a globally unique and fully-qualified identifier for a specific asset on an Ethereum chain" (Rationale, NFT Identifiers).
- Transfers can be started by the owner, the approved address for that NFT, or an authorised operator of the owner (Rationale, Transfer Mechanism).
- "Creation of NFTs ("minting") and destruction of NFTs ("burning") is not included in the specification." Each contract can implement them however it chooses (the second half is our reading).
- The metadata extension is optional. It adds `name()`, `symbol()` and `tokenURI(uint256)`. `tokenURI` returns "A distinct Uniform Resource Identifier (URI) for a given asset", which may point to a JSON file. The page says "The URI MAY be mutable (i.e. it changes from time to time)."
- The metadata JSON schema has three properties: `name`, `description` and `image`. The `image` property is "A URI pointing to a resource with mime type image/*", with a recommended width of 320 to 1080 pixels and an aspect ratio of 1.91:1 to 4:5.

## Durable principles
1. Per the standard, an NFT is a token ID tracked in a contract, and the metadata extension that supplies a URI is optional. The picture and item stats living behind a URI is the usual pattern (our reading, supported by the ACM note).
2. The standard says minting is not included in the specification, so who mints, how many and at what price are left to each contract.
3. The Rationale lets an authorised operator of the owner start transfers, so approvals are a risk point (our reading) (see [[ethereum-org-security-scams-and-wallet-protection]]).
4. The page says the URI MAY be mutable, so how lasting an item's record is depends on where the URI points (our reading) (see [[ipfs-docs-best-practices-for-nft-data]], [[arweave-docs-storage-endowment]]).

## In the game
- **Item record shape (our design):** every uniform, boot upgrade or tool would carry a serial number and an owner whether or not it is ever on a chain. That mirrors the contract-address-plus-ID pair, so these fields may help a later mapping onto a chain. ERC-721 gives no migration path from a private ledger and leaves minting outside the standard, so whether the move is feasible is untested (hypothesis, not tested). See [[nist-ir-8202-blockchain-technology-overview]] for the private-ledger case.
- **Metadata fields (our design):** keep the item's name, description, image and game stats in one JSON record per item, in the same three-field shape the standard uses, plus our own stats.

## Links
- Source: [EIP-721](https://eips.ethereum.org/EIPS/eip-721)
- Related: [[erc-1155-eip-multi-token-standard]], [[erc-2981-eip-nft-royalty-standard]], [[metaplex-core-solana-nft-standard]], [[ipfs-docs-best-practices-for-nft-data]], [[ethereum-org-security-scams-and-wallet-protection]]

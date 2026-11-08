---
title: "IPFS docs: best practices for storing NFT data"
slug: ipfs-docs-best-practices-for-nft-data
domain: digital-collectibles
subtopic: fundamentals-and-minting
source_type: project-docs
institution: "IPFS project documentation (ipfs.tech)"
authors: ["not shown on the page"]
url: "https://docs.ipfs.tech/how-to/best-practices-for-nft-data/"
published: "no date in the fetched page"
retrieved: 2026-10-23
evidence_grade: B2
jurisdiction: [global]
game: [business-rule, decision]
apprentice_year: 1
grounds: [restoration-world, restoreassist, carsi, nrpg]
tags: [ipfs, cid, pinning, link-rot, metadata, storage]
status: draft
---
# IPFS docs: best practices for storing NFT data

> **Source:** IPFS project docs · technical guidance · [Best practices for NFT data](https://docs.ipfs.tech/how-to/best-practices-for-nft-data/) · retrieved 2026-10-23
> **Evidence grade:** B2 — written by the maintainers of the technology, so reliable on how it works but not neutral about it. Read through a summarising fetch tool.

## Why this matters
In ERC-721 the metadata link is optional, so an NFT does not have to keep its picture and stats behind a link; this page covers NFTs that do, and says how to make that link last and what breaks it. It answers "where do the files live" for any item the game might put on a chain.

## Key claims
- "CIDs uniquely identify a piece of content." Because the identifier comes from the content, the data can be checked against it.
- "IPFS links can't be tampered with or altered to point to different data after they've been created."
- Content is "addressed by CID instead of location".
- Gateway links can fail: "a gateway link can fail if the gateway operator goes offline." They "should not be the primary or canonical link to your data on IPFS", and "hardcoding `ipfs.io` or `dweb.link` gateway URLs is not future-proof".
- Copies on the network are not permanent. They are "temporary and will eventually be deleted unless the user decides to 'pin' the data." The page recommends pinning to robust, highly available nodes (such as IPFS Cluster) or a remote pinning service (it names Pinata and Filebase).
- Metadata recommendations: JSON encoded in UTF-8; follow ERC-721 or ERC-1155 conventions; link with `ipfs://<CID>` rather than gateway URLs; use CIDv1 in base32 for new content; wrap files in a directory to keep readable filenames.

## Durable principles
1. The page says a CID identifies content and that copies on the network are "temporary and will eventually be deleted unless the user decides to 'pin' the data".
2. The page recommends linking with `ipfs://<CID>` rather than gateway URLs, and says gateway links should not be the canonical link.
3. Planning and budgeting for pinning as a running cost is our design. Evidence of the damage when this is skipped: [[acm-ccs-2022-understanding-security-issues-nft-ecosystem]].

## In the game
- **Own the files (our design):** whatever is in an item's record (picture, stats JSON) should be kept by us first, on our storage, with a second copy pinned somewhere else if any item goes on a chain. If we stop paying for hosting, owners should not find a blank picture.
- **Content hash in the private ledger (our design):** store a hash of each item's image and stats file in the internal ledger now, so we can prove the file has not been swapped. A later move to IPFS still means adding the files to get their content IDs (CIDs), updating the metadata links and keeping the files pinned; a hash we store now is not necessarily the CID.

## Links
- Source: [IPFS best practices for NFT data](https://docs.ipfs.tech/how-to/best-practices-for-nft-data/)
- Related: [[arweave-docs-storage-endowment]], [[erc-721-eip-non-fungible-token-standard]], [[acm-ccs-2022-understanding-security-issues-nft-ecosystem]]

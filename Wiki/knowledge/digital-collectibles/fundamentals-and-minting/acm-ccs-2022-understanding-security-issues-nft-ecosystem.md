---
title: "Understanding Security Issues in the NFT Ecosystem (ACM CCS 2022)"
slug: acm-ccs-2022-understanding-security-issues-nft-ecosystem
domain: digital-collectibles
subtopic: fundamentals-and-minting
source_type: paper
institution: "Peer-reviewed, ACM Conference on Computer and Communications Security 2022"
authors: ["Dipanjan Das", "Priyanka Bose", "Nicola Ruaro", "Christopher Kruegel", "Giovanni Vigna"]
url: "https://arxiv.org/abs/2111.08893"
published: 2022
retrieved: 2026-10-23
evidence_grade: B2
jurisdiction: [global]
game: [business-rule, decision]
apprentice_year: 1
grounds: [restoration-world, restoreassist, carsi, nrpg]
tags: [nft, link-rot, counterfeit, wash-trading, marketplaces, security]
status: draft
---
# Understanding Security Issues in the NFT Ecosystem (ACM CCS 2022)

> **Source:** ACM CCS 2022 paper (arXiv preprint) · peer-reviewed study · [arXiv:2111.08893](https://arxiv.org/abs/2111.08893) · retrieved 2026-10-23
> **Evidence grade:** B2 — peer-reviewed and measured, but the data is from 2021 (a boom year) and covers OpenSea mostly. The numbers were read from the PDF text extracted on this machine; the arXiv abstract page itself holds no figures. Authors confirmed on the PDF's first page (arXiv v3, 27 Apr 2022, UC Santa Barbara).

## Why this matters
It measures what goes wrong after minting: pictures that vanish, copies of other people's work, and fake trading. It gives measured figures for the claim that an NFT and the file it points to are separate things (our reading).

## Key claims
- The dataset: 12,215,650 NFTs from OpenSea as of 15 June 2021. Only 3,175,644 had a valid metadata URL field. 8,363,550 had a non-empty image URL field.
- Image URLs of 3,945,231 tokens (32.30% of the 12,215,650 NFTs; about 47% of the 8,363,550 with an image URL, my arithmetic) were inaccessible, which the paper does not equate with permanently dead. OpenSea still served cached copies of 2,691,030 (68.21%) of those, "creating the illusion that the asset linked to the NFT is still alive".
- Since metadata and asset are off-chain, they "do not enjoy the same guarantee of immutability as the NFT itself".
- Between June and December 2021, 3.91% of IPFS-hosted images and 9.04% of IPFS-hosted metadata records disappeared. NFTs on IPFS were less likely to disappear than NFTs on other domains.
- But 88.71% of asset URLs and 80.69% of metadata URLs were hosted on non-IPFS domains.
- The paper says the lost NFTs "generated a staggering amount of $160,761,805 USD in revenue from 118,294 transactions".
- Where an NFT holds a URL to an IPFS gateway rather than the content hash, "if the gateway becomes unavailable, the NFT 'breaks.'" This describes the implementations the paper studied; the IPFS docs recommend ipfs:// content-ID links instead ([[ipfs-docs-best-practices-for-nft-data]]).
- Of 8,869 collections with more than $2K trading volume, 2,569 (28.97%) showed signs of wash trading (fake trades between accounts the same person controls). 1,571 collections had a wash-trade factor above 95%, totalling $3,407,284. The factor is the study's heuristic measure: the share of a collection's trading volume it attributes to detected wash trades.
- Verification on OpenSea was weak: only 0.40% of sellers and 0.77% of collections were verified, yet each verified seller made 10 times and each verified collection 1,059 times the average sales of unverified ones.
- The paper reports counterfeit NFTs: it compared 9,991,013 images and found 59,425 hash-collision pairs. A manual check of 100 random pairs found 90% visually identical.
- The abstract says the authors analysed the top 8 marketplaces by volume and found weaknesses that "can lead to substantial financial losses".
- Related result, abstract only (not a note): a separate paper, [arXiv:2212.11181](https://arxiv.org/abs/2212.11181), studied 12,353 Ethereum NFT contracts (6,234,141 NFTs) and found "assets of 25.24% of Ethereum NFT contracts are not accessible".

## Durable principles
1. The paper says the metadata and asset are off-chain and "do not enjoy the same guarantee of immutability as the NFT itself". In its dataset, an unreachable image URL left a token whose image could not be fetched.
2. In the paper's data, NFTs on IPFS were less likely to disappear than NFTs on other domains, and most asset URLs (88.71%) were on non-IPFS domains.
3. The paper detected signs of wash trading in 28.97% of the collections it analysed and found weak verification coverage. Treating market prices as proof of value would be unsafe on this evidence (our reading).

## In the game
- **Host items ourselves first (our design):** an item the player earns should survive our own server move. Backups of item art and stats are a launch requirement, not a later job.
- **Anti-copy rule (our design):** if items ever go to a chain, only our contract is "official". The app shows an item as genuine only if it comes from that contract, so copies on other marketplaces are not shown.
- **No fake-as-real (our design, from the founder's standing principle):** the app would not show a cached picture for an item whose file is missing. Show the broken state.

## Links
- Source: [arXiv:2111.08893](https://arxiv.org/abs/2111.08893) (PDF: https://arxiv.org/pdf/2111.08893)
- Related: [[ipfs-docs-best-practices-for-nft-data]], [[arweave-docs-storage-endowment]], [[ethereum-org-security-scams-and-wallet-protection]]

---
title: "NISTIR 8202: Blockchain Technology Overview"
slug: nist-ir-8202-blockchain-technology-overview
domain: digital-collectibles
subtopic: fundamentals-and-minting
source_type: report
institution: "National Institute of Standards and Technology (NIST), US"
authors: ["Dylan Yaga", "Peter Mell", "Nik Roby", "Karen Scarfone"]
url: "https://nvlpubs.nist.gov/nistpubs/ir/2018/NIST.IR.8202.pdf"
published: 2018
retrieved: 2026-10-23
evidence_grade: A2
jurisdiction: [US]
game: [business-rule, decision]
apprentice_year: 1
grounds: [restoration-world, restoreassist, carsi, nrpg]
tags: [blockchain, private-ledger, centralised-ledger, immutability, when-to-use]
status: draft
---
# NISTIR 8202: Blockchain Technology Overview

> **Source:** NIST · government report · [NISTIR 8202 PDF](https://nvlpubs.nist.gov/nistpubs/ir/2018/NIST.IR.8202.pdf) · retrieved 2026-10-23
> **Evidence grade:** A2 — a US standards body, primary on the technology's limits, but from 2018 and written before NFTs were mainstream. The fetch tool could not read the PDF, so I extracted the text locally with pdftotext and read sections 7 and 8. Authors confirmed on the title page of the extracted text.

## Why this matters
It is the neutral answer to "do we even need a chain?". It lists conditions under which blockchain "may be suitable" and describes ledgers kept in databases run by a trusted third party. That bears on the founder's "internal NFTs" question (our reading).

## Key claims
- Section 7: "There is a tendency to overhype and overuse most nascent technology." Many projects try to use blockchain "even if it is unnecessary".
- Section 7.1: blockchain ledgers are often called immutable, but "this is not strictly true". They are "tamper evident and tamper resistant".
- Section 8 lists when blockchain "may be suitable": many participants; distributed participants; "want or need for lack of trusted third party"; transactional workflow; "a need for a globally scarce digital identifier (i.e., digital art, digital land, digital property)"; "a need for a cryptographically secure system of ownership"; and "full provenance of digital assets and a full transactional history to be shared amongst participants".
- The report describes ledgers kept "in large databases owned and operated by a centralized trusted third party (i.e., the owner of the ledger)". These can run on one server or be distributed.
- It cites an ETH Zurich flowchart where "most paths lead to 'no' with only a few leading to 'maybe'", and says "This critical view on the technology is one that most organizations should take".
- It quotes an IEEE Spectrum article: "But you should also consider the possibility that you don't need a blockchain at all."
- It quotes a Coindesk article: "blockchains are 'incredibly inefficient'... It's worth paying the cost when you need the decentralization, but it's not when you don't."

## Durable principles
1. Section 8 lists conditions where blockchain "may be suitable", including many participants and no trusted third party. Whether a single company that owns the record needs a chain is our reading: a database may do the job.
2. Section 8 names "a globally scarce digital identifier" and "full provenance of digital assets". Treating these as the NFT-shaped benefits that matter only if outside parties rely on them is our reading.
3. The report describes ledgers owned and operated by a centralized trusted third party. Calling a private ledger inside one company an acceptable design for our items is our reading.
4. Whether what a chain adds beyond a ledger (resale on open markets, items that outlive our company) is worth fees, key-loss risk and regulation is our reading and a founder decision (see [[ethereum-org-security-scams-and-wallet-protection]], [[apple-app-store-review-guidelines-nfts]]).

## In the game
- **Internal ledger design (our design):** a table of items with a unique serial, owner, edition number, mint date and history of transfers, append-only so history is visible. Hashing each row to the previous one makes edits detectable only if the hashes are checked against something the operator cannot rewrite, such as published checkpoints or signatures; an administrator can rewrite rows and hashes together. Items usable across Nexus apps read this one ledger through an API. This matches the founder's "internal NFTs" wording.
- **Bridge later (our design):** keep the item's serial, content hash and owner account as stable fields. A later chain version maps serial to token ID. Lazy minting ([[alchemy-lazy-minting-overview]]) is one possible route, untested (hypothesis, not tested). See [[erc-1155-eip-multi-token-standard]] for the contract shape.
- **What this note cannot answer:** whether any player or partner wants outside portability. That is a product question for the founder.

## Links
- Source: [NISTIR 8202](https://nvlpubs.nist.gov/nistpubs/ir/2018/NIST.IR.8202.pdf)
- Related: [[erc-721-eip-non-fungible-token-standard]], [[alchemy-lazy-minting-overview]], [[erc-4337-eip-account-abstraction]], [[apple-app-store-review-guidelines-nfts]]

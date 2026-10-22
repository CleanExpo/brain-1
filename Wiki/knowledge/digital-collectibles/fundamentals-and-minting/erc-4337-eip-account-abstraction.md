---
title: "ERC-4337: Account Abstraction Using Alt Mempool (EIP-4337)"
slug: erc-4337-eip-account-abstraction
domain: digital-collectibles
subtopic: fundamentals-and-minting
source_type: standard
institution: "Ethereum Improvement Proposals (ethereum.org community standards process)"
authors: ["Vitalik Buterin", "and six others (the page lists seven authors; only the first is confirmed by name)"]
url: "https://eips.ethereum.org/EIPS/eip-4337"
published: "created 2021-09-29"
retrieved: 2026-10-23
evidence_grade: A1
jurisdiction: [global]
game: [business-rule, decision]
apprentice_year: 1
grounds: [restoration-world, restoreassist, carsi, nrpg]
tags: [account-abstraction, erc-4337, paymaster, bundler, smart-wallet, social-recovery]
status: draft
---
# ERC-4337: Account Abstraction Using Alt Mempool (EIP-4337)

> **Source:** Ethereum Improvement Proposals · standard · [EIP-4337](https://eips.ethereum.org/EIPS/eip-4337) · retrieved 2026-10-23
> **Evidence grade:** A1 — the specification. It describes design intent. Whether a given wallet product works as described is a separate question, and the page was read through a summarising tool.

## Why this matters
This standard lets users run smart contract accounts with custom verification logic, and lets a paymaster pay fees for them. An app could use it so players never see a wallet or gas, and could build custom recovery (our reading). The page does not say these fully remove gas or lost-key costs.

## Key claims
- The proposal "completely avoids the need for consensus-layer protocol changes". Users send `UserOperation` objects into a separate mempool, and bundlers package a set of them into a transaction that calls `handleOps` on the `EntryPoint`. The page lists status Final.
- The goal is to let users run smart contract accounts with custom verification logic in place of externally owned accounts (EOAs). "Do not require any Ethereum consensus changes" is one stated goal.
- Use cases named (Motivation): "Privacy-preserving applications", "Atomic multi-operations" and "Pay tx fees with ERC-20 tokens, allow developers to pay fees for their users".
- A bundler is a node that can handle `UserOperations`, build a valid `entryPoint.handleOps()` transaction and add it to a block.
- A paymaster is "a helper contract that agrees to pay for the transaction, instead of the sender itself." "The paymaster must also have a deposit, which the `EntryPoint` will charge `UserOperation` costs from" (Specification).
- The `signature` field's usage "is not defined by the protocol, but by the Smart Contract Account implementation." Abstracting validation lets accounts use "different signature schemes, multisig configuration, custom recovery, and more". The words "social recovery" were not confirmed on the page.
- "The EntryPoint contract will need to be audited and formally verified" because it is a central trust point for all ERC-4337 accounts.

## Durable principles
1. A paymaster "agrees to pay for the transaction" and must hold a deposit that the EntryPoint charges. If the game ran the paymaster, that deposit would be its running cost (our reading).
2. The recovery method is the account's design. The standard allows custom recovery, but a product has to build it.
3. Linking a player's email login to a smart account so the player never sees a key is a proposed design (hypothesis, not tested). The page does not say how this is done; it would be a wallet-provider feature to check (see [[nist-ir-8202-blockchain-technology-overview]] on key custody trade-offs).

## In the game
- **Invisible wallet (our design):** a player signs in with the Nexus account. The app creates a smart account behind it and sponsors fees. The player sees "your boots", never "0x...". Custody, who can recover the account, and what law applies are not answered here.
- **Not checked (our design to check later):** which providers offer this in Australia, their price, and what happens if the provider shuts down. All three were outside the pages read.

## Links
- Source: [EIP-4337](https://eips.ethereum.org/EIPS/eip-4337)
- Related: [[ethereum-org-gas-and-fees]], [[base-docs-network-fees-layer-2]], [[ethereum-org-security-scams-and-wallet-protection]], [[alchemy-lazy-minting-overview]]

---
title: "ethereum.org: Security and scam prevention"
slug: ethereum-org-security-scams-and-wallet-protection
domain: digital-collectibles
subtopic: fundamentals-and-minting
source_type: project-docs
institution: "ethereum.org"
authors: ["not shown on the page"]
url: "https://ethereum.org/en/security/"
published: "updated 2026-06-06"
retrieved: 2026-10-23
evidence_grade: B3
jurisdiction: [global]
game: [business-rule, decision]
apprentice_year: 1
grounds: [restoration-world, restoreassist, carsi, nrpg]
tags: [scams, phishing, approvals, seed-phrase, wallet-security, fake-airdrops]
status: draft
---
# ethereum.org: Security and scam prevention

> **Source:** ethereum.org · guidance page · [Security and scam prevention](https://ethereum.org/en/security/) · retrieved 2026-10-23
> **Evidence grade:** B3 — foundation guidance, reliable on method. It gives no loss totals. I tried the Australian ACCC Scamwatch and the US FTC pages for NFT losses; the Scamwatch pages returned 403 and the FTC page returned 404, so no regulator loss figure for NFTs is in this note. Chainalysis figures are in the domain note, not here.

## Why this matters
This is the practical list of how holders lose NFTs. If items ever reached a chain, players who are not crypto users could meet these scams (our reading), and protecting them would be our design choice.

## Key claims
- Phishing: emails or sites imitate real services to collect seed phrases, passwords or ETH. Link previews on social media can be spoofed to show a trusted domain. The page says to check you are on the right domain, especially after clicking a link (paraphrase).
- Fake airdrops: scammers send an NFT or token to your wallet, then point you to a scam site. Claiming it can mean signing a malicious approval that lets the scammer spend your tokens, or typing your seed phrase into a fake site. The page says the transaction sends "your public and private keys to the scammer"; signing does not send a key, so that wording is not repeated here as fact.
- Approvals: granting unlimited spending rights to a smart contract can let it drain your wallet. The page advises against unlimited spend limits, recommends limits set to the amount needed, and links to a guide on revoking smart contract access.
- "Never, for any reason, share your recovery phrase or private keys!"
- "A transaction sent on Ethereum is irreversible."
- The page does not explain how to recover after losing a seed phrase. It calls the phrase "the master key to your wallet". Scammers may pose as support staff offering to recover funds in exchange for keys.
- A hardware wallet (Ledger and Trezor are named) keeps keys offline. Screenshots of seed phrases or private keys might sync them to a cloud provider. SMS two-factor is susceptible to SIM jacking.
- "Over 80% of account hacks are a result of weak or stolen passwords" (a figure the page cites; its original source was not checked).
- Other scams named: the "2-for-1" giveaway scam, recorded interviews or talks replayed as YouTube livestreams (the page does not say "deepfake"), impersonated support staff, and the fake "Eth2" token scam.

## Durable principles
1. The attacks the page lists centre on the owner signing something, such as approvals and fake claim pages. It gives no figures on how often loss comes from signing rather than from a chain or bridge failure.
2. The page gives no way to recover a lost recovery phrase, and says a transaction "is irreversible". A product that holds items for players would have to supply recovery itself (see [[erc-4337-eip-account-abstraction]]).
3. Because the page gives no way to recover a lost recovery phrase, account recovery would be a design requirement for any chain-held item (our design).

## In the game
- **Never ask for a seed phrase (our design):** the app, support staff and bots never request one. Say so in the app. Fake "free item" pages that copy our brand are a risk to plan for (our reading).
- **No airdrops from outside (our design):** items arrive only inside the app, never as unsolicited tokens that link to a claim site.
- **Account recovery equals email recovery (our design):** an internal ledger could restore an item to a verified account. The page gives no way to recover a lost recovery phrase, so a chain item in a plain wallet may be unrecoverable. Smart accounts (ERC-4337) allow custom recovery, which someone would have to build and run. This may be a cost of going on chain.
- **Regulators:** Scamwatch NFT page and ATO NFT page returned 403 here. A search result summary said the ATO treats NFT tax outcome as depending on use. That summary is not a fetched page and is not relied on here.

## Links
- Source: [ethereum.org security](https://ethereum.org/en/security/)
- Related: [[acm-ccs-2022-understanding-security-issues-nft-ecosystem]], [[erc-4337-eip-account-abstraction]], [[erc-721-eip-non-fungible-token-standard]], [[nist-ir-8202-blockchain-technology-overview]]

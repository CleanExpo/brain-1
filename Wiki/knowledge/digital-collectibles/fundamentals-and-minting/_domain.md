---
title: "Digital collectibles, fundamentals and minting: subtopic scope"
domain: digital-collectibles
subtopic: fundamentals-and-minting
status: draft
retrieved: 2026-10-23
---

# Digital collectibles, fundamentals and minting: subtopic scope

## Scope
What an NFT is technically, how one is made and what it costs, where its files live, how a private (internal) ledger compares, how rarity works, and how people lose items. Written so the founder of Restoration World can decide whether "internal NFTs" (player uniforms, steel-cap boot upgrades, tools, rare hidden finds, usable across Nexus apps) need a blockchain at all. 16 notes, retrieved 2026-10-23. Design ideas carry the label "our design". Nothing here describes the White Rabbit Hidden Gem game; it is the founder's idea and no source was read on it.

## Notes
- [[erc-721-eip-non-fungible-token-standard]]: the base NFT standard; an NFT is an owner plus an ID; its metadata link is optional, and where one is used the files sit behind it.
- [[erc-1155-eip-multi-token-standard]]: one contract for many item types and editions, with batch transfers.
- [[erc-2981-eip-nft-royalty-standard]]: royalty payment "must be voluntary", because a transfer between wallets "does not always imply a sale occurred"; a marketplace that supports the standard "MUST pay royalties".
- [[metaplex-core-solana-nft-standard]]: the Solana design; one account per NFT, about 0.003 SOL per mint (vendor figure).
- [[ipfs-docs-best-practices-for-nft-data]]: content addresses and pinning; gateway links break.
- [[arweave-docs-storage-endowment]]: prepaid "permanent" storage and its assumptions.
- [[acm-ccs-2022-understanding-security-issues-nft-ecosystem]]: measured link rot (image URLs of 3,945,231 NFTs inaccessible, 32.30% of the 12,215,650 studied), counterfeits, wash trading.
- [[ethereum-org-energy-consumption-after-the-merge]]: 0.0026 TWh a year; more than 99.988% lower electricity.
- [[ethereum-org-gas-and-fees]]: the gas formula; no mint figure on the page.
- [[base-docs-network-fees-layer-2]]: layer 2 fee has an L2 part and an L1 part.
- [[erc-4337-eip-account-abstraction]]: smart accounts and paymasters, so players might not see a wallet or gas (our reading).
- [[alchemy-lazy-minting-overview]]: in a sale, minting waits until the NFT is sold and the buyer pays the gas; minting on claim for earned items is our untested adaptation (hypothesis, not tested).
- [[nist-ir-8202-blockchain-technology-overview]]: conditions where a chain may suit, and the case against.
- [[apple-app-store-review-guidelines-nfts]]: an iOS app may show a player's own NFTs provided NFT ownership does not unlock features or functionality within the app.
- [[ethereum-org-security-scams-and-wallet-protection]]: phishing, fake airdrops, approvals, irreversible transactions.
- [[arxiv-2204-10243-rarity-patterns-nft-price-dynamics]]: rarity is uneven; rarer items sold higher on average in its dataset.

## Findings that cross notes
- **F1. An NFT is a record, not the item.** In ERC-721 the token holds an owner and an ID, and an optional metadata URI "MAY be mutable". The ACM paper found many image URLs inaccessible, so picture and stats behind a link can change or die ([[erc-721-eip-non-fungible-token-standard]], [[acm-ccs-2022-understanding-security-issues-nft-ecosystem]], [[ipfs-docs-best-practices-for-nft-data]]). Also in the data: arXiv:2212.11181 (abstract only) found that "assets of 25.24% of Ethereum NFT contracts are not accessible" across 12,353 contracts.
- **F2. A private ledger is a design to consider (our reading).** NIST warns of a tendency to "overhype and overuse" nascent technology and lists the cases where blockchain "may be suitable" ([[nist-ir-8202-blockchain-technology-overview]]). Whether a serial-numbered ledger with content hashes and stable IDs could later be bridged by lazy minting is a proposed design needing technical support (hypothesis, not tested). Alchemy describes a signed authorisation minted on purchase, not an existing ledger entry ([[alchemy-lazy-minting-overview]]).
- **F3. The iOS rule may favour the internal route (our reading).** Apple allows viewing your NFTs provided that "NFT ownership does not unlock features or functionality within the app" ([[apple-app-store-review-guidelines-nfts]]). Items unlocked by our own account system may be a different case (our reading); unconfirmed with Apple and a question for the legal sign-off.
- **F4. Cost is a formula plus a date.** Gas x (base fee + tip) on Ethereum; a two-part fee on a layer 2; SOL on Solana. None of the pages gave a live all-in mint price ([[ethereum-org-gas-and-fees]], [[base-docs-network-fees-layer-2]], [[metaplex-core-solana-nft-standard]]).
- **F5. The wallet could be hidden, with the cost landing on the game (our reading).** Smart accounts and paymasters can pay fees and allow custom recovery ([[erc-4337-eip-account-abstraction]]); Polygon describes the same idea as meta transactions (user signs, relayer pays). The ethereum.org page gives no way to recover a lost recovery phrase ([[ethereum-org-security-scams-and-wallet-protection]]).
- **F6. Proof-of-stake Ethereum uses far less energy than before the Merge** ([[ethereum-org-energy-consumption-after-the-merge]]). The notes do not rank energy against other objections such as fees, lost keys, scams or rules.
- **F7. ERC-2981 says royalty payment "must be voluntary"**, because a transfer between wallets "does not always imply a sale occurred", though a marketplace that supports it "MUST pay royalties"; meanwhile Metaplex Core's Royalties plugin enforces creator royalties by default, per its page ([[erc-2981-eip-nft-royalty-standard]], [[metaplex-core-solana-nft-standard]]).

## Other sources read, without a note (16-note cap)
- ASIC, [INFO 225 Digital assets](https://www.asic.gov.au/regulatory-resources/digital-transformation/crypto-assets/) (page read to character 100,000 of 145,573; the last 45,573 characters were not read): Example 2, gaming NFTs. Company B sells limited-edition in-game "skins" usable in the game and tradeable on secondary markets. ASIC concludes they are "unlikely to be a facility for making a financial investment", because funds are not used to generate a return for buyers and marketing makes no claim that prices will rise. The Overview says "each product needs to be assessed on its own facts and circumstances"; future marketing that promises returns could change the outcome. Grade A2 for regulator guidance; Example 2 is a hypothetical example, not rule text. The page says it "was updated in October 2025", with minor edits in April 2026 (see [[asic-info-225-gaming-nft-example]]). Not legal advice; a lawyer should check the game's actual terms.
- Steamworks, [onboarding](https://partner.steamgames.com/doc/gettingstarted/onboarding): item 13 of what not to publish: "Applications built on blockchain technology that issue or allow exchange of cryptocurrencies or NFTs." Relevant if a PC release on Steam is ever planned. Grade A2, as in [[steam-blockchain-nft-publishing-rule]].
- Chainalysis, [2022 crypto scam revenue](https://www.chainalysis.com/blog/2022-crypto-scam-revenue/): total crypto scam revenue fell from $10.9 billion in 2021 to $5.9 billion in 2022 (lower-bound estimates). No NFT scam revenue figure; it defines NFT scams as tricking victims into buying fake NFTs that imitate more notable collections. Grade B2.
- Flow, [NFT guide](https://developers.flow.com/build/guides/nft): NFTs are Cadence resources that "can only exist in one place at a time"; in the guide's example, only the contract account can mint. Grade B2.
- Polygon, [meta transactions](https://docs.polygon.technology/pos/concepts/transactions/meta-transactions): "Meta transactions enable users to interact with the blockchain without holding tokens to cover gas fees." Grade B2.

## Open gaps
- **Australian tax.** Closed later by [[ato-non-fungible-tokens-guidance]] (law-and-platform-rules). In this folder's own run, the ATO NFT page returned 403 on two attempts. A search summary said the tax outcome depends on use (CGT asset, trading stock, business income), but that summary is not a fetched page. A tax adviser should confirm before any item can be sold or traded for value.
- **Scam losses in Australia.** The Scamwatch NFT and crypto pages returned 403. The FTC NFT alert URL returned 404. No regulator loss figure for NFTs is in this folder. Search for ACCC "Targeting Scams" found only general crypto totals.
- **Real mint cost.** No live gas price or ETH price was fetched, so no dollar cost per mint or per player is stated. Needs a test mint with the date recorded.
- **OpenSea's own lazy minting documentation** was read only for its October 2023 removal of the lazy minting tool; how OpenSea's tool worked before then was not read, and the main source is a vendor explainer ([[alchemy-lazy-minting-overview]]).
- **Google Play's NFT policy** was not read here; see [[google-play-blockchain-based-content-policy]] (law-and-platform-rules). Apple's text beyond character 100,000 was read in the fact-check and has no NFT or crypto clause; Apple's page shows Last Updated October 16, 2026.
- **Whether items earned by play and held in our ledger need any NFT-style label** under platform or Australian consumer rules was not answered. See `law-and-platform-rules/`, finding F2.
- **Custodial wallet providers** (price, Australian availability, shutdown risk) were not examined; only the standard behind them.
- **Rarity and supply caps** have only one thin source (an abstract). Mechanics such as published caps, editions and provenance are inferred from the standards, not from a rarity source.
- **The White Rabbit Hidden Gem game** is not covered by any source read.
- **Metaplex dollar cost, Solana energy use, and Base/Polygon energy use** are not checked.

---
title: "ATO: Non-fungible tokens (tax treatment for makers and holders)"
slug: ato-non-fungible-tokens-guidance
domain: digital-collectibles
subtopic: law-and-platform-rules
source_type: regulator-guidance
institution: "Australian Taxation Office"
authors: ["Australian Taxation Office"]
url: "https://www.ato.gov.au/individuals-and-families/investments-and-assets/crypto-asset-investments/transactions-acquiring-and-disposing-of-crypto-assets/non-fungible-tokens"
published: "last updated 2026-06-22"
retrieved: 2026-10-23
evidence_grade: A2
jurisdiction: [AU]
game: [regulation, business-rule, decision]
apprentice_year: 1
grounds: [restoration-world, restoreassist, carsi, nrpg]
tags: [ato, tax, cgt, gst, nft, personal-use-asset, gaming-rewards]
status: draft
---
# ATO: Non-fungible tokens

> **Source:** Australian Taxation Office · regulator guidance · [Non-fungible tokens](https://www.ato.gov.au/individuals-and-families/investments-and-assets/crypto-asset-investments/transactions-acquiring-and-disposing-of-crypto-assets/non-fungible-tokens) · retrieved 2026-10-23
> **Evidence grade:** A2 — the ATO's own page, read in full (about 40 lines of text) this session. Page says "Last updated 22 June 2026". It is ATO guidance with examples, not law. The linked "personal use asset" page returned an outage notice and was not read. WebFetch was blocked (HTTP 403) on ato.gov.au; a browser-style download worked.

## Why this matters
Two groups may owe tax on game NFTs: the business that sells them (Unite-Group entities) and the players who earn, buy and sell them. Whether tax is payable, and when, depends on each person's circumstances and use of the NFT, as the ATO page says; buying or earning an NFT does not settle it alone. The ATO has a worked example about gaming cards. Research, not legal advice, and not tax advice.

## Key claims
- **Definition.** "NFTs typically record ownership of digital pictures or artworks, video clips, memes and items used in online games."
- **Treatment depends on use.** The tax treatment of an NFT depends on "your circumstances", "the way you use the NFT" and "your reasons for holding and transacting with the NFT" (a bulleted list on the page).
- **Possible treatments.** You may pay income tax on the NFT (bulleted list on the page): "as a CGT asset under the capital gains tax (CGT) regime", "on revenue account as trading stock", "as part of a business", "as a profit-making scheme".
- **Personal use.** "As with other types of crypto asset, in rare circumstances you could hold an NFT as a personal use asset."
- **Gaming example.** Under the heading "Example: personal use NFT for gaming rewards and transactions": "Jude, a gamer, acquires and uses NFTs which are cards in an online game. While playing the game Jude acquires cards as a reward for winning games. These are also used by Jude in the game. Jude can buy and sell these cards on a marketplace associated with the game. For Jude the NFT cards used in the game are personal use assets. As Jude doesn't have any rights to the artwork on the cards, they are not collectibles."
- **Seller.** In the artist example, "The proceeds of the initial sale of the NFTs are assessable as business income to Kim." Commissions on later sales are business income while she remains in business, and "If Kim stopped carrying on the business, the commissions would still be assessable as her ordinary income."
- **GST.** "Under the GST rules, an NFT isn't a form of digital currency." "The GST treatment of an NFT depends on whether your transaction meets the requirements of being either a taxable or GST-free supply."
- **Marketplace operators.** "If your entity operates an NFT marketplace as an electronic distribution platform (EDP), you are responsible for GST on NFT sales that you facilitate for offshore sellers to Australian consumers."

## Durable principles
1. The ATO page ties treatment to a person's circumstances, how they use the NFT and why they hold it (Key claims), not to the label alone.
2. In the ATO's gaming example, cards won, used, and also bought and sold on the game's marketplace are personal use assets for that gamer. Because Jude has no rights to the artwork, they are not collectibles. The page says personal use applies "in rare circumstances", so we read it as helping players only on similar facts (our reading).
3. The ATO says an entity operating an NFT marketplace as an electronic distribution platform is responsible for GST on sales it facilitates for offshore sellers to Australian consumers (Key claims). Whether a Nexus app would be such an operator is a question for the accountant.

## In the game
- **(a) Internal serial-numbered items, no blockchain.** We read these as outside this NFT page, since they are not NFTs (our reading). This page does not cover the GST treatment of off-chain item sales; the accountant must set it. (our design)
- **(b) On-chain NFTs.** Players may have a tax outcome when they dispose of one, depending on their circumstances and use. The ATO's artist example treats initial-sale proceeds as assessable business income, and later commissions as assessable whether or not the artist is still in business; whether that holds for the seller entity is a question for the accountant. (our design: the game offers an exportable record of what the player earned or bought and when)
- **(c) Earned rare finds.** The ATO example (Jude "acquires cards as a reward for winning games") is the closest match we found (our reading). Whether a finder owes tax on receipt is not covered by this page. (our design: ask the accountant before launch)
- **Terms rule (our design):** state that the game gives no tax advice, and state "no cash value" only for items that cannot be transferred, sold or redeemed; that statement would be false for an on-chain or resale design. Do not publish "market value" figures for items.

## Links
- Source: [ATO, Non-fungible tokens](https://www.ato.gov.au/individuals-and-families/investments-and-assets/crypto-asset-investments/transactions-acquiring-and-disposing-of-crypto-assets/non-fungible-tokens)
- Related: [[asic-info-225-gaming-nft-example]], [[austrac-virtual-asset-designated-services]], [[google-play-real-money-gambling-policy]]

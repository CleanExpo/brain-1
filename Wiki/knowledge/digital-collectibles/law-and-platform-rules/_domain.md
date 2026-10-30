---
title: "Digital collectibles, law and platform rules: domain scope"
domain: digital-collectibles
subtopic: law-and-platform-rules
status: draft
retrieved: 2026-10-23
---

# Digital collectibles, law and platform rules: domain scope

## Scope
What app stores, Australian regulators and Australian legislation say about NFTs and other collectible in-game items. It covers three designs: (a) internal serial-numbered items with no blockchain, (b) on-chain NFTs, and (c) rare hidden items that are earned, not bought. It serves Restoration World (a $29 per month App Store subscription for adults 18+, sold in Australia first), with notes on where RestoreAssist, CARSI and NRPG are touched. 15 notes, retrieved 2026-10-23. This is research, not legal advice. Design ideas carry the label "our design". The 2023 classification explanatory statement is already in the library as [[au-games-guidelines-2023-gambling-like-content]] and is linked, not repeated.

## Notes
Platform rules
- [[apple-app-review-guidelines-3-1-1-nft-and-iap]] — A1 — https://developer.apple.com/app-store/review/guidelines/
- [[apple-app-review-guidelines-multiplatform-crypto-gambling]] — A1 — https://developer.apple.com/app-store/review/guidelines/
- [[google-play-blockchain-based-content-policy]] — A1 — https://support.google.com/googleplay/android-developer/answer/13607354
- [[google-play-real-money-gambling-policy]] — A1 — https://support.google.com/googleplay/android-developer/answer/9877032
- [[steam-blockchain-nft-publishing-rule]] — A2 — https://partner.steamgames.com/doc/gettingstarted/onboarding

Financial and tax
- [[asic-info-225-gaming-nft-example]] — A2 — https://asic.gov.au/regulatory-resources/digital-transformation/crypto-assets/
- [[asic-info-225-membership-nft-prepaid-and-payment-facilities]] — A2 — same URL
- [[austrac-virtual-asset-designated-services]] — A2 — https://www.austrac.gov.au/new-austrac/designated-services-newly-regulated-entities/virtual-asset-designated-services
- [[digital-assets-framework-act-2026-digital-token]] — A1 — https://www.legislation.gov.au/C2026A00038/asmade
- [[ato-non-fungible-tokens-guidance]] — A2 — https://www.ato.gov.au/individuals-and-families/investments-and-assets/crypto-asset-investments/transactions-acquiring-and-disposing-of-crypto-assets/non-fungible-tokens

Chance, gambling, consumer, privacy
- [[games-guidelines-2023-chance-definitions]] — A1 — https://www.legislation.gov.au/F2023L01424/asmade/text
- [[classification-gambling-like-content-fact-sheet]] — A2 — https://www.classification.gov.au/sites/default/files/documents/game-guidelines-for-gambling-like-content-fact-sheet.pdf
- [[interactive-gambling-act-2001-gambling-service]] — A1 — https://www.legislation.gov.au/C2004A00851/latest/text
- [[accc-v-valve-2016-digital-goods-consumer-guarantees]] — A2 — https://www.judgments.fedcourt.gov.au/judgments/Judgments/fca/single/2016/2016fca0196
- [[privacy-act-1988-personal-information-app-11]] — A1 — https://www.legislation.gov.au/C2004A03712/latest/text

## Findings that cross notes
- **F1 An off-chain item model may avoid the blockchain-specific store conditions (our reading).** Apple 3.1.1 allows apps to show a player's own NFTs, provided "NFT ownership does not unlock features or functionality within the app". Google's blockchain page sets conditions for NFTs, including a declaration, no promotion of potential earnings and use of bought NFTs in the game. Steam lists blockchain apps that "issue or allow exchange of cryptocurrencies or NFTs" among content not to publish. A serial-numbered database item may not meet those blockchain-specific wordings, but other store rules (in-app purchase, loot box odds, gambling) may still apply, and the pages do not approve our app (apple 3.1.1, google blockchain, steam notes).
- **F2 On the texts read, a chance purchase involves both chance and a route from real money.** A chance purchase is one acquired with real world currency, which includes digital currency, "including cryptocurrency", or with in-game currency that real money can buy. The regulator's fact sheet says games with chance rewards "but no way to directly or indirectly use real world currency to obtain rewards are not intended to be captured". An earn-only rare find may fit, if the currency that opens it cannot be bought. The $29 monthly subscription is real money paid to play, and whether it counts as an indirect route to rewards is not resolved (games-guidelines definitions, classification fact sheet, Apple 3.1.1).
- **F3 Convertibility to money may bring in four regimes.** AUSTRAC lists as excluded from "virtual asset" digital value "used exclusively within an electronic game", and value the issuer does not intend to be convertible into other digital value or money, with non-investment collectible NFTs given as that row's example; each has its own conditions. Our items are meant for use across several Nexus apps, which may not meet "exclusively within an electronic game", and a no-cash-out rule does not by itself establish an exclusion. A cash-out or a game-run market may bring in AUSTRAC, the Interactive Gambling Act ("anything else of value"), Google's real-money policy and ATO treatment. A no-cash-out rule may lower the Google real-money risk but does not settle the others: the Act's text says "anything else of value" and does not mention a cash-out (our reading), and the ATO's artist example treats initial-sale proceeds as assessable business income, and later commissions as assessable whether or not the artist is still in business. All of this is a question for the legal sign-off (austrac, interactive gambling act, google gambling, ato).
- **F4 ASIC's hypothetical gaming NFT example reaches a favourable view on its stated facts.** In Example 2, NFTs used as skins, earned or purchased, with no representation of a financial return, are "unlikely to be a facility for making a financial investment". ASIC says examples are not exhaustive, each product is assessed on its own facts, and changes in rights and benefits may change the classification (asic notes).
- **F5 Custody is a new question.** The Act commences 8 April 2027. It defines a digital asset platform as a facility where an operator possesses digital tokens for or on behalf of another person. Note 4 gives a database record altered by a custodian as an example of a record that is not a digital token. It is an example only, and regulations can prescribe or exclude records (digital assets act).
- **F6 A public ledger may conflict with APP 11.2 if the holder is an APP entity.** APP 11.2 binds an APP entity that holds personal information it no longer needs, where the information is not in a Commonwealth record and no Australian law or court or tribunal order requires the entity to retain it; it must take reasonable steps to destroy or de-identify it. Whether each Nexus entity is an APP entity is unresolved. A public chain generally cannot delete an entry, so a wallet linked to a player may be hard to remove (privacy note; the chain point is technical, not from the Act).
- **F7 Wording is tested in several sources.** Google's blockchain page says "You may not promote or glamorize any potential earning", ASIC's Example 2 conclusion rests on stated facts that include no return representations, and the Valve case dealt with "no refund" statements as representations under the ACL. We would keep any "rare", "limited" or "worth" claim true and provable (our design) (google blockchain, asic, accc-v-valve).

## Summary by design
- **(a) Internal serial-numbered items.** Our reading: the fewest blockchain-specific conditions in the notes; other conditions still apply. Conditions we would set (our design): no cash-out, fixed or earned supply, true scarcity wording, a deletable player link.
- **(b) On-chain NFTs.** Apple 3.1.1 says NFT ownership may not unlock features or functionality (F1), and custody, privacy and tax questions may arise (F5, F6). We do not see on-chain as required for items usable across Nexus apps; a shared database is our proposed route (our design), subject to the AUSTRAC question in F3.
- **(c) Earned rare hidden items.** May fit the regulator's not-captured example (F2); the paid subscription is the open question. Two traps: a bought route to the unlock currency, and a valuable transferable prize.

## Open gaps
- **Q1** The ACCC site returned HTTP 403 to every automated route tried. Its guidance on digital goods, refunds, in-app purchases and misleading scarcity or "limited edition" claims was not read. No Australian regulator text on scarcity claims was found. The Valve judgment (2016) stands in for the consumer-guarantee point only.
- **Q2** Apple's practice on 3.1.3(b) for earned-only items, and on serial-number or rarity labels, is not stated on the page. Ask App Review.
- **Q3** The ATO "crypto asset as a personal use asset" page returned an outage notice, so the personal use test was read only through the NFT page and its gaming example.
- **Q4** State and territory law on games of chance, lotteries and trade promotions (relevant to any sponsor prize draw) was not read.
- **Q5** Whether the finished game needs its own classification, and under which scheme for app-store distribution, was not examined. Only the content rules were read.
- **Q6** AML/CTF Act text and the Payment Service Provider (stablecoin) reforms were not read. AUSTRAC's page is guidance. The Digital Assets Framework Act's regulations, exemptions and thresholds were not read.
- **Q7** The 2023 Games Guidelines were read as registered 27/10/2023. Later amendments were not checked.
- **Q8** Steam's scope for fictional currency or off-chain items is not defined by Valve on the page.
- **Q9** New Zealand rules were not examined (the game is Australia-first).
- **Q10** Unfair contract terms and subscription auto-renewal rules under the ACL were not read.

---
title: "Google Play policy: Blockchain-based Content (tokenised digital assets and NFT gamification)"
slug: google-play-blockchain-based-content-policy
domain: digital-collectibles
subtopic: law-and-platform-rules
source_type: platform-rules
institution: "Google LLC, Play Console Help"
authors: ["Google LLC"]
url: "https://support.google.com/googleplay/android-developer/answer/13607354"
published: undated
retrieved: 2026-10-23
evidence_grade: A1
jurisdiction: [AU, global]
game: [regulation, business-rule, decision]
apprentice_year: 1
grounds: [restoration-world, restoreassist, carsi, nrpg]
tags: [google-play, android, nft, tokenised-assets, financial-features-declaration]
status: draft
---
# Google Play policy: Blockchain-based Content

> **Source:** Google LLC · platform rules · [Blockchain-based Content, Play Console Help](https://support.google.com/googleplay/android-developer/answer/13607354) · retrieved 2026-10-23
> **Evidence grade:** A1 — rule-maker's own page, read in full this session by two routes. The page shows no revision date (only a 2026 copyright footer). Earlier press said Google first allowed NFTs in July 2023; that was not re-checked at source.

## Why this matters
Android is the second store Restoration World may ship to. Google's page has a section titled "Additional Requirements for NFT Gamification" (Key claims). Research, not legal advice.

## Key claims
- **Definition.** "For the purposes of this policy, we consider blockchain-based content to be tokenized digital assets secured on a blockchain."
- **Declaration.** "If your app sells or enables users to earn Tokenized Digital Assets, you must declare this via the Financial features declaration form on the App Content page in Play Console."
- **Product flag.** "When creating an in-app product, you must indicate in the product details that it represents a Tokenized Digital Asset."
- **No earnings promotion.** "You may not promote or glamorize any potential earning from playing or trading activities."
- **Chance for money.** Under "Additional Requirements for NFT Gamification": "anything of monetary value should not be accepted in exchange for a chance to obtain an NFT of unknown value."
- **Use in game.** "NFTs bought by users should be consumed or used in the game to enhance a user's experience or aid users in advancing the game."
- **No wagering.** "NFTs must not be used to wager or stake in exchange for the opportunity to win prizes of real-world monetary value (including other NFTs)."
- **Listed violations.** "Apps that sell bundles of NFTs without disclosing the specific contents and values of the NFTs." and "Pay-to-play social casino games, such as slot machines, that reward NFTs."
- **Exchanges.** "The purchase, holding, or exchange of cryptocurrencies should be conducted through certified services in regulated jurisdictions."

## Durable principles
1. Google's NFT gamification rules ask that bought NFTs are used in the game and that nothing of monetary value is taken for a chance at an NFT of unknown value.
2. A marketing line like "earn rare items worth money" may fall within the earnings-promotion rule (our reading).
3. Disclosure is a form filled in Play Console plus a flag on each product.

## In the game
- **(a) Internal serial-numbered items, no blockchain.** Not "tokenized digital assets secured on a blockchain", so we read this policy as not applying (our reading); other Play policies may still apply. (our design)
- **(b) On-chain NFTs.** For apps that sell or let users earn tokenized digital assets, the policy says developers must make a Play Console declaration and must flag the product, may not promote or glamorize potential earnings, and must not let NFTs be used to wager or stake for prizes of real-world monetary value. In "should" wording (some of it under the heading "Additional Requirements for NFT Gamification"), it says nothing of monetary value should be taken for a chance at an NFT of unknown value, purchased NFTs should be consumed or used in the game, and crypto purchase, holding or exchange should go through certified services in regulated jurisdictions (Key claims). The page does not approve our app. Whether on-chain NFTs would meet these terms is a question for the legal sign-off and Play review. (our design: if ever built, Android may be the less restrictive store on this point, while Apple 3.1.1 is the main obstacle there (our reading))
- **(c) Earned rare finds.** The policy says "anything of monetary value should not be accepted in exchange for a chance to obtain an NFT of unknown value", so a paid mystery box would appear to conflict with it (our reading). The page does not say a free chance drop is approved, and other Play rules still apply. (our design: earned-by-play drops only, checked against all Play rules)
- **Marketing rule (our design):** never describe items as an investment, an earning source or something that "holds value". Say "cosmetic" and "collectable".

## Links
- Source: [Blockchain-based Content](https://support.google.com/googleplay/android-developer/answer/13607354)
- Related: [[google-play-real-money-gambling-policy]], [[apple-app-review-guidelines-3-1-1-nft-and-iap]], [[steam-blockchain-nft-publishing-rule]]

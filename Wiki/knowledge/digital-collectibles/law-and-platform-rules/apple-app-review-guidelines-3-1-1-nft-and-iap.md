---
title: "Apple App Review Guidelines 3.1.1: in-app purchase, NFTs, loot box odds"
slug: apple-app-review-guidelines-3-1-1-nft-and-iap
domain: digital-collectibles
subtopic: law-and-platform-rules
source_type: platform-rules
institution: "Apple Inc., Apple Developer"
authors: ["Apple Inc."]
url: "https://developer.apple.com/app-store/review/guidelines/"
published: "last updated 2026-10-16"
retrieved: 2026-10-23
evidence_grade: A1
jurisdiction: [AU, global]
game: [regulation, business-rule, decision]
apprentice_year: 1
grounds: [restoration-world, restoreassist, carsi, nrpg]
tags: [apple, app-store, nft, in-app-purchase, loot-boxes, crypto-wallet]
status: draft
---
# Apple App Review Guidelines 3.1.1: in-app purchase, NFTs, loot box odds

> **Source:** Apple Inc. · platform rules · [App Review Guidelines](https://developer.apple.com/app-store/review/guidelines/) · retrieved 2026-10-23
> **Evidence grade:** A1 — the rule-maker's own page, fetched twice this session (WebFetch and a raw HTML download), section 3.1.1 read in full. The page footer says "Last Updated: October 16, 2026". Apple applies these rules by review, so a reviewer's reading can differ from the plain text.

## Why this matters
Restoration World is a paid App Store subscription, so Apple's rules are likely to bear on what an NFT or collectible item may do inside the iOS app (our reading). This note covers the NFT sentences and the rules on in-game currency and random items. It is research, not legal advice.

## Key claims
- **IAP is the unlock route.** "If you want to unlock features or functionality within your app, (by way of example: subscriptions, in-game currencies, game levels, access to premium content, or unlocking a full version), you must use in-app purchase." — *3.1.1*
- **No crypto unlock.** "Apps may not use their own mechanisms to unlock content or functionality, such as license keys, augmented reality markers, QR codes, cryptocurrencies and cryptocurrency wallets, etc." — *3.1.1*
- **NFT services can be sold by IAP.** "Apps may use in-app purchase to sell and sell services related to non-fungible tokens (NFTs), such as minting, listing, and transferring." (wording as published, including "sell and sell") — *3.1.1*
- **Owning an NFT cannot unlock anything.** "Apps may allow users to view their own NFTs, provided that NFT ownership does not unlock features or functionality within the app." — *3.1.1*
- **Browsing others' NFTs.** "Apps may allow users to browse NFT collections owned by others, provided that, except for apps on the United States storefront, the apps may not include buttons, external links, or other calls to action that direct customers to purchasing mechanisms other than in-app purchase." — *3.1.1*
- **Bought currency must not expire.** "Any credits or in-game currencies purchased via in-app purchase may not expire, and you should make sure you have a restore mechanism for any restorable in-app purchases." — *3.1.1*
- **Gifts.** "Apps may enable gifting of items that are eligible for in-app purchase to others. Such gifts may only be refunded to the original purchaser and may not be exchanged." — *3.1.1*
- **Loot box odds.** "Apps offering "loot boxes" or other mechanisms that provide randomized virtual items for purchase must disclose the odds of receiving each type of item to customers prior to purchase." — *3.1.1*

## Durable principles
1. On iOS, owning an NFT may not unlock a feature. A paid unlock must use in-app purchase, and the app may not use its own mechanisms (the page names license keys, QR codes, cryptocurrencies and wallets) to unlock content.
2. The NFT sentence is about viewing and trading. It allows an app to show a player's own NFTs and to sell NFT services such as minting, listing and transferring through in-app purchase. Its condition is that NFT ownership does not unlock features or functionality within the app.
3. The odds rule attaches to randomised items "for purchase". Items earned by play are not within that wording, but the page does not say so. Treat that as an inference.
4. Credits or in-game currency bought by in-app purchase "may not expire", and the app needs "a restore mechanism for any restorable in-app purchases". The page does not say every consumable currency must be restorable. We would apply the no-expiry rule to any purchasable gem or credit in a Nexus app (our design).

## In the game
- **(a) Internal serial-numbered items, no blockchain.** We read these as ordinary in-app items (our reading). If they are sold for money, they must go through IAP. If they are earned in play or bought with earned in-game currency, we read no separate purchase rule as applying, but that is an inference: players reach them through the paid subscription, so Apple could treat them as bought (see 3.1.3(b) on multiplatform access). A database row is not a crypto wallet. (our design)
- **(b) On-chain NFTs.** Apple says apps "may use in-app purchase" to sell NFT services such as minting, listing and transferring, and may show a player's own NFTs. Under that sentence, NFT ownership may not unlock features such as the boots, uniform or tool inside the iOS app. We read that as removing the main reason to put the items on-chain (our reading). (our design: not recommended for iOS while this sentence stands)
- **(c) Earned rare "White Rabbit" finds.** No Apple rule against earned random drops is in 3.1.1. Its odds rule names randomised items "for purchase", and the page does not say whether drops reached through a paid subscription count. Treat that as unresolved and disclose the odds. Showing the drop rate anyway is cheap and matches [[aifs-loot-box-simulated-gambling-harms-review-2022]]. (our design)
- **Guard rule (our design):** no item the player can buy with real money may be a random draw, and no earned-only currency may be topped up with IAP. The aim is to stay clear of the chance-plus-money category in [[games-guidelines-2023-chance-definitions]]; whether it does is a question for the legal sign-off.
- **Not confirmed:** how a human reviewer treats a player-visible serial number or "rarity" label on an earned item.

## Links
- Source: [App Review Guidelines](https://developer.apple.com/app-store/review/guidelines/)
- Related: [[apple-app-review-guidelines-multiplatform-crypto-gambling]], [[google-play-blockchain-based-content-policy]], [[games-guidelines-2023-chance-definitions]], [[au-games-guidelines-2023-gambling-like-content]]

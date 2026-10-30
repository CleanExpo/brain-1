---
title: "Apple App Review Guidelines 3.1.2, 3.1.3(b), 3.1.5 and 5.3: subscriptions, multiplatform items, crypto, gambling"
slug: apple-app-review-guidelines-multiplatform-crypto-gambling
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
tags: [apple, app-store, multiplatform, cryptocurrency, gambling, subscriptions, cross-app-items]
status: draft
---
# Apple App Review Guidelines 3.1.2, 3.1.3(b), 3.1.5 and 5.3

> **Source:** Apple Inc. · platform rules · [App Review Guidelines](https://developer.apple.com/app-store/review/guidelines/) · retrieved 2026-10-23
> **Evidence grade:** A1 — rule-maker's own text, sections quoted below read in this session. Page footer: "Last Updated: October 16, 2026". Whether an earned-only item counts under 3.1.3(b) is not stated on the page.

## Why this matters
The founder wants items usable "across all Nexus apps", including iOS, web and other apps. We read rule 3.1.3(b) as the one relevant to items carried between platforms, and 3.1.5 and 5.3 as relevant if tokens or chance touch money (our reading). Research, not legal advice.

## Key claims
- **Multiplatform items.** "Apps that operate across multiple platforms may allow users to access content, subscriptions, or features they have acquired in your app on other platforms or your web site, including consumable items in multi-platform games, provided those items are also available as in-app purchases within the app." — *3.1.3(b)*
- **Subscription must give ongoing value on every device.** "If you offer an auto-renewable subscription, you must provide ongoing value to the customer, and the subscription period must last at least seven days and be available across all of the user's devices." — *3.1.2(a)*
- **Subscriptions can carry currency.** "Subscriptions may include consumable credits, gems, in-game currencies, etc., and you may offer subscriptions that include access to discounted consumable goods" — *3.1.2(a)*
- **Should not need extra tasks.** Subscription apps "should allow a user to get what they've paid for without performing additional tasks, such as posting on social media, uploading contacts, checking in to the app a certain number of times, etc." — *3.1.2(a)*
- **Crypto apps.** "(i) Wallets: Apps may facilitate virtual currency storage, provided they are offered by developers enrolled as an organization." "(iii) Exchanges: Apps may facilitate transactions or transmissions of cryptocurrency on an approved exchange, provided they are offered only in countries or regions where the app has appropriate licensing and permissions to provide a cryptocurrency exchange." — *3.1.5*
- **No task-reward crypto.** "(v) Cryptocurrency apps may not offer currency for completing tasks, such as downloading other apps, encouraging other users to download, posting to social networks, etc." — *3.1.5*
- **Real-money gaming.** "5.3.3 Apps may not use in-app purchase to purchase credit or currency for use in conjunction with real money gaming of any kind." — *5.3.3*
- **Licensed gambling only.** Real-money gaming apps "must have necessary licensing and permissions in the locations where the app is used, must be geo-restricted to those locations, and must be free on the App Store." — *5.3.4*

## Durable principles
1. The rule read is about access inside the iOS app to content acquired elsewhere. It does not address items travelling out of the iOS app. Items that start elsewhere face the condition "also available as in-app purchases within the app". The page does not say how that applies to items that cannot be bought at all.
2. If a Nexus web app can sell an item for money, the iOS app may need to offer the same item by IAP, or may need not to unlock it (our reading, not a confirmed Apple ruling).
3. Apple puts licensing and location duties on real money gaming (5.3.4) and on cryptocurrency exchanges (3.1.5(iii)). The page does not say which cash-out designs fall under those rules, so a cash-out needs its own check against both rules and against the law.

## In the game
- **(a) Internal serial-numbered items.** Earned in the iOS game and shown in the web app or other Nexus apps. 3.1.3(b) does not cover this outward direction, so it neither approves nor forbids it. Possibly lower-risk, not confirmed: make acquisition happen in the game, display elsewhere. (our design)
- **(b) On-chain NFTs.** A wallet inside the app may fall under 3.1.5(i) (virtual currency storage; developer enrolled as an organisation). A buy, sell or swap function may fall under the exchange limits in 3.1.5(iii). Whether 3.1.5 covers NFT wallets is not stated on the page. (our design: avoid in-app wallet)
- **(c) Earned rare finds.** Earn-only items may fall outside 3.1.3(b)'s IAP condition (our reading); the page does not confirm it. Ask Apple through App Review before building cross-app unlocks. (our design: Q for the first TestFlight review)
- **Nexus cross-app rule (our design):** let RestoreAssist, CARSI and NRPG apps show the player's cosmetics and badges, but do not let them unlock paid features. Display is the lower-risk side, but no Apple rule read here confirms it is allowed; this is an unconfirmed design reading. We read unlocks as the place Apple's rules are most likely to apply (our reading).

## Links
- Source: [App Review Guidelines](https://developer.apple.com/app-store/review/guidelines/)
- Related: [[apple-app-review-guidelines-3-1-1-nft-and-iap]], [[austrac-virtual-asset-designated-services]], [[google-play-real-money-gambling-policy]]

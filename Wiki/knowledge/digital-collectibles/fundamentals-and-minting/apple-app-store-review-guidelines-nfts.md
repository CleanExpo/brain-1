---
title: "Apple App Store Review Guidelines: rules on NFTs (3.1.1)"
slug: apple-app-store-review-guidelines-nfts
domain: digital-collectibles
subtopic: fundamentals-and-minting
source_type: platform-rules
institution: "Apple Inc."
authors: ["Apple Inc."]
url: "https://developer.apple.com/app-store/review/guidelines/"
published: "last updated 2026-10-16"
retrieved: 2026-10-23
evidence_grade: A1
jurisdiction: [global]
game: [regulation, business-rule, decision]
apprentice_year: 1
grounds: [restoration-world, restoreassist, carsi, nrpg]
tags: [app-store, nft, in-app-purchase, platform-rules, wallets, us-storefront-exception]
status: draft
---
# Apple App Store Review Guidelines: rules on NFTs (3.1.1)

> **Source:** Apple · platform rules · [App Store Review Guidelines](https://developer.apple.com/app-store/review/guidelines/) · retrieved 2026-10-23
> **Evidence grade:** A1 — the rule text from the platform owner, read in full. The page was read in two parts (characters 0 to 100,000, then the last 14,428). The last part has no NFT, cryptocurrency or blockchain text. Apple changes these rules; the page shows "Last Updated: October 16, 2026" and applies on the retrieval date only.

## Why this matters
The founder's goal is an App Store release. Apple's rule text bears on whether NFT-linked items can unlock anything inside an iOS app, so it may shape the design before any chain choice is made (our reading).

## Key claims
- Guideline 3.1.1, quoted: "Apps may use in-app purchase to sell and sell services related to non-fungible tokens (NFTs), such as minting, listing, and transferring."
- "Apps may allow users to view their own NFTs, provided that NFT ownership does not unlock features or functionality within the app."
- Paraphrased: apps may let users browse NFT collections owned by others. Outside the United States storefront, such apps may not include buttons, links or other calls to action that lead to purchasing other than in-app purchase.
- General rule in 3.1.1, paraphrased: unlocking features or functionality within the app requires in-app purchase. The app may not use its own unlock mechanisms; the guideline's list includes license keys, augmented reality markers, QR codes, cryptocurrencies and cryptocurrency wallets.
- 3.1.5 (Cryptocurrencies), paraphrased: item (i) allows virtual currency storage only in apps from developers enrolled as an organization; item (v) bars cryptocurrency apps from offering currency for completing tasks such as downloading other apps, encouraging downloads or posting to social networks.

## Durable principles
1. Guideline 3.1.1 says viewing your own NFTs is allowed provided ownership "does not unlock features or functionality within the app". Treating an item that is a row in our own database as a different case is our reading; it is unconfirmed with Apple and is a question for the legal sign-off.
2. The guideline says apps "may" use in-app purchase to sell NFT-related services such as minting, listing and transferring. Which sales must use it depends on the item, the storefront and other purchase-method rules, which were not all read here. Any in-app purchase fee rate was not on the pages read.
3. Rules on rewards for tasks apply to cryptocurrency apps. Whether a game that grants NFT-style items for play counts was not answered by the text read; ask Apple or a specialist before building.

## In the game
- **Design consequence (our design):** one path to test is that the "internal NFT" is a plain in-app item stored in our ledger, granted by playing, and no chain item or wallet unlocks anything on iOS. Chain items, if ever added, would be a viewable extra, not the thing that unlocks uniforms, boots or tools.
- **Cross-app use (our design):** "usable across all Nexus apps" through our ledger and our accounts may not conflict with the NFT text read, if ownership comes from our own account system and not from a token. Guideline 3.1.3(b) adds a condition for content acquired on other platforms; whether earned-only items meet it is not confirmed ([[apple-app-review-guidelines-multiplatform-crypto-gambling]]). This is our reading, not Apple's statement, and is a question for the legal sign-off.
- **Not checked:** Google Play's equivalent policy, and any Apple wording specific to games earning items. Both are open gaps.

## Links
- Source: [App Store Review Guidelines](https://developer.apple.com/app-store/review/guidelines/)
- Related: [[nist-ir-8202-blockchain-technology-overview]], [[erc-4337-eip-account-abstraction]], [[ethereum-org-security-scams-and-wallet-protection]]

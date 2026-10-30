---
title: "Google Play policy: Real-Money Gambling, Games, and Contests"
slug: google-play-real-money-gambling-policy
domain: digital-collectibles
subtopic: law-and-platform-rules
source_type: platform-rules
institution: "Google LLC, Play Console Help"
authors: ["Google LLC"]
url: "https://support.google.com/googleplay/android-developer/answer/9877032"
published: undated
retrieved: 2026-10-23
evidence_grade: A1
jurisdiction: [AU, global]
game: [regulation, business-rule, decision]
apprentice_year: 1
grounds: [restoration-world, restoreassist, carsi, nrpg]
tags: [google-play, gambling, prizes, loyalty-programs, in-app-items]
status: draft
---
# Google Play policy: Real-Money Gambling, Games, and Contests

> **Source:** Google LLC · platform rules · [Real-Money Gambling, Games, and Contests](https://support.google.com/googleplay/android-developer/answer/9877032) · retrieved 2026-10-23
> **Evidence grade:** A1 — rule-maker's own page, read this session (WebFetch and raw HTML). No revision date on the page. The page itself says its summaries are overviews and the full policy takes precedence.

## Why this matters
The default ban covers using real money, "including in-app items purchased with money", to obtain a prize of real world monetary value (Key claims). It may matter for any rare item that could be traded or cashed out (our reading). Research, not legal advice.

## Key claims
- **Default ban.** For apps that are not licensed gambling apps, "we don't allow content or services that enable or facilitate users' ability to wager, stake, or participate using real money (including in-app items purchased with money) to obtain a prize of real world monetary value."
- **Examples of violations include.** "Games that accept money in exchange for an opportunity to win a physical or monetary prize" and "Apps that accept or manage wagers, in-app currencies, winnings, or deposits in order to gamble for, or obtain a physical or monetary prize."
- **Licensed gambling apps.** Must "NOT be purchasable as a paid app on Google Play, nor use Google Play In-app Billing", must be "rated AO (Adult Only) or IARC equivalent", and must prevent under-age use.
- **Loyalty exception for games.** "Loyalty points or rewards with benefits, perks or rewards associated with a qualifying monetary transaction may only be awarded and redeemed on a fixed ratio basis" and "may not be wagered, awarded or exponentiated by game performance or chance-based outcomes."
- The page text does not mention loot boxes or NFTs. "Randomized reward systems" appears only in the rules for non-Game loyalty programs, which require disclosure of odds or selection method in the program's official terms. The NFT rule sits in the separate policy in [[google-play-blockchain-based-content-policy]].

## Durable principles
1. The policy covers gambling apps and also "Other Real-Money Games, Contests, and Tournament Apps". The second group is defined by paying in with real money to obtain "a prize of real world monetary value", and the quoted wording does not mention chance. We read chance as not required, so removing chance alone may not take a design outside the policy (our reading).
2. In-app items bought with money count as a way to pay in: users may not "wager, stake, or participate using real money (including in-app items purchased with money)". That is the stake side. The prize side is a separate test: "a prize of real world monetary value".
3. A prize that is only an in-game cosmetic may not be a "prize of real world monetary value" if it cannot be sold out of the game. The page does not define the term, so that is our reading.

## In the game
- **(a) Internal serial-numbered items.** May fall outside the policy if they cannot leave the game for money (our reading). (our design: no player-to-player cash sale, no marketplace that settles in money)
- **(b) On-chain NFTs.** A public chain may let third parties sell the item for money. The game would then have "in-app items" with real value, which may engage this policy and [[ato-non-fungible-tokens-guidance]] (our reading).
- **(c) Earned rare finds.** No money is staked on the find itself, but the $29 monthly subscription is a payment to take part. If a find could win a prize of real-world monetary value, the policy could be engaged. Keep finds free of cash value, and do not add paid "keys", "extra tries" or "boost" purchases to the hidden-find mechanic. (our design)
- **Sponsor prize idea (our design):** a real prize draw at a virtual booth needs its own legal check. This source does not cover trade-promotion law.

## Links
- Source: [Real-Money Gambling, Games, and Contests](https://support.google.com/googleplay/android-developer/answer/9877032)
- Related: [[google-play-blockchain-based-content-policy]], [[interactive-gambling-act-2001-gambling-service]], [[apple-app-review-guidelines-multiplatform-crypto-gambling]]

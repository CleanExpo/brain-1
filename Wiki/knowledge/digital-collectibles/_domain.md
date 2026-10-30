---
title: "Digital collectibles: domain scope"
domain: digital-collectibles
status: draft
retrieved: 2026-10-23
---

# Digital collectibles: domain scope

## Scope
What NFTs (non-fungible tokens: a blockchain record that one owner holds one numbered item) and other in-game collectibles are, what happened when games and brands used them, and what app stores and Australian law say about them. It serves the founder's idea of internal items for Restoration World (work uniforms, steel-cap boot upgrades, tools, rare hidden finds) usable across the Unite-Group Nexus apps. 47 notes in 3 subfolders, retrieved 2026-10-23. Every subfolder was written and reviewed against its sources; the review is not complete. Design ideas carry the label "our design". The legal notes are research, not legal or tax advice.

## Subfolders
- `fundamentals-and-minting/` (16 notes): token standards, minting, fees, file storage, private ledgers, rarity, wallet security.
- `games-and-brands/` (16): Axie Infinity, Ronin, Reddit, Starbucks, Nike, NBA Top Shot, Sorare, Ubisoft, Fortnite, Steam and Epic, Zelda's hidden Korok Seeds.
- `law-and-platform-rules/` (15): Apple, Google Play and Steam rules; ASIC, AUSTRAC, ATO; the Digital Assets Framework Act 2026; the 2023 games guidelines on chance; the Interactive Gambling Act; consumer and privacy law.

## Findings that cross subfolders
- **F1 An internal, serial-numbered item may do the job without a blockchain (our reading).** An NFT is a record that can point at the item, and the files behind it can die (fundamentals F1). A private ledger is a design to consider (fundamentals F2). Fortnite keeps its items account-bound and non-tradeable (games F7).
- **F2 The off-chain model may meet fewer store conditions (our reading).** Apple 3.1.1 lets an app show owned NFTs but says "NFT ownership does not unlock features or functionality within the app". Google allows blockchain content under its own policy. Steam lists blockchain apps that "issue or allow exchange of cryptocurrencies or NFTs" among content not to publish. Whether a database item avoids those conditions is a question for the legal sign-off, and the notes do not show it is the only design a store accepts (law F1, games F4).
- **F3 Real money buying a chance is the classification line; other regimes have their own tests (our reading).** Australian chance rules, as the law notes report them, turn on buying with real money (law F2). Separately, a cash-out or a game-run market could bring in AUSTRAC, gambling law, Google's real-money policy and tax, each on its own conditions; AUSTRAC also looks at use, issuer intent and function, the Interactive Gambling Act covers "anything else of value", and no cash-out does not by itself settle either (law F3). The brand programmes that sold tradeable items closed or shrank (games F1); only RTFKT has a recorded item price fall before its exit (games F2).
- **F4 Custody is where the recorded loss and the new duties are.** The Ronin bridge hack took 173,600 ETH and 25.5M USDC (games F3). Without a recovery mechanism, a lost plain-wallet key may leave the items unrecoverable (fundamentals F5). From 8 April 2027, holding digital tokens for others can be a regulated digital asset platform (law F5).
- **F5 Rare hidden finds may fit better when earned, not bought (our reading).** The law note reports that the classification regulator does not intend to capture chance rewards with no route from real money (law F2); whether that applies to our game is a question for the legal sign-off. Zelda's Korok Seeds are fixed-location rewards (games F7).
- **F6 Words carry risk.** "Rare", "limited" or "worth" claims, and any talk of earnings, need proof or must go (law F7).

## Reading for the founder (our design)
Internal items in our own database, with serial numbers, account-bound, earned in play, a published supply rule, no cash-out and no resale. That shape is our reading of the three subfolders, not a finding any one of them states. On-chain NFTs stay a later option and a founder decision. Bridging a ledger to a chain by lazy minting is a proposed design that needs technical support (hypothesis, not tested; fundamentals F2).

## Open gaps
Each subfolder's `_domain.md` lists its own gaps. The gaps that cut across the folder:
- No Australian regulator text on scarcity or "limited edition" claims was read; the ACCC site returned HTTP 403 to every automated route (law Q1).
- No live mint cost in dollars was fetched (fundamentals).
- Apple's practice for earned-only items and for serial-number or rarity labels is not on the page; ask App Review (law Q2).
- State and territory law on games of chance and trade promotions, NZ rules and game classification were not read (law Q4, Q5, Q9).
- No player survey on attitudes to tradeable items was found (games).
- The White Rabbit Hidden Gem game is the founder's idea; no source covers it and it is not yet defined.

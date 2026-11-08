---
title: "Steam Playtest (Steamworks Documentation)"
slug: steam-playtest-feature-guide
domain: game-development
subtopic: playtesting
source_type: guidance
institution: "Valve Corporation (Steamworks)"
authors: ["Valve Corporation"]
url: "https://partner.steamgames.com/doc/features/playtest"
published: undated
retrieved: 2026-10-22
evidence_grade: B2
jurisdiction: [AU, NZ]
game: [business-rule, decision, scenario]
apprentice_year: 2
grounds: [restoration-world]
tags: [playtest, steam-keys, feedback, wishlist, confidential-testing, beta]
status: draft
---
# Steam Playtest (Steamworks Documentation)

> **Source:** Valve Corporation · official platform documentation · [Steam Playtest](https://partner.steamgames.com/doc/features/playtest) · retrieved 2026-10-22
> **Evidence grade:** B2 — the platform owner's documentation on its own tool; reliable for how Steam works, silent on how to run a good test. Undated.

## Why this matters
A trade-training game needs testers who actually do the trade. This page shows how to run a gated test without touching reviews or wishlists, and where the limits are.

## Key claims
- Steam Playtest is a free feature that uses a separate "child" app ID associated with the main game, so testing does not interfere with the main game.
- Developers can gate access, admit as many or as few players as they need, and deactivate the playtest when they choose.
- Keys for a playtest are Standard Release keys only. The base game's Release State Override keys are normally limited to 2,500, while playtest keys can be requested in much larger quantities.
- Once a request goes beyond 50,000 keys, the page says the playtest is effectively an open beta and signups should open on the store page.
- It is not allowed to charge customers for access to a playtest.
- Friend Invites, which the page calls an experimental new way to invite players, let each player invite 1, 2 or 3 friends; invited friends must have been friends for at least 30 days, and growth can compound quickly.
- For limited playtests Steam picks testers at random from accounts that requested access, with optional country selection.
- Confidential tests of unannounced games are only as confidential as the least confidential tester; testers are not under NDAs by default, so the developer needs its own NDA solution.
- Feedback collection is up to the developer, for example a feedback button in the main menu linking to a forum, Discord or bug tracker.
- A playtest reset removes all participants and is not reversible.
- Jurisdiction note: a US platform; testing with Australian minors needs separate privacy care (see [[oaic-childrens-online-privacy-code]]).

## Durable principles
1. Decide what you want to learn before choosing who and how many to invite.
2. Random selection is not a trade-representative sample; recruit practitioners yourself.
3. Collect feedback where you can act on it.

## In the game
- **Practitioner test ladder (our design):** friends and family, then working restorers and property managers recruited directly, then a Steam Playtest for general players. Restorers are scored on whether the game's decisions match real practice. Build team, from the first vertical slice.
- **Telemetry questions (our design):** log where testers stall in a scenario and ask each tester one sheet of "what would a real restorer do differently". A scenario that experts reject is reworked before release.
- **Year-4 studio mechanic (our design):** the player decides between an open beta (fast data, spoiled reveal) and a small invite-only test (slow, safer).

## Links
- Source: [Steam Playtest](https://partner.steamgames.com/doc/features/playtest)
- Related: [[steam-direct-onboarding-and-fee]], [[oaic-childrens-online-privacy-code]], [[screen-australia-games-production-fund-guidelines]]

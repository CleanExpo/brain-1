---
title: "itch.io: Getting paid and open revenue sharing"
slug: itch-io-payments-and-revenue-share
domain: game-development
subtopic: platforms
source_type: guidance
institution: "itch.io"
authors: ["itch.io"]
url: "https://itch.io/docs/creators/payments"
published: undated
retrieved: 2026-10-22
evidence_grade: B2
jurisdiction: [AU, NZ]
game: [business-rule, decision]
apprentice_year: 4
grounds: [restoration-world]
tags: [itch-io, revenue-share, payment-fees, pay-what-you-want, web-games, pricing]
status: draft
---
# itch.io: Getting paid and open revenue sharing

> **Source:** itch.io · official creator documentation · [Getting paid](https://itch.io/docs/creators/payments) · retrieved 2026-10-22
> **Evidence grade:** B2 — the store's own documentation, reliable for its rules but undated and changeable.

## Why this matters
itch.io is the low-friction place to put a free demo or web build in front of testers and early buyers. It lets the seller set the platform's cut, which changes the maths of a small studio.

## Key claims
- itch.io uses third-party payment gateways, PayPal and Stripe, and says it never stores payment information on its servers.
- For most PayPal and most credit card transactions, a fee of $0.30 plus 2.9% applies per transaction.
- Under Open Revenue Sharing the seller chooses the share that goes to itch.io, from 0% to 100%; the example on the page uses a default of 10%.
- The page's worked example: a $10 sale at the 10% default, less $0.30 and 2.9%, leaves $8.41 to the seller.
- The page lists two payment modes: paid directly to the creator, or collected by itch.io and paid later through payouts.
- The page lists payout eligibility and review requirements, VAT support, currencies, a tax interview and tax withholding as topics; the detail under those headings was not read.
- The Pricing page (source: [Pricing](https://itch.io/docs/creators/pricing), opened the same day) says any price set is a minimum, buyers can pay more, and a buyer who pays becomes an owner while a free downloader does not.
- Jurisdiction note: itch.io is a US-based marketplace. Australian GST and consumer law obligations on the seller are not covered by the page.

## Durable principles
1. Net revenue is price minus platform share minus processor fee, so model all three.
2. A free or pay-what-you-want demo builds an audience; ownership rules decide what you can change later.
3. A marketplace is not a substitute for your own refund and tax compliance.

## In the game
- **Pricing sandbox (our design):** the studio-business track gives the player a $10 product and sliders for platform share and processor fee; the sale shows net revenue as in the $8.41 example. Year 4.
- **Demo channel (our design):** a free web or desktop demo of one scenario (for example the water-damage assessment) on itch.io feeds the early playtest funnel. Web delivery depends on the renderer limits in [[godot-exporting-for-the-web]].
- **Buyer-type split (our design):** consumer sales on itch.io or Steam; employer licences by invoice, outside any store.

## Links
- Source: [Getting paid](https://itch.io/docs/creators/payments)
- Related: [[steam-direct-onboarding-and-fee]], [[godot-exporting-for-the-web]], [[accc-sony-playstation-penalty-digital-games]], [[ijsg-business-models-serious-games]]

---
title: "App Store Review Guidelines (business and kids rules)"
slug: apple-app-review-guidelines-business-rules
domain: game-development
subtopic: platforms
source_type: guidance
institution: "Apple Inc."
authors: ["Apple Inc."]
url: "https://developer.apple.com/app-store/review/guidelines/"
published: undated
retrieved: 2026-10-22
evidence_grade: B2
jurisdiction: [AU, NZ]
game: [business-rule, decision, regulation]
apprentice_year: 4
grounds: [restoration-world, restoreassist]
tags: [app-store, in-app-purchase, enterprise-services, kids-category, mobile]
status: draft
---
# App Store Review Guidelines (business and kids rules)

> **Source:** Apple Inc. · platform rules · [App Store Review Guidelines](https://developer.apple.com/app-store/review/guidelines/) · retrieved 2026-10-22
> **Evidence grade:** B2 — the platform owner's rules, shown as last updated 16 October 2026 (no publication date given). Only sections 1.3, 3.1.1, 3.1.3(c) and 4.2 were read; the rest were not.

## Why this matters
If Restoration World reaches phones or tablets, Apple decides how it may sell content, whether an employer can buy seats, and what a kids-targeted app may collect.

## Key claims
- Section 3.1.1: to unlock features or functionality (subscriptions, in-game currencies, game levels, premium content, a full version) an app must use in-app purchase, and may not use its own mechanisms such as license keys or QR codes.
- Section 3.1.3(c) Enterprise Services: an app sold directly by the developer to organisations for their employees or students may let enterprise users access previously purchased content or subscriptions. Consumer, single-user or family sales must use in-app purchase.
- Section 1.3 Kids Category: apps must not include links out, purchasing opportunities or other distractions unless behind a parental gate.
- Kids Category apps may not send personally identifiable or device information to third parties, and should not include third-party analytics or advertising, with narrow exceptions.
- Section 1.3 also requires compliance with applicable privacy laws worldwide on collecting data from children online.
- Section 4.2 Minimum Functionality: an app should include features, content and UI beyond a repackaged website, and may be rejected if not useful, unique or "app-like".
- Jurisdiction note: a US company's private rules, not law. They apply to Australian and New Zealand developers who publish through the App Store.

## Durable principles
1. Platform rules are a second rulebook on top of the law.
2. Separate consumer purchase from enterprise purchase in the product, not just the invoice.
3. A wrapped website is not an app.

## In the game
- **Enterprise seat mechanic (our design):** employer licences are sold by invoice outside the app and used on mobile through section 3.1.3(c) access, while individual players buy inside the app. The studio-business track tests whether the player routes each buyer correctly. Year 4.
- **Kids and apprentices (our design):** if a mobile edition is aimed at young apprentices, strip third-party analytics and links out, or avoid the Kids Category and publish for general audiences with a minimal-data mode.
- **Open check:** Apple's commission and the Google Play equivalent were not read; they are open gaps.

## Links
- Source: [App Store Review Guidelines](https://developer.apple.com/app-store/review/guidelines/)
- Related: [[godot-exporting-for-the-web]], [[oaic-childrens-online-privacy-code]], [[australian-classification-classify-once]], [[accc-sony-playstation-penalty-digital-games]]

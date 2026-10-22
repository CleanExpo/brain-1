---
title: "WCAG 2.2 Understanding 3.3.8: Accessible Authentication (Minimum)"
slug: wcag-22-accessible-authentication-minimum
domain: game-development
subtopic: ux-accessibility
source_type: standard
institution: "World Wide Web Consortium (W3C)"
authors: ["W3C Web Accessibility Initiative"]
url: "https://www.w3.org/WAI/WCAG22/Understanding/accessible-authentication-minimum.html"
published: undated
retrieved: 2026-10-22
evidence_grade: A2
jurisdiction: [AU, NZ]
game: [regulation, business-rule, decision]
apprentice_year: 4
grounds: [restoration-world, carsi]
tags: [wcag-2-2, authentication, login, passkeys, cognitive-accessibility, 3-3-8]
status: draft
---
# WCAG 2.2 Understanding 3.3.8: Accessible Authentication (Minimum)

> **Source:** World Wide Web Consortium (W3C) · standard · [Understanding SC 3.3.8](https://www.w3.org/WAI/WCAG22/Understanding/accessible-authentication-minimum.html) · retrieved 2026-10-22
> **Evidence grade:** A2 — the standards body's explanatory document for a Level AA criterion; not the normative text.

## Why this matters
The game plans verified certificates and supplier accounts. If sign-in depends on memorising or retyping codes, some learners, including older tradespeople and people with dyslexia, are locked out.

## Key claims
- Success criterion 3.3.8 is Level AA.
- A login step may not depend on a cognitive function test, such as remembering a password, solving a puzzle or retyping a code, unless it offers an alternative, a helper mechanism, object recognition, or personal content.
- Page examples of passing methods include WebAuthn device sign-in (face, fingerprint or PIN), OAuth third-party login and a USB security key; accepted mechanisms include password managers and copy-and-paste.
- Blocking paste, or asking for only certain characters of a password, can fail the criterion; one-time codes must be pasteable or auto-fillable.
- Object recognition (pick the cars in a CAPTCHA) and personal content (pick an image you uploaded earlier) are allowed at AA only; the AAA version, 3.3.9, does not allow them.
- Multi-step logins, including recovery flows, must each have a path without a cognitive test.
- The criterion covers existing users signing in, not account creation.
- Jurisdiction note: international W3C document; no AU or NZ rule is stated on the page.

## Durable principles
1. Never block paste or password managers.
2. Prefer passkeys and device-based sign-in to puzzles.
3. Recovery flows count as login.

## In the game
- **Account and certificate wallet (year 4, build team):** sign-in supports passkeys and paste, with no CAPTCHA that is a transcription puzzle. (our design)
- **Supplier booth login in CleanExpo247:** exhibitors and buyers sign in with email link or passkey, and a code field accepts paste and auto-fill. (our design)
- **Upload verification step:** a player's certificate upload does not use a timed or memory challenge to prove identity. (our design)

## Links
- Source: [Understanding SC 3.3.8](https://www.w3.org/WAI/WCAG22/Understanding/accessible-authentication-minimum.html)
- Related: [[wcag-22-recommendation]], [[wcag-22-target-size-minimum]]

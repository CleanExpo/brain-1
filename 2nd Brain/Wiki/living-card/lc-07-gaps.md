---
title: "Living Card research 7 — gaps: what users praise, what breaks, what we're missing"
type: wiki
updated: 2026-10-23
tags: [living-card, business-card, gaps, recipient-experience, vcard, consent, accessibility, research]
---

# Living Card research 7 — gaps

Phill (23/10/2026): "find out and have a guess what we're missing". This page mines what owners and recipients say about Popl, Blinq, HiHello, Linq, V1CE, Mobilo, Tapt and Wave, plus browser and venue limits, and turns each gap into a concrete fix for the Living Card. White-hat only; Google policy and Australian law apply. Researched 23/10/2026. Companion to [[lc-01-digital-card-market]] (pricing and features) and [[lc-05-event-follow-up]] (follow-up sequence and Spam Act); this page does not repeat them.

Tags: `[VERIFIED: URL]` = fetched on 23/10/2026 and the page says it. `[INFERENCE]` names what it is drawn from. `[UNCONFIRMED]` = seen only in a search-engine snippet or not reopened at a primary source; the URL is a lead, not proof. Quotes are under 15 words. Recurrence counts are **only from the page fetched**, never extrapolated to the product. **Not legal advice.**

## Scope and what was not reached

- Fetched: Trustpilot pages for Popl (AU, page 9), Blinq (AU, page 3), V1CE, Mobilo, Linq; Apple App Store listings for Popl and HiHello; Blinq support and enrichment pages; OVOU help; OutSystems and Apple developer forums; WCAG 2.2; OAIC APP 3 guidelines; Integrate on venue Wi-Fi; an exhibitor-facts handout (NAA); ACS Information Age on subscription traps.
- **Not reached:** reddit.com (search tool refuses the domain), Hacker News (no threads surfaced), Google Play (404 on the Blinq listing), Tapt Trustpilot (404), Linq Trustpilot (0 reviews), G2, Capterra, GetApp, PFFC and Inman (all 403). Dot was not searched. So the recipient voice here is thin: it comes mostly from owner reviews, vendor help pages and developer forums, not from recipients themselves.
- App Store pages show only four reviews each, so they say little about complaints.

## Jobs people hire a card for

From the praise on the pages fetched [VERIFIED: https://au.trustpilot.com/review/blinq.me?page=3] [VERIFIED: https://au.trustpilot.com/review/popl.co?page=9] [VERIFIED: https://www.trustpilot.com/review/mobilocard.com]:
1. **Swap details fast at events.** "exchange contact information with several people in less time" (Blinq, 12/11/2025).
2. **Look modern and credible.** "creates immediate respect" (Blinq, 08/07/2026).
3. **Stop carrying paper.** "I don't have to fumble with business cards" (Popl).
4. **Get the leads in one place.** "All my leads go into one place." (Mobilo).
5. **Start a conversation.** "Definitely a conversation started" (Popl).

[INFERENCE: from the five themes] Owners hire the card for the moment of exchange and the after-show pile of leads. Nobody's praise mentions the recipient's experience a week later. That is the opening.

## The gaps

### G1. The contact doesn't land on Android (and takes too many steps everywhere)
- **Evidence.** A developer asked how to open a .vcf straight into Contacts from a mobile browser; it works in iOS Safari and Chrome, "no solution for Android yet" (13/06/2024); the only reply: "No way." [VERIFIED: https://www.outsystems.com/forums/discussion/97467/open-vcard-directly-from-browser-in-ios-and-android/] Popl's own iPhone steps are Save Contact, then View, then Done [UNCONFIRMED: https://support.popl.co/en/articles/8728463-how-do-they-save-my-information, snippet only]. HiHello's Android route needs the HiHello app and a sync switch (updated 06/06/2025) [VERIFIED: https://www.hihello.com/blog/add-hihello-contacts-to-android]. Trustpilot's AI summary for Blinq mentions "interface loops when adding contacts" but no visible review on the page fetched said it [VERIFIED: Blinq page 3]. A GetApp summary lists a "cumbersome contact saving process" [UNCONFIRMED: https://www.getapp.com/marketing-software/a/blinq-1/reviews/, 403].
- **Recurrence.** Present in vendor help for 2 of 8 brands checked and a developer forum; low in reviews fetched (likely because owners, not recipients, write reviews) [INFERENCE].
- **Our card today.** Hosted save does `location.href = KIT.id + ".vcf"` (card.html ~line 1006). On Android that is a download the recipient must find and open [INFERENCE: card.html + OutSystems thread].
- **Fix.** After the tap, detect the platform and show the next step in one line ("Android: tap the download, then Contacts"). Keep a visible "Copy number" and "Copy email" fallback (the card already has `contactText()`). Try the Web Share API with a `.vcf` File on Android so it can go straight to Contacts [UNCONFIRMED: needs a real Android test before shipping]. Count a save only when the recipient confirms "Saved", so the owner's numbers are honest.

### G2. No signal on the show floor = no card
- **Evidence.** Event connectivity is "expensive, inconsistent, and easy to overload"; teams should treat "unreliable connectivity as the default condition" (27/05/2016) [VERIFIED: https://www.integrate.com/?p=4488]. A Wave review on Capterra: the exchange was a hassle when the other phone lacked NFC [UNCONFIRMED: https://www.capterra.com/p/10014173/Wave-Digital-Business-Card/reviews/, 403]. Popl: "The tap works approximately 1/2 the time" (30/03/2023) [VERIFIED: Popl page 9].
- **Recurrence.** NFC reliability: 3 of about 19 negative Popl reviews on the page fetched. Venue Wi-Fi: every exhibitor-guidance source in the search said plan for it to fail [UNCONFIRMED: search snippets beyond Integrate].
- **Our card today.** The owner's copy works offline (PWA), but the recipient's phone still needs signal to load the URL in the QR or NFC tag [INFERENCE: card.html lines 892–894 encode a URL].
- **Fix.** Add an "offline save" QR on the owner's screen and lock-screen image that encodes the vCard itself (name, mobile, email, inbox link, one-line note; no photo, kept small). It saves with zero signal on the recipient's side. Keep the URL QR as the main one; offer the vCard QR as "No signal? Scan this one" [INFERENCE: vCard QR offline save is a standard pattern; test on iPhone and Android camera apps].

### G3. A week later the recipient can't remember who you were
- **Evidence.** Blinq's enrichment sells exactly this: "title, company, LinkedIn, a photo, and where you met" [VERIFIED: https://blinq.me/solutions/enrichment]. HiHello's App Store listing says it auto-tags contacts by event, and a reviewer praises "tags and notes" for follow-up [VERIFIED: https://apps.apple.com/app/id1378114205]. Blinq auto-tags leads captured in a campaign window to the event [VERIFIED: https://support.blinq.me/en/articles/76263-event-lead-capture-setup-guide]. LinkedIn's "how you met" notes moved to paid plans [UNCONFIRMED: https://www.lireo.com/linkedin-notes-remember-contacts/].
- **Recurrence.** Every major vendor checked (Blinq, HiHello, Popl) gives the **owner** event tags and notes; none fetched gives the **recipient** the same memory aid [INFERENCE: from pages fetched].
- **Our card today.** `vcard()` writes no PHOTO, and NOTE is a fixed `P.vcardNote` (card.html lines 511–523). The card already greets the recipient by name and event.
- **Fix.** Write the context into the saved contact: NOTE = "Met at [event], DD/MM/YYYY. [one line on what Phill does for them]". Add a small owner photo to the served `.vcf` (PHOTO, base64 JPEG). Caveat: iOS does not reliably import PHOTO even from its own exports (Apr 2026) [VERIFIED: https://developer.apple.com/forums/thread/822738], and Android may ignore it [UNCONFIRMED: Adobe community thread, snippet only], so the NOTE line is the dependable part. Test both.

### G4. Follow-up never happens, and the owner can't see it slipping
- **Evidence.** A widely shared exhibitor handout says "87% of tradeshow leads captured are never effectively followed up on", citing an Exhibit Surveys study [VERIFIED: https://www.naahq.org/sites/default/files/naa-documents/suppliers/7-Eye-Opening-Exhibiting-Facts.pdf]. The underlying study was not reached; the related "80%" figure has been disavowed by CEIR according to industry writers [UNCONFIRMED: https://alndata.com/is-your-company-wasting-trade-show-leads/]. Treat the numbers as industry lore. A 2010 Lynch/In4med survey reportedly found under 70% of exhibitors had a formal follow-up plan [UNCONFIRMED: search snippet].
- **Recurrence.** Present in every exhibitor-advice source surfaced [UNCONFIRMED: snippets].
- **Our card today.** The AI inbox drafts replies only when someone writes in. Nothing starts from the save itself [INFERENCE: brief + card.html].
- **Fix.** Make the save event the trigger: each confirmed save (or each personalised link opened) creates a "met" record with name, event and date, and the owner gets a same-day draft personal note to approve. Show a simple "people met / followed up" count on the owner screen. Only send to someone who has given their details and agreed (see G5); the sequence and Spam Act rules are in [[lc-05-event-follow-up]].

### G5. The exchange is one-way, and two-way tools skip the consent step
- **Evidence.** Blinq's lead-capture mode shows the recipient a form instead of the card: "they will receive your lead form to fill out"; the setup article does not mention a consent checkbox or privacy notice (that is "not found in that article", not proof Blinq has none) [VERIFIED: https://support.blinq.me/en/articles/76263-event-lead-capture-setup-guide]. Popl reviewers complain of marketing email "every time someone downloads my contact" (30/03/2023) and of failing to unsubscribe "a dozen times" (31/01/2023) [VERIFIED: Popl page 9]. Enrichment draws on "outside data providers" and the page never uses the word consent [VERIFIED: https://blinq.me/solutions/enrichment]. Under APP 3.6 an entity "must collect personal information about an individual only from the individual" unless that is unreasonable or impracticable [VERIFIED: https://www.oaic.gov.au/privacy/australian-privacy-principles/australian-privacy-principles-guidelines/chapter-3-app-3-collection-of-solicited-personal-information]. (The small-business exemption may apply to Unite Group, but not necessarily to every buyer of the product.)
- **Recurrence.** Unwanted email: 2 of about 19 negative Popl reviews on the page fetched.
- **Our card today.** The only way back is the AI inbox. A recipient can't leave "my name, my business, call me about X" in one tap [INFERENCE: brief].
- **Fix.** Add an optional "Swap details" step **after** the save, never in front of the card (Blinq's form-first mode adds friction to the recipient's first moment). Ask for three fields: name, mobile or email, and "what do you need?". Above the button, one plain line of purpose: "Phill will use this to follow up about what you asked. Nothing else." Add a separate, unticked box for news. Store the consent wording and a timestamp with the record. No third-party enrichment. Send nothing to the recipient's email unless they asked.

### G6. Sound and motion the recipient didn't ask for
- **Evidence.** WCAG 1.4.2: if audio "plays automatically for more than 3 seconds", users need a way to pause or stop it. Intent: "Individuals who use screen reading software can find it hard to hear" [VERIFIED: https://www.w3.org/WAI/WCAG22/Understanding/audio-control.html].
- **Recurrence.** No review fetched complained about card audio. This is a standards gap, not a review theme [INFERENCE].
- **Our card today.** The code comment says the generative score is "On by default ... starts on the visitor's first tap anywhere", with a mute button that remembers the choice (card.html lines 617–620). An older CSS comment says "off until the visitor taps it" (line 168). **Check:** does the first tap on "Save to my phone" also start music for a stranger on a noisy floor or in a quiet meeting? A mute button exists, so 1.4.2 is probably met [INFERENCE: lines 222–224, 617–620; not tested on a device].
- **Fix.** Start the score only when the visitor taps the sound button itself, not on any tap. Keep short effects quiet and off for `prefers-reduced-motion`. Make sure the video opener has a skip and captions if it has speech.

### G7. Details go stale after the save
- **Evidence.** OVOU: "Changes to your digital profile will not alter the information already saved directly on their phones" [VERIFIED: https://help.ovou.com/portal/en/kb/articles/will-my-profile-updates-reflect-in-others-saved-contacts]. A vendor's docs say the recipient must re-save the vCard [UNCONFIRMED: https://doc.ecardnfc.fr/en/docs/vcard, snippet].
- **Recurrence.** Structural to every vCard-based card; no vendor fetched solves it [INFERENCE].
- **Our card today.** The vCard includes up to two URL lines (card.html line 518).
- **Fix.** Make the first URL in the vCard the card itself, labelled so it reads "Latest details". When Phill's number or role changes, the AI inbox can draft a short "my details changed" note only for people who gave consent (G5). Do not promise "always up to date" in sales copy.

### G8. When the card is the product: billing traps destroy trust
- **Evidence.** Mobilo: TrustScore 3.1 from 309 reviews; on the page fetched, 11 of 12 negative reviews are about renewal or surprise charges, e.g. "I was automatically charged $180 for an annual subscription." (16/10/2026) [VERIFIED: https://www.trustpilot.com/review/mobilocard.com]. V1CE: charged after cancelling twice (09/10/2026) [VERIFIED: https://www.trustpilot.com/review/v1ce.co.uk]. Blinq: "charged three or four times within the same month" (08/07/2026) [VERIFIED: Blinq page 3]. Popl: "They offer no refunds or returns" (17/02/2023) [VERIFIED: Popl page 9]. Parliament passed a ban on subscription traps from 01/07/2027; JustAnswer was ordered to pay $10 million (article 08/07/2026) [VERIFIED: https://ia.acs.org.au/article/2026/justanswer-fined--10m-as-subscription-traps-banned.html].
- **Recurrence.** The most frequent complaint across the review pages fetched (Mobilo, V1CE, Blinq, Popl).
- **Fix (for the product sold to trades).** One-tap cancel online, a renewal reminder with the price, and a plain refund rule on the sales page. Make it a selling point: "Cancel in one tap. We remind you before we charge." (Synthex itself is internal; this applies to the card product's own sale.)

### G9. Recipients are wary of QR codes
- **Evidence.** CHOICE reports QR-code scams impersonating myGov and the ATO, and fake stickers over real codes overseas [UNCONFIRMED: https://www.choice.com.au/electronics-and-technology/phones/mobile-phones/articles/qr-code-scams, snippet only].
- **Fix.** Use a short, readable domain on the card and say it under the QR ("opens synthex.social/…" or the owner's own domain). Never ask for a login or payment after a scan. The first screen shows the owner's face and name so the recipient knows it is the person in front of them.

### Smaller items (one source each)
- **Scan their paper card back.** A HiHello reviewer wished to "scan a printed business card" [UNCONFIRMED: G2 snippet]. HiHello's listing now advertises an AI scanner [VERIFIED: https://apps.apple.com/app/id1378114205]. For our card, an owner-only "snap their card" that fills the G5 record would cover people who hand over paper. Use with consent; it is the owner's own record.
- **Hard-to-find settings.** "I don't know where to see the information for more options." (Blinq, 08/07/2026) [VERIFIED: Blinq page 3]. Keep owner tools on one screen.
- **Email signature breakage.** "HiHello seems to no longer work with mobile Apple Mail" (15/11/2024) [VERIFIED: HiHello App Store]. Not in our scope yet.

## What owners wish existed (synthesis)
[INFERENCE: from G1–G9] A card that (1) always lands in the other person's phone, even with no signal; (2) tells the other person, a week later, who you were and where you met; (3) starts the follow-up for you on the same day; (4) lets the other person share back in one step, with consent recorded; and (5) never surprises anyone with sound, spam or a charge.

## Sources (fetched 23/10/2026 unless marked snippet)
| # | URL | Used for |
|---|---|---|
| 1 | https://au.trustpilot.com/review/popl.co?page=9 | NFC reliability, unwanted email, refunds |
| 2 | https://au.trustpilot.com/review/blinq.me?page=3 | jobs, billing, findability |
| 3 | https://www.trustpilot.com/review/v1ce.co.uk | billing after cancel |
| 4 | https://www.trustpilot.com/review/mobilocard.com | billing traps, lead praise |
| 5 | https://www.trustpilot.com/review/linqapp.com | 0 reviews (scope) |
| 6 | https://apps.apple.com/app/id1503939262 | Popl App Store (4 reviews visible) |
| 7 | https://apps.apple.com/app/id1378114205 | HiHello notes, event tags, scanner |
| 8 | https://support.blinq.me/en/articles/76263-event-lead-capture-setup-guide | lead-capture mode, event tagging |
| 9 | https://blinq.me/solutions/enrichment | "where you met", enrichment, no consent wording |
| 10 | https://www.hihello.com/blog/add-hihello-contacts-to-android | Android save route |
| 11 | https://www.outsystems.com/forums/discussion/97467/open-vcard-directly-from-browser-in-ios-and-android/ | Android vCard limit |
| 12 | https://developer.apple.com/forums/thread/822738 | iOS PHOTO import |
| 13 | https://help.ovou.com/portal/en/kb/articles/will-my-profile-updates-reflect-in-others-saved-contacts | stale contacts |
| 14 | https://www.integrate.com/?p=4488 | venue connectivity |
| 15 | https://www.naahq.org/sites/default/files/naa-documents/suppliers/7-Eye-Opening-Exhibiting-Facts.pdf | 87% handout claim |
| 16 | https://www.w3.org/WAI/WCAG22/Understanding/audio-control.html | WCAG 1.4.2 |
| 17 | https://www.oaic.gov.au/privacy/australian-privacy-principles/australian-privacy-principles-guidelines/chapter-3-app-3-collection-of-solicited-personal-information | APP 3.6 |
| 18 | https://ia.acs.org.au/article/2026/justanswer-fined--10m-as-subscription-traps-banned.html | subscription trap ban |
| s1 | https://support.popl.co/en/articles/8728463-how-do-they-save-my-information | snippet: iPhone save steps |
| s2 | https://www.getapp.com/marketing-software/a/blinq-1/reviews/ | snippet (403) |
| s3 | https://www.capterra.com/p/10014173/Wave-Digital-Business-Card/reviews/ | snippet (403) |
| s4 | https://alndata.com/is-your-company-wasting-trade-show-leads/ | snippet: 80% disavowed |
| s5 | https://www.choice.com.au/electronics-and-technology/phones/mobile-phones/articles/qr-code-scams | snippet: QR scams |
| s6 | https://www.lireo.com/linkedin-notes-remember-contacts/ | snippet: LinkedIn notes paywalled |
| s7 | https://g2.com/products/hihello/reviews | snippet: paper-card scan wish |

18 fetched sources plus 7 snippet-only leads. Card code read: `business-card/card.html` at HEAD b5b8601 with uncommitted edits present.

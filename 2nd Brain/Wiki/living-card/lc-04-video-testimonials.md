---
title: "Living Card research 4 — video testimonials: conversion, phone capture, consent, publishing"
type: wiki
updated: 2026-10-23
tags: [living-card, video, testimonials, privacy, research]
---

# Living Card research 4 — video testimonials

Research for the living digital business card (Phill's showpiece, also sold to Australian restoration, cleaning, trades and training businesses). Lens: white hat only, play the game Google sets. Researched 23/10/2026. **Legal lines are a sourced map, not legal advice.**

Tags: `[VERIFIED: URL]` = fetched this session and the page says it. `[INFERENCE]` = reasoned from named verified material. `[UNCONFIRMED]` = not fetched or not stated by a source. ACCC, Wyzowl and Taylor & Francis pages refused WebFetch/curl (HTTP 403); both were read via the Exa fetch tool on 23/10/2026 and are marked VERIFIED on that basis.

## Summary

- Video testimonials have one direct experimental result in their favour: a 2006 study found audio/video testimonials made people rate a site and product more favourably than text/picture or no testimonials [VERIFIED: https://www.tandfonline.com/doi/abs/10.1080/10641734.2006.10505192]. A large 2021 PNAS study (political content, not testimonials) found video is more *believable* than text but only slightly more *persuasive* [VERIFIED: https://pmc.ncbi.nlm.nih.gov/articles/PMC8617416/]. Treat "video converts better" as plausible, modest, not proven for Australian trades [INFERENCE: from those two studies].
- The real length constraint is Google: Business Profile and Maps videos are capped at 30 seconds [VERIFIED: https://support.google.com/business/answer/6103862?hl=en; https://support.google.com/maps/answer/2622947?hl=en&co=GENIE.Platform%3DAndroid]. YouTube treats square/vertical uploads up to 3 minutes as Shorts [VERIFIED: https://support.google.com/youtube/answer/15424877?hl=en]. So: record a 60–90 s master, cut a ≤30 s version for Google [INFERENCE: from those limits].
- Self-serving review stars on your own LocalBusiness/Organization pages are ineligible for Google's star feature [VERIFIED: https://developers.google.com/search/docs/appearance/structured-data/review-snippet]. VideoObject markup on a proper watch page is the white-hat structured data that does apply [VERIFIED: https://developers.google.com/search/docs/appearance/structured-data/video].
- An identifiable face or voice is personal information; consent must be informed, voluntary, current and specific, and can be withdrawn at any time [VERIFIED: https://www.oaic.gov.au/privacy/privacy-guidance-for-organisations-and-government-agencies/handling-personal-information/what-is-personal-information; https://www.oaic.gov.au/privacy/australian-privacy-principles/australian-privacy-principles-guidelines/chapter-b-key-concepts].
- ACCC: reviews edited by someone else, undisclosed incentives, and business-drafted reviews mislead; Service Seeking paid $600,000 for letting businesses draft their own reviews [VERIFIED: https://www.accc.gov.au/business/advertising-and-promotions/online-reviews]. This directly constrains how the card's review flow may help a customer.

## Conversion evidence

| Finding | Limit | Tag |
|---|---|---|
| Audio/video testimonials: browsers rated site and product more favourably than text/picture or no testimonials | 2006, single lab study, paywalled methods (sample size not seen) | [VERIFIED: https://www.tandfonline.com/doi/abs/10.1080/10641734.2006.10505192] |
| Video raises belief an event occurred vs text; effect on attitudes and behavioural intentions "much smaller" | Political content, 7,609 US adults, not testimonials | [VERIFIED: https://pmc.ncbi.nlm.nih.gov/articles/PMC8617416/] |
| 85% of people say they have been convinced to buy by watching a video; 57% of video marketers make testimonial videos | Vendor survey (Wyzowl sells video), 266 respondents, late 2025, self-report | [VERIFIED: https://www.wyzowl.com/video-marketing-statistics/] |
| 63% would most like to learn about a product via a short video | Same Wyzowl caveats | [VERIFIED: https://www.wyzowl.com/video-marketing-statistics/] |
| "89% say video quality affects trust in a brand" | Seen only on secondary sites; not on the Wyzowl extract read | [UNCONFIRMED] |
| Purchase likelihood with five reviews is 270% greater than with none; peaks at 4.0–4.7 stars | 2017 e-commerce product data, reviews generally (not video) | [VERIFIED: https://spiegel.medill.northwestern.edu/how-online-reviews-influence-sales/] |
| 36% of consumers rank an appealing photo or video with a review as important | US, 1,002 adults, Feb 2026 | [VERIFIED: https://www.brightlocal.com/research/local-consumer-review-survey/] |
| 74% seek reviews from the last three months; 31% only use 4.5-star-plus businesses | Same BrightLocal caveats | [VERIFIED: https://www.brightlocal.com/research/local-consumer-review-survey/] |

Read-across: freshness and volume of genuine reviews matter more than polish; a steady trickle of short, real customer videos fits the evidence better than one produced hero video [INFERENCE: from BrightLocal recency and Spiegel volume findings]. Australian-specific video-testimonial data: none found in this search scope [UNCONFIRMED].

## Phone capture how-to + in-browser recording tech

### Shooting guidance (practitioner guidance — no source fetched)
All lines in this sub-section are [UNCONFIRMED — practitioner guidance]:
- Vertical (9:16) for Shorts/Reels; hold phone at eye level, subject a third from frame edge, face in window light, never backlit by a window.
- Audio beats picture: quiet room, phone within about 1 m, or a clip-on mic; turn off fans and radios.
- Length: 30–60 s spoken answer; one clean take beats a cut-up one.
- Prompts (open, not leading): "What was going on before you called us?", "What happened on the day?", "How are things now?", "Who would you tell about us and why?" Never script the words or the star rating.
- Show the work, not just the face: 5–10 s of the restored room or finished job (with the owner's permission) [INFERENCE: real job footage also feeds the owned real-image library rule in Synthex].

Format note: YouTube describes Shorts as vertical videos up to 3 minutes [VERIFIED: https://support.google.com/youtube/answer/12921536?hl=en].

### In-browser recording options for the card
1. **Native camera hand-off (simplest).** `<input type="file" accept="video/*" capture="user">` asks the phone to open the front camera; `environment` selects the rear camera [VERIFIED: https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/capture]. MDN: "not Baseline"; desktops "likely" get a normal file picker [VERIFIED: same URL]. Upside: the phone's own camera app does the encoding [INFERENCE].
2. **Live recorder in the page.** `getUserMedia()` prompts for permission and is available only in secure contexts (HTTPS) [VERIFIED: https://developer.mozilla.org/en-US/docs/Web/API/MediaDevices/getUserMedia]. Denial rejects with `NotAllowedError`, and the promise may never settle if the prompt is ignored [VERIFIED: same URL] — so the UI needs a timeout and a fallback to option 1 [INFERENCE]. `MediaRecorder` records the stream; `isTypeSupported()` reports which MIME types the browser supports and bit-rate options can be set [VERIFIED: https://developer.mozilla.org/en-US/docs/Web/API/MediaRecorder]. Probe `video/mp4` then `video/webm` rather than assuming a container [INFERENCE: from isTypeSupported; per-browser support not fetched].

### File size
- Size ≈ bitrate × seconds. At 2.5 Mbps video + 128 kbps audio: 30 s ≈ 10 MB, 90 s ≈ 30 MB [INFERENCE: arithmetic, assumed bitrate]. Native phone camera files at 4K/1080p 60fps run far larger [UNCONFIRMED].
- Google Business Profile accepts up to 75 MB, 30 s, 720p or higher [VERIFIED: https://support.google.com/business/answer/6103862?hl=en]. So cap recorder bitrate, cap duration, and use resumable/chunked upload on mobile data [INFERENCE].

## Consent & Australian privacy basics (not legal advice)

- Personal information = "information or an opinion about an identified individual" or reasonably identifiable one; it covers "images (especially photos) and sounds" [VERIFIED: https://www.oaic.gov.au/privacy/privacy-guidance-for-organisations-and-government-agencies/handling-personal-information/what-is-personal-information]. A close-up talking-head video is therefore personal information [INFERENCE: from that page's close-vs-distant photo example and voice-recording line].
- Health context: OAIC treats patient images as personal information and those collected for a health service as sensitive information [VERIFIED: https://www.oaic.gov.au/privacy/privacy-guidance-for-organisations-and-government-agencies/health-service-providers/taking-photos-of-patients]. Restoration jobs can show mould illness, injuries or home interiors — keep those out of frame [INFERENCE].
- APP 5: notify at or before collection, or as soon as practicable after; tell identity, purposes, usual disclosures, overseas recipients, access and complaints [VERIFIED: https://www.oaic.gov.au/privacy/australian-privacy-principles/australian-privacy-principles-guidelines/chapter-5-app-5-notification-of-the-collection-of-personal-information].
- APP 6: use or disclose only for the purpose collected "unless an exception applies" (consent is one) [VERIFIED: https://www.oaic.gov.au/privacy/australian-privacy-principles/australian-privacy-principles-guidelines/chapter-6-app-6-use-or-disclosure-of-personal-information]. So name each channel (Google, YouTube, website, card, paid ads) separately [INFERENCE].
- Consent elements: adequately informed, voluntary, current and specific, capacity; "may withdraw their consent at any time" [VERIFIED: https://www.oaic.gov.au/privacy/australian-privacy-principles/australian-privacy-principles-guidelines/chapter-b-key-concepts].
- Minors: no fixed age; an entity may presume 15+ has capacity [VERIFIED: same Chapter B URL]; under 15 therefore cannot be presumed to consent alone [INFERENCE: from the 15+ presumption]. Practical rule: no under-18s in testimonial video without a parent/guardian release, none under 15 on their own consent [INFERENCE: conservative reading of Chapter B].
- Small-business exemption and the statutory privacy tort: see existing vault source [[sfc-v1-au-privacy-spam-acl-obligations-2026-10-22]] (build to the APPs regardless of turnover).
- Queensland Invasion of Privacy Act 1971: s 43(1) offence to record a private conversation with a listening device; s 43(2)(a) excepts a party to the conversation; s 45(1) restricts a party later publishing that recording [VERIFIED: https://www.legislation.qld.gov.au/view/whole/html/inforce/current/act-1971-050]. "Private conversation" excludes words where a person "ought reasonably to expect" recording [VERIFIED: same URL]. A customer knowingly speaking to camera is therefore not a private conversation [INFERENCE: from the s 4 definition]. Do not covertly record site chats with customers and repurpose them — s 45 risk [INFERENCE]. The s 45 exceptions list was not read [UNCONFIRMED].
- ACCC: reviews mislead if written by people paid by the business without disclosure, by someone who has not used the service, or "edited or changed by someone else after being created"; incentives must apply regardless of sentiment and be "clearly disclosed"; suppressing or editing negative reviews misleads (HealthEngine $2.9m) [VERIFIED: https://www.accc.gov.au/business/advertising-and-promotions/online-reviews].
- ACL s 18 / s 29 text not fetched (legislation.gov.au returned TOC only; AustLII 403) [UNCONFIRMED].

### Minimal consent checklist (for the card's capture screen)
1. Who is collecting (business legal name/ABN) and contact [VERIFIED basis: APP 5 URL above].
2. Purpose and each place it may appear, as separate tick boxes: Google review/Profile, YouTube, business website, the card, paid ads [INFERENCE: APP 6 specific consent].
3. Overseas hosting disclosed (Google/YouTube servers) [INFERENCE: APP 5 overseas-recipient matter].
4. Statement that it is the customer's own words, unedited except trimming for length, with no rating or wording suggested [INFERENCE: ACCC editing line].
5. Any incentive stated, and that it applies whatever they say [VERIFIED basis: ACCC URL].
6. Age check: 18+ or guardian co-signs; no children in frame without guardian release [INFERENCE: Chapter B].
7. How to withdraw (one link/email), and what happens: business takes it down from surfaces it controls; a Google review is the customer's own to delete [INFERENCE: Chapter B withdrawal + Google reviews are user content].
8. Timestamped record of consent stored with the file [INFERENCE: evidence of informed, current consent].

## Where to publish

**Google.** Business Profile video: up to 30 s, up to 75 MB, 720p+ [VERIFIED: https://support.google.com/business/answer/6103862?hl=en]. Maps contributions: photos and videos up to 30 s [VERIFIED: https://support.google.com/maps/answer/2622947?hl=en&co=GENIE.Platform%3DAndroid]. Reviews can carry photos; after posting a reviewer can change "the rating and pictures" [VERIFIED: https://support.google.com/maps/answer/6230175?hl=en]. Whether a video can be attached *inside* a written review was not confirmed by any Google page read [UNCONFIRMED]. Customers (not the business) must upload their own review media; the card can only open Google's review form [INFERENCE: ACCC Service Seeking case + reviews must be genuine].

**YouTube.** Square or vertical uploads up to 3 minutes count as Shorts (standard channels, after 15/10/2024) [VERIFIED: https://support.google.com/youtube/answer/15424877?hl=en]. Horizontal or longer = normal video, better for a website watch page and search [INFERENCE].

**Website.** VideoObject required properties: `name`, `thumbnailUrl`, `uploadDate` [VERIFIED: https://developers.google.com/search/docs/appearance/structured-data/video]. A watch page's "main purpose is to show users a single video" [VERIFIED: https://developers.google.com/search/docs/appearance/video]. Google "may index the video both on your web page and on the third-party platform" for YouTube embeds [VERIFIED: same URL]. The 30 s minimum applies to Clip/SeekToAction key moments only, not base VideoObject [VERIFIED: structured-data/video URL]. Review stars: if "the entity that's being reviewed controls the reviews about itself", LocalBusiness/Organization pages are ineligible for star review feature [VERIFIED: https://developers.google.com/search/docs/appearance/structured-data/review-snippet]. Marking up anyway risks a structured-data manual action [INFERENCE: from Google's guideline framing; manual-action page not fetched].

## Tactic classification

| Tactic | Verdict | Harm / why | Source |
|---|---|---|---|
| Customer posts own photo/video to their Google review or Maps (≤30 s) | WORKS (photos) / UNPROVEN (video inside review) | Photos in reviews confirmed; video-in-review not confirmed; Maps video ≤30 s confirmed | support.google.com/maps/answer/6230175; /2622947 |
| Testimonial videos on own site with self-serving Review/AggregateRating stars (LocalBusiness) | HARMS | Ineligible for stars; wasted markup; manual-action risk [INFERENCE] | developers.google.com/.../review-snippet |
| Edited testimonials (changing meaning, cutting negatives) | HARMS | ACCC: reviews "edited or changed by someone else" mislead; HealthEngine $2.9m | accc.gov.au/.../online-reviews |
| Trim-only edits for length, meaning intact, disclosed | UNPROVEN | ACCC page does not carve out trimming; keep raw original on file | [INFERENCE] |
| Incentivised testimonials, undisclosed | HARMS | ACCC: must be clearly disclosed and sentiment-neutral; Google: "Don't include fake or undisclosed incentivized reviews" | accc.gov.au/.../online-reviews; review-snippet |
| Business drafts the review for the customer | HARMS | Service Seeking $600,000 penalty | accc.gov.au/.../online-reviews |
| YouTube Shorts (vertical ≤3 min) | WORKS (as distribution) / UNPROVEN (as conversion) | Format confirmed; no data seen on Shorts testimonials converting for local trades | support.google.com/youtube/answer/15424877 |
| VideoObject markup on a dedicated watch page | WORKS (eligibility) | Required props verified; rich result not guaranteed [INFERENCE] | developers.google.com/.../video |
| Covertly recording on-site chats and posting them | HARMS | Qld IPA s 45 publication offence risk; APP consent | legislation.qld.gov.au act-1971-050 |

## Buildable ideas

1. **Record once, publish three ways.** Card recorder (getUserMedia + MediaRecorder, fallback to `capture` input) takes a 60–90 s master; Synthex auto-cuts a ≤30 s Google-ready version (≤75 MB, 720p+) and a vertical Short; full version goes to a website watch page with VideoObject (name, thumbnailUrl, uploadDate) and no self-serving stars.
2. **Consent-first capture screen.** The 8-point checklist above as per-channel tick boxes, age gate, incentive disclosure, timestamped consent record bound to the file, and a one-tap withdraw link that takes the video down everywhere the business controls.
3. **Genuine-review guardrails as a product feature.** The card never pre-fills review text or rating, never gates the Google link on sentiment, offers any incentive to everyone and labels it, and keeps raw originals so trim-only edits are provable — sold as "ACCC-safe reviews" to trades clients.

## Sources

| URL | Publisher | Tier | Accessed |
|---|---|---|---|
| https://developers.google.com/search/docs/appearance/structured-data/review-snippet | Google Search Central | 1 | 23/10/2026 |
| https://developers.google.com/search/docs/appearance/structured-data/video | Google Search Central | 1 | 23/10/2026 |
| https://developers.google.com/search/docs/appearance/video | Google Search Central | 1 | 23/10/2026 |
| https://support.google.com/business/answer/6103862?hl=en | Google Business Profile Help | 1 | 23/10/2026 |
| https://support.google.com/maps/answer/2622947?hl=en&co=GENIE.Platform%3DAndroid | Google Maps Help | 1 | 23/10/2026 |
| https://support.google.com/maps/answer/6230175?hl=en | Google Maps Help | 1 | 23/10/2026 |
| https://support.google.com/youtube/answer/15424877?hl=en | YouTube Help | 1 | 23/10/2026 |
| https://support.google.com/youtube/answer/12921536?hl=en | YouTube Help | 1 | 23/10/2026 |
| https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/capture | MDN | 1 | 23/10/2026 |
| https://developer.mozilla.org/en-US/docs/Web/API/MediaRecorder | MDN | 1 | 23/10/2026 |
| https://developer.mozilla.org/en-US/docs/Web/API/MediaDevices/getUserMedia | MDN | 1 | 23/10/2026 |
| https://www.oaic.gov.au/privacy/privacy-guidance-for-organisations-and-government-agencies/handling-personal-information/what-is-personal-information | OAIC | 1 | 23/10/2026 |
| https://www.oaic.gov.au/privacy/privacy-guidance-for-organisations-and-government-agencies/health-service-providers/taking-photos-of-patients | OAIC | 1 | 23/10/2026 |
| https://www.oaic.gov.au/privacy/australian-privacy-principles/australian-privacy-principles-guidelines/chapter-b-key-concepts | OAIC | 1 | 23/10/2026 |
| https://www.oaic.gov.au/privacy/australian-privacy-principles/australian-privacy-principles-guidelines/chapter-5-app-5-notification-of-the-collection-of-personal-information | OAIC | 1 | 23/10/2026 |
| https://www.oaic.gov.au/privacy/australian-privacy-principles/australian-privacy-principles-guidelines/chapter-6-app-6-use-or-disclosure-of-personal-information | OAIC | 1 | 23/10/2026 |
| https://www.legislation.qld.gov.au/view/whole/html/inforce/current/act-1971-050 | Queensland Government | 1 | 23/10/2026 |
| https://www.accc.gov.au/business/advertising-and-promotions/online-reviews | ACCC (via Exa fetch) | 1 | 23/10/2026 |
| https://pmc.ncbi.nlm.nih.gov/articles/PMC8617416/ | PNAS (PMC mirror) | 1 | 23/10/2026 |
| https://www.tandfonline.com/doi/abs/10.1080/10641734.2006.10505192 | J. Current Issues & Research in Advertising (abstract, via Exa) | 2 | 23/10/2026 |
| https://spiegel.medill.northwestern.edu/how-online-reviews-influence-sales/ | Spiegel Research Center | 2 | 23/10/2026 |
| https://www.brightlocal.com/research/local-consumer-review-survey/ | BrightLocal | 3 (vendor survey) | 23/10/2026 |
| https://www.wyzowl.com/video-marketing-statistics/ | Wyzowl (via Exa) | 3 (vendor survey) | 23/10/2026 |
| Sources/sfc-v1-au-privacy-spam-acl-obligations-2026-10-22.md | Vault (OAIC/ACMA/ACCC) | vault | 23/10/2026 |

## Claims ledger (VERIFIED)

| Claim | URL | Quote (≤15 words) |
|---|---|---|
| Self-serving LocalBusiness stars ineligible | developers.google.com/.../review-snippet | "the entity that's being reviewed controls the reviews about itself" |
| Undisclosed incentives banned in markup | same | "Don't include fake or undisclosed incentivized reviews on your page" |
| VideoObject required props | developers.google.com/.../structured-data/video | "The date and time the video was first published, in ISO 8601 format" |
| Watch page definition | developers.google.com/.../appearance/video | "A watch page's main purpose is to show users a single video." |
| GBP video limits | support.google.com/business/answer/6103862 | "Up to 30 seconds long" … "Up to 75 MB" … "720p or higher" |
| Maps video length | support.google.com/maps/answer/2622947 | "share your favorite photos and videos up to 30 seconds long" |
| Shorts up to 3 min | support.google.com/youtube/answer/15424877 | "square or vertical aspect ratio up to three minutes in length" |
| capture attribute | developer.mozilla.org/.../capture | "The user-facing camera and/or microphone should be used." |
| getUserMedia HTTPS | developer.mozilla.org/.../getUserMedia | "available only in secure contexts (HTTPS)" |
| Images are personal information | oaic.gov.au/.../what-is-personal-information | "such as images (especially photos) and sounds" |
| Withdraw consent | oaic.gov.au/.../chapter-b-key-concepts | "An individual may withdraw their consent at any time." |
| Age 15 presumption | same | "may presume that an individual aged 15 or over has capacity to consent" |
| APP 5 timing | oaic.gov.au/.../chapter-5 | "at or before the time an APP entity collects" |
| APP 6 purpose limit | oaic.gov.au/.../chapter-6 | "unless an exception applies" |
| Qld party exception | legislation.qld.gov.au act-1971-050 | "where the person using the listening device is a party" |
| Not private if recording expected | same | "ought reasonably to expect the words may be overheard, recorded" |
| ACCC edited reviews mislead | accc.gov.au/.../online-reviews | "edited or changed by someone else after being created" |
| ACCC incentives disclosed | same | "clearly disclosed so consumers know the review was incentivised" |
| Service Seeking penalty | same | "ordered Service Seeking pay $600,000 in penalties" |
| Video testimonials rated higher | tandfonline Appiah 2006 | "rate the product more favorably when the site contained audio / video testimonials" |
| Video believability vs persuasion | pmc PMC8617416 | "the impact on attitudes and behavioral intentions is much smaller" |
| Wyzowl purchase stat | wyzowl.com/video-marketing-statistics | "85% of people have been convinced to buy by watching a video" |
| Spiegel 270% | spiegel.medill.northwestern.edu | "purchase likelihood for a product with five reviews is 270% greater" |
| BrightLocal 4.5 stars | brightlocal.com/research/local-consumer-review-survey | "31% of consumers will only use a business with 4.5 stars" |

## Fetch failures
wyzowl.com (WebFetch/curl 403, Cloudflare; read via Exa) · accc.gov.au testimonials-and-online-reviews (403; Exa: not found) — online-reviews page read via Exa · tandfonline (403; Exa ok) · pnas.org (403; PMC mirror ok) · austlii ACL Sch 2 (403) · OAIC "photos-and-videos" URL (404) · legislation.gov.au C2010A00113 (wrong Act) and C2004A00109 (TOC only, ACL text not reached).

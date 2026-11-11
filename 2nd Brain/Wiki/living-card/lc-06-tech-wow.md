---
title: "Living Card research 6 — technical wow that works in a phone browser today"
type: wiki
updated: 2026-10-23
tags: [living-card, business-card, webar, wallet, haptics, web-apis, privacy, research]
---

# Living Card research 6 — technical wow that works in a phone browser today

Phill's brief (23/10/2026): "deliver something on this card that no one's ever seen before". This page checks which platform features can do that **today**, in iOS Safari and Android Chrome or with zero-install platform features, without breaking Google policy or Australian law (ACL, Privacy Act, Spam Act). Researched 23/10/2026.

What the card already does, so it is not re-proposed here: QR/NFC/link opening with no app, the glass-crack opener and branded video, greeting by `?to=&at=`, one "Save to my phone" vCard button, sound synthesised in code, the white rabbit gift, the review wheel, owner tools (bouncing QR, lock-screen QR wallpaper, Web NFC sticker writing, home-screen app with offline mode) and the AI inbox. The Wallet pass and NameDrop basics are in [[lc-01-digital-card-market]]; this page only adds what lc-01 does not cover.

Tags: `[VERIFIED: url, date accessed]` = fetched this session and the page says it. `[INFERENCE]` names what it is drawn from. `[UNCONFIRMED]` = from a search snippet, secondary source or memory, not reopened at a primary source. **Legal and privacy lines are a sourced map, not legal advice.**

**Browser-support source.** Support versions below come from MDN's compiled browser-compat-data (BCD) package, version 8.1.7, timestamp 22/10/2026, read with a script. It is MDN's data, not the vendors' own statement. caniuse.com could not be reached (DNS failure). Cited as `BCD` = [VERIFIED: https://unpkg.com/@mdn/browser-compat-data/data.json v8.1.7, 23/10/2026].

## Summary

- **The tightest test is "works on both iOS Safari and Android Chrome with no paid account and no app".** That test removes App Clips (paid Apple program, built inside a full app), Android Instant Apps (shut down December 2025), Web Share Target (no iOS), Chrome's built-in AI (desktop only), WebXR (no iOS), Web NFC reading (Android only) and NFC Wallet passes (Apple entitlement). [INFERENCE: from the rows below]
- **What survives and still feels new:** a real 3D scan of Phill or his kit standing in the recipient's room (AR Quick Look on iPhone, Scene Viewer on Android, one `<model-viewer>` tag); tilt-to-life glass parallax; spatial (HRTF) sound that moves with the tilt; a live "people holding this card right now" count; a haptic thud when the glass cracks (reliable on Android, best-effort on iPhone); a talking card. [INFERENCE: from the rows below]
- **AR business cards already exist as a product** (ARLOOPA sells them, "No app required"), so AR alone is not "never seen". The new part would be a life-size real scan of the person plus a Save-contact banner inside the AR view. [VERIFIED: https://studio.arloopa.com/ar-business-cards, 23/10/2026] [INFERENCE: novelty judgement]
- **Privacy rule of thumb:** motion sensors, sound and AR run on the phone and send nothing back unless we code it. Microphone, camera, location and presence are the risky ones. OAIC says device location is personal information and voice and face biometrics are personal information, with "some aspects" of biometrics being sensitive information. [VERIFIED: https://www.oaic.gov.au/privacy/your-privacy-rights/your-personal-information/what-is-personal-information, 23/10/2026]

## Support matrix

| Feature | iOS Safari | Android Chrome | Paid account / cost | Privacy (AU) | Seen on a business card? | Verdict |
|---|---|---|---|---|---|---|
| Apple App Clips | Yes, but built as a target inside a full app | No | Apple Developer Program, "$99 annual membership" (currency not stated on page) | Normal app privacy duties | Rare [UNCONFIRMED] | KILL for this card |
| Android Instant Apps | n/a | **Shut down** from December 2025 | n/a | n/a | n/a | KILL |
| Apple Wallet pass (extends lc-01) | Yes, added from web or email, no app | n/a | Apple program fee; pass must be signed with an Apple-issued certificate | Pass relevance is matched on the phone [INFERENCE] | Yes, competitors include static passes (lc-01) | KEEP as event-aware layer |
| Google Wallet Generic pass | Not checked [UNCONFIRMED] | Yes, "Save to Google Wallet" link | Issuer onboarding; cost not stated [UNCONFIRMED] | Needs a signed-in Google identity | Yes (lc-01) | KEEP with Apple pass |
| NFC Wallet pass | Needs Apple NFC/VAS entitlement | Smart Tap [UNCONFIRMED] | Entitlement request is behind Apple login; vendor reports say selective [UNCONFIRMED] | Low | Rare | KILL for now |
| Contact Poster / NameDrop | The person sets their own poster; a website cannot | No | Free | Sharing is the sender's choice | n/a | Use as a tip, not a feature |
| AR Quick Look (USDZ) | Yes, iOS 12+ | n/a | Free | Nothing leaves the phone [INFERENCE] | AR cards exist (ARLOOPA) | KEEP |
| Scene Viewer (glTF/glb) | n/a | Yes, ARCore phones, Android 7+ | Free | As above | As above | KEEP |
| WebXR | **No** | Yes (Chrome Android 79+) | Free | Camera use | Some WebAR cards | Android-only extra |
| Device motion / orientation (parallax) | Yes; iOS 14.5+ needs a permission call from a tap | Yes | Free | Motion data stays on the phone unless sent [INFERENCE] | Uncommon [UNCONFIRMED] | KEEP |
| Haptics (Vibration API) | **No** `navigator.vibrate`; switch-control workaround is best effort | Yes, needs a user gesture since Chrome 60 | Free | None | Rare [UNCONFIRMED] | KEEP, Android-first |
| Web Share Target | **No** | Yes, installed web app only | Free | Shared content arrives at our server | No | KILL (no iOS) |
| Web Speech: talking (`speechSynthesis`) | Yes (iOS 7+) | Yes | Free | None | Rare [UNCONFIRMED] | KEEP |
| Web Speech: listening (`SpeechRecognition`) | Yes, `webkit` prefix, iOS 14.5+ | Yes: unprefixed since Chrome 139, `webkit`-prefixed since 33 | Free | Audio goes to a server by default | Rare | MAYBE, with typed fallback |
| On-device AI: Chrome built-in AI | **No** | **No** (desktop only) | Free | On device | No | KILL for phones |
| On-device AI: WebGPU | Yes, Safari 26 | Yes, Chrome Android 121+ | Free | On device | No | Not needed; too heavy for a card |
| Live presence ("who else has this card") | Yes (WebSocket) | Yes | Supabase (already in the stack) | Show counts only; never other people's names | Not searched [UNCONFIRMED] | KEEP |
| Audio-reactive visuals / spatial audio | Yes (`PannerNode` iOS 6+) | Yes | Free | None, if no microphone | Not searched [UNCONFIRMED] | KEEP |
| Camera interactions (`getUserMedia`) | Yes (iOS 11+) | Yes | Free | Camera; face data can be biometric | WebAR cards use it | MAYBE, low priority |
| QR art codes | Any camera app | Any | Free | None | QR art exists generally [UNCONFIRMED] | KEEP, with real-photo rule |
| Screen Wake Lock (support act) | Yes, iOS 18.4+ | Yes | Free | None | n/a | Use for owner QR screen |

Sources for each row are below.

## Details by feature

### App Clips and Instant Apps: not for this card

- Apple: "An App Clip is a lightweight version of your app that offers access to some of the app's functionality." Setup steps say to "add an App Clip target and share code between your App Clip and full app" and "Archive the full app for your App Clip". [VERIFIED: https://developer.apple.com/tutorials/data/documentation/appclip.json, 23/10/2026]
- Size: an App Clip of 17 MB was rejected with "maximum allowable size of 15 MB after app thinning"; Apple's article allows 50 MB only for digital-only invocations, and the poster says Apple told him the minimum is iOS 17, not 16.4. [VERIFIED: https://developer.apple.com/forums/thread/740061, 23/10/2026]
- The Apple Developer Program page shows "$99 annual membership". [VERIFIED: https://developer.apple.com/programs/, 23/10/2026] Certificates, Identifiers & Profiles and App Store Connect need program membership. [VERIFIED: https://developer.apple.com/support/compare-memberships/, 23/10/2026]
- Google: "Starting December 2025, Instant Apps cannot be published through Google Play, and all Google Play services Instant APIs will no longer work." [VERIFIED: https://developer.android.com/topic/google-play-instant, 23/10/2026]
- **Verdict:** App Clips mean building and maintaining a native iOS app for an iPhone-only feature. The web card already opens instantly from QR and NFC. Not worth it. [INFERENCE]

### Wallet passes: what lc-01 does not cover

lc-01 already proposes an event-aware pass with `locations` and `webServiceURL`. Additions:

- `relevantDate` is deprecated; use `relevantDates`, "an array of objects that represent date intervals that the system uses to show a relevant pass". So one pass can carry the dates of each trade show. [VERIFIED: https://developer.apple.com/tutorials/data/documentation/walletpasses/pass.json, 23/10/2026]
- Apple: "Passes are distributed in an app, via email, or on the web" and "Users can add a pass ... that doesn't have a related app at all." Passes "can be updated by using push notifications or the pull-to-refresh gesture", and "must be signed with an Apple-issued certificate associated with your Apple developer account". [VERIFIED: https://developer.apple.com/wallet/get-started/, 23/10/2026]
- Google: the save link is `https://pay.google.com/gp/v/save/<signed_jwt>`, recommended JWT "safe length" 1800 characters, saving needs "a logged-in Google identity", and demo passes show "[TEST ONLY]" until publishing access is granted. Cost and the issuer-account requirement are not stated on that page. [VERIFIED: https://developers.google.com/wallet/generic/web, 23/10/2026] [UNCONFIRMED: issuer account cost]
- NFC passes: `pass.json` has an `nfc` key for "Value-Added Services protocol transactions". [VERIFIED: https://developer.apple.com/tutorials/data/documentation/walletpasses/pass.json, 23/10/2026] The request form (developer.apple.com/contact/passkit/) redirects to Apple sign-in, so its terms were not read. Forum and vendor posts say approval is selective and slow. [UNCONFIRMED: https://developer.apple.com/forums/thread/773982 seen only as a search result]
- **Spam Act angle:** a pass update shows a notification on the phone. If the update is promotional, treat it like a commercial electronic message: consent, identify the sender, offer a way out. [INFERENCE: from the Spam Act summary in lc-05; not checked against ACMA for Wallet notifications specifically]
- **Wow verdict:** competitors already give a Wallet pass, so a pass is not new. What could be new: one pass that wakes up on the lock screen on the date of the next show (`relevantDates` plus `locations`), with a back field that changes after the event to "Here's what we talked about". [INFERENCE]

### Contact Posters and NameDrop

- Apple: "Turn on Name & Photo Sharing to start sharing your contact photo and poster with others. ... You can share automatically with Contacts Only, or select Always Ask". [VERIFIED: https://support.apple.com/guide/iphone/add-your-contact-info-iph18b749db1/ios, 23/10/2026]
- So the poster is set and shared by the person on their own iPhone. No source was found that lets a website or vCard set the poster someone else sees. [INFERENCE: from the Apple page; absence searched only on support.apple.com]
- **Use:** add a one-line tip in Phill's owner tools: "Set your Contact Poster to your card artwork so NameDrop shows it." Not a recipient feature. NameDrop limits are in lc-01. [INFERENCE]

### AR: the person or the kit in your room

- AR Quick Look is built into Safari: "tap the AR icon to experience the object in AR"; it needs iOS 12 or later. A `.usdz` link can carry a banner: `#callToAction=...&checkoutTitle=...` or `#custom=<url-to-html>&customHeight=large`. Quick Look can "play an audio track while viewing the model". [VERIFIED: https://developer.apple.com/augmented-reality/quick-look/, 23/10/2026]
- Markup: `<a rel="ar" href="model.usdz"><img src="model-preview.jpg"></a>`, served as `model/vnd.usdz+zip`; check with `a.relList.supports("ar")`. [VERIFIED: https://webkit.org/blog/8421/viewing-augmented-reality-assets-in-safari-for-ios/, 23/10/2026]
- Android Scene Viewer: launched by an intent to `arvr.google.com/scene-viewer`; format "glTF 2.0/glb"; recommended up to 100,000 triangles and 10 MB; needs an ARCore phone on Android 7.0 or later; falls back to a 3D view if AR is missing, or to `S.browser_fallback_url`. [VERIFIED: https://developers.google.com/ar/develop/scene-viewer, 23/10/2026]
- `<model-viewer>` handles both: default `ar-modes` is `'webxr scene-viewer quick-look'`, it has an `ios-src` attribute, and it imports three.js's `USDZExporter` to make the iPhone file from the glb. [VERIFIED: https://raw.githubusercontent.com/google/model-viewer/master/packages/model-viewer/src/features/ar.ts, 23/10/2026] Licence: Apache 2.0. [VERIFIED: https://modelviewer.dev/docs/index.html, 23/10/2026]
- WebXR itself: Chrome Android 79+, not iOS Safari. [VERIFIED: BCD `api.XRSystem`]
- Whether a tap on the Quick Look custom banner can trigger the vCard download was not checked. [UNCONFIRMED]
- **Idea:** a real photogrammetry scan of Phill (life size, waving) or of the actual drying kit, so the recipient can stand Phill in their office. Real capture, so it fits the real-images rule; a generated 3D avatar would not. [INFERENCE: from `.claude/rules/real-images-only.md`]
- **Seen before?** AR business cards are sold (ARLOOPA: "launch video, 3D, contact actions ... from QR codes and WebAR links"). A life-size real person with a Save banner inside AR was not found in this search. [VERIFIED: https://studio.arloopa.com/ar-business-cards, 23/10/2026] [INFERENCE: novelty]

### Motion, parallax and haptics

- `DeviceMotionEvent`: iOS Safari 4.2+, Chrome Android 31+. `DeviceOrientationEvent.requestPermission()`: iOS Safari 14.5+ (BCD also lists Chrome 152). [VERIFIED: BCD]
- The permission call "requires transient activation, meaning that it must be triggered by a UI event such as a button click", needs HTTPS, and resolves to `'granted'` or `'denied'`. [VERIFIED: https://developer.mozilla.org/en-US/docs/Web/API/DeviceOrientationEvent/requestPermission_static, 23/10/2026] The card's first tap (which already starts the sound) can ask for it. [INFERENCE]
- `navigator.vibrate`: Chrome Android 32+, "Beginning in Chrome 60, this method requires a user gesture"; iOS Safari: not supported. [VERIFIED: BCD `api.Navigator.vibrate`]
- iOS workaround: the `ios-haptics` library clicks a hidden `<input type="checkbox" switch />`; switch controls "gained haptic feedback on iOS"; it is "best effort" and cannot set strength or patterns. [VERIFIED: https://unpkg.com/ios-haptics@0.0.8/README.md, 23/10/2026] WebKit's own post on the switch (Safari 17.4) does not mention haptics. [VERIFIED: https://webkit.org/blog/15054/an-html-switch-control/, 23/10/2026] A tool site says Apple patched it in iOS 26.5. [UNCONFIRMED: rapidtoolset.com search snippet only]
- **Idea:** "living glass": the card's glass layers shift as you tilt the phone; the crack opener gives a physical thud on Android (and on iPhone where the workaround still works). Must still look right with motion denied or reduced motion on. [INFERENCE]

### Voice: a card that talks and listens

- `speechSynthesis`: iOS Safari 7+, Chrome Android 33+. `SpeechRecognition`: iOS Safari 14.5+ with `webkit` prefix; Chrome Android unprefixed since 139 and `webkit`-prefixed since 33. [VERIFIED: BCD]
- MDN: "By default, using speech recognition on a web page involves a server-based recognition engine. Your audio is sent to a web service". `processLocally = true` keeps audio and text on the device, after a one-time language pack. [VERIFIED: https://developer.mozilla.org/en-US/docs/Web/API/Web_Speech_API/Using_the_Web_Speech_API, 23/10/2026]
- Whether iOS Safari needs a tap before speaking was not checked. [UNCONFIRMED]
- **Privacy:** voice is personal information and voice-print biometrics can be sensitive. Offer "type your question" as the default, the microphone as an option, and do not store audio. [VERIFIED: OAIC page above] [INFERENCE: design]
- **Caution:** a synthetic voice saying "I'm Phill" is close to impersonation. Use device voices clearly as "the card", or Phill's own recorded clips. [INFERENCE]

### On-device AI in the browser: not for phones yet

- Chrome's built-in AI APIs are Prompt, Summarizer, Translator, Language Detector, Writer, Rewriter and Proofreader. [VERIFIED: https://developer.chrome.com/docs/ai/built-in, 23/10/2026]
- Requirements: Windows, macOS 13+, Linux or ChromeOS Chromebook Plus; "Chrome for Android, iOS, and ChromeOS on non-Chromebook Plus devices are not yet supported"; 22 GB free space, more than 4 GB VRAM, 16 GB RAM. [VERIFIED: https://developer.chrome.com/docs/ai/get-started, 23/10/2026]
- WebGPU exists on both phones (Safari 26, Chrome Android 121) [VERIFIED: BCD `api.GPU`], but downloading a model is too slow for a card opened at a booth. Use the existing server-side AI instead. [INFERENCE]

### Live presence: "you're not the only one holding this card"

- Supabase Presence: clients `track()` a small payload; the server keeps "a merged view of all connected clients"; events are `sync`, `join`, `leave`; best for "slow-changing state such as online/offline status". [VERIFIED: https://supabase.com/docs/guides/realtime/presence, 23/10/2026]
- **Idea:** at a show, the card shows "4 people from today's expo are looking at Phill's card right now", with a soft glow per person. Counts and anonymous dots only. No names or `?to=` values go into the shared channel. [INFERENCE: privacy design]
- **Privacy:** an anonymous count with no identifier stored is low risk; storing who opened when, joined to `?to=`, is personal information and needs a privacy notice. [INFERENCE: from the OAIC definitions above]

### Sound: spatial and audio-reactive

- `PannerNode`: iOS Safari 6+, Chrome Android 18+. [VERIFIED: BCD] The `HRTF` model "uses a convolution with measured impulse responses from human subjects" for higher-quality stereo. [VERIFIED: https://developer.mozilla.org/en-US/docs/Web/API/PannerNode/panningModel, 23/10/2026]
- **Idea:** with earbuds in, the card's synthesised chime sits in space and moves as you tilt the phone. Visuals react to the card's own sound, not the microphone, so no permission is needed. [INFERENCE]

### Camera

- `getUserMedia`: iOS Safari 11+, Chrome Android 53+. `BarcodeDetector`: Chrome Android 83+, iOS only behind a flag. [VERIFIED: BCD]
- Camera tricks (face filters, "put on the hard hat") are common on social apps and process face data, which OAIC treats as personal information. Low priority. [VERIFIED: OAIC page above] [INFERENCE: priority]

### QR art codes

- QR error correction: "Level M (15%) is most frequently selected"; Level Q corrects 25% of codewords. [VERIFIED: https://www.qrcode.com/en/about/error_correction.html, 23/10/2026] The L and H figures are in an image on that page and were not read. [UNCONFIRMED]
- **Idea:** the owner's bouncing QR becomes a halftone of Phill's real photo (or the Unite Group mark), encoded at a high correction level and checked with two phone cameras before use. Build it from owned photos by deterministic halftoning, or through `lib/services/ai/image-generation.ts` if any generation is involved. Do not use free-standing generative QR-art models. [INFERENCE: from `.claude/rules/real-images-only.md`]

### Small support acts

- Screen Wake Lock: iOS Safari 18.4+, Chrome Android 84+. Keeps the owner's QR screen awake at a booth. [VERIFIED: BCD `api.Navigator.wakeLock`]
- View Transitions (`document.startViewTransition`): iOS Safari 18+, Chrome Android 111+. Smooth crack-to-card morph. [VERIFIED: BCD]
- Web Share Target: Chrome Android 76+, not iOS. [VERIFIED: BCD `manifests.webapp.share_target`]
- Contact Picker: Chrome Android 80+, iOS behind a flag. [VERIFIED: BCD `api.ContactsManager`]
- Web NFC (`NDEFReader`): Chrome Android 89+, not iOS Safari. So the card's existing NFC sticker-writing tool works only on Android, and an NFC reading feature for recipients would miss every iPhone. [VERIFIED: BCD `api.NDEFReader`] [INFERENCE: consequence]

## Ranked ideas (wow x feasibility)

Feasibility = works on both phones today, no paid account, no new app.

1. **Real-scan Phill in your room (AR).** Wow high; feasibility high (one `<model-viewer>` tag, free); needs a real photogrammetry scan.
2. **Living glass parallax.** Tilt moves the glass layers and light; permission asked on the existing first tap. Wow medium-high; feasibility high.
3. **Live presence glow.** "4 people at today's expo are holding this card right now", counts only. Wow high; feasibility high (Supabase already used).
4. **Spatial sound that follows the tilt.** HRTF panning of the existing synthesised sound. Wow medium-high with earbuds; feasibility high.
5. **Haptic crack.** A thud when the glass breaks. Wow high on Android; iOS best effort and may break.
6. **Ask the card.** Typed or spoken question, answered aloud by a device voice labelled as the card. Wow medium; feasibility medium (server AI cost, microphone privacy).
7. **Photo QR art.** QR made from Phill's real photo. Wow medium; feasibility high; must test scanning.
8. **Show-date Wallet pass.** Wakes on the lock screen on the next show's date. Wow medium; feasibility medium (Apple fee "$99" as shown, Google issuer onboarding).

## Sources

| URL | Publisher | Uses | Accessed |
|---|---|---|---|
| https://unpkg.com/@mdn/browser-compat-data/data.json (v8.1.7) | MDN BCD | many | 23/10/2026 |
| https://developer.android.com/topic/google-play-instant | Android Developers | 1 | 23/10/2026 |
| https://developer.apple.com/tutorials/data/documentation/appclip.json | Apple Developer | 1 | 23/10/2026 |
| https://developer.apple.com/forums/thread/740061 | Apple Developer Forums | 1 | 23/10/2026 |
| https://developer.apple.com/programs/ | Apple Developer | 2 | 23/10/2026 |
| https://developer.apple.com/support/compare-memberships/ | Apple Developer | 1 | 23/10/2026 |
| https://developer.apple.com/wallet/get-started/ | Apple Developer | 1 | 23/10/2026 |
| https://developer.apple.com/tutorials/data/documentation/walletpasses/pass.json | Apple Developer | 2 | 23/10/2026 |
| https://developers.google.com/wallet/generic/web | Google for Developers | 1 | 23/10/2026 |
| https://support.apple.com/guide/iphone/add-your-contact-info-iph18b749db1/ios | Apple Support | 1 | 23/10/2026 |
| https://developer.apple.com/augmented-reality/quick-look/ | Apple Developer | 1 | 23/10/2026 |
| https://webkit.org/blog/8421/viewing-augmented-reality-assets-in-safari-for-ios/ | WebKit | 1 | 23/10/2026 |
| https://developers.google.com/ar/develop/scene-viewer | Google for Developers | 1 | 23/10/2026 |
| https://raw.githubusercontent.com/google/model-viewer/master/packages/model-viewer/src/features/ar.ts | Google (GitHub) | 1 | 23/10/2026 |
| https://modelviewer.dev/docs/index.html | Google | 1 | 23/10/2026 |
| https://studio.arloopa.com/ar-business-cards | ARLOOPA | 1 | 23/10/2026 |
| https://developer.mozilla.org/en-US/docs/Web/API/DeviceOrientationEvent/requestPermission_static | MDN | 1 | 23/10/2026 |
| https://unpkg.com/ios-haptics@0.0.8/README.md | ios-haptics (npm) | 1 | 23/10/2026 |
| https://webkit.org/blog/15054/an-html-switch-control/ | WebKit | 1 | 23/10/2026 |
| https://developer.mozilla.org/en-US/docs/Web/API/Web_Speech_API/Using_the_Web_Speech_API | MDN | 1 | 23/10/2026 |
| https://developer.chrome.com/docs/ai/built-in | Chrome for Developers | 1 | 23/10/2026 |
| https://developer.chrome.com/docs/ai/get-started | Chrome for Developers | 1 | 23/10/2026 |
| https://supabase.com/docs/guides/realtime/presence | Supabase | 1 | 23/10/2026 |
| https://developer.mozilla.org/en-US/docs/Web/API/PannerNode/panningModel | MDN | 1 | 23/10/2026 |
| https://www.qrcode.com/en/about/error_correction.html | DENSO WAVE | 1 | 23/10/2026 |
| https://www.oaic.gov.au/privacy/your-privacy-rights/your-personal-information/what-is-personal-information | OAIC | 3 | 23/10/2026 |

Lead-only (search snippets, not reopened): Apple forum threads on NFC pass entitlement (773982, 769877, 829630), passkit.com and passcreator.com NFC guides, rapidtoolset.com iOS haptics tester (iOS 26.5 claim), WebKit WWDC25 post via heise (every home-screen site opens as a web app on iOS 26), kivicube.com WebAR card guide, carrier Contact Poster guides.

**Fetch failures:** caniuse.com (DNS failure, replaced by BCD); developer.apple.com/app-clips/ (title only); developer.apple.com/tutorials/data/documentation/appclips.json (404); developer.apple.com/contact/passkit/ (redirects to Apple sign-in); support.apple.com/en-au/105111 (was a macOS article); developer.apple.com/documentation/updating-your-app-for-the-new-contact-sharing-and-namedrop-features (404); modelviewer.dev docs (title and licence only; the source file was read instead); oaic.gov.au biometrics page (404); developers.google.com/wallet/generic/use-cases/location-based-notifications (404).

None of this is legal advice.

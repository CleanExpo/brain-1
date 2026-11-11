---
title: "Living Card research 9 — 3-minute demo videos for each business on YouTube"
type: wiki
updated: 2026-10-23
tags: [living-card, video, youtube, demo, elevenlabs, ffmpeg, playwright, accc, research]
---

# Living Card research 9 — demo videos

Research for one narrated demo video (about 3 minutes) per Unite Group business, linked from Phill's digital business card with a desktop-screenshot thumbnail: Disaster Recovery, CARSI, RestoreAssist, Synthex, NRPG and TradeHall. Planned build: real captures of each live site at 1920x1080, a short Higgsfield image-to-video opener from a real screenshot, ElevenLabs narration, ffmpeg composition, YouTube upload (unlisted first). Researched 23/10/2026. **Legal lines are a sourced map, not legal advice.**

Tags: `[VERIFIED: URL]` = fetched this session and the page says it. `[VERIFIED: local test]` = run on Phill's Mac mini on 23/10/2026 (ffmpeg 9.0.1, Playwright 1.60.0). `[INFERENCE]` = reasoned from named verified material. `[UNCONFIRMED]` = snippet-only, secondary or not stated by a primary source. accc.gov.au refused WebFetch (HTTP 403); its pages were read through the Exa fetch tool on 23/10/2026 and are marked VERIFIED on that basis.

## Summary

- **Correction to the brief: the thumbnail spec is not 1280x720 under 2 MB.** YouTube now recommends 3840x2160, with a minimum width of 640 px and a 16:9 ratio. The 2 MB limit applies to mobile uploads; on desktop the limit is 50 MB. The channel must be verified [VERIFIED: https://support.google.com/youtube/answer/72431?hl=en].
- **Correction to the brief: Playwright `recordVideo` does not give 60 fps.** A local test produced VP8 WebM at 1920x1080 and **25 fps** [VERIFIED: local test]. The smoothest route is the one `business-card/demos/capture.mjs` already takes: a full-page PNG panned by ffmpeg at 30 or 60 fps. Frame rate then does not depend on the browser, and no cursor is involved [INFERENCE: from the test and capture.mjs].
- **YouTube's Intro metric** is the percentage of viewers still watching after 30 seconds. YouTube's advice is to make the title and thumbnail match the content and to rework the first 30 seconds [VERIFIED: https://support.google.com/youtube/answer/9314415?hl=en]. The "hook in 5–15 seconds" figure is industry practice, not a YouTube number [UNCONFIRMED].
- **AI disclosure:** YouTube requires disclosure of realistic AI-generated or altered content. Disclosure "alone won't limit a video's audience or impact its eligibility to earn money" [VERIFIED: https://support.google.com/youtube/answer/14328491?hl=en]. A realistic Higgsfield opener should be disclosed. A stock ElevenLabs voice is a grey area (the page exempts only cloning your own voice), so tick the box on every upload: it costs nothing [INFERENCE].
- **ACL:** every claim must be "true, accurate and based on reasonable grounds", and "a business must be able to prove any claim they advertise". This covers images and testimonials [VERIFIED: https://www.accc.gov.au/business/advertising-and-promotions/false-or-misleading-claims]. Maximum penalty for a corporation is the greater of $100,000,000, 3 times the benefit, or 30% of adjusted turnover, for conduct on or after 28/03/2026 [VERIFIED: https://www.accc.gov.au/business/compliance-and-enforcement/fines-and-penalties].
- **Narration that "only repeats what the site says" (tours.json) still has to be substantiated.** The video inherits every site claim, for example "80 published courses", "Trusted by … teams across Australia", "24/7 … Australia-wide". Phill must confirm each one before narration is cut [INFERENCE: from the ACCC rule above].

## 1. Structure of a 2–3 minute demo video

| Point | Evidence | Tag |
|---|---|---|
| Intro metric = % still watching at 30 s; fix by matching title/thumbnail and reworking the first 30 s | YouTube Help | [VERIFIED: https://support.google.com/youtube/answer/9314415?hl=en] |
| Wistia 2026 State of Video (13 million+ videos): videos under 1 min average 52% engagement; viewers typically watch over 50% of 1–5 min educational and tutorial videos; "most viewers usually drop off around the halfway point" | Vendor data (Wistia sells hosting) | [VERIFIED: https://wistia.com/blog/optimal-video-length] |
| Put the key message and call to action (CTA) early. Do not save them for the end | Halfway drop-off above | [INFERENCE] |
| Narration pace: voice actors average 150 words per minute (wpm), and a 60 s script runs 140–150 words. So 3:00 is about 450 words; budget 400–430 to leave pauses | Production-studio blog, not a standard | [VERIFIED: https://breadnbeyond.com/how-many-words-does-a-60-seconds-explainer-video-needs/] (arithmetic = INFERENCE) |
| Order: problem → solution → proof → CTA | Common practice; no primary study found | [UNCONFIRMED] |
| Captions: WCAG 2.2 SC 1.2.2 (Level A) requires captions on prerecorded video. Open (burned-in) captions are a sufficient technique (G93) | W3C | [VERIFIED: https://www.w3.org/WAI/WCAG22/Understanding/captions-prerecorded.html] |
| Music under speech: WCAG SC 1.4.7 (AAA) covers audio-only content, not video, so it is a benchmark here: background sounds "at least 20 decibels lower than the foreground speech content". Mixing guides say 12–20 dB | W3C + secondary guides | [VERIFIED: https://www.w3.org/WAI/WCAG22/Understanding/low-or-no-background-audio.html]; guides [UNCONFIRMED] |
| Loudness: YouTube normalises playback to about −14 LUFS and only turns loud videos down | Secondary sources only (Meter Plugs 2019, Youlean); no YouTube page found | [UNCONFIRMED] |

Suggested 3:00 beat sheet [INFERENCE: from the rows above]:
- 0:00–0:08: opener plus the one-line problem.
- 0:08–0:30: what the business does and who for, with the CTA spoken once.
- 0:30–2:20: 3–4 site sections, one idea each.
- 2:20–2:45: proof. Use only what is substantiated.
- 2:45–3:00: CTA and URL on screen, plus end-screen space.

## 2. YouTube specifics

| Item | Rule | Tag |
|---|---|---|
| Custom thumbnail | 3840x2160 recommended, min width 640, JPG/PNG, 16:9; 2 MB on mobile, 50 MB on desktop; verified account; daily upload limit | [VERIFIED: https://support.google.com/youtube/answer/72431?hl=en] |
| Title, thumbnail, description vs tags | "Your video's title, thumbnail, and description are more important"; tags "play a minimal role" (useful mainly for misspellings) | [VERIFIED: https://support.google.com/youtube/answer/146402?hl=en] |
| Chapters | First timestamp 00:00; at least 3 timestamps in ascending order; each chapter at least 10 s | [VERIFIED: https://support.google.com/youtube/answer/9884579?hl=en] |
| End screens | Video at least 25 s; last 5–20 s; up to 4 elements at 16:9; not on made-for-kids videos or mobile web; viewers can hide them | [VERIFIED: https://support.google.com/youtube/answer/6388789?hl=en] |
| Cards | Up to 5 per video: video, playlist, channel, or link. Link cards (to an external site) need YouTube Partner Program membership. Not on made-for-kids videos. The page says viewers see cards only on computers | [VERIFIED: https://support.google.com/youtube/answer/6140493?hl=en] |
| Unlisted | "can be seen and shared by anyone with the link". Not on the channel's Videos tab, not in search (unless added to a public playlist), not in recommendations | [VERIFIED: https://support.google.com/youtube/answer/157177?hl=en] |
| Embedding unlisted | Not stated on the page. Embedding is controlled by the "Allow embedding" checkbox, so unlisted plus embedding allowed should play on the card | [INFERENCE: from answer/157177 and https://support.google.com/youtube/answer/171780?hl=en] |
| Privacy-enhanced embed | Use youtube-nocookie.com in the embed URL. Embeds need an HTTP Referer, or viewers may see error 153 | [VERIFIED: https://support.google.com/youtube/answer/171780?hl=en] |
| Thumbnail/title A/B test (Test & compare) | Up to 3 versions; the winner is chosen by watch time; needs advanced features; private videos excluded. The page says nothing about unlisted | [VERIFIED: https://support.google.com/youtube/answer/13861714?hl=en] |
| AI disclosure | Disclose realistic altered or synthetic content. No disclosure needed for scripts, captions or thumbnails made with AI, colour fixes, or "cloning one's own voice"; a label may show in the player or the description; failing to disclose risks penalties | [VERIFIED: https://support.google.com/youtube/answer/14328491?hl=en] |
| Inauthentic content (monetisation, renamed 15/07/2025) | Not allowed: "Image slideshows, templated storylines, or scrolling text with minimal or no narrative" and "AI-generated content made with generic or unoriginal templates". Text-to-speech is not mentioned | [VERIFIED: https://support.google.com/youtube/answer/1311392?hl=en] |
| What it means for six videos built from one pipeline | Each video needs its own script and real site footage, not a templated slideshow. This matters only for monetisation, which is not the goal here | [INFERENCE] |
| Desktop-screenshot thumbnails: what works | Not researched to a primary source. Reasoning: a full desktop page shrinks to unreadable text at small sizes, so crop to one hero element and add 2–4 large words plus the logo | [UNCONFIRMED] |

## 3. Australian advertising law (not legal advice)

| Point | Tag |
|---|---|
| Claims must be "accurate, truthful and based on reasonable grounds". This includes "images and descriptions of what is offered" and applies to advertising, social media, testimonials and websites. Intent makes no difference | [VERIFIED: https://www.accc.gov.au/business/advertising-and-promotions/false-or-misleading-claims] |
| Future claims (predictions) need reasonable grounds at the time they are made. "Silence can be misleading". Fine print must not conflict with the overall message. Puffery ("best steaks on earth") is generally not misleading | same [VERIFIED] |
| Don't make false claims about "the sponsorship … benefits" of services. This is the hook for any implied IICRC endorsement | same [VERIFIED] |
| Penalties: corporations, the greater of $100,000,000, 3x benefit, or 30% of adjusted turnover (conduct on or after 28/03/2026). The $2.5 million figure for individuals appears in a search highlight of that page but was not in the fetched excerpt | [VERIFIED: https://www.accc.gov.au/business/compliance-and-enforcement/fines-and-penalties]; individual figure [UNCONFIRMED] |
| Testimonials and reviews: see [[lc-02-review-generation-compliance]] and [[lc-04-video-testimonials]]. Edited, incentivised-but-undisclosed or business-written reviews mislead (Service Seeking paid $600,000). The ACCC testimonials page itself returned not-found this session | via lc-04 [VERIFIED there] |
| Before/after restoration images: use only real photos from your own jobs, labelled as that job, and do not imply every job ends that way. This matches Synthex's real-images-only rule. No restoration-specific ACCC guidance was found | [INFERENCE: from "images and descriptions … must be accurate"] |
| An AI-animated opener showing damage or a result that never happened, presented as real, would breach both the ACCC image rule and the YouTube disclosure rule. Animate the real screenshot only (pan, parallax, light) | [INFERENCE] |
| CARSI's own site wording is "CEC hours on courses the IICRC has approved" and "IICRC CECs on approved courses". The narration should mirror this per course and never say "IICRC accredited", "IICRC certified" or "nationally recognised" | [VERIFIED: https://www.carsi.com.au/ read via Exa 23/10/2026]; rule [INFERENCE] |
| ASQA: it is "an offence to imply that non-accredited training is accredited training", and the Nationally Recognised Training (NRT) logo is for Registered Training Organisations (RTOs) only. Only snippets were read (fetches timed out), and nothing fetched says CARSI is an RTO. "CARSI designations" are CARSI's own credentials, not a qualification | [UNCONFIRMED: https://asqa.gov.au/node/1487 snippet] |
| IICRC's rules for how an approved provider may word its marketing were not found. Promotional material is part of the IICRC course approval. The place to ask is CECCourse@iicrcnet.org (not contacted) | [UNCONFIRMED: https://www.restorationindustry.org/cec-course-providers, Credly badge snippets] |

Claims Phill must substantiate before narration is cut [INFERENCE]:
- Disaster Recovery: "24/7" and "Australia-wide".
- CARSI: "80 published courses", "Trusted by … teams across Australia", and the CEC count on each named course.
- RestoreAssist, NRPG, TradeHall: any count, speed or "insurer-approved" style wording on their pages.
- Synthex: keep it internal-agency framing per FD-8, with no pricing or launch talk.

## 4. Technical

**Playwright**
- `recordVideo` defaults to the viewport "scaled down to fit 800x800", so `size` must be set explicitly [VERIFIED: https://playwright.dev/docs/videos].
- Video is saved only when the browser context closes [VERIFIED: https://playwright.dev/docs/videos].
- Local test with `size` 1920x1080 gave VP8, 25 fps, about 0.54 Mbit/s on a simple gradient. That is fine for previews but soft for YouTube [VERIFIED: local test].
- CDP `Page.startScreencast` is marked experimental. It sends JPEG or PNG frames that you reassemble yourself (`quality`, `maxWidth`, `everyNthFrame`, `maxFramesInFlight`, default 3) [VERIFIED: https://raw.githubusercontent.com/ChromeDevTools/devtools-protocol/master/json/browser_protocol.json].
- Recommended route: take a full-page PNG at 1920 wide with `deviceScaleFactor` 1 (2 for crisper text), then pan it in ffmpeg with an eased crop expression at 30 or 60 fps. Use `recordVideo` only for short interaction clips, where 25 fps is acceptable [INFERENCE].
- Whether the cursor appears in `recordVideo`: no primary source found. If a cursor is needed, inject a DOM cursor element [UNCONFIRMED].
- Hide cookie and chat pop-ups before capture. capture.mjs already does this.

**ffmpeg** (local ffmpeg 9.0.1 has `sidechaincompress`, `loudnorm` and `subtitles`/libass [VERIFIED: local test])
- Positive control run 23/10/2026 with a test tone standing in for the voice:
  - Music at `volume=0.15` plus `sidechaincompress=threshold=0.02:ratio=20:attack=15:release=500` dropped the music from −31.7 dB to −46.4 dB mean while the voice ran at −21.1 dB. That is about a 25 dB gap, which passes the WCAG 1.4.7 20 dB benchmark.
  - With looser defaults (`volume=0.25`, threshold 0.03, ratio 12) the duck was only 11 dB.
  - `loudnorm=I=-14:TP=-1.5:LRA=11` measured −14.0 LUFS integrated. The burned-in SRT rendered correctly in an extracted frame.
  - [VERIFIED: local test]. A test tone is not speech, so re-measure on the real narration.
- `loudnorm` defaults are I −24, LRA 7, TP −2, so the target must be set [VERIFIED: local `ffmpeg -h filter=loudnorm`].

**ElevenLabs**
- Model choice: Multilingual v2 is "Most stable on long-form generations", with a 10,000-character limit per request. Eleven v3 is for "dramatic delivery" (5,000 limit). For long text, split it and pass previous/next text to keep the intonation consistent [VERIFIED: https://elevenlabs.io/docs/capabilities/text-to-speech].
- Defaults: stability 0.5 (lower = wider range, higher can sound monotone), similarity_boost 0.75, style 0, speaker boost on, speed 1.0 [VERIFIED: https://elevenlabs.io/docs/api-reference/voices/settings/get-default].
- Speed range is 0.7–1.2, and extreme values may hurt quality [VERIFIED: https://elevenlabs.io/docs/best-practices/prompting].
- `<break time="x.xs" />` gives pauses up to 3 s, but v3 and v4 do not support it, and too many breaks cause instability [VERIFIED: https://elevenlabs.io/docs/best-practices/prompting/controls].
- Text normalisation is on by default. Expand abbreviations and write dates and numbers as they should be spoken, for example "twenty-four seven" and "I-I-C-R-C" [VERIFIED: https://elevenlabs.io/docs/best-practices/prompting].
- Commercial-use terms for the ElevenLabs plan and Higgsfield output were not read (help page returned 403). Check the plan before publishing [UNCONFIRMED].
- Synthex rule: image and video generation must go through `lib/services/ai/image-generation.ts` or the studio `generate_video` tool (`.claude/rules/real-images-only.md`). A direct Higgsfield call for the opener breaks that rule unless it is routed through the studio tool [VERIFIED: repo rule file].

## Sources (accessed 23/10/2026)
- https://support.google.com/youtube/answer/14328491 (altered or synthetic content)
- https://support.google.com/youtube/answer/72431 (thumbnails)
- https://support.google.com/youtube/answer/9884579 (chapters)
- https://support.google.com/youtube/answer/157177 (privacy settings)
- https://support.google.com/youtube/answer/6388789 (end screens)
- https://support.google.com/youtube/answer/1311392 (monetisation policies / inauthentic content)
- https://support.google.com/youtube/answer/146402 (tags)
- https://support.google.com/youtube/answer/171780 (embedding)
- https://support.google.com/youtube/answer/2734796 (captions, auto-sync)
- https://support.google.com/youtube/answer/9314415 (audience retention / intro)
- https://support.google.com/youtube/answer/13861714 (A/B testing)
- https://wistia.com/blog/optimal-video-length
- https://breadnbeyond.com/how-many-words-does-a-60-seconds-explainer-video-needs/
- https://www.w3.org/WAI/WCAG22/Understanding/captions-prerecorded.html
- https://www.w3.org/WAI/WCAG22/Understanding/low-or-no-background-audio.html
- https://www.accc.gov.au/business/advertising-and-promotions/false-or-misleading-claims (Exa)
- https://www.accc.gov.au/business/compliance-and-enforcement/fines-and-penalties (Exa)
- https://www.carsi.com.au/ (Exa)
- https://playwright.dev/docs/videos
- ChromeDevTools devtools-protocol browser_protocol.json (GitHub raw)
- https://elevenlabs.io/docs/capabilities/text-to-speech
- https://elevenlabs.io/docs/api-reference/voices/settings/get-default
- https://elevenlabs.io/docs/best-practices/prompting and /controls
- Snippet-only: asqa.gov.au/node/1487, restorationindustry.org/cec-course-providers, meterplugs.com (−14 LUFS), WCAG/mixing guide summaries

## Claims ledger (VERIFIED)
| Claim | Source | Quote or observation |
|---|---|---|
| AI disclosure cost-free | yt 14328491 | "won't limit a video's audience or impact its eligibility to earn money" |
| Own-voice clone exempt | yt 14328491 | "Cloning one's own voice to create voice overs or dubs" |
| Thumbnail mobile limit | yt 72431 | "2 MB for video thumbnails" (mobile); desktop "50MB" |
| Chapters | yt 9884579 | "minimum length for video chapters is 10 seconds" |
| End screen window | yt 6388789 | "last 5–20 seconds of a video" |
| Unlisted | yt 157177 | "can be seen and shared by anyone with the link" |
| Tags minor | yt 146402 | "tags play a minimal role in your video's discovery" |
| WCAG 1.4.7 benchmark | w3.org low-or-no-background-audio | "at least 20 decibels lower than the foreground speech content" |
| Cards | yt 6140493 | "Link cards require membership in the YouTube Partner Program" (summary) |
| Intro metric | yt 9314415 | "still watched your video after the first 30 seconds" |
| ACCC proof | accc false-or-misleading | "A business must be able to prove any claim they advertise." |
| ACCC images | same | "images and descriptions of what is offered" |
| ACL max | accc fines-and-penalties | "$100,000,000" … "on or after 28 March 2026" |
| CARSI CEC wording | carsi.com.au | "CEC hours on courses the IICRC has approved" |
| recordVideo default | playwright.dev/docs/videos | "scaled down to fit 800x800" |
| recordVideo fps | local ffprobe | vp8 1920x1080 r_frame_rate=25/1 |
| Duck gap | local volumedetect | music −46.4 dB under voice −21.1 dB |
| Loudness | local ebur128 | I: −14.0 LUFS |
| EL long-form | elevenlabs tts | "Most stable on long-form generations" |
| EL breaks | elevenlabs controls | "Eleven v4 and Eleven v3 do not support SSML break tags" |

## Fetch failures
accc.gov.au (WebFetch 403; read via Exa) · accc testimonials-and-online-reviews (Exa CRAWL_NOT_FOUND) · asqa.gov.au node/1487 and practice guide (WebFetch failed, Exa timeout) · help.elevenlabs.io commercial-use article (403) · ffmpeg.org filters page (too long for WebFetch; local `ffmpeg -h filter=` used instead) · Chrome DevTools docs page (redirect; protocol JSON used instead). Not researched: thumbnail click-through studies, YouTube official loudness documentation, IICRC logo policy.

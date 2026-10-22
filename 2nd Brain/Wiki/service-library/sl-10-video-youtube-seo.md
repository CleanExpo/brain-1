---
title: "SL-10 — Video and YouTube SEO"
type: service
service: "video-youtube-seo"
captured: "2026-10-22"
tags: [service-library, video-youtube-seo]
---

# SL-10 — Video and YouTube SEO

Links: [[service-library]] · [[client-journey-map]] · related services [[sl-04-schema-structured-data]] · [[sl-08-content-marketing]] · [[sl-09-social-media]] · [[sl-01-technical-seo]] · [[sl-14-analytics-attribution]]
Video and YouTube SEO makes the group's real footage findable in two places. On YouTube that means titles, descriptions, chapters, captions, thumbnails and Shorts. On Google Search it means watch pages on the business's own site with VideoObject markup, key moments and a clean video-indexing report. It matters because restoration and cleaning work is visual: a real before-and-after or a CARSI lesson clip does more for trust than text. YouTube now asks channels to show "expertise, authoritativeness, and trustworthiness". Everything is produced from owned footage (real-footage-only), and realistic AI alteration is disclosed. Candidate client metric: CARSI paid enrolments from course-preview videos; RestoreAssist trial sign-ups from demo videos; calls and bookings from job-showcase videos for DR, NRPG and CCW.
Prior leads (Tier 3, not proof): [[video-to-video-editing-pipeline-saraev-2026-07-08b-ingest]] (edit real footage rather than generate from scratch).

## What good looks like
- YouTube search ranks on relevance, engagement and quality: it looks at "how well the title, tags, description, and video content match your search query", engagement "such as the watch time", and channels showing "expertise, authoritativeness, and trustworthiness" — https://support.google.com/youtube/answer/16090438 [VERIFIED]
- Chapters help people navigate and give Search key moments: "the first timestamp you list starts with 00:00", "at least three timestamps listed in ascending order", and "The minimum length for video chapters is 10 seconds" — https://support.google.com/youtube/answer/9884579 [VERIFIED]
- Accurate captions on every video: YouTube's automatic captions are "in the video's default language only" and come from speech recognition. Upload a reviewed caption file (AU spelling, product names correct) rather than relying on auto captions — https://support.google.com/youtube/answer/2734796 [VERIFIED]
- Custom thumbnails to spec and honest: 16:9 for videos and 9:16 for Shorts, at least 640 px, JPG or PNG. Thumbnails "must follow our Community Guidelines" — https://support.google.com/youtube/answer/72431 [VERIFIED]
- No misleading titles, thumbnails or descriptions: YouTube's spam policy prohibits "maliciously misleading titles, thumbnails, descriptions, or imagery" — https://support.google.com/youtube/answer/2801973 [VERIFIED]
- Shorts are vertical and up to 3 minutes: YouTube supports "short-form videos that are up to 3 minutes long", uploaded as vertical video — https://support.google.com/youtube/answer/10059070 [VERIFIED]
- Disclose realistic altered or synthetic content: "We require creators to disclose AI-generated or altered content that seems realistic". Minor edits and non-realistic AI need no label, and repeat non-disclosure risks "removal of content or suspension from the YouTube Partner Program" — https://support.google.com/youtube/answer/14328491 [VERIFIED]
- Paid relationships use the paid-promotion setting: "selecting the paid promotion button in your video details" adds a disclosure label — https://support.google.com/youtube/answer/154235 [VERIFIED]
- On the business's website, every important video gets its own watch page: Google advises "a dedicated watch page for each video". The video "can't be hidden behind other elements" and "must have a valid thumbnail image" — https://developers.google.com/search/docs/appearance/video [VERIFIED]
- VideoObject structured data with the required properties: `name` (unique per video), `thumbnailUrl` and `uploadDate` in ISO 8601 — https://developers.google.com/search/docs/appearance/structured-data/video [VERIFIED]
- Key moments through Clip or SeekToAction: the video must be at least 30 seconds and deep-linkable, and no two Clips may share a start time — https://developers.google.com/search/docs/appearance/structured-data/video [VERIFIED]
- Add `transcript`, `duration`, `contentUrl` and `embedUrl` from schema.org: `transcript` is "the transcript of that object", which also feeds AI answers ([[sl-06-geo-aeo-ai-search]]) — https://schema.org/VideoObject [VERIFIED]
- Monitor the Search Console video indexing report: it shows "how many videos on your site are eligible for video features" and why others fail (for example "Video isn't on a watch page", "Invalid thumbnail size") — https://support.google.com/webmasters/answer/9495631 [VERIFIED]

## How Synthex produces it
1. **Inputs:** owned footage (job sites, CARSI lessons, product demos) via the media library and Railway media worker; channel connection from [[cj-04-access-connections]] (`lib/oauth/providers/youtube.ts`); keyword and question map from [[sl-08-content-marketing]].
2. **Real-footage-only:** editing works on recorded footage (`video-editor`, `video-use`, Remotion via `remotion-*` skills). Any generative element goes through `submitGenerativeVideo()` in `lib/services/ai/video/generation-service.ts`, grounded on owned references. With no references, it is BLOCKED. Each output records provenance (real, edited, AI-altered).
3. **Metadata:** `video-distribution-strategist` and `shortform-youtube-shorts` write the title (query first, under about 70 characters), description (first two lines carry the answer and the link), chapters from scene detection plus the transcript, tags and the playlist.
4. **Captions:** transcribe with Whisper-class ASR, apply an AU-English and product-name dictionary, then upload a caption file.
5. **Thumbnail:** a frame from the real footage plus brand text; check spec and honesty (the thumbnail shows what is in the video).
6. **Upload:** `lib/video/youtube-uploader.ts` (resumable `videos.insert`, playlists) or `lib/publish/platformAdapters/youtube.ts`; `app/api/social/youtube/post/route.ts`.
7. **Website watch page:** `lib/video/blog-companion.ts` builds a companion article; `seo-schema` emits VideoObject with transcript, Clip key moments and thumbnail; add a video sitemap entry ([[sl-04-schema-structured-data]], [[sl-01-technical-seo]]).
8. **Shorts and social cuts:** `lib/video/social-derivation.ts` cuts 9:16 versions up to 3 minutes for [[sl-09-social-media]].
9. **Measure:** YouTube Analytics API through `lib/social/youtube-service.ts` and `lib/queue/workers/analytics-worker.ts`; Search Console video indexing for watch pages.

## Automation and agents
- **Unattended:** transcription, captions, chapter detection, metadata drafts, thumbnail candidates, spec checks, VideoObject and sitemap generation, scheduling as private or unlisted, analytics pulls, indexing-report checks.
- **Human required:** choosing and approving footage (consent of people on camera, customer sites); taste sign-off on thumbnail and title; switching a video to public in the business's name; the synthetic-media and paid-promotion declarations when provenance is unclear; any claim about results (ACL).
- **Cadence:** per video at upload; a channel metadata refresh quarterly (old videos with high impressions and low CTR get new titles and thumbnails); indexing report checked monthly.

## Tools and APIs
- **YouTube Data API v3 `videos.insert`** — upload with snippet and status; quota "100 calls per day", "1 unit in the Video Uploads quota bucket". The page now says "Videos uploaded from unverified API projects are not restricted to private viewing mode" — https://developers.google.com/youtube/v3/docs/videos/insert [VERIFIED]
- **YouTube Data API quota** — "10,000 units per day combined for all other endpoints"; reads usually 1 unit, writes usually 50; free — https://developers.google.com/youtube/v3/getting-started [VERIFIED]
- **YouTube `videos` resource `status.containsSyntheticMedia`** — lets the channel owner "disclose that a video contains realistic Altered or Synthetic (A/S) content" through the API; `privacyStatus` defaults to public — https://developers.google.com/youtube/v3/docs/videos [VERIFIED]
- **YouTube Analytics API and Reporting API** — "targeted, real-time queries" vs "bulk reports"; OAuth on the channel; free — https://developers.google.com/youtube/analytics [VERIFIED]
- **Google Search Console video indexing report** — eligibility and failure reasons for watch pages; no public API for this report found this run — https://support.google.com/webmasters/answer/9495631 [VERIFIED]

## Open-source candidates
- **SYSTRAN/faster-whisper** — fast Whisper transcription for captions and transcripts — MIT, 26,025 stars, pushed 16/10/2026 — https://github.com/SYSTRAN/faster-whisper [VERIFIED]
- **m-bain/whisperX** — word-level timestamps and diarisation for accurate caption timing — BSD-2-Clause, 24,758 stars, pushed 18/10/2026 — https://github.com/m-bain/whisperX [VERIFIED]
- **Breakthrough/PySceneDetect** — scene-cut detection to seed chapters and Clip key moments — BSD-3-Clause, 5,278 stars, pushed 21/10/2026 — https://github.com/Breakthrough/PySceneDetect [VERIFIED]
- **Zulko/moviepy** — scripted cutting, reframing and thumbnail frame extraction — MIT, 15,010 stars, pushed 26/08/2026 — https://github.com/Zulko/moviepy [VERIFIED]
- **remotion-dev/remotion** — programmatic video already used by Synthex; licence shows as NOASSERTION on GitHub (custom Remotion licence, company licence may apply), 66,036 stars, pushed 21/10/2026 — https://github.com/remotion-dev/remotion [VERIFIED]

## What we have
- Video production pipeline (cron `video-production`) with YouTube uploader, social cuts, HeyGen routes and video canaries. No YouTube-specific SEO code (titles, chapters, tags) was seen; not separately grepped. [UNCONFIRMED]

Inventory of Synthex `3f399d12c` and Unite-Group `origin/main` `e4d92d8ff` (22/10/2026, read-only agent). "Wired" means a route or cron imports it, not that it works with live credentials.

## Gap
Production exists; missing is YouTube metadata/chapters/captions optimisation and VideoObject + key moments on the client site. [INFERENCE] (from What we have and this note's research)

## KPIs and tests
**KPIs**
- Enrolments, trial sign-ups and enquiries from YouTube and watch pages (UTMs on description links, GA4) — monthly.
- YouTube impressions CTR, average view duration and percentage viewed per video — YouTube Analytics API, weekly.
- YouTube search traffic share (traffic source = YouTube search) — Analytics API, monthly.
- Watch pages with an indexed video vs total watch pages — Search Console video indexing report, monthly.
- Shorts engaged views — Analytics API, weekly.

**Automated QA tests ([[cj-10-quality-assurance]])**
- Chapter test: the description has 3 or more timestamps, the first is 00:00, they are ascending, and each chapter is at least 10 seconds.
- Caption test: an uploaded caption track exists; word error rate against a human-checked sample stays under 5%; zero US spellings.
- Thumbnail test: 16:9 (or 9:16 for Shorts), at least 640 px, JPG or PNG, file size within the limit; a vision check that the depicted subject appears in the video.
- Disclosure test: provenance says realistic AI-altered, so `status.containsSyntheticMedia=true` must be set; a commercial relationship means paid promotion is set; otherwise the upload is blocked.
- Real-footage test: every source clip resolves to an owned media-library item or a grounded generation record; zero stock or ungrounded clips.
- Shorts test: vertical, 180 seconds or less.
- Watch-page test: VideoObject has `name`, `thumbnailUrl` and `uploadDate`; Clip start times are unique; the video is 30 seconds or longer for key moments; Rich Results Test passes; the URL appears in the video sitemap.
- Indexing test: after 14 days the watch page shows as "video indexed"; otherwise report the reason, never "done".
- Quota test: planned uploads per day stay at or under 100 calls in the Video Uploads bucket.

## Where it plugs into the journey
- [[cj-04-access-connections]] connects the YouTube channel and Search Console.
- [[cj-05-analysis-initial-review]] audits channel metadata, captions, chapters and the video indexing report.
- [[cj-08-creative-direction]] selects owned footage and the thumbnail style.
- [[cj-09-production]] edits, captions, writes metadata and builds the watch page.
- [[cj-10-quality-assurance]] runs the chapter, caption, thumbnail, disclosure, real-footage and schema tests.
- [[cj-11-client-review-revisions]] approves the title, thumbnail and declarations.
- [[cj-12-delivery-publishing]] uploads (private, then public on approval) and publishes the watch page.
- [[cj-13-reporting-retention]] reports views, CTR, retention, indexing and attributed conversions.

## Compliance and risks
- **Code finding (22/10/2026, [INFERENCE] from reading `lib/video/youtube-uploader.ts` lines 183–185):** the upload `status` sets `privacyStatus` and `selfDeclaredMadeForKids: false` but never `containsSyntheticMedia`. Synthetic-media disclosure is therefore not wired. Separately, the preset metadata templates in the same file set `privacyStatus: 'public'` (lines 358 and 382), and the playlist helper defaults to public (line 280). A private-first review therefore depends on the caller or an upstream gate.
- **Policy drift:** older YouTube guidance restricted unverified API projects to private viewing. Today's `videos.insert` page says they are "not restricted". Re-check before relying on either.
- **YouTube altered/synthetic policy and spam policy** — https://support.google.com/youtube/answer/14328491 and https://support.google.com/youtube/answer/2801973
- **ACL:** before-and-after videos and results claims must be genuine and substantiated — https://www.accc.gov.au/business/advertising-and-promotions/false-or-misleading-claims
- **Real-footage-only (founder rule):** no invented scenes, people or job results; generative edits only through the grounded pipeline, labelled when realistic.
- **Consent and privacy:** people and customer property on camera need consent; see [[cj-x4-privacy-consent-cost]].
- **Music and licence:** only licensed audio (Content ID claims); Remotion's custom licence may need a company licence.

## Sources
1. https://support.google.com/youtube/answer/16090438
2. https://support.google.com/youtube/answer/9884579
3. https://support.google.com/youtube/answer/2734796
4. https://support.google.com/youtube/answer/72431
5. https://support.google.com/youtube/answer/2801973
6. https://support.google.com/youtube/answer/10059070
7. https://support.google.com/youtube/answer/14328491
8. https://support.google.com/youtube/answer/154235
9. https://developers.google.com/search/docs/appearance/video
10. https://developers.google.com/search/docs/appearance/structured-data/video
11. https://schema.org/VideoObject
12. https://support.google.com/webmasters/answer/9495631
13. https://developers.google.com/youtube/v3/docs/videos/insert
14. https://developers.google.com/youtube/v3/getting-started
15. https://developers.google.com/youtube/v3/docs/videos
16. https://developers.google.com/youtube/analytics
17. https://www.accc.gov.au/business/advertising-and-promotions/false-or-misleading-claims
18. https://github.com/SYSTRAN/faster-whisper
19. https://github.com/m-bain/whisperX
20. https://github.com/Breakthrough/PySceneDetect
21. https://github.com/Zulko/moviepy
22. https://github.com/remotion-dev/remotion

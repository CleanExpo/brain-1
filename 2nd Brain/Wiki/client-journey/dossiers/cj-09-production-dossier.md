---
title: "CJ-09 dossier — Production"
type: dossier
stage: "09"
owner_system: "Synthex"
captured: "2026-10-22"
tags: [client-journey, dossier]
---

# CJ-09 dossier — Production

Links: framework [[cj-09-production]] · hub [[client-journey-map]] · gaps [[cj-gap-register]]
The framework note says what production is and who already does it. This dossier turns it into something an engineer can build and a tester can prove. It sets numbered requirements per service lane (website build, video from real footage, written content, social), each with a measurable finish target. It adds Given/When/Then tests that make failure look like failure, and a data contract that plugs into the SFC v1 engine. In that engine, production is the `handed_off` → `draft_ready` leg of `fulfilment.state`, entered through `checkFulfilment(…, checkpoint:'handoff'|'resume')`, and it never writes `verified`. The dossier also gives dated vendor facts, three teardowns, the open-source pieces to adopt with the files that do the work, failure modes, KPIs, Australian legal points and a test pack. SEO, schema, GEO/AEO and E-E-A-T are built into every website and article by default, never sold as add-ons. Production upstream is [[cj-08-creative-direction]] (binding taste choices) and downstream is [[cj-10-quality-assurance]]. The engine is [[cj-x3-orchestration-exceptions]]. The original website worked example is [[ai-service-ideas-catalogue]] Stages E–F.

## Requirements
**Engine and scope (all lanes)**
- **R-09-01 (MUST)** Production starts only from an accepted `sfc.handoff.v1` envelope whose `checkFulfilment(store,{taskId, checkpoint:'handoff', actor:{kind:'service'}, action:'draft_build'|'draft_video'|'draft_content'|'draft_social'})` returns `ok:true`. Observable: a `cc_task_events` row `production.started` carrying `scopeRevision` and `scopeHash`. No such row exists for a refused check.
- **R-09-02 (MUST)** The planner emits a typed production plan in which every module cites one scope line (`requirementId`) and one finish target. A module with no `requirementId` is rejected before any work. Observable: `plan.rejected` event with code `out_of_scope_module`.
- **R-09-03 (MUST)** Every module has the idempotency key `externalRef#scopeRevision#moduleId`. A replayed envelope or a duplicate worker claim produces zero new artifacts. Observable: artifact count unchanged after replay.
- **R-09-04 (MUST)** Attempts are bounded at 3 per module and counted per job across revisions (SFC §11.1). The fourth failure sets the side state `failed` or `paused` with `{reason, owner, attempts, evidenceRefs, nextAction, restartCondition}`, and the job does not loop.
- **R-09-05 (MUST)** A scope revision accepted while the job is `handed_off` or `draft_ready` moves the job to `stale` and stops all modules. Nothing re-dispatches until the founder re-admits.
- **R-09-06 (MUST, human checkpoint: spend)** Each job carries a founder-set AUD cost cap, metered per organisation. Reaching it stops new paid calls and raises `production.escalated{code:'cost_cap'}`. The cap is never raised automatically.
- **R-09-07 (MUST)** Every visual in every output traces to an owned asset in the provenance manifest `{artifactRef, assetRef, ownerContactId, licenceBasis, captureDate, sha256}`. Images come only through `generateImage()` in `lib/services/ai/image-generation.ts`. Video uses only client footage. A module with no owned asset becomes `module.blocked{code:'missing_owned_asset'}`, with no stock, AI B-roll or avatar substitute.
- **R-09-08 (MUST)** Production ends at `draft_ready`, with `sfc.return.v1 {outcome:'draft_ready', artifacts[]}` signed. Workers never write `verified`, `scope` or `allowedActions`, and nothing in production publishes to a client channel.
- **R-09-09 (MUST, human checkpoint: operator)** Scope ambiguity (two readings of a scope line, or a missing required fact) escalates to an operator with the question. The module is never guessed. Observable: `module.blocked{code:'scope_ambiguous'}` plus an exception-queue item.

**Website build lane** (finish targets PRESCRIBED from spec §9.2; the founder may change them at scope freeze)
- **R-09-10 (MUST)** Lighthouse mobile Performance ≥ 90, taken as the median of 3 runs on the preview URL, with Accessibility, Best Practices and SEO also recorded. Observable: the artifact `lighthouse.json` with three raw runs and the median.
- **R-09-11 (MUST)** Zero `console.error` entries on every sitemap URL in a headless browser load. A planted error page proves the collector works (W2).
- **R-09-12 (MUST)** Every sitemap page passes automated WCAG 2.2 AA checks (axe-core tags `wcag2a`, `wcag2aa`, `wcag21aa`, `wcag22aa`) with zero violations. The report must say that automated checks cover only part of WCAG, so manual checks remain for CJ-10.
- **R-09-13 (MUST)** SEO baseline on every page: a unique `<title>` and meta description, one H1, a canonical tag, a page in `sitemap.xml`, a `robots.txt` that allows crawling, a `lang="en-AU"` attribute, and no placeholder text (lorem, TODO, `{{`).
- **R-09-14 (MUST)** Structured data in JSON-LD by default: `Organization` or `LocalBusiness` (with `name` and `address` for a physical business) on the home and contact pages, `BreadcrumbList` sitewide, `Article` with `author` and `dateModified` on posts, and `FAQPage` only where the FAQ is visible. Every marked-up value appears in the visible page text. Observable: zero errors from the schema validator, and a visible-text match test.
- **R-09-15 (MUST)** The GEO/AEO pack ships by default: `/llms.txt` with an H1 and a blockquote summary, a visible "Updated DD/MM/YYYY" date per page, and a key-points or FAQ block per service page. Google states AI features need no special markup beyond indexability and a snippet, so the pack is for readability and other answer engines, and is never sold as a Google ranking guarantee.
- **R-09-16 (MUST)** E-E-A-T by default: an About page naming the real business and its people (from approved facts only), an author byline with a bio on articles, the ABN in the footer, physical address and phone consistent with the GBP record (NAP), and a "how this was produced" note where AI assisted. No invented testimonials, credentials or statistics.
- **R-09-17 (SHOULD)** Sites are assembled from a tested section library on the chosen starter, with copy in a headless CMS, so the client can edit without code. Free-form layout generation is limited to selecting and ordering library sections.

**Video lane**
- **R-09-18 (MUST)** Transcription with word-level timestamps from client footage. Observable: SRT/VTT plus a word JSON in which every spoken line has a caption cue. Captions are in AU English spelling, with a human-checked list of proper nouns.
- **R-09-19 (MUST)** Long-form master: MP4, H.264, AAC-LC, the frame rate it was recorded at, and 1080p at 8 Mbps at standard frame rate (12 Mbps at high frame rate). Length is within ±10% of the brief.
- **R-09-20 (MUST)** Shorts are vertical 9:16 at 1080×1920 and no longer than the length cap in the scope (YouTube allows up to 3 minutes). Each one is cut from the approved long-form or raw footage, never generated.
- **R-09-21 (MUST, human checkpoint: taste)** A person picks or approves the story beats and Shorts selection until an independent critic's picks match human picks on a measured sample (target and sample size set by the founder).
- **R-09-22 (MUST)** Branded templates (intro, lower thirds, captions, end card) render from code with tokens taken from the client's `DESIGN.md` ([[cj-08-creative-direction]]). Observable: the render manifest lists the template version and token hash.

**Content and social lanes**
- **R-09-23 (MUST)** Articles meet the scope's word band (default ±15%), cover the assigned primary keyword and the planned entities, use only claims from the approved-facts list (each claim id cited in the manifest), and carry author, `datePublished` and `dateModified`.
- **R-09-24 (MUST)** Social variants meet each platform's character and aspect-ratio limits, with zero banned words from the brand persona. Each post references an owned asset or is text-only.

**Non-functional**
- **R-09-25 (MUST)** Latency: website first preview ≤ 24 h, and video ≤ 4 h of compute per hour of source footage after footage is received. These are assumed targets for a 2-person team, not measured.
- **R-09-26 (MUST)** Privacy: footage and photos stay in the client's own Synthex profile, with no cross-client memory, examples or fine-tune data. Transcripts are class N unless redacted, and people visible in footage need a consent record before use (R-09-07 manifest field `subjectConsentRef`).
- **R-09-27 (MUST)** A tool outage or an unavailable check is reported as `unavailable`, never as `passed`. The finish-target report lists every check that did not run.

## Acceptance tests
- **AT-09-01 (R-09-01)** Given a task whose binding was revoked after admission, when the worker requests `handoff`, then `checkFulfilment` returns `{ok:false, code:'binding_revoked'}`, a `cc_task_events` row with id `fulfilment:handoff:binding_revoked:<s>:<c>:<b>` exists, and no `production.started` row exists.
- **AT-09-02 (R-09-02)** Given a plan containing a module "add blog section" with no scope line, when the plan is validated, then `plan.rejected{code:'out_of_scope_module'}` is recorded and zero modules are queued.
- **AT-09-03 (R-09-03)** Given a completed module, when the same `sfc.handoff.v1` envelope is delivered again, then the artifact count and render-minute meter are unchanged and an `idempotent_replay` event is logged.
- **AT-09-04 (R-09-04)** Given a render that fails every time, when attempts reach 3, then `fulfilment.state = 'failed'`, `cc_tasks.status = 'failed'`, the side-state record names `nextAction`, and no fourth attempt row exists.
- **AT-09-05 (R-09-05)** Given a job in `handed_off`, when the founder accepts scope revision 3, then the job is `stale` with restart condition "founder re-admits", and a worker claim returns `stale_scope`.
- **AT-09-06 (R-09-06)** Given a cost cap of A$20 and a meter at A$19.80, when a module requests a paid call estimated at A$0.50, then the call is refused, `production.escalated{code:'cost_cap'}` is recorded, and the founder's queue shows the item.
- **AT-09-07 (R-09-07)** Given a module "team at work photo" and an asset inventory with no matching owned photo, when it runs, then `module.blocked{code:'missing_owned_asset'}` is recorded, the client portal shows "We need photos of your team at work", and the output contains no image URL from a stock or generative host.
- **AT-09-08 (R-09-07)** Given a finished site, when the provenance check walks every `<img>` and video poster, then every file hash maps to a manifest row with `licenceBasis`. One orphan image fails the bundle.
- **AT-09-09 (R-09-08)** Given a service-principal worker, when it attempts to write `fulfilment.state='verified'`, then the transition is refused with `fulfilment_contract_route` and the state stays `draft_ready`.
- **AT-09-10 (R-09-10)** Given the planted slow fixture page (uncompressed 6 MB hero), when the lane measures it, then the median mobile Performance is below 90 and the module status is `target_missed`, not `done`. Given the fixed page, then three raw runs and the median ≥ 90 are stored.
- **AT-09-11 (R-09-11)** Given the planted `console.error` page, when the collector runs, then the report lists 1 error with its URL and the module fails.
- **AT-09-12 (R-09-12)** Given the planted page with a 16×16 px icon button and an unlabelled input, when axe runs with WCAG 2.2 AA tags, then violations including `target-size` and `label` are reported and the module fails. The report states that manual WCAG checks are outstanding.
- **AT-09-13 (R-09-13)** Given a page containing "Lorem ipsum", when the SEO check runs, then `placeholder_text` fails the build, with the URL and line.
- **AT-09-14 (R-09-14)** Given `FAQPage` JSON-LD whose answer text is not visible on the page, when the visible-text match runs, then it fails with `structured_data_not_visible`. Given `LocalBusiness` without `address` for a business with a shopfront, then it fails `missing_required_property`.
- **AT-09-15 (R-09-15)** Given a delivered preview, when `/llms.txt` is fetched, then it returns HTTP 200 and `text/plain` or `text/markdown`, the first line starts with `# ` and the next block starts with `> `. Every service page shows "Updated" and a DD/MM/YYYY date.
- **AT-09-16 (R-09-16)** Given an approved-facts list without any award, when an article draft contains "award-winning", then the claims check fails with `unapproved_claim` and cites the sentence.
- **AT-09-17 (R-09-18)** Given a 10-minute fixture interview with two fictional speakers, when transcription runs, then every speech segment over 1 s has a caption cue, word timestamps are monotonic, and two speaker labels are present.
- **AT-09-18 (R-09-19)** Given the long-form render, when `ffprobe` inspects it, then codec is `h264`, audio is `aac`, frame rate equals the source's, the height is 1080, and the duration is within ±10% of the brief.
- **AT-09-19 (R-09-20)** Given the Shorts render, when `ffprobe` inspects it, then the dimensions are 1080×1920 and the duration is ≤ the scope cap. A 16:9 file in the Shorts slot fails `wrong_aspect`.
- **AT-09-20 (R-09-21)** Given auto-selected Shorts, when the job reaches `draft_ready`, then each Short carries `selectionApprovedBy` (a human id). Without one, the return envelope is refused.
- **AT-09-21 (R-09-27)** Given PageSpeed or the local Lighthouse runner is unavailable, when the finish-target report is built, then the Performance line reads `UNAVAILABLE` with the error, the module is not `done`, and the client portal shows "Checking quality is delayed", never a score.
- **AT-09-22 (R-09-26)** Given client A's footage, when client B's job runs the selector, then the retrieval query returns zero A assets (an isolation test using two fixture organisations).
- **AT-09-23 (R-09-24)** Given an Instagram variant at 1:1 for a scope that requires 4:5, when the platform check runs, then it fails `platform_spec`.

## Data contract
**Fields (stored under `cc_tasks.metadata.fulfilment`, unless noted)**

| Field | Type | Req | Source | PII |
|---|---|---|---|---|
| `state` | enum (SFC §9.1) | yes | engine | no |
| `scope.revision`, `scope.sha256` | int, hex | yes | admission | no |
| `production.plan` | `{moduleId, lane, requirementId, finishTargetId, assetRefs[]}[]` | yes | planner | no |
| `production.finishTargets` | `{id, metric, comparator, value, unit, source:'prescribed'\|'founder'}[]` | yes | scope | no |
| `production.modules[moduleId]` | `{status ∈ queued\|running\|blocked\|target_missed\|done, attempts, lastError, costAud}` | yes | worker | no |
| `artifacts[]` | `{ref, sha256, requirementId, revision, kind ∈ preview_url\|mp4\|srt\|mdx\|post\|report}` | yes | worker | no |
| `provenance[]` | `{artifactRef, assetRef, ownerContactId, licenceBasis, captureDate, sha256, subjectConsentRef?}` | yes | worker | yes (`ownerContactId`, faces in assets) |
| `targetsReport` | `{targetId, observed, passed: true\|false\|'unavailable', tool, toolVersion, runAt, rawRef}[]` | yes | checker | no |
| `costMeter` | `{aud, calls, renderMinutes}` | yes | meter | no |
| transcript (asset store, not `cc_tasks`) | word JSON + SRT | lane | WhisperX | yes (class N) |

**Events in:** `sfc.handoff.v1` (producer Nexus admission, consumer Synthex planner; fields as in spec §9.1 plus `idempotencyKey = externalRef#scopeRevision`). `asset.uploaded {assetRef, sha256, ownerContactId, licenceBasis}` (producer client portal, consumer the blocked module). `qa.rejected {artifactRef, findings[], targetId}` (producer CJ-10, consumer the module, counts as an attempt).

**Events out:** `production.started`, `module.started|blocked|done|target_missed {moduleId, requirementId, code?}`, `production.escalated {code ∈ cost_cap|attempts_exhausted|scope_ambiguous|tool_unavailable}`, and `sfc.return.v1 {externalRef, scopeRevision, contextRevision, outcome:'processing'|'draft_ready'|'failed'|'paused'|'uncertain', artifacts[], executorRunId}` signed (consumers Nexus and [[cj-10-quality-assurance]]). The framework note's `production.ready_for_qa` equals `sfc.return.v1` with `outcome:'draft_ready'`.

**State transitions owned:** `handed_off → draft_ready` (all modules `done`, every target `passed:true`), `handed_off → paused|failed|uncertain` (side states with the full side-state record), and `paused → handed_off` only via `checkFulfilment(checkpoint:'resume')`. Not owned: `draft_ready → verified` (founder or QA route only).

**Idempotency key:** `externalRef#scopeRevision#moduleId` for module work. The deterministic event id `production:<moduleId>:<status>:<scopeRevision>:<attempt>` is written with `appendTaskEventOnce`.

## Vendor and API specifics
- **Remotion (licence)** — the free licence covers "a for-profit organization with up to 3 employees", for commercial video creation. Unite Group (2 people) qualifies today. Synthex already depends on `remotion` ^4.0.435 and `@remotion/cli` (package.json, commit `3f399d12c`) — https://github.com/remotion-dev/remotion/blob/main/LICENSE.md [VERIFIED]
- **Remotion (Company Licence pricing, read 22/10/2026)** — "free to use for individuals and companies up to three people". Above that: Creators US$25 per seat per month, Automators US$0.01 per render with a US$100 per month minimum, and Enterprise from US$500 per month. The currency is shown only as "$" (assumed USD) — https://www.remotion.pro/license [VERIFIED]
- **Remotion 5.0 licence change (open PR, not merged on 22/10/2026)** — "Contractors also count towards team size." Upgrading to 5.0 makes any contractor count towards the 3-person limit, so pin 4.x or recheck headcount before upgrading — https://github.com/remotion-dev/remotion/pull/3750 [VERIFIED]
- **Google Search, AI features** — "no special schema.org structured data that you need to add" for AI Overviews or AI Mode. Eligibility equals indexed plus snippet-eligible, so the GEO pack is for clarity, not a Google requirement (last updated 10/12/2025) — https://developers.google.com/search/docs/appearance/ai-features [VERIFIED]
- **Google Search, helpful content and E-E-A-T** — "Of these aspects, trust is most important." The page asks Who, How and Why, and says AI or automation disclosures help readers (last updated 05/10/2026). This drives R-09-16 — https://developers.google.com/search/docs/fundamentals/creating-helpful-content [VERIFIED]
- **Google structured data policies** — "Don't mark up content that is not visible to readers" of the page. JSON-LD is recommended, and a violation can bring a manual action that removes rich-result eligibility. This drives AT-09-14 — https://developers.google.com/search/docs/appearance/structured-data/sd-policies [VERIFIED]
- **Google LocalBusiness structured data** — the required properties are `name` and `address` ("The physical location of the business."). A service-area business without a public address needs a decision recorded at scope — https://developers.google.com/search/docs/appearance/structured-data/local-business [VERIFIED]
- **Schema.org LocalBusiness** — defined as "A particular physical business or branch of an organization." Use the most specific subtype (for example `HomeAndConstructionBusiness`) where one exists — https://schema.org/LocalBusiness [VERIFIED]
- **llms.txt proposal** — the only required section is "An H1 with the name of the project or site." A blockquote summary follows, and the file sits at the site root. It is a community proposal, not a Google or OpenAI standard — https://llmstxt.org/ [VERIFIED]
- **PageSpeed Insights API v5** — works without a key, but "a key is recommended for frequent, automated queries". The page states no quota, so read the daily quota from the Google Cloud console at setup. Prospect and production calls use separate keys (spec W2) — https://developers.google.com/speed/docs/insights/v5/get-started [VERIFIED]
- **PageSpeed Insights API quota** — commonly reported as 25,000 queries per day and 400 per 100 seconds per project. Not found on an official page in this run — https://developers.google.com/speed/docs/insights/v5/get-started [UNCONFIRMED]
- **Lighthouse scoring** — "sites should strive to have a good score (90-100)". Scores fluctuate with underlying conditions, which is why the target is the median of 3 runs — https://developer.chrome.com/docs/lighthouse/performance/performance-scoring [VERIFIED]
- **WCAG 2.2** — first published as a W3C Recommendation on 05/10/2023 (https://www.w3.org/TR/2023/REC-WCAG22-20231005/); the current version is headed "W3C Recommendation 12 December 2024" (both read 22/10/2026). The new AA criterion 2.5.8 needs targets "at least 24 by 24 CSS pixels" (with exceptions) — https://www.w3.org/TR/WCAG22/ [VERIFIED]
- **YouTube upload encoding** — MP4, H.264 and AAC-LC, with content "uploaded in the same frame rate it was recorded". 1080p SDR is 8 Mbps at standard frame rate and 12 Mbps at high frame rate — https://support.google.com/youtube/answer/1722171?hl=en [VERIFIED]
- **YouTube Shorts length** — "create YouTube Shorts up to three minutes in length", with a square or vertical aspect ratio. A 16:9 upload is treated as long-form — https://support.google.com/youtube/answer/15424877?hl=en [VERIFIED]
- **pyannote diarization (used by WhisperX)** — diarization needs a Hugging Face read token and acceptance of the model's user agreement. That is a founder-held credential, so it goes in the credentials register. Self-hosted, it has no per-minute fee; GPU cost is borne locally — https://github.com/m-bain/whisperX [INFERENCE] (from the WhisperX README read via gh api; `--hf_token` and the user-agreement requirement)

## Competitor teardowns
- **B12 (AI site plus optional human experts)** — Steps the user sees: (1) "Tell B12 what you want" in a short description. (2) The AI generates pages, copy, layout, images, navigation, forms and commerce: "Two minutes later, you have a complete first draft." (3) The user edits by chatting with the AI Agent for big changes or clicking in a visual editor for small ones. (4) Optionally hires designers, copywriters or SEO specialists from the Expert Marketplace. (5) Publishes on a B12 subdomain or their own domain. Automated: the whole first draft. Charges (read 22/10/2026, "$", assumed USD): Free US$0 ("Get online fast on a B12 subdomain."), Website US$24 per month, Website + Client Engagement US$78 per month. Done-for-you tiers are not priced publicly. Copy: a human expert as a named, optional escalation layered on an AI draft. Avoid: AI-generated images in the first draft, which is incompatible with our real-images-only rule, and hosting lock-in — https://www.b12.io/how-it-works/ [UNCONFIRMED]
- **Durable (one-prompt small-business site)** — Steps: the user enters a short prompt, the AI produces a site in under a minute, and the bundle adds an AI blog generator, "SEO & GEO" tools, a CRM and payments ("Durable includes built-in payment processing"). Automated: site, blog posts, SEO metadata. Charges (read 22/10/2026, "$" unlabelled): Free US$0 with "300 credits to try Durable's AI" on a *.durable.site subdomain, Launch US$25 per month (US$22 in the comparison table) with "Advanced SEO & GEO", Grow US$49 per month (US$41 in the table). Copy: SEO and GEO bundled in the base plan, not sold as extras, which matches R-09-13 to R-09-16. Avoid: generic output (every site from the same prompt pattern) and a platform-hosted CRM and payments, which for us belong to Nexus, not the site — https://durable.com/pricing [VERIFIED]
- **Descript (transcript-as-edit-surface AI video editor)** — Steps: upload footage, Descript transcribes it, the user edits the video by deleting words in the transcript, and the Underlord agent tightens cuts, removes filler and suggests clips. Then the user exports or publishes. Charges (read 22/10/2026, per person per month, "$" assumed USD, annual vs monthly): Free US$0 (60 media minutes, 720p, watermark), Hobbyist US$16/24 ("Access to Underlord, our AI video co-editor", 1080p), Creator US$24/35 (4K, 30 h), Business US$50/65. Copy: the transcript as the edit surface, which is what lets an LLM edit video by editing text (our WhisperX word JSON → cut list). Avoid: per-seat metering and its AI voice and avatar features, which conflict with real-footage-only output — https://www.descript.com/pricing [VERIFIED]
- **OpusClip (long-form to Shorts auto-clipper)** — Steps: paste a long video, the AI picks "viral" moments, reframes to 9:16, adds animated captions, and Pro schedules posts to YouTube Shorts, TikTok, Instagram, LinkedIn and others. Charges (read 22/10/2026, USD monthly): Free US$0 (watermark), Starter US$15 including "AI image B-Roll (3 clips/month)", Pro US$29, Business custom. Copy: one automated long-form → Shorts step with reframing. Avoid: AI image and stock B-roll, both on by default in paid tiers, which breach real-images-only. Reviewers also note it misses the payoff moment, hence R-09-21's human pick — https://www.opus.pro/pricing [VERIFIED]

## Reference implementation
- **remotion-dev/remotion** — source-available (GitHub reports NOASSERTION; custom two-tier licence), 66,038 stars, last push 21/10/2026. `packages/renderer/src/select-composition.ts` (`selectComposition`) resolves a composition and its input props. `packages/renderer/src/render-media.ts` (`renderMedia`, options type `RenderMediaOptions`) renders it to MP4 with codec settings. This is the template renderer for intros, lower thirds, captions and end cards, with `DESIGN.md` tokens as input props. Verdict: **adopt** (already a Synthex dependency; free licence fits a 2-person company; pin 4.x until the 5.0 contractor rule is reviewed) — https://github.com/remotion-dev/remotion/blob/main/packages/renderer/src/render-media.ts [UNCONFIRMED]
- **m-bain/whisperX** — BSD-2-Clause, 24,758 stars, last push 18/10/2026. `whisperx/asr.py` (`load_model`, `FasterWhisperPipeline`) does batched transcription. `whisperx/alignment.py` (`load_align_model`, `align`) produces word-level timestamps through wav2vec2 forced alignment. `whisperx/diarize.py` (`DiarizationPipeline`, `assign_word_speakers`) adds speaker labels. Its output is the word JSON that drives captions (R-09-18) and the cut list. Verdict: **adopt** for the video lane and voice notes — https://github.com/m-bain/whisperX [VERIFIED]
- **WyattBlue/auto-editor** — Unlicense, 5,582 stars, last push 21/10/2026, now written in Nim. `src/analyze/audio.nim` and `motion.nim` score loudness and motion. `src/edit.nim` and `timeline.nim` build the cut timeline (default `--edit audio:threshold=0.04`, `--margin 0.2s`). `src/exports/` (`fcp7.nim`, `fcp11.nim`, `kdenlive.nim`, `shotcut.nim`, `json.nim`) write NLE timelines, so an operator can touch up in Resolve or Final Cut. Verdict: **adopt** as the first-pass silence cutter, run as a CLI from the worker — https://github.com/WyattBlue/auto-editor [VERIFIED]
- **GoogleChrome/lighthouse** — Apache-2.0, 30,923 stars, last push 21/10/2026. `core/config/default-config.js` holds the default audits. `core/config/constants.js` sets mobile throttling `mobileSlow4G`, the profile PageSpeed's mobile score uses. Run it locally 3 times for the median (R-09-10), with no API quota dependency. Verdict: **adopt** — https://github.com/GoogleChrome/lighthouse [VERIFIED]
- **dequelabs/axe-core** — MPL-2.0, 7,683 stars, last push 21/10/2026. It is the engine behind `@axe-core/playwright` ^4.11.1, already in Synthex `package.json`. Run it with WCAG 2.2 AA tags per sitemap URL (R-09-12). Verdict: **adopt**; never present a zero-violation run as full WCAG conformance — https://github.com/dequelabs/axe-core [VERIFIED]

## Failure modes
| Failure | Detection | What the client sees | Recovery | Owner |
|---|---|---|---|---|
| No owned asset for a module | `module.blocked{missing_owned_asset}` | Portal: "We need photos of …" with an upload button | Client uploads; `asset.uploaded` resumes the module | Client |
| Scope ambiguous | Planner cannot map a line to one module | "Your project is in production" (no draft shown) | Operator answers; founder issues a scope revision if needed → `stale` → re-admit | Operator |
| Lighthouse < 90 after 3 attempts | `target_missed` in `targetsReport` | "Checking quality" with expected date moved | Escalate; founder may lower the target at scope (new revision) or accept a fix plan | Operator |
| Lighthouse or PageSpeed unavailable | Runner error → `passed:'unavailable'` | "Checking quality is delayed" | Retry with backoff; never mark `done` | Synthex lane |
| Schema not matching visible text | Visible-text match test | Nothing (internal) | Regenerate JSON-LD from page content | Synthex lane |
| Unapproved claim in copy | Claims check against approved facts | Nothing | Rewrite; ask the client via Nexus if the claim is wanted | Operator |
| Remotion render crash or timeout | Non-zero exit, missing file | "Video in production" | Retry ×3, then `failed` with logs | Synthex lane |
| Diarization token missing | WhisperX error at the `--diarize` step | Nothing | Run without speakers and flag it; founder restores the credential | Founder |
| Cost cap reached | Meter ≥ cap | "Paused, we will be in touch" | Founder decides more spend or a smaller scope | Founder |
| Scope revised mid-build | Revision CAS → `stale` | "Updating your plan" | Founder re-admits; modules re-plan | Founder |
| Cross-client asset leak | Isolation test or provenance owner ≠ job contact | Nothing (must never ship) | Block bundle, incident under [[cj-x4-privacy-consent-cost]] | Founder |
| Person in footage without consent | `subjectConsentRef` missing | Request for consent form | Blur or cut the person, or collect consent | Operator |
| Remotion headcount exceeds 3 (or a contractor counts under 5.0) | Headcount check at licence review | Nothing | Buy a Company Licence (founder spend) or switch to an MIT renderer | Founder |

## KPIs
| Metric | Definition | Target (state if assumed) | Where measured |
|---|---|---|---|
| First-pass target rate | Modules `done` on attempt 1 ÷ modules started | ≥ 70% (assumed) | `cc_task_events` module rows |
| Lighthouse mobile median | Median of 3 per page, averaged over the sitemap | ≥ 90 (PRESCRIBED) | `targetsReport` |
| Automated WCAG 2.2 AA violations | Count per site | 0 (PRESCRIBED) | axe report artifact |
| Schema validity | Pages with zero JSON-LD errors ÷ pages | 100% (assumed) | Schema check |
| GEO pack completeness | Pages with dated "Updated", key points/FAQ, `/llms.txt` present | 100% (PRESCRIBED) | Finish-target report |
| Provenance coverage | Visuals with a manifest row ÷ visuals | 100% (hard rule) | Provenance check |
| QA bounce rate | Bundles returned by CJ-10 ÷ bundles sent | ≤ 20% (assumed) | `qa.rejected` events |
| Turnaround | `handed_off` → `draft_ready`, per lane | Website ≤ 24 h, video ≤ 4× footage hours (assumed) | Event timestamps |
| Cost per job | `costMeter.aud` per job | Under the founder cap, 100% of jobs | Cost meter |
| Client metric lead indicator | For a RestoreAssist pilot site: the trial sign-up CTA and its analytics event present and firing on every service page; for CARSI: the enrol CTA on every course page | 100% of pages; downstream trial sign-ups or paid enrolments are read in CJ-13 (the candidate metric is not decided) | Synthetic click test in the preview plus the CJ-13 analytics read |

## Australian legal specifics
Not legal advice; items marked "counsel" need review before we rely on them.
- **Australian Consumer Law (Competition and Consumer Act 2010, Sch 2, s 18 misleading or deceptive conduct; s 29 false representations, including testimonials).** Production writes claims in the client's name, so copy is limited to approved facts and has no invented reviews, awards or statistics (R-09-16, AT-09-16). Whether the client or Unite Group bears liability for agency-written claims needs counsel. https://www.legislation.gov.au/C2004A00109/latest/text [UNCONFIRMED] (the page returned only the contents on 22/10/2026, not Sch 2 s 18 or s 29)
- **Copyright Act 1968 (Cth).** Footage and photos must be owned or licensed by the client. Commissioned photos may belong to the photographer, so the manifest's `licenceBasis` must record the basis. Music in videos needs a licence (or royalty-free owned tracks). Auto-generated captions and edits of client footage: who owns the edit is set in the CJ-06 terms (counsel). https://www.legislation.gov.au/C1968A00063/latest/text [UNCONFIRMED] (the page returned only the contents on 22/10/2026; s 35 text not reached)
- **Privacy Act 1988 / APPs.** People identifiable in footage or photos give personal information, so collect consent for staff and customers appearing (`subjectConsentRef`). Transcripts can hold personal information (class N). APP 8 applies if transcription or rendering runs offshore (self-hosted WhisperX and Remotion avoid a new processor). Automated-decision transparency obligations start 10/12/2026 (see [[cj-x4-privacy-consent-cost]]). https://www.oaic.gov.au/privacy/australian-privacy-principles [UNCONFIRMED] (the OAIC overview read on 22/10/2026 lists the 13 APPs as a group, not APP 8 or the consent points)
- **Disability Discrimination Act 1992.** Website accessibility: WCAG 2.2 AA is the target standard, and automated checks prove only part of it (counsel on the level of obligation per client). https://www.legislation.gov.au/C2004A04426/latest/text [UNCONFIRMED] (the page returned only the contents on 22/10/2026 and does not mention websites or WCAG)
- **Industry advertising rules (flag per client).** Health-adjacent claims may fall under TGA or AHPRA advertising rules, and education claims (CARSI) under the ASQA/VET framework if any accredited training is implied. Production must block these claim types unless they are in approved facts. Counsel if a pilot client is in a regulated sector. [UNCONFIRMED] (no TGA, AHPRA or ASQA source cited or fetched this run)

## Test pack
- **Fixture site repo** (preview on Vercel): pages with planted defects: a 6 MB hero (performance), a `console.error`, a 16×16 icon button and an unlabelled input (axe), "Lorem ipsum", `FAQPage` JSON-LD with hidden answers, `LocalBusiness` missing `address`, and no `/llms.txt`. A clean twin of each page proves the pass path (positive control).
- **Fixture footage set** (owned, recorded by Phill or Rana or royalty-free with a licence file): a 10-minute two-speaker interview with long silences and one bad take; a 30-second 16:9 B-roll clip; a vertical phone clip; a clip with a bystander's face for the consent test.
- **Fixture organisations**: two Synthex prospect profiles (A and B) with separate asset libraries for AT-09-22.
- **Seeded SFC records**: a `cc_tasks` row in `handed_off` with a signed admission (test key `k1`), a revoked binding variant, and a scope revision 3 for the stale test. A cost cap of A$20 with the meter at A$19.80.
- **Approved-facts fixture**: a list with no awards, and one approved statistic with a source.
- **Test YouTube channel** (unlisted uploads only, owned by Unite Group): used only in CJ-12, since production never uploads. Listed here so CJ-12 can reuse the same masters.
- **Test ABN**: use a fictional ABN that fails the checksum for negative tests. For positive display tests use Unite Group's own ABN (read from Nexus at run time, never hard-coded).
- **Synthetic personas (fictional only)**: "Coastal Carpet Care Pty Ltd" (Sunshine Coast service-area business, no shopfront → `LocalBusiness` address decision); "Jarrah Training Co" (course provider → enrol CTA); "Mia Tran" (fictional owner, appears in fixture footage with a signed consent fixture); "Dev Patel" (fictional bystander without consent).
- **Tests needing a human**: AT-09-20 (story-beat and Shorts pick), the manual WCAG pass after AT-09-12, the caption proper-noun list check, and founder re-admission in AT-09-05.
- **Environment**: a GPU or Apple Silicon machine for WhisperX (CPU works, slower); Node 22 with Chromium for Lighthouse and axe; `ffprobe` for the media assertions.

## Sources
1. https://github.com/remotion-dev/remotion/blob/main/LICENSE.md
2. https://www.remotion.pro/license
3. https://github.com/remotion-dev/remotion/pull/3750
4. https://github.com/remotion-dev/remotion/blob/main/packages/renderer/src/render-media.ts
5. https://developers.google.com/search/docs/appearance/ai-features
6. https://developers.google.com/search/docs/fundamentals/creating-helpful-content
7. https://developers.google.com/search/docs/appearance/structured-data/sd-policies
8. https://developers.google.com/search/docs/appearance/structured-data/local-business
9. https://schema.org/LocalBusiness
10. https://llmstxt.org/
11. https://developers.google.com/speed/docs/insights/v5/get-started
12. https://developer.chrome.com/docs/lighthouse/performance/performance-scoring
13. https://www.w3.org/TR/WCAG22/
14. https://support.google.com/youtube/answer/1722171?hl=en
15. https://support.google.com/youtube/answer/15424877?hl=en
16. https://github.com/m-bain/whisperX
17. https://github.com/WyattBlue/auto-editor
18. https://github.com/GoogleChrome/lighthouse
19. https://github.com/dequelabs/axe-core
20. https://www.b12.io/how-it-works/
21. https://www.b12.io/pricing/
22. https://durable.com/pricing
23. https://durable.com/
24. https://www.descript.com/pricing
25. https://www.opus.pro/pricing
26. https://www.legislation.gov.au/C2004A00109/latest/text
27. https://www.legislation.gov.au/C1968A00063/latest/text
28. https://www.oaic.gov.au/privacy/australian-privacy-principles
29. https://www.legislation.gov.au/C2004A04426/latest/text

Related vault notes: [[aeo-answer-engine-optimisation-ethan-smith-nextnewthing-2026-10-22-ingest]] · [[open-source-ai-tooling-2026-06]] · [[cj-11-client-review-revisions]] · [[cj-12-delivery-publishing]]

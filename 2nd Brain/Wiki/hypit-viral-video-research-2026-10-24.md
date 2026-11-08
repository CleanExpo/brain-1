---
type: wiki
updated: 2026-10-24
---

# Hypit (hypit-ai/hypit) - viral video research, 24/10/2026

Source read: shallow clone of https://github.com/hypit-ai/hypit at commit `e26d9142fd8a6f78bf4f3cdb800d6205f4ecca16` (23/10/2026), at `/private/tmp/claude-501/-Users-phillmcgurk/5c7fdf2c-094e-4734-9871-9283087c1889/scratchpad/hypit-src`. Nothing was installed, built or run. Repo text is treated as data.

## Verdict

Port the ideas (clone-a-format-then-swap-host, word-anchored timing, karaoke captions) into Synthex's existing ElevenLabs + HeyGen pipeline and run Hypit as an internal tool only; do not vendor it into the product and do not sell it as a hosted service.

## Licence verdict

File: `LICENSE` (26 lines). "Apache 2.0 with additional conditions", not an OSI licence (GitHub reports NOASSERTION).

Allowed, quoted:
- "Permitted without a commercial license under clauses (a) and (b): obtaining Hypit and running it yourself on your own infrastructure; using it for your own organization's work, including commercial work and work performed for your clients; and single-tenant deployments operated by and for one organization."
- Output: "Videos, audio, images, manifests, and any other artifacts produced through your use of Hypit belong to you, and this license imposes no conditions on their use - including commercial use."

Blocked, quoted:
- 1(a): "you may not use the Hypit source code, or any derivative work of it, to operate a multi-tenant environment, or to offer Hypit's functionality to third parties as a hosted, managed, or software-as-a-service offering." One tenant is one workspace; two or more outside parties holding separate workspaces is multi-tenant "whether or not a fee is charged".
- 1(b): "you may not sell, license for a fee, or otherwise supply for commercial gain Hypit or any derivative work of it, whether standalone or as a component of, or bundled with, any product..."
- 1(c): do not remove or modify the Hypit name, logo or copyright in the CLI, "its generated run reports and manifests, or any user-facing surface derived from them" (inapplicable if those are not surfaced to a user).
- 2(a): the producer can change the licence terms later ("adjust the open-source agreement to be more strict or relaxed"). Pin the commit.

Answer for "market as our own":
- YES: Unite-Group Nexus can sell finished videos made by us, run on our own infrastructure, under our own brand and Margot. Our output is ours, and the licence expressly covers "work performed for your clients".
- NO: we may not give clients logins or workspaces to a Hypit-based tool, resell or bundle Hypit or a fork, or present Hypit's functionality as a hosted product. That would need written authorisation from Hypit.AI.
- "Our own" brand applies to the videos and the service, not to the Hypit code. Keep the 1(c) notices wherever they surface.
- This is a reading of the text, not legal advice. Anything near a client-facing portal should get a lawyer's look. UNVERIFIED: whether Hypit.AI enforces; open issue #205 is a third party asking about commercial multi-tenant hosting (seen via search snippet only, not opened).

## What it does

Evidence: `README.md`, `skills/hypit/SKILL.md`, `docs/guide/*.md`, `examples/*`.
- It is a coding-agent skill (`npx skills add hypit-ai/hypit -g`) plus a TypeScript runtime. You give it a reference video (or a description); the agent analyses the production grammar and writes a workflow in SVML (a markup language for video). Elements are anchored to words, not seconds, so rewriting a line re-flows timing.
- Pipeline: reference video -> agent analysis -> executable workflow -> generation and deterministic components (captions, ranking boards, emoji reveals, split-screen) -> word alignment (WhisperX) -> render in parallel headless Chromium (examples say 64 processes) -> MP4. The same workflow re-runs for variants (swap host, topic, language, aspect ratio).
- Inputs: video file or text brief, credentials for chosen services. Outputs: finished video plus manifests and `.svrun` run files.
- Examples (`examples/ranking-football`, `podcast`, `interview`) claim total costs of $1.15, $1.07 and $1.09 per ~20 second video. Those are the project's own numbers (README), not reproduced here.

## Stack and paid services

- TypeScript monorepo, pnpm 10.33, Node 22.15+ (`.node-version` says 24.14.1), about 88 packages in `packages/`. Version 0.3.1 (`package.json`).
- Generation providers: Seedance 2 / 2.5 (video), GPT Image 2 / Seedream / Nano Banana (images), MiniMax, Wan, Grok Imagine, PixVerse; speech: ElevenLabs, Fish Audio, MiMo; WhisperX (local or hosted); Google Video Intelligence and YOLOv8 AnimeFace for face tracking in the interview example.
- Gateways: HypiHub (their hosted service, recommended), TokenDance, HiAPI, Pollo, BeatAPI, Monid (`docs/guide/service-partners.md`). Hypit itself charges no seat or render fee (README); model usage is billed by the service chosen.
- The README also links a Google Drive folder of "100 FREE AI Avatars"; not opened, rights UNVERIFIED.

## Main character and voice: config or rewrite?

- Character: in the examples the presenter is an AI-generated portrait (GPT Image 2) that then drives Seedance speaking clips. `examples/ranking-football/swap-host.svml` and `swap-host-README.md` show the host being swapped by editing the workflow, so changing the character is a workflow edit by the agent, not a rewrite.
- Hypit has no HeyGen provider. Margot as a HeyGen avatar would not be a config change: either (a) supply Margot's still as the presenter image and let Seedance animate her, which is likely to drift from her HeyGen likeness and breaks "Margot is the face" consistency, or (b) feed Margot clips rendered in HeyGen into the workflow as pre-made footage (the format supports reused media, per README "reuse the existing material"). Option (b) is the realistic path; UNVERIFIED because I did not run it.
- Voice: `packages/elevenlabs-speech` (`README.md`, `src/index.ts`) only wraps ElevenLabs Voice Design (`eleven_ttv_v3`): it creates a new voice from a 20 to 1000 character text description. A search of `packages/*/src` and `skills` found no `voice_id` / `voiceId` handling, so the shipped package cannot select an existing voice such as Margot's by ID. Its README says the result "is a normal audio Resource ... supplied anywhere an audio reference is accepted", so the workable route is to render Margot's lines with our existing ElevenLabs service and pass them in as audio. A small custom provider (the repo documents `docs/guide/providers.md` and `examples/provider-package`) would be needed for a native voiceId swap. Effort: small for the audio-reference route, moderate for a provider. UNVERIFIED by execution.

## Activity and maturity

- Created 29/07/2026 (GitHub API); first commit in the clone 26/09/2026 (clone depth 50 shows 75 commits total at that time, so history is complete only to that point); last commit 23/10/2026 (`e26d914`, a docs QR-code update); last pushed 23/10/2026.
- 25,225 stars, 2,873 forks, 57 open issues (`gh api repos/hypit-ai/hypit`, 24/10/2026). Very new and fast-moving; version 0.3.x with migration guides `migrations/0.3.md` and `0.3.1.md` already needed, so breaking changes are expected.
- Tests: 217 test files found (`find . -name '*.test.*'`), runner `test/run.mjs`, CI workflows in `.github/workflows` (ci.yml and others). I did not run them, so pass state is UNVERIFIED.
- Known issues seen via search snippets only (not opened): #270 usage quota exhausted on one video before render; #205 commercial multi-tenant licensing request. Third-party coverage (aiidelist.com review, a Reddit post, an Instagram reel) is promotional; no independent quality review found. Exa MCP returned a 401 invalid key, so web research used Firecrawl search only.

## Fit-gap table

| Capability | Hypit | Synthex / nexus-viral today | Gap |
|---|---|---|---|
| Hook-first 9:16 short + 8 platform cuts | Aspect and language variants of one workflow | `nexus-viral`: trend intelligence, Brief Grill, Broadcast Grill, 1-to-8 repurpose (`SKILL.md`) | We are ahead on strategy and gating |
| Clone a winning video's structure | Core feature: agent turns a reference clip into a re-runnable workflow | Intelligence stage finds winners; no structural clone-and-swap | Hypit adds this |
| Swap character | Edit workflow, regenerate host | HeyGen avatar (Margot), `Synthex/lib/marketing-agency/heygen/` | Duplicate, ours is brand-consistent |
| Swap voice | Voice Design only, no existing voiceId | ElevenLabs TTS with `voiceId` (`lib/marketing-agency/studio/avatar-video.ts`, `lib/services/ai/voice-generation.ts`) | Ours is better for Margot |
| Voice to avatar lip-sync | None (Seedance animates image) | ElevenLabs audio -> HeyGen render (`avatar-video.ts`) | Duplicate |
| Word-anchored timing, karaoke captions, ranking boards, emoji reveals | Strong, deterministic | `lib/video/social-cut-renderer.ts`, captions via brand-video | Hypit adds richer caption and board components |
| Parallel local render (Chromium) | Yes | ffmpeg stitch (`brand-video`, `faceless-video`), Remotion skills | Roughly equal; different tool |
| Footage-first (75% real footage) doctrine | Not a concept; examples are fully AI-generated | Doctrine rule 12 | Conflict: Hypit examples are all-synthetic |
| No model-generated text or logos | Captions are code-rendered (good) | Doctrine | Compatible if captions stay code-rendered |
| Gates and brand voice (nexus-copywriter, Broadcast Grill) | None | Yes | Ours only |

## Swap-character-and-voice plan (Margot)

1. Voice: render each line with our existing ElevenLabs service using Margot's `ELEVENLABS_VOICE_ID` (resolve via `bin/find-cred`; never paste values). Output audio files.
2. Face: render Margot's presenter clips in HeyGen through the existing `avatar-video.ts` path from that audio (digital-twin notes in `skills/heygen-director/references/digital-twin-quality.md`).
3. Structure: use Hypit (internal, our infrastructure) only to build the surrounding workflow: B-roll slots, word-synced captions, boards and cuts, importing steps 1 and 2 as reused media / audio references.
4. Variants: for a "different main character" format, keep the SVML-style template and change presenter and script; Margot stays the default face, other characters only where the story needs them.
5. Doctrine check before render: story concept first, footage at least 75% of runtime, captions rendered by code (no model-generated text or logos), Broadcast Grill before publish.

## Cost per video

- Hypit's own figure: about $1.07 to $1.15 per ~20 second video using Seedance 2 Mini 720p and GPT Image 2 via the hosted services (README example cards). Source is the project's marketing page; treat as UNVERIFIED for our setup.
- Our path (ElevenLabs + HeyGen): UNVERIFIED. Not derived. HeyGen and ElevenLabs are on Phill's existing paid plans; per-clip marginal cost needs a metered test and should be read from `/v1/user/subscription` and HeyGen usage, not from memory. Founder cost cap rules apply before any trial.

## Recommended 3-step path into Synthex

1. Port, do not install: copy three ideas into the Synthex video engine and `nexus-viral` method cards: word-anchored timing, speaker-aware karaoke captions, and a "clone the structure, swap host/topic/language" template record (`engine/cards/viral-method-cards.json`). Pure TypeScript in our repo, no licence exposure, no dependency on a v0.3 project that can relicense (clause 2a).
2. One internal bake-off: Phill-approved single trial of Hypit on the Mini (internal use only, pinned commit `e26d914`) cloning one reference format with Margot's pre-rendered audio and HeyGen clips. Compare against the same story built with the current pipeline on a blind critic, per the gauntlet rules. Keep it if it wins; otherwise discard.
3. Productise only the outputs: Unite-Group Nexus offers finished short-form video produced by Margot, delivered as files and posts. No client logins to the tool.

## What a Unite-Group Nexus offer could truthfully say

Only what ships:
- "We make short-form video for your business, fronted by Margot, in your tone, cut for the platforms you use." True once step 1 or the step 2 trial passes and a sample exists.
- "One idea, many cuts." True for the 1-to-8 repurpose that `nexus-viral` already defines (platform cuts), once a real job has run.
- Do not claim: "100 variants", "viral", "100M views" (Hypit's slogan, not our evidence), "built on Hypit" as a product feature, "your own AI video platform", or any guaranteed reach. No fabricated virality numbers (nexus-viral rule).
- Synthex stays internal: this is Unite-Group's own marketing capacity, not a launch, billing or pricing exercise.

## Risks

- Licence: multi-tenant or client-access use breaches 1(a); bundling or reselling breaches 1(b); logo removal breaches 1(c); the owner can tighten terms (2a). Contributors also grant commercial use of their code to Hypit.AI (2b).
- Maturity: three weeks of git history in the clone, version 0.3.x, breaking migrations, 57 open issues; hype-driven star count (a promoted reel and Trendshift badges) is not a quality signal.
- Cost and quota: issue #270 reports one video exhausting a usage quota; model costs sit with third-party gateways whose prices change.
- Doctrine conflict: examples are fully AI-generated footage with an AI-generated host, against footage-first and "no model-generated text or logos". Output would need re-shooting the format with real or composited footage to pass.
- Identity: Margot's likeness and voice are not a native Hypit input (no HeyGen provider, no voiceId); drift between Seedance-animated and HeyGen faces would break the single-face brand.
- Supply chain: 88 packages and many third-party API providers; run only on the Mini with scoped keys, never with Phill's main credentials, and review dependencies before any install.
- Platform risk: mass cloning of other creators' viral videos carries copyright, platform-policy and reputational risk; clone structure, never footage, music or scripts.
- Unverified: no code execution, no test run, no cost measured, issue text seen only as search snippets, Google Drive avatar pack not opened.

## Code harvest

Source: hypit commit `e26d914`, read as text only (nothing run or installed). Paths are under `packages/` unless stated. Synthex state checked in `/Users/phillmcgurk/Synthex` at origin/main `918d4f065`.

| # | Hypit file | What it does | Synthex has it? | Effort | Verdict |
|---|---|---|---|---|---|
| 1 | `narrative-speech-alignment/src/align.ts`, `normalize.ts` | Dynamic-programming aligner that matches the script's words to the words a recogniser heard (exact, split, merge, omission, insertion), with an exact-match fast path | No. Only whole-caption text exists | S | TAKE (ported: word timing) |
| 2 | `caption-fine/src/schedule.ts` | Turns word timing into per-cue visible windows: lead and tail frames, and a "cut" handoff so two cues never overlap | No. `lib/video/social-cut-renderer.ts` burns one static caption with ffmpeg drawtext | S | TAKE (ported: karaoke captions) |
| 3 | `caption-fine/src/render.ts` (1162 lines), `style.ts` | Draws the karaoke look in headless Chromium frames | No | L | SKIP as code; ported the idea as an ASS subtitle file burned by ffmpeg, which needs no Chromium |
| 4 | `script/src/parser.ts`, `narrative.ts` (grammar seen in `examples/ranking-football/*.svml`) | Anchored script: `\|\|` marks caption cue breaks, `@{id}...@{/id}` ties a beat to a span of words, so a rewritten line re-flows timing | No. Beats are timed by seconds | M | TAKE (ported: anchored script, beat-to-shot windows). Display/spoken pairs `<D \| Dee>` skipped |
| 5 | `examples/*/swap-host.svml`, `swap-topic.svml`, `variants.md` | Clone-the-format: one reference workflow, variants swap host, topic or language by editing slots | Strategy only (nexus-viral), no re-runnable record | S | TAKE (ported: format template with swap slots, Margot default) |
| 6 | `speech-estimate/src` | Estimates speech length before audio exists (CMUdict syllables) | No | M | SKIP: ElevenLabs gives real timing and needs no dictionary |
| 7 | `elevenlabs-speech/src` | Voice Design only (creates a new voice from a text description); no voiceId handling | Yes: `lib/services/ai/voice-generation.ts` takes a `voiceId` | n/a | SKIP: ours is better for Margot |
| 8 | `runtime/src/capacity.ts`, `log.ts`, `.svrun` files | Run files and capacity limits. Source has no cost ledger: the $1.07 to $1.15 figures are README claims, and the CLI only shows price-page links | No | S | SKIP the hypit code; we wrote our own small render manifest with estimated spend, so nothing paid can run unrecorded |
| 9 | `ranking/src` (4302 lines), `comment-sticker`, `interview-emoji-reveal` | Tier boards, top-three boards, emoji reveals | No | L | SKIP: emoji reveals break the no-emoji rule; boards are a later format |
| 10 | `whisperx`, `provider-whisperx-local`, `yt-dlp`, `provider-*` gateways | Local alignment ML, downloader, third-party gateways | No | L | SKIP: ElevenLabs character timestamps replace WhisperX; downloader and gateways add licence and supply-chain risk |
| 11 | `seedance`, `gpt-image`, `seedream`, `nano-banana`, `wan` | Synthetic video and image generation | Higgsfield/Artlist exist | n/a | SKIP: conflicts with footage at least 75% and no model-generated text |

Ported in branch `feat/viral-video-harvest` (items 1, 2, 4, 5, plus a small manifest): `lib/video/viral/` with Margot (ElevenLabs voice from `MARGOT_ELEVENLABS_VOICE_ID`, HeyGen avatar from `MARGOT_HEYGEN_AVATAR_ID`) as the default character. No fallback voice: if the Margot IDs are unset the plan stops, so a stand-in voice can never pass as Margot. Each ported file carries the line "Adapted from Hypit (hypit-ai/hypit, modified Apache 2.0)".

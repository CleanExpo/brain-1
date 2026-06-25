---
type: source
status: draft
created: 2026-06-26
source_url: https://www.youtube.com/watch?v=yYwPEcGQG08
author: Duncan Rogoff (Learn Claude Code / claudecodeclub)
ingested_from: Sources/Claude Code + YouTube = $11,769Month.md
tags: [faceless-youtube, claude-code-skills, video-pipeline, higgsfield, whisper, ffmpeg, content-engine]
---

# Faceless YouTube Pipeline in Claude Code — Duncan Rogoff teardown (2026-06-26)

**Source:** YouTube — "Claude Code + YouTube = $11,769/Month" by Duncan Rogoff (former art director: Apple, PlayStation, Nissan; runs the `claudecodeclub` skool community). Ingested from the Obsidian `Sources/` clipping; full transcript preserved there before deletion — see git history if the raw transcript is needed.

## The proof point
A faceless channel called **Zen** — hand-drawn marker-doodle illustrations, no face/camera/editing — launched ~2 months ago, **156K subscribers, 19 videos, top video 7M+ views, ~$11.8K/mo**. Sibling channels (e.g. Nick Invest, ~185K subs) run the same simple-animation style and funnel viewers to paid skool communities. YouTube monetisation bar: 1,000 subs + 4,000 public watch-hours — trivially cleared by one viral video.

Duncan reverse-engineers the format and rebuilds the **entire production line as a single reusable Claude Code skill** (`/faceless-video <topic>`).

## The pipeline (4-stage skill)
1. **Style extraction** — screenshot 5 reference frames → Claude prompt: *"Analyse this image's visual style for an AI image generator. Give (1) a short positive style description, (2) negative prompts to prevent drift toward polished/realistic. Style only, not subject."* Yields a reusable style token (e.g. "hand-drawn marker doodle, thick uneven black felt-tip outlines; NOT photorealistic / 3D / photograph").
2. **Script-format extraction** — feed a 7M-view reference video URL to Claude; use **yt-dlp** to pull its transcript; Claude decomposes the **hook (4 beats), intro, three-pillar body, transition sentences, length**. Saved into the working folder, then turned into **Stage 1 of the skill**: give any topic → get a clean script in that exact format. Skill is prompted to **research real studies/stats/dates** (the format's authority comes from hard facts).
3. **Voiceover + transcription** — record the script in your **own voice** (Mac Voice Memos) — *AI voice can get the channel flagged/banned*. Then **Whisper** (runs locally, free, unlimited) transcribes **with per-phrase timestamps**. This is Stage 2; the skill waits for the user to drop the audio file, then transcribes.
4. **Image gen + stitch** — connect **Higgsfield** as a Claude Code MCP connector (custom connector, "always allow"). Stage 3: generate **one image per timestamp**, every image carrying the Stage-1 style token (~2 credits/image, ~16 images ≈ 32 credits; GPT-image-2, recommend 2K for YouTube). Stage 4: **FFmpeg** stitches images end-to-end on their timestamps and layers the voiceover. Free.

**Output:** a `/faceless-video` skill — type the slash command + a topic ("why are cheetahs so fast"), it does script → images → edit autonomously.

## Toolchain
| Stage | Tool | Cost |
|---|---|---|
| Script transcript pull | yt-dlp | free |
| Script + skill authoring | Claude Code | plan |
| Voiceover | own voice (Voice Memos) | free |
| Transcription w/ timestamps | Whisper (local) | free |
| Image generation | Higgsfield MCP (GPT-image-2) | ~2 credits/image |
| Stitch + audio mux | FFmpeg | free |

## Why this matters for us (discussion seed)
- We already own most of this stack: see [[video-agency-architecture-2026-05-14]], [[synthex-media-assets-production-stack-2026-05-19]], [[artlist-mastery]], [[research-codex-video-generation-2026-05-14]]. The novel pieces here are the **multi-stage skill packaging** and the **Higgsfield MCP** image-per-timestamp loop.
- The **own-voice / no-AI-voice** constraint is a real platform-risk signal worth locking into any faceless-channel SOP.
- Open question for discussion: do we want a faceless-channel **content engine** as a Unite-Group/portfolio distribution play, or just harvest the **skill-packaging pattern** (style-token → format-extraction → timestamped-asset-gen → stitch) for the existing video agency?

## DECISION (2026-06-26)
Phill chose **all three** objectives — build the reusable skill, launch an owned channel, productise as a Synthex client service. Sequenced: **skill (keystone) → dogfood on owned channel → productise**, because the skill is the dependency for the other two.

**Built this session:** `~/.claude/skills/faceless-video/SKILL.md` (4-stage pipeline, registered in skills catalog).

**Substrate calls (within decision rights):**
- **Higgsfield is the SOURCE VIDEO's tool, NOT ours.** Phill's image platform is **Artlist AI Toolkit** (`toolkit.artlist.io/image-video-generator`, model Nano Banana 2, 16:9/2K), driven in-browser via `browser-harness`. (NB: "artist.io" was a typo — the working signed-in platform is **artlist.io**, already in our stack — see [[artlist-mastery]].) `mcp__margot__image_generate` (also Nano Banana 2) is the unattended fallback only. Never Higgsfield.
- **whisper.cpp (`whisper-cli`)** for local/free timestamping; `yt-dlp` installed for reference-transcript pull; `ffmpeg` for stitch.

**Voice substrate (Phill override 2026-06-26):** **ElevenLabs Voice Artist** (paid plan), NOT own-voice. Key + default voice in `~/.hermes/.env`. The source video used own-voice fearing YouTube's AI-voice flag; Phill accepts AI voice. **Mandatory mitigation:** mark uploads as altered/synthetic content in YouTube Studio's disclosure field. This makes the pipeline **fully automated — no human-in-loop gate** at Stage 2.

## Dogfood run — PASS (2026-06-26)
Topic "Why do we dream?" — full mechanical chain verified end-to-end at `~/faceless-video/why-do-we-dream/`:
- **ElevenLabs** `/with-timestamps` endpoint works with the key in `~/.hermes/.env`; returns audio + char alignment in one call. Phill's chosen library voice **`ouFAjcjtdrVBT9bRFhFQ`** is API-usable (45.2s, more deliberate pacing than the default voice's 33.6s).
- Beat parsing: 11 sentence beats with timings. Image-per-beat via **margot fallback** (Artist.io untested this run — needs live browser). Style token produced clean Zen-style doodles. **FFmpeg** stitch → `final.mp4` 1280×720 h264+aac, 45.23s, audio-synced, correct image per beat. Cost ≈ $0.50 (11×1K img) + ElevenLabs.
- **Gotchas found:** (1) margot saves as `<name>.png.jpg` not `.png` — copy step must account for it. (2) Images render 1376×768, padded to 1280×720 in stitch (negligible). (3) ElevenLabs library voices must be usable via API — this one is.
- **Still unproven (as of run 1):** Artlist image gen via browser-harness; live yt-dlp script-format extraction (dogfood hand-authored the script).

## Artlist image run — PASS (2026-06-26)
Re-ran the 11 images through **Artlist AI Toolkit** in Phill's Chrome (browser-harness Way-1) → `final_artlist.mp4` (1280×720, 45.2s, audio-synced, beat→image verified at 27s). Art quality noticeably richer than the margot run. **The real image substrate is now proven end-to-end.** Mechanics now encoded in the `faceless-video` skill Stage 3. Hard-won gotchas:
- Platform is **Artlist** not "artist.io" (that domain 522s / is unrelated). AI Toolkit: `toolkit.artlist.io/image-video-generator?mode=image`, model Nano Banana 2.
- Prompt = `[contenteditable]` div; Generate button by innerText. Default 16:9/2K/1-image is correct.
- Results at `ai-toolkit-generations.imgix.net` — **download EXACT src** (rewriting `w=`/any imgix param → 403). UUID regex must be generic (filename prefix varies: `image-<uuid>` vs `-t-e-x-t_-t-o_-i-m-a-g-e-<uuid>`).
- **Generate ONE AT A TIME** — bursts queue/throttle and the grid view virtualizes the DOM, breaking new-image detection. Salvage stragglers from the grid (download distinct UUIDs → montage → map visually).

## Design decision — FACT/STORY mode switch (2026-06-26)
The pipeline is **not** one fixed format — it's a multi-client engine. First question every run: **"FACT (non-fiction) or STORY (fiction)?"** The two are distinct lanes proven by reference analysis:
- **FACT (non-fiction):** educational/explainer (e.g. Phill's educational product). Lane = hook + 3-pillar body + payoff. Authority = researched real stats/dates; **accuracy-gated**; never invent facts.
- **STORY (fiction):** narrative/parable (e.g. wife's childcare tales). Lane = protagonist → flaw → journey → shown lesson → resolution. Authority = emotional resonance; **age/brand-appropriateness gated**; never present fiction as fact.
Voice and style token are also **per-channel/client**, not fixed (gentle storyteller vs authoritative educator). Encoded as Stage 0 of the `faceless-video` skill. This is what makes it reusable across the portfolio + client work, not a single-channel tool.

## Next actions
1. **Dogfood run (fully automated)** — needs only: a target style (3–5 reference screenshots for the Artist.io style token), a topic, and a proven reference-video URL. Voiceover + images + stitch all run unattended.
2. **Channel launch** — hand to `video-distribution-strategist` once the first video proves the pipeline; lock the synthetic-content disclosure into the publish SOP.
3. **Productise** — package as a Synthex service offer after the owned channel validates it.

---
type: pitch
status: shaped
created: 2026-06-26
appetite: 1w
component: command-center-faceless-video
---

# Faceless-video as a Command Center video-generation option

## Where it slots in
The Unite-Group Command Center = the Synthex dashboard. Video generation already exists:
- `app/api/video/generate/route.ts` — takes `{topic, style: enum['social-reel','explainer','how-to'], duration}`, builds a SCRIPT via the AI provider (script-only today; no render).
- `app/dashboard/video/page.tsx` — the Video UI.
- `app/dashboard/admin/remotion-studio/` — Remotion render surface.
Synthex already ships the full render stack: **remotion + @remotion/cli, fluent-ffmpeg, @ffmpeg-installer/ffmpeg, bullmq, ElevenLabs**. So faceless-video needs NO new infra — it's a new option on existing rails.

## Key architecture decision (substrate)
The `faceless-video` SKILL runs **browser-Artlist + local ffmpeg** — neither runs in a serverless route/worker. The Command Center path must be **headless**:
- **Script** → existing `/api/video/generate` (extend enum).
- **Voiceover** → ElevenLabs API (already in stack; with-timestamps endpoint).
- **Images** → `margot`/Nano-Banana image **API** (same model as Artlist's AI Image — identical look, no browser). Artlist stays the manual/creative path; the Command Center uses the API.
- **Render** → **Remotion composition** (still-image-per-beat timeline + audio) — reuses Synthex's existing render engine instead of bolting on ffmpeg. fluent-ffmpeg is the fallback.
- **Orchestration** → BullMQ worker (same pattern as `app/api/social/youtube/post` scheduled jobs).

## Phased plan
**Phase 1 — Option + script (thin slice, 1 PR).** Add `faceless-doodle` to the `style` enum + `STYLE_CONFIG` in `/api/video/generate`, with FACT/STORY sub-mode (mirrors the skill's Stage 0 switch). Add a UI card in `app/dashboard/video/page.tsx`. Output = script + storyboard beats (what the route does today). Ships behind a flag.
**Phase 2 — Headless render worker.** BullMQ job: script → ElevenLabs VO (+timestamps) → margot images per beat (style token) → Remotion render → MP4 to Supabase storage. Surfaces in the Publishing Queue.
**Phase 3 — FACT mode source-gating.** FACT runs call `source-ingest` so claims cite Tier-1/2 (the accuracy gate from the skill). Disclosure metadata carried to the YouTube publish (AI-use per the realistic-content test; see `Sources/youtube-synthetic-content-disclosure-policy-2026-06-26.md`).

## Reuse
The `faceless-video` skill is the proven reference implementation; each stage has a server-side API equivalent already in Synthex. This productizes the skill without rebuilding it. NO-GOS: no browser automation in the worker; no local-disk dependence; no AI-voice without the disclosure determination.

## First step
Branch off Synthex main, Phase-1 PR: enum + STYLE_CONFIG + UI card + flag. CI gates per [[restoreassist-ship-flow]]-style flow.

---
type: wiki
created: 2026-07-14
---

# Footage-First Video Pipeline — the RA-Shorts-202607 v2 pattern

The proven end-to-end pattern for Artlist-STYLE brand videos, born from the founder correction captured in memory [[feedback-artlist-style-footage-first]] ("Remotion videos are not Artlist style videos"). Supersedes card-heavy composites for ALL future brand video work. Worked example + all artifacts: `Synthex/marketing-studio/outputs/ra-shorts-202607/` (V2-FOOTAGE-FIRST-MAP.md is the template).

## Syntax quick reference

### HeyGen

- `create_video_agent(prompt, mode="generate|chat", avatar_id?, voice_id?, style_id?, brand_kit_id?, files?, orientation?, callback_url?, callback_id?, incognito_mode?)`
- `create_video(type="avatar" | "image", avatar_id?|image?, script?|audio_url?|audio_asset_id?, voice_id?, engine=avatar_iii|avatar_iv|avatar_v?, resolution?, aspect_ratio?, caption?, callback_url?, callback_id?)`
- `generate_from_template(template_id, variables, scene_ids?, title?, dimension?, caption?, subtitles?, reorder_music?, brand_glossary_id?)`
- `create_video_translation(video_id, target_languages, mode="speed|precision")`
- `create_lipsync(video_id, audio_url?|audio_asset_id?, mode="speed|precision")`
- `create_brand_kit(website_url|assets)`
- `list_voices` / `design_voice(prompt)` / `create_speech(voice_id, text)`
- `search_audio_sounds(type="music|sound_effects", query)`

### HyperFrames

- `/hyperframes` → router and capability map
- `/product-launch-video` → website, product, app, or company promo
- `/faceless-explainer` → topic/article/notes with invented visuals
- `/pr-to-video` → GitHub PR to video
- `/embedded-captions` → captions/subtitles on existing talking-head footage
- `/talking-head-recut` → designed overlays on existing talking-head footage
- `/music-to-video` → music-driven beat-synced video
- `/motion-graphics` → short unnarrated motion-first unit
- `/slideshow` → navigable presentation/deck
- `/remotion-to-hyperframes` → port a Remotion composition
- `/figma` → Figma file/frame/URL to imported motion
- `/general-video` → fallback for everything else

### Recommended split

- **HeyGen**: presenter, voice, template, translation, lipsync, delivery.
- **HyperFrames**: composition, motion, overlays, narration timing, scene assembly.
- **Both**: use HeyGen for the avatar/presenter layer and HyperFrames for the composed output when the job needs a branded finish.

## The pattern

1. **Map before spend** (nexus-viral Brief Grill): one map file = v2 timelines + new-shot list + declared credit budget + gates. Shots specify what stays CLEAN in the plate (blank screens, empty wall/sky) for later in-world compositing.
2. **Generate footage-dominant coverage** (≥75% of runtime; v2 achieved ≥97%): saved character + locations via Artlist MCP, storyboard 512px → winner 1K → Kling img2video. Live pricing at queue time, hard caps, one-variable re-rolls.
3. **Type lives IN the world**: perspective/parallax comped onto scene surfaces (walls, screens, sky-billboard) — never flat cards; full-frame cards ≤1s pattern-interrupt max. Real UI corner-pinned onto device screens held in-scene.
4. **Auto-tracked corner pins**: plates with camera motion detach static pins — `remotion/scripts/track-quads.mjs` detects blank-screen corners at 4fps → per-frame interpolated quads (`CornerPinUI`). Reusable; survived a 2× push-in and a ~40° tablet rotation.
5. **Gate twice**: RA-157 five-check + nexus-viral Broadcast Grill (first-frame scroll-stop, hook ≤2s, no dead middle, captions burned, clean loop, AI disclosure in descriptions). Frame-grid evidence saved per cut.
6. **Derivatives from the same timelines**: LinkedIn 4:5 re-cuts = center-crop band + safe-area recaption + 1.5s dawn-billboard CTA bumper.

## Substrate lessons (all verified this run)

- LinkedIn credential plane = **Synthex prod `platform_connections`** (3 live tokens, w_member_social, AES-GCM `enc:v1:` via FIELD_ENCRYPTION_KEY) — but the Synthex adapter posts text/article only; native VIDEO upload is unbuilt (registerUpload flow required). Claude Code's classifier hard-blocks agent-side extraction of these tokens — posting runs as a founder-executed script or via a future Synthex pipeline endpoint.
- YouTube: thumbnails <2MB JPG; playlists eventually-consistent (retry with backoff); captions.insert needs `youtube.force-ssl` scope; `videos.update part=status` minimal-body rule per [[youtube-api-upload-restoreassist]].

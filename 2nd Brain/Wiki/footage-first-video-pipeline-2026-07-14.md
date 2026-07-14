---
type: wiki
created: 2026-07-14
---

# Footage-First Video Pipeline — the RA-Shorts-202607 v2 pattern

The proven end-to-end pattern for Artlist-STYLE brand videos, born from the founder correction captured in memory [[feedback-artlist-style-footage-first]] ("Remotion videos are not Artlist style videos"). Supersedes card-heavy composites for ALL future brand video work. Worked example + all artifacts: `Synthex/marketing-studio/outputs/ra-shorts-202607/` (V2-FOOTAGE-FIRST-MAP.md is the template).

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

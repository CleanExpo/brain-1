---
type: wiki
title: Claude Motion → Synthex Motion Studio (Oct 2026)
description: What Claude Motion is (official facts), the RoboNuggets guide (plan-first prompt shape, 6-words rule, green-screen overlay, HyperFrames vs Remotion licence), the method that makes it look expensive (brief not wish, house-style file, references, self-critique, one-defect fixes), why Synthex can't call it by API, and how Synthex delivers the same thing natively with Remotion, brand motion tokens, claims registers and its Remotion skill suite
updated: 2026-10-16
tags: [synthex, video, claude-motion, remotion, motion-graphics, ree]
---

# Claude Motion → Synthex Motion Studio (16/10/2026)

Sources: [[robonuggets-claude-motion-guide-2026-10-15]] (RoboNuggets guide PDF, supplied by Phill 16/10/2026 — the companion to the requested video) and [[claude-motion-tutorial-transcripts-2026-10-16]] (6 tutorials). The video itself ("How to use Claude MOTION better than 99% of people (in 3 simple steps)") was not found on YouTube search on 16/10/2026. Related: [[greg-isenberg-writing-style-2026-10]], [[living-website-engine-2026-10]].

## Official facts `[VERIFIED: support.claude.com/en/articles/17454997, claude.com/resources/articles/dashboards-and-motion, 16/10/2026]`

- Launched 08/10/2026 (beta). **Team and Enterprise plans only**; on by default for Team, off for Enterprise until an owner enables it in Organization settings > Artifacts.
- Builds an animation **as code** that animates your text, charts, shapes and images; **no video-generation model, no generated footage or people**. Edit one word, number or timing and the rest stays.
- Use from any chat ("Output" → Motion) or the Artifacts tab Motion template. Export MP4; share links if the admin allows.
- Counts toward plan usage limits; long or complex animations use more.
- Hand-off partners: Adobe, Descript, HeyGen, Higgsfield, invideo, Luma AI, Runway (Canva, Captions coming).
- **No public API was found**, so Synthex cannot call Claude Motion directly.

## RoboNuggets guide — what it adds `[guide, facts checked 15/10/2026; beta details may change]`

1. **Plan first in a normal chat** (cheap), then take the prompt into Motion (Artifacts → Motion, Output → Motion, `/motion`, or just ask). Model picker under the prompt box (they used Opus 5.5, Medium effort).
2. **The prompt shape** (their coffee ad): first line = job, length, size, fps → **the look** (style + exact hex colours + texture details) → **who watches and where** → **scenes with seconds that add to the total**, one idea each → **Avoid** (more than 6 words on screen at once, text near edges, any fact or logo not given) → **Done means** (all scenes in order, readable at phone size, name holds at the end).
3. **Edit without rebuilding:** Tweaks (words, scene length, speed 0.5×/1×/2×), Comment pinned on one object, or chat edits that say what stays the same.
4. **Share/export:** private by default; view/comment/edit access; Export → MP4 (resolution, fps, quality in the beta).
5. **Your own footage:** Motion can't take video in. Export graphics on solid green **#00B140** and key them over your footage in the editor (untested by the authors). Keep green out of the graphics.
6. **Cost:** no extra fee; counts toward plan limits; no published per-animation figure.
7. **AI images/video via Kie AI** (GPT Image 2 ≈ $0.05/2K image; Kling 3.0 ≈ $0.45/5s 1080p; Seedance 2.5 ≈ $1.58/5s 720p). **Not for Synthex brand output:** conflicts with the real-images-only rule (direct provider calls fail CI). Use real job photos instead.
8. **No Motion plan?** HyperFrames (HeyGen, Apache 2.0, free incl. business use, renders locally, **holds your own video and audio**, Claude Code plugin + HyperFrames Studio). **Remotion is free only for individuals, non-profits and for-profit companies with up to 3 employees; bigger companies need a paid company licence** — Synthex uses Remotion today, so Unite Group must confirm its licence or move Motion Studio to HyperFrames.
9. **Review rig:** a local app with one card per scene, comment pins at a second and a spot, "Copy comments" back to Claude, "Render". Matches our one-still-per-second critique loop.
10. **8 style prompts** (kinetic type, risograph, blueprint-to-real, chalkboard, isometric, 8-bit select, sketchnote, pop-art comic) all share one template: length + style + colours/texture → what appears scene by scene with exact words → how things move → final frame and hold → "every key moment holds still for at least a second… big readable text" → "give me the plan in three lines first".

## The method that works `[UNCONFIRMED: creator tests]`

1. **Brief, not wish** (Charlie Hills): what it is, length, the exact source words or data, where it plays (muted feed → every point as on-screen words), "use only what's in the source", end on the CTA.
2. **House-style file:** one file with brand colours, type, spacing and **motion rules** (easing curve, durations, springs, one hero object 60–70% of the frame, minimum label size). Reverse-engineer it from the brand's own site (style, never logos or trademarks). With the file, output beat the bare prompt "by a mile".
3. **References:** a video for the *moves* (pace, transitions) and a look for the *style*.
4. **Self-critique:** "render a still every 1 second and judge each like a design director; judge again at 200 px wide and fix anything cheap."
5. **Fix one defect at a time** in the same chat ("fix one defect, then finish… keep everything else"); duplicate before big changes.
6. **Check every number** before posting; Motion computes derived figures itself (e.g. conversion %), so verify.
7. Audio: Motion has no voiceover track. Add ElevenLabs narration separately; browsers block sound until a play click (for HTML builds).
8. Cost: heavy usage (one tester hit 90% of org monthly credits). Build one, check, then the next.
9. Same result outside Motion: Claude Code + **Remotion** (code-to-video). Remotion needs a **company licence** for company use `[UNCONFIRMED: creator statement; check remotion.dev licence]`.

## How Synthex delivers it (REE of our own stack)

| Motion lever | Synthex asset that already exists |
|---|---|
| Brief | `remotion-script`, `remotion-direction` skills; admin Remotion brief route (creative-director) |
| House style | `packages/brand-config` (BrandConfig motion tokens, `*.design.md`, `ra.motion.md`), `remotion-brand-research` → `remotion-brand-codify` → `remotion-motion-language` |
| Build | 21 Remotion compositions (`lib/remotion`), `remotion-composition-builder` |
| Critique | `remotion-professionalism`, synthex-design independent critic, `lib/video/quality-gate.ts` |
| Facts | `*.claims.md` registers (DR, CARSI, RA) — approved claims with source and expiry |
| Voice | ElevenLabs pipeline (brand-video skill, BrandConfig voiceover) |
| Gate | `remotion-production`, `remotion-render-pipeline`; exact-artifact approvals |

**Gaps:** one orchestrated brief→reviewed-MP4 flow; a number guard tying every figure to the source or the claims register; a Motion option inside Synthex; a Claude Motion hand-off brief for Team-plan users; durable job checkpoints; server rendering (none configured). Build: Synthex branch `feature/synthex-motion-studio`, spec `docs/ree/MOTION-STUDIO-SPEC.md`.

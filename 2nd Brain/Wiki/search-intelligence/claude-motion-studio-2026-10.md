---
type: wiki
title: Claude Motion → Synthex Motion Studio (Oct 2026)
description: What Claude Motion is (official facts), the method that makes it look expensive (brief not wish, house-style file, references, self-critique, one-defect fixes), why Synthex can't call it by API, and how Synthex delivers the same thing natively with Remotion, brand motion tokens, claims registers and its Remotion skill suite
updated: 2026-10-16
tags: [synthex, video, claude-motion, remotion, motion-graphics, ree]
---

# Claude Motion → Synthex Motion Studio (16/10/2026)

Sources: [[claude-motion-tutorial-transcripts-2026-10-16]] (6 tutorials). The founder's requested video "How to use Claude MOTION better than 99% of people (in 3 simple steps)" was **not found** on YouTube search or in any vault on 16/10/2026; add it when the link is known. Related: [[greg-isenberg-writing-style-2026-10]], [[living-website-engine-2026-10]].

## Official facts `[VERIFIED: support.claude.com/en/articles/17454997, claude.com/resources/articles/dashboards-and-motion, 16/10/2026]`

- Launched 08/10/2026 (beta). **Team and Enterprise plans only**; on by default for Team, off for Enterprise until an owner enables it in Organization settings > Artifacts.
- Builds an animation **as code** that animates your text, charts, shapes and images; **no video-generation model, no generated footage or people**. Edit one word, number or timing and the rest stays.
- Use from any chat ("Output" → Motion) or the Artifacts tab Motion template. Export MP4; share links if the admin allows.
- Counts toward plan usage limits; long or complex animations use more.
- Hand-off partners: Adobe, Descript, HeyGen, Higgsfield, invideo, Luma AI, Runway (Canva, Captions coming).
- **No public API was found**, so Synthex cannot call Claude Motion directly.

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

---
type: reference
updated: 2026-10-23
---

# Film brief template (one long autonomous run)

Pattern taken from Leon Lin's Clawd film prompt (https://x.com/LexnLin/status/2110441438815101126, 14/10/2026: about 12 h on one agent run). What makes it work: one short, ambitious brief; one subject; the agent sources and rebuilds its own assets; 3D rendered for real; no text; real sourced sound; an explicit ban on slop. We keep that shape and add our house rules. Do not copy his 12-hour run: size the run to the film and stop at the checkpoints below.

Fill in the brackets, delete the notes, paste as the whole prompt.

---

Make a [30 / 60 / 90]-second film for [business] about [one subject: a real moment, e.g. "the night a family's floor flooded and the first reading that showed it was drying"].

**Who it is for and what they must feel.** The viewer is [buyer, e.g. a homeowner at 2 am, an insurer's assessor, a carpet cleaner thinking about a CARSI course]. In the first two seconds they must feel [one feeling]. The one thing they remember afterwards is [one sentence, traceable to the business's own site or records].

**Story first.** Before any image, write three genuinely different story ideas; a separate reviewer that has not seen the drafting picks one and says why. Then design the world (setting, palette, light, camera language, pacing) before generating anything. The logo is earned at the end, never slapped on.

**Picture.**
- Footage is at least 75% of runtime: our own filmed clips first, then generated moving shots (hero still first, every other shot built around its story moment).
- Render 3D where it tells the story better than a camera could: [e.g. a cutaway of the wall cavity, water receding in a Blender Mantaflow sim, an exploded view of the dehumidifier]. Use Blender 5.2 or the Higgsfield 3D scene builder; rebuild real equipment from our reference photos and check it side by side.
- Pick [4 to 8] techniques from `Wiki/video-style-library/library.json` that fit this story (draw from at least four categories, never two of the same kind back to back) and record why each was chosen.
- Bright, never dark. Real equipment must match our reference photos exactly; if unsure, leave the tool out.
- Think of ideas the viewer would not expect from a trade film; every shot clean and detailed. Take inspiration from great films, copy none.

**Words.** No full-frame text card over 1 s. Any type lives inside the picture (signage, a meter's LCD, a reflection) and is composited, never generated. No model-made text or logos anywhere: composite the real [business] logo from our files in the final shot.

**Voice.** Margot narrates (ElevenLabs, Australian English), [n] short lines, every claim traceable to [source]. [Or: no narration, picture and sound only.]

**Sound.** Only real, licensed sound: Artlist music and SFX searches, no code-made sound. Sync to the frame (taps lead the cut by 1 to 2 frames, whoosh peaks just after), duck music under Margot, loudness about -14 LUFS for YouTube.

**No slop.** No stock or invented people as heroes, no lens flares or glow particles, no purple-blue gradients, no slow Ken Burns on every still, no generic whoosh on every cut, no emoji.

**Checkpoints (stop and show me).** 1) the three stories and the reviewer's pick; 2) the world design and hero still; 3) a rough cut with sound. Final: a judge scores the film on story, design and appeal against [named reference films]; our old draft must fail that judge first.

**Deliver.** [16:9 1920x1080 and 9:16 1080x1920], 25 or 30 fps, captions file, YouTube title, description and chapters, plus a list of every asset with its licence or owner.

---

Related: [[video-style-library/README|video style library]], memory `reference-leon-lin`, `film-order-of-work`.

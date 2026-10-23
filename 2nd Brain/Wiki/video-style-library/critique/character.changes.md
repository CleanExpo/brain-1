# character: Codex critique log (model: Codex CLI 0.163.0 on ChatGPT login, config model gpt-6.1-sol)

Round 0 draft: 35 entries. Final: 38 entries.

## Round 1 verdicts: {'vague': 9, 'ok': 12, 'impossible': 6, 'slop': 4, 'copy': 3, 'rule': 1}; Codex suggested 10 missing techniques.
Applied: unchanged 12, fixed 17, dropped 6, added 10.

## Round 2 verdicts: {'vague': 13, 'impossible': 4, 'ok': 20, 'dup': 1, 'rule': 1}; Codex suggested 8 more (not added).
Applied: unchanged 19, fixed 19, dropped 1, added 0.

## Example changes Codex caused

- chr-pixel-grid-mascot (impossible): before: Canvas HTML at 720x720 with image-rendering: pixelated, px(gx,gy,col) drawing 20 px cells, requestAnimationFrame at 30 fps; capture frames with Playwright page.screenshot per frame (or canvas.toDataURL), assemble with ff -> after: Canvas HTML at 720x720, image-rendering: pixelated, px(gx,gy,col) drawing 20 px cells on a 36x36 grid; expose renderFrame(n) deriving every position from n/30, live rAF loop disabled during capture; Playwright: for each n, await page.evaluate(n => renderFrame(
- chr-particle-burst-key-beat (slop): before: Particle list with x, y, vx, vy, life 12 to 20 f, gravity 0.3 px/f; spawn 8 to 12 at the action frame only; pair with an Artlist search_sfx 'soft water pop' aligned to the same frame. -> after: At the contact frame spawn 6 droplets with seeded random vx -2..2 and vy -4..-1 px/frame; y = y0 + vy*t + 0.15*t*t, x = x0 + vx*t, lifetime 12 frames, opacity fading last 4; pair with an Artlist search_sfx 'water droplet splash' aligned to the same frame.
- chr-speech-bubble-reaction (impossible): before: Bubble as a tiny SVG with a symbol glyph only (no words); pop in with spring({damping:12, stiffness:200}) scale 0 to 1 over 8 f, hold 20 f, scale out 6 f. -> after: Bubble as a small authored SVG with a symbol only (no words); s = spring({frame: frame - start, fps, config:{damping:12, stiffness:200}, durationInFrames: 8}) for scale 0 to 1; hold frames 8 to 27; shrink over frames 28 to 33 with interpolate.
- chr-badge-mascot-carsi (vague): before: Keep the real badge artwork untouched as a PNG; add eyes on a separate layer only; hop with squash and stretch; Margot line over it. -> after: Real badge PNG untouched on its own layer; authored eyes on a layer ABOVE the badge at explicit normalised coordinates (e.g. 0.38,0.42 and 0.62,0.42); the badge-plus-eyes group hops: at the real lesson-complete frame t translateY over local [0,5,12] to [0,-8,0
- chr-phase-table-sting dropped (vague): A phase table is planning scaffolding, not a distinct visual technique; no actual movements are specified. Drop as an entry and move the phase percentages into authoring guidance.
- chr-blush-pixels dropped (slop): Drop. Pink cheeks as a generic happy ending are stock mascot decoration, with no connection to the trade task or evidence of success.

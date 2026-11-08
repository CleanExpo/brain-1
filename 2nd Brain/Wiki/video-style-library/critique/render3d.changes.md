# render3d: Codex critique log (model: Codex CLI 0.163.0 on ChatGPT login, config model gpt-6.1-sol)

Round 0 draft: 49 entries. Final: 52 entries.

## Round 1 verdicts: {'ok': 15, 'impossible': 13, 'vague': 10, 'copy': 2, 'slop': 4, 'rule': 5}; Codex suggested 10 missing techniques.
Applied: unchanged 15, fixed 29, dropped 5, added 9.

## Round 2 verdicts: {'ok': 31, 'copy': 3, 'impossible': 12, 'slop': 2, 'rule': 1, 'vague': 4}; Codex suggested 10 more (not added).
Applied: unchanged 31, fixed 21, dropped 1, added 0.

## Example changes Codex caused

- r3d-exploded-dehumidifier (impossible): before: Higgsfield generate_3d from the owned product photo to GLB; check silhouette against the reference; import to Blender, separate by loose parts, keyframe each part's location along local Z with offset index*0.12 m over 36 -> after: Model from owned service and teardown photos (verified geometry); casing panel rotates about its real hinge axis 0 to 95 degrees over 30 frames (Bezier, auto-clamped), filter translates along its rail axis 0.25 m over 24 frames starting frame 26; camera dolly 
- r3d-mantaflow-flood-rise (impossible): before: Blender Mantaflow liquid: domain resolution 128, inflow object at doorway with velocity 0.6 m/s, furniture as effectors, rigid-body cork cubes as debris; water material Principled transmission 1.0, IOR 1.33, slight blue  -> after: Blender Mantaflow liquid: domain resolution 128, inflow object at the doorway with initial velocity 0.6 m/s, furniture as Effector (collision); debris cubes are not simulated: key their Z to the baked water surface height (sample it with a Raycast in Geometry 
- r3d-mantaflow-recede-reverse (impossible): before: Bake the Mantaflow flood once, render it, reverse in ffmpeg: -vf reverse (short clips) or setpts with a reversed image sequence; simultaneously animate floor material roughness 0.1 to 0.8 and darken multiplier 0.6 to 1.0 -> after: Blender: render the whole scene forward while a Mantaflow Outflow object (drain under the doorway) removes liquid, and key floor roughness 0.1 to 0.8 and colour multiplier 0.6 to 1.0 on the same frames; water and room render together so refraction, reflections
- r3d-mould-growth-geonodes (vague): before: Blender geometry nodes: Distribute Points on Faces (Poisson, density driven by a growing radial gradient from the corner via frame-driven Map Range), Instance on Points a small fuzzy icosphere with hair-like noise displa -> after: Blender Geometry Nodes: Distribute Points on Faces (Poisson Disk, Distance Min 0.003 m, Density Max 20000) with Density Factor = 1 where distance-to-corner < radius, radius animated 0.01 to 0.25 m over 72 frames; Instance on Points 1 to 3 mm colony meshes carr
- r3d-blueprint-to-render-wipe dropped (copy): The travelling boundary converting wire lines into a finished object closely restates cinetic's Wireframe-to-product scan. Drop the conversion wipe. A distinct replacement is a fixed cutaway where str
- r3d-volumetric-dust-beam dropped (slop): Floating dust presented as proof of freshly cleaned air is a stock visual that undermines the story. Rewrite as filter capture: visible particles approach a reference-matched filter, stop at its upstr

# camera: Codex critique log (model: Codex CLI 0.163.0 on ChatGPT login, config model gpt-6.1-sol)

Round 0 draft: 45 entries. Final: 50 entries.

## Round 1 verdicts: {'ok': 14, 'vague': 11, 'copy': 4, 'impossible': 13, 'rule': 2, 'dup': 1}; Codex suggested 10 missing techniques.
Applied: unchanged 13, fixed 25, dropped 7, added 12.

## Round 2 verdicts: {'ok': 38, 'impossible': 4, 'vague': 6, 'rule': 1, 'dup': 1}; Codex suggested 8 more (not added).
Applied: unchanged 38, fixed 12, dropped 0, added 0.

## Example changes Codex caused

- cam-seedance-orbit-equipment (vague): before: seedance_2_5 prompt: "camera orbits 90 degrees clockwise around the dehumidifier at waist height, constant speed, background stays bright"; source still must be checked against the owned product photo first. -> after: Higgsfield seedance_2_5 image-to-video, 5 s; prompt: "camera orbits 90 degrees clockwise around the dehumidifier at waist height, constant speed, background stays bright"; source still checked against the owned product photo first; reject takes where the unit'
- cam-blender-split-spline-rig (impossible): before: Blender: camera with Follow Path constraint on curve A (Fixed Position, offset keyed 0 to 1, F-curve ease in-out) plus Track To an Empty that follows curve B with a slightly different timing (offset lag 12 frames). -> after: Blender: camera Follow Path on curve A with use_fixed_location=True, key offset_factor 0 to 1 over frames 1 to 120 (Bezier ease); aim Empty Follow Path on curve B, use_fixed_location=True, offset_factor 0 to 1 over frames 13 to 132; camera Track To the Empty (
- cam-blender-handheld-noise (impossible): before: Blender: Noise F-curve modifier on camera rotation X/Y (strength 0.15 degrees, scale 40 frames) and location Z (strength 0.004 m, scale 60); phase offset per channel. -> after: Blender: Noise F-curve modifiers on camera rotation X and Y (radians: strength 0.002618 = 0.15 degrees, scale 40) and location Z (strength 0.004 m, scale 60); phase 0, 17 and 43 on the three channels.
- cam-zoompan-still-push (impossible): before: ffmpeg: -vf "scale=3840:-1,zoompan=z='min(zoom+0.0008,1.12)':x='iw*0.62-iw/zoom/2':y='ih*0.40-ih/zoom/2':d=90:s=1920x1080:fps=30"; upscale first to stop stair-step jitter. -> after: ffmpeg on a 16:9 still upscaled to 3840 px wide first: zoompan=z='1+0.12*on/89':x='0.62*(iw-iw/zoom)':y='0.40*(ih-ih/zoom)':d=90:s=1920x1080:fps=30 (keeps the chosen point at 62 percent across, 40 percent down).
- cam-seedance-pull-back-context dropped (copy): Matches the supplied 'Detail first, then pull back' structure. Drop, or replace with a distinct move: maintain the meter's screen size while trucking sideways 0.6 m to expose the damaged wall behind i
- cam-reverse-reveal-pullout dropped (rule): A frame filled by a black tile conflicts with the bright-picture rule; brightening only as the shot widens does not fix the opening. Replace the black tile with a brightly lit patterned tile and verif

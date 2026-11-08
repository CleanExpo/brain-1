# motion: Codex critique changes (fork D)

Critic: Codex CLI 0.163.0, ChatGPT subscription login, config model gpt-6.1-sol (self-reports GPT-6), sandbox read-only, prompt in lib/critique.sh.

## Round 1
- Entries reviewed: 44; verdicts: impossible 16, ok 10, copy 10, vague 6, rule 1, slop 1
- unchanged: 9; fixed: 24; dropped: 11; added: 10; total after: 43
- Dropped: mot-stagger-cascade-tiles, mot-counter-roll-moisture, mot-breathing-loop-motif, mot-noise-drift-hold, mot-card-flip-certificate, mot-parallax-photo-layers, mot-snap-grid-layout, mot-line-chart-grow, mot-shape-carry-cut, mot-cursor-choreography, mot-loop-seam-check
- Added: mot-registered-drying-timelapse, mot-pile-grid-deform, mot-vibration-outline, mot-airflow-streamlines, mot-occluded-wall-label, mot-coverage-trails, mot-reading-pins, mot-wall-cutaway, mot-uncertainty-band, mot-contact-shadow-slide

## Round 2
- Entries reviewed: 43; verdicts: ok 22, impossible 8, vague 8, rule 2, slop 1, copy 1, dup 1
- unchanged: 21; fixed: 19; dropped: 3; added: 2; total after: 42
- Dropped: mot-orbital-badge-loop, mot-calendar-flip-days, mot-reading-pins
- Added: mot-inspection-date-strip, mot-witness-mark-align

## Example changes Codex caused (draft -> final)

- mot-weighted-tool-drop
  - before: Remotion: y = interpolate(spring({frame, fps, config:{damping:18, stiffness:120, mass:2.2}}), [0,1], [-600, 0]); add a 2 px shadow scale from 0.6 to 1 tied to the same spring.
  - after: Remotion, base-anchored cut-out of the owned product photo: frames 0-15 fall y = -600*(1-(frame/15)^2) (accelerating); frames 15-25 single small rebound y = -18*sin(PI*(frame-15)/10); then y=0. Contact shadow scale = clamp(interpolate(frame,[0,15],[0.6,1]),0.6,1), opacity clamp 0.15 to 0.35.
- mot-floor-plan-extrude
  - before: @remotion/three: extrude the plan SVG with SVGLoader and ExtrudeGeometry (depth animated 0 to 2.4 m via spring); camera on a 35 degree orbit; wet room material colour interpolated to brand blue.
  - after: SVGLoader.createShapes on verified closed wall footprints, SVG units normalised to metres; ExtrudeGeometry({depth:2.4, bevelEnabled:false}) built once, then geometry.rotateX(-Math.PI/2) so walls extrude along +y; animate mesh.scale.y from 0.01 to 1 with spring; wet room floor colour interpolated to brand blue; camera orbit 35 degrees in @remotion/three.
- mot-tilt-shift-model
  - before: ffmpeg -vf "split[a][b];[b]gblur=sigma=8[bl];[a][bl]maskedmerge" with a gradient mask (sharp band in the middle third), plus eq=saturation=1.2 and setpts=0.5*PTS for toy-like speed.
  - after: Mask PNG at the plate's size (black sharp middle third, feathered white top and bottom); ffmpeg -i street.mp4 -loop 1 -i mask.png -filter_complex '[1:v]scale=1920:1080,format=gray[m];[0:v]format=yuv420p,split[a][b];[b]gblur=sigma=8[bl];[a][bl][m]maskedmerge=shortest=1,eq=saturation=1.2,setpts=0.5*(PTS-STARTPTS)[v]' -map '[v]' -an miniature.mp4; add fresh sourced ambience.
- mot-phase-table-sting
  - before: Write a phase table first (enter 10%, spot 10%, approach 15%, act 35%, react 15%, settle 15%); in Remotion compute t=frame/durationInFrames, map to phase and local progress, easeOut cubic for entrances, easeInOut for moves, particles only on the act beat; character drawn from fixed data so it never drifts.
  - after: 120-frame loop at 30 fps for a droplet mascot overlay on footage: frames 0-12 enter x -80 to 120 (easeOut cubic); 12-24 eyes turn toward the real meter reading (pupil offset 0 to +3 px); 24-42 approach to x 300 (easeInOut); 42-84 point (arm path rotate 0 to 35 degrees, hold); 84-120 retract and return to the start pose so frame 120 equals frame 0. Eye and limb coordinates kept in one data object; no particles.

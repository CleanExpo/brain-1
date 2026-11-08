---
type: reference
updated: 2026-10-23
---

# Video style library

660 concrete rendering and editing techniques for Unite Group films (Disaster Recovery, NRPG, CARSI, RestoreAssist, TradeHall, Synthex) and customers. Every entry says what it looks like, when to use it, and how to make it with our tools (Higgsfield, Artlist, ElevenLabs Margot, ffmpeg, ImageMagick, OpenCV, Blender 5.2, Remotion, Playwright). Data: `library.json`. Brief pattern: [[video-style-library/brief-template|brief-template]].

House rules apply to every entry: story first, footage at least 75%, no full-frame text over 1 s, real composited logos only, bright, equipment matches reference photos, Margot narrates, real sourced audio, Australian English.

## Categories

| Category | Entries | About |
|---|---|---|
| render3d | 43 | 3D render looks (Blender, Higgsfield 3D scene builder, GLB of real gear) |
| camera | 49 | Camera moves (seedance camera verbs, Blender rigs, zoompan, 2.5D parallax) |
| transitions | 31 | Cuts and transitions (match cuts, xfade, optical-flow morphs) |
| edit-rhythm | 45 | Pacing and editing (picture change, J/L cuts, beat grid, holds) |
| story | 59 | Story devices for our businesses (openings, middles, endings) |
| vertical | 42 | 9:16 social (hooks, safe zones, reframes, loops) |
| compositing | 46 | Compositing (real logos in perspective, roto, clean plates, matching) |
| screen-insert | 36 | Device-screen treatments (real captures, corner-pin, UI into the room) |
| type-in-world | 39 | Type inside the picture (reflections, engraving, light, signage) |
| data-physical | 37 | Data made physical (real readings as objects in the room) |
| grade | 45 | Grading looks, all bright (curves, lut3d, matching generated to real) |
| motion | 33 | Motion design (Remotion springs, paths, phase-table stings) |
| sound | 43 | Sound with real sourced audio (Artlist SFX/music, sync, ducking, loudness) |
| generation | 40 | Generation craft (gpt_image_2_5, seedance_2_5, reference-locked gear) |
| character | 38 | Mascot and character animation (clawd-style phases, eye-only emotion) |
| texture | 34 | Texture and finish (grain, halation, print, paper, deband) |
| **Total** | **660** | easy 362, medium 240, hard 58 |

## Top 30 for restoration-trade films

Picked for Disaster Recovery, NRPG, RestoreAssist and CARSI restoration courses: the moments buyers care about (the call, the reading, the hidden cause, wet to dry, the earned logo).

| ID | Name | Look | Difficulty |
|---|---|---|---|
| `sty-two-am-call` | The 2 am call | A phone lights up a dim bedroom (lifted, never black), a hand reaches for it, the story starts. | medium |
| `sty-before-after-hold` | Same-frame before/after | Locked frame: the damaged room in motion, then the identical frame restored, moving, held 3 s. | medium |
| `sty-technicians-hands` | The technician's hands | Story told through a real technician's hands: gloves on, actual meter placement, documented notes, handover. | medium |
| `sty-the-reading-drops` | The reading drops | Real readings from the same marked point fall across dated visits until they reach the documented drying target for that material. | medium |
| `sty-earned-logo` | The earned logo | The logo appears only when the story resolves, as part of the final picture (on a van door or uniform). | hard |
| `sty-trace-the-source` | Trace the water source | Successive inspection shots follow a wet patch through the building back to the failed fitting. | easy |
| `cam-locked-off-timelapse-room` | Locked-off time-lapse | Camera fixed on a room while days of drying happen in seconds, equipment appearing and leaving. | easy |
| `cam-probe-through-carpet` | Through the carpet pile | Camera descends between carpet fibres like a forest into the backing. | hard |
| `r3d-cutaway-wall-cavity` | Wall cavity cutaway | A boolean slice removes the front of a plasterboard wall to show wet insulation and a moisture gradient inside. | medium |
| `r3d-mantaflow-recede-reverse` | Water recedes, room dries | The flood sim plays in reverse while surfaces shift from dark wet to dry matte. | hard |
| `r3d-exploded-dehumidifier` | Service-access opening sequence | A real dehumidifier's casing hinges open, the filter slides out along its actual rails, and the camera follows to the exposed coil. | hard |
| `r3d-pbr-wet-dry-split` | Wet to dry surface split | The same timber floor shown half glossy wet, half matte dry, a line moving across as it dries. | medium |
| `r3d-clay-miniature-job-site` | Clay miniature job site | A flooded house rendered as matte grey-white clay on a tabletop, soft top light, tilt-shift blur at frame edges. | medium |
| `gen-equipment-reference-lock` | Equipment reference lock | Generated equipment matches the real product exactly: shape, controls, colour, how it is held. | easy |
| `gen-hero-first` | Hero image first | One approved hero still sets the world's light, palette and lens; every other shot is derived from it. | easy |
| `gen-start-end-frame` | Start and end frame control | A generated move guided by approved opening and closing compositions, so cuts line up. | medium |
| `trn-xfade-custom-expr-water-line` | Rising water-line wipe | A wavy horizontal line rises up the frame, replacing the flood shot with the restored room as it climbs. | medium |
| `trn-thermal-reveal-cut` | Thermal camera reveal | The ordinary wall image switches to a thermal false-colour view showing the hidden wet patch. | medium |
| `cmp-wipe-on-matched-plates` | Locked-off before and after wipe | The same room, aligned to the pixel, wipes from water-damaged to restored along the line of a moving squeegee. | easy |
| `cmp-homography-van-door-logo` | Planar logo corner-pin | The real company logo sits on a moving van door, warping with the panel and catching the same sun. | medium |
| `cmp-wet-floor-reflection-logo` | Logo mirrored in a wet floor | The real logo appears only as a rippling reflection in water on a tiled floor; the ripples settle and it steadies as the water drains. | medium |
| `typ-meter-lcd-number` | Real moisture meter reading | The real meter's LCD reads the real job reading as the probe touches the wall. | medium |
| `typ-condensation-glass` | Wiped in condensation | A finger wipes a short word in a fogged bathroom mirror; the reflected room shows clear inside the letters. | medium |
| `dat-water-line-room` | Dated moisture marks on wall | Dated marks beside each real probe location on the wall step down a labelled WME scale as the room dries. | medium |
| `dat-dehumidifier-tank-gauge` | Tank level gauge in real time | The dehumidifier's tank window shows the logged water level rising, with drops where it was emptied. | easy |
| `grd-clinical-white` | Clinical white restoration | True neutral whites on plaster and tile with a slightly lifted, clean midtone; nothing tinted. | easy |
| `grd-wet-to-dry-shift` | Wet-to-dry colour shift | The grade itself recovers: a damp cyan-grey look warms to clean neutral as the room dries. | medium |
| `snd-dehumidifier-room-tone` | Dehumidifier bed as room tone | A steady low machine hum sits under the drying scenes, so silence never sounds empty. | easy |
| `snd-silence-before-reveal` | Music steps back for the last pass | Room ambience stays, the music drops away, and the final extraction sound is heard clearly before the dry-room shot. | easy |
| `scr-photo-from-app-to-full` | App thumbnail grows to full photo | A tiny job photo thumbnail in the app expands smoothly into the full-frame real photo. | medium |

## How it was made

- Sources studied 23/10/2026: Leon Lin (https://x.com/LexnLin, 100 posts 11 to 22/10/2026, GitHub repos July to October 2026: cinetic, earshot, realestateopus5 AURIGA, golden-temple, procedural-alpine-lake) and Clawd Animation by Lingbo Guo (https://mmguo.dev/clawd/, skill files read from the page bundle). Entries are our own; cinetic's 273 technique names were given to the critic as a do-not-copy list.
- Drafted by Claude Opus 5.5 in four parallel forks (16 categories). Critic: Codex CLI 0.163.0 on the ChatGPT subscription (config model gpt-6.1-sol, reports itself as GPT-6), read-only.
- Round 1 Codex verdicts: ok 209, vague 165, impossible 162, rule 48, copy 38, slop 36, dup 16.
- Round 2 Codex verdicts: ok 431, vague 134, impossible 82, rule 29, slop 21, dup 18, copy 11.
- What Codex changed most: wrong ffmpeg options (xfade names and offsets, zoompan expressions, sidechaincompress without asplit), wrong Blender and Remotion API details, entries too close to cinetic, AI-invented people as heroes, dark openers, missing equipment-fidelity checks. Per-category round counts and before/after examples are in `critique/<category>.changes.md`; the cross-category duplicate pass is `critique/global.round3.json`.
- Round 3: Codex cross-category duplicate pass over all 727 entries; 51 groups, 67 entries dropped, leaving 660.
- Not yet proven: fixes applied after round 2 were not re-reviewed, and no recipe has been rendered as a test. Treat each recipe as a starting point: render once and check before using it in a client film.

## All entries by category

### render3d (43)

| ID | Name | Look | Difficulty |
|---|---|---|---|
| `r3d-clay-miniature-job-site` | Clay miniature job site | A flooded house rendered as matte grey-white clay on a tabletop, soft top light, tilt-shift blur at frame edges. | medium |
| `r3d-exploded-dehumidifier` | Service-access opening sequence | A real dehumidifier's casing hinges open, the filter slides out along its actual rails, and the camera follows to the exposed coil. | hard |
| `r3d-cutaway-wall-cavity` | Wall cavity cutaway | A boolean slice removes the front of a plasterboard wall to show wet insulation and a moisture gradient inside. | medium |
| `r3d-mantaflow-flood-rise` | Rising floodwater sim | Clear water rises through a scaled room, swirling around furniture legs with small debris floating. | hard |
| `r3d-mantaflow-recede-reverse` | Water recedes, room dries | The flood sim plays in reverse while surfaces shift from dark wet to dry matte. | hard |
| `r3d-mould-growth-geonodes` | Mould colony growth | A mould colony spreads across a ceiling corner as soft fuzzy speckles, filmed in fast time-lapse. | hard |
| `r3d-procedural-suburb-golden` | Procedural suburb at golden hour | A whole Australian suburban street generated in code, low sun raking across corrugated roofs and gum trees. | hard |
| `r3d-reference-to-3d-rebuild` | Reference-board 3D rebuild | A 3D environment rebuilt from ten owned reference photos so a camera can fly where no photographer stood. | hard |
| `r3d-isometric-diorama-office` | Isometric diorama | A small office or van interior shown as an isometric diorama block, orthographic camera, clean shadows. | medium |
| `r3d-turntable-hero-product` | Turntable hero on infinite white | A real piece of equipment spins 360 degrees on a white cyclorama with a soft contact shadow. | easy |
| `r3d-xray-shader-equipment` | X-ray shell reveal | The outer casing of a machine fades to a glassy fresnel shell, showing the motor and fan spinning inside. | medium |
| `r3d-hologram-free-wireframe` | Survey plane alignment | A supplied textured room scan stays visible while a measured wall plane rotates into alignment with three surveyed points. | easy |
| `r3d-pbr-wet-dry-split` | Wet to dry surface split | The same timber floor shown half glossy wet, half matte dry, a line moving across as it dries. | medium |
| `r3d-paper-cut-layers-3d` | Layered paper-cut set | A scene built from flat paper layers at depth, lit from the side so each layer casts a soft shadow on the next. | medium |
| `r3d-ink-wash-landscape` | Ink-wash render of a landscape | A scene rendered as soft ink-wash: diluted grey washes, dry-brush edges, lots of white paper. | hard |
| `r3d-ocean-modifier-coast` | Coastal storm water | Heavy grey-green sea with whitecaps rolling at a seawall. | medium |
| `r3d-scan-to-mesh-room` | Room scan point cloud | A room appears as a cloud of coloured points that settle into solid surfaces. | hard |
| `r3d-miniature-van-roll-in` | Miniature van roll-in | A small toy-scale branded van rolls onto the clay job site, wheels turning, real logo on the door. | medium |
| `r3d-god-ray-attic` | Attic light slats | Hard bright slats of light through roof gaps across insulation, revealing dampness. | medium |
| `r3d-glb-from-photo-insert` | Photo-to-3D equipment insert | A real owned product photo becomes a 3D object that rotates 30 degrees then settles into the shot. | medium |
| `r3d-stylised-low-poly-world` | Simplified service territory map | A real service area built as simplified 3D blocks: actual road layout, suburb footprints and branch locations in brand colours. | easy |
| `r3d-glass-pressure-gauge` | Precise instrument dial | A moisture meter dial or gauge needle sweeps to a reading in a crisp close up. | medium |
| `r3d-cloth-tarp-reveal` | Tarp pulled off reveal | A tarpaulin slides off restored furniture or a rebuilt room with real cloth folds. | medium |
| `r3d-rigid-body-tile-collapse` | Tile set into adhesive bed | One tile lowers 15 mm onto a notched adhesive bed; the ridges compress and a spacer sets the measured joint. | medium |
| `r3d-grease-pencil-in-3d` | Hand-drawn marks in 3D space | Loose hand-drawn chalk arrows and circles live inside a 3D room, sticking to surfaces as the camera moves. | medium |
| `r3d-matte-painting-extension` | 3D set extension behind footage | Real footage of a street extended upward into a rendered skyline and sky without a seam. | hard |
| `r3d-sunrise-timelapse-sky` | Sky time-lapse over a house | Sun moves across the sky and shadows sweep over a restored house in seconds. | easy |
| `r3d-silhouette-crew-rim` | Contour-lit equipment | Equipment outlined by a strong rim light against bright haze, while the front stays readable. | easy |
| `r3d-cross-section-carpet` | Carpet cross-section dive | A slice through carpet shows pile, backing, underlay and subfloor with a stain wicking upward. | medium |
| `r3d-humidity-fog-clear` | Condensate tank fills | Cutaway of a dehumidifier: droplets form on the coils, run off and the tank water level visibly rises. | hard |
| `r3d-museum-plinth-equipment` | Museum plinth display | A single tool on a white plinth under a gallery spotlight, label as a real composited card. | easy |
| `r3d-photogrammetry-room-insert` | Real room scan fly-through | An existing, authorised textured scan of a real room is flown through as a 3D space. | medium |
| `r3d-chrome-free-satin-metal` | Satin brushed metal | Brushed stainless panels with soft anisotropic highlights, no mirror chrome. | easy |
| `r3d-brand-colour-light-only` | Brand colour as light, not paint | A neutral white scene where only the light carries the brand colour, washing one wall. | easy |
| `r3d-toon-outline-explainer` | Toon outline explainer | Cel-shaded 3D with clean black outlines, bright flat colours, for simple how-to steps. | easy |
| `r3d-extraction-head-cutaway` | Extraction head suction cutaway | A transparent section under a reference-matched extraction head shows water leaving the carpet pile and travelling up the recovery hose. | hard |
| `r3d-moisture-probe-insertion` | Moisture probe insertion depth | Two correctly spaced meter pins enter a timber cross-section; the measurement depth is visible beside a real reading. | medium |
| `r3d-carpet-pile-recovery` | Carpet pile recovery pass | Flattened carpet fibres rise behind a grooming pass while the camera sits at fibre height. | hard |
| `r3d-ceiling-leak-tracing` | Ceiling leak path trace | Water enters at a roof penetration, runs along a rafter and drips through a distant ceiling joint. | medium |
| `r3d-timber-cupping-profile` | Timber cupping profile | A floor-level cross-section shows board edges curling up as the wet underside zone expands. | medium |
| `r3d-filter-loading-section` | Filter loading cross-section | A labelled schematic: particles approach a reference-matched filter and lodge at depths through its layers, following the approved course material. | medium |
| `r3d-raking-light-inspection` | Raking light defect inspection | A narrow light moves across plaster, revealing shallow ridges and repair marks through moving shadows. | easy |
| `r3d-hose-bend-restriction` | Hose bend restriction | A hose section flattens at a tight kink, visibly narrowing the passage, then a wider bend restores the round section (illustrative). | medium |

### camera (49)

| ID | Name | Look | Difficulty |
|---|---|---|---|
| `cam-seedance-slow-push-detail` | Slow push to the tell-tale detail | Camera creeps toward a water stain on a ceiling until it fills a third of frame. | easy |
| `cam-seedance-orbit-equipment` | Quarter orbit around equipment | Camera circles 90 degrees around a real dehumidifier at waist height. | easy |
| `cam-seedance-crane-up-reveal` | Crane up over the fence | Camera rises from ground level over a fence to reveal the whole job site. | easy |
| `cam-seedance-tracking-walk` | Side tracking with a walk | Camera tracks sideways alongside someone carrying equipment down a hallway. | medium |
| `cam-blender-split-spline-rig` | Position and aim on separate paths | A camera that travels one curve while its gaze drifts along another, so it turns while it moves like a real operator. | medium |
| `cam-blender-handheld-noise` | Subtle handheld breath | A rendered camera with small natural sway, as if hand-held, never jittery. | easy |
| `cam-zoompan-still-push` | Still push with zoompan | A bright still slowly pushes in toward a chosen point (not centre). | easy |
| `cam-crop-pan-panorama` | Panorama pan across a wide photo | A sideways pan across a wide owned photo of a damaged street. | easy |
| `cam-depth-parallax-25d` | 2.5D parallax from a depth map | A still photo gains depth: foreground slides more than background in a small move. | medium |
| `cam-macro-probe-lens` | Probe lens through the gap | A tiny camera slides between floorboards or into a wall cavity. | medium |
| `cam-whip-pan-joint` | Whip pan between two places | A fast sideways smear carries us from one location to another. | easy |
| `cam-drone-top-down-rise` | Top-down rising drone | Straight-down view rising slowly to reveal a flood map pattern of streets. | easy |
| `cam-dolly-zoom-realisation` | Dolly zoom realisation | Background stretches behind a person or object at the moment of realisation. | medium |
| `cam-rack-focus-handover` | Rack focus handover | Focus shifts from a foreground meter reading to the technician's face behind it. | easy |
| `cam-snorricam-tool-lock` | Body-locked tool camera | Camera locked to a carpet wand as it moves, the room swinging around it. | medium |
| `cam-top-shot-bench-layout` | Overhead bench layout | Directly overhead view of tools laid neatly on a bench, items placed one by one. | easy |
| `cam-seedance-push-through-window` | Push through a window | Camera moves from outside a house through an already open window into the bright room. | medium |
| `cam-ping-pong-micro-loop` | Cosine micro-move loop | A tiny push and return on a static scene that loops forever with no visible turnaround. | easy |
| `cam-speed-ramp-camera` | Speed ramp on a move | A camera move runs fast, slows to a crawl on the key moment, then speeds out. | hard |
| `cam-locked-off-timelapse-room` | Locked-off time-lapse | Camera fixed on a room while days of drying happen in seconds, equipment appearing and leaving. | easy |
| `cam-tilt-up-hero-building` | Tilt up the building | Camera tilts up from the front door to the roof line of a restored building. | easy |
| `cam-pov-phone-in-hand` | Phone in hand POV | First-person view looking down at a phone running RestoreAssist, with the job site beyond. | medium |
| `cam-seedance-low-angle-hero` | Low angle hero equipment | Camera low to the floor, slowly rising as a truck-mount hose snakes past. | easy |
| `cam-continuous-room-to-room` | One-take house journey | A single continuous move through several rooms showing each step of a job. | hard |
| `cam-snap-zoom-punch` | Snap zoom punch | A sudden three-frame zoom-in on a detail, then a hold. | easy |
| `cam-dutch-to-level` | Tilted to level | Shot starts tilted 8 degrees in chaos and rotates level when the crew arrives. | easy |
| `cam-follow-the-water-path` | Follow the water path | Camera follows a trickle of water from a burst pipe across the floor to where it pools. | medium |
| `cam-orbit-pause-orbit` | Orbit with a held beat | Camera orbits, pauses for a second on the key face of an object, then continues. | easy |
| `cam-focus-pull-from-blur` | Open on blur, focus in | The shot opens fully defocused and pulls focus to reveal a crisp subject. | easy |
| `cam-bird-eye-floorplan-to-3d` | Floor plan tilts into 3D | A flat floor plan tilts and rises into a 3D model of the house. | hard |
| `cam-vehicle-mount-arrival` | Vehicle-mounted arrival | Camera mounted on the van bonnet as it pulls into the flooded street. | medium |
| `cam-stabilise-and-reframe` | Stabilise and reframe phone footage | Shaky customer phone footage becomes a smooth slow drift. | easy |
| `cam-probe-through-carpet` | Through the carpet pile | Camera descends between carpet fibres like a forest into the backing. | hard |
| `cam-orbit-time-freeze` | Frozen moment orbit | Water spray from an extraction wand freezes mid-air while the camera orbits. | hard |
| `cam-vertical-crane-9x16` | Vertical crane for 9:16 | A tall vertical move from floor to ceiling suited to phone screens. | easy |
| `cam-jib-over-shoulder` | Over the shoulder to screen | Camera moves over a person's shoulder to land on the screen they are using. | hard |
| `cam-hyperlapse-site-walk` | Site walk hyperlapse | A fast forward walk around a job site compressed into a few seconds, smooth. | easy |
| `cam-meter-locked-truck` | Meter-locked side truck | The meter's screen stays the same size in frame while the camera trucks sideways 0.6 m, revealing the damaged wall behind. | medium |
| `cam-phone-lowered-reveal` | Phone lowered reveal | A technician lowers a phone showing the real report and the same room appears behind it. | medium |
| `cam-inspection-mirror-view` | Inspection mirror viewpoint | A stationary shot sees the underside of a pipe in a real inspection mirror as the technician angles it. | easy |
| `cam-split-diopter-inspection` | Split diopter two planes | A close moisture probe and a distant damaged wall are both sharp, divided by a soft focus seam. | medium |
| `cam-long-lens-approach` | Long lens crew approach | A crew walks toward camera through compressed rows of equipment while the camera stays fixed. | easy |
| `cam-doorway-threshold-hold` | Doorway threshold hold | A fixed camera outside a room watches the technician enter, work and leave through the same doorway. | easy |
| `cam-shift-lens-facade` | Shift lens facade | A tall restored building stays square with parallel verticals as framing shifts upward without tilting. | easy |
| `cam-under-glass-extraction` | Under glass extraction view | A camera below a clear demonstration channel shows water being lifted away as an extraction head passes directly overhead. | medium |
| `cam-puddle-reflection-angle` | Puddle reflection angle | A low fixed camera sees the ceiling leak reflected in a shallow puddle while the technician works beyond it. | easy |
| `cam-survey-station-repeat` | Repeatable survey stations | Matched shots from marked tripod positions show the same room before, during and after restoration. | easy |
| `cam-corner-pivot-survey` | Corner pivot survey pan | From one marked room corner the camera pans at constant speed across two walls, keeping their relationship clear. | easy |
| `cam-fixed-macro-work-pass` | Fixed macro work pass | A locked macro camera watches a real carpet seam or repair pass through a narrow, pre-focused zone. | easy |

### transitions (31)

| ID | Name | Look | Difficulty |
|---|---|---|---|
| `trn-xfade-smoothleft-handoff` | Slide-left object handoff | Two shots whose subjects both move left are joined by a 0.4 s push so the motion carries straight through. | easy |
| `trn-xfade-custom-expr-water-line` | Rising water-line wipe | A wavy horizontal line rises up the frame, replacing the flood shot with the restored room as it climbs. | medium |
| `trn-minterpolate-morph-cut` | Optical-flow morph cut | A jump cut between two takes of a technician talking is smoothed so the head glides into place instead of jumping. | medium |
| `trn-wheelwipe-dial` | Needle settles, cut to log | The real needle swings and settles on the dial; on its settle we cut to the same reading in the logged report. | easy |
| `trn-luma-key-sunlight` | Bright exposure bridge | The frame lifts to near-white window light for a moment and settles on the restored room. | easy |
| `trn-timelapse-dissolve-chain` | Drying time-lapse chain | Five stills of the same room over documented visits dissolve in rhythm, the wet area shrinking each step. | easy |
| `trn-slide-up-floor-to-report` | Floor photo lands in the report | The photographed wet floor flies and warps into its exact image slot in the report page. | easy |
| `trn-thermal-reveal-cut` | Thermal camera reveal | The ordinary wall image switches to a thermal false-colour view showing the hidden wet patch. | medium |
| `trn-zoom-into-screen-pixels` | Push into a phone screen | Camera pushes into a technician's phone until the app UI fills frame. | hard |
| `trn-smear-frame-cut` | One-frame directional smear | One directionally blurred double-exposure frame bridges two matching left-to-right actions. | easy |
| `trn-depth-layer-parallax-cut` | Depth-layer peel | Foreground, midground and background of a still peel apart at different speeds to reveal the next scene behind. | medium |
| `trn-hard-cut-on-impact` | Cut on the impact frame | Cut lands exactly on the frame a tool touches a surface. | easy |
| `trn-ripple-water-transition` | Puddle ripple transition | A drop hits a puddle and a travelling ring ripple distorts the frame into the next shot. | hard |
| `trn-calendar-page-cut` | Job-card flip | A paper job card flips like a page to reveal the completed job photo on the back. | medium |
| `trn-light-sweep-across-frame` | Torch beam reveal | A technician's torch beam sweeps across a dark crawlspace and the lit area shows the next scene. | medium |
| `trn-reverse-time-undo` | Reverse undo | The damage plays backwards, water flowing back to the pipe, then cuts forward into the repaired room. | easy |
| `trn-newspaper-to-scene` | Print to life | A printed photo on a page comes alive into moving footage. | medium |
| `trn-glass-pane-reflection-cut` | Window reflection switch | We see a reflection in a window, then focus through the glass to the inside scene. | medium |
| `trn-zoom-through-hole` | Through-the-wall push | Camera pushes through an inspection hole into the lit wall cavity, showing the hidden damage. | hard |
| `trn-sweep-glass-tradehall` | Booth-glass slide | A glass booth wall slides across frame, carrying the next exhibitor into view. | medium |
| `trn-repair-consequence-cut` | Cause and effect cut | A valve closes in close-up; the very next shot shows the leak stopping. | easy |
| `trn-eyeline-to-damage` | Eyeline to the damage | A real inspector looks up; a hard cut shows the ceiling stain at the matching angle. | easy |
| `trn-room-geography-handover` | Doorway geography handover | A wide establishes the doorway and technician; the next angle inside keeps them on the same side of frame. | easy |
| `trn-reflection-in-water-cut` | Reflection in floodwater | We see the room upside down in standing water; the water drains and the real room is above. | medium |
| `trn-insert-then-complete-reach` | Interrupted reach | A technician reaches for a meter, an explanatory insert intervenes, then the reach completes. | easy |
| `trn-reverse-from-inside` | Reverse from inside the cupboard | The inspector opens a cupboard toward camera; the next shot looks out from inside that cupboard. | easy |
| `trn-overlap-valve-turn` | Overlapped fast action | The close angle repeats the last two frames of a valve turn so the quick action reads. | easy |
| `trn-archive-to-today` | Archive to today | A dated real flood recording cuts to today's repair at the same address, with a brief date label. | easy |
| `trn-observer-reveal-cut` | Whose view was it | An inspection detail cuts to the real inspector watching it, revealing whose viewpoint framed the shot. | easy |
| `trn-plan-insert-route` | Floor-plan route insert | A technician exits a room; a 1 s overhead plan insert marks the next room before footage resumes there. | medium |
| `trn-meter-beep-cut` | Cut on the meter beep | The cut lands on the meter's real confirmation beep, so sound and picture agree. | easy |

### edit-rhythm (45)

| ID | Name | Look | Difficulty |
|---|---|---|---|
| `edt-four-second-picture-change` | Four-second freshness check | QA guide: a review pass flags stretches where the picture does not visibly change for longer than a set threshold (default 4 s), so the editor decides whether each hold is earned. | easy |
| `edt-j-cut-margot-lead` | Margot J-cut | Margot's next line starts 10 to 15 frames before the picture changes to the shot it describes. | easy |
| `edt-l-cut-room-tone` | Room-tone L-cut | The sound of the job (fans, dehumidifier hum) continues 1 s into the next shot before fading. | easy |
| `edt-bpm-grid-cut` | Beat-grid cutting | Cuts land on the bar downbeats of the music track. | easy |
| `edt-half-time-cuts-on-voice` | Half-time cuts under voice | Under narration, cut every 2 bars instead of every beat so the voice is easy to follow. | easy |
| `edt-freeze-annotate-under-1s` | Freeze and annotate | Picture freezes for 20 frames while a single arrow and reading (e.g. 38 percent) points at the wet spot. | easy |
| `edt-hold-length-by-content` | Hold by information | Shots hold 1.5 s for a simple action, 3 s for a reading, 4 s for a wide reveal. | easy |
| `edt-contact-sheet-review` | Contact-sheet QA | QA guide: one image with one frame per second of the whole film shows pacing gaps and repeated shots at a glance. | easy |
| `edt-cut-on-blink` | Cut on the blink | Cuts in interviews land on the speaker's blink so they feel invisible. | medium |
| `edt-decelerating-settle` | Decelerating settle | After a fast run, shots lengthen to land calmly on the result. | easy |
| `edt-insert-cutaway-cover` | Cutaway cover | A detail insert (hands, meter, screen) covers a jump in the talking-head take. | easy |
| `edt-three-beat-repetition` | Three-beat repetition | The same action repeated across three jobs (three different homes) cut in rhythm. | medium |
| `edt-smash-to-quiet` | Smash to quiet | A loud chaotic flood shot smashes to a calm restored room with only quiet room tone. | easy |
| `edt-time-compression-dissolves` | Long-job compression | A day of work compressed into six short shots joined by five dissolves. | easy |
| `edt-matched-pace-to-voice` | Voice-paced cutting | Cuts align with the end of Margot's phrases, not mid-word. | easy |
| `edt-loud-quiet-alternation` | Loud-quiet blocks | Film alternates 8 s of busy action with 4 s of calm hold. | easy |
| `edt-first-frame-motion` | Motion on frame one | The film starts already moving; no fade-in from black. | easy |
| `edt-end-on-action-not-fade` | End on an action | The last shot ends on a completed action (door closes, van leaves) before the logo. | easy |
| `edt-tempo-map-from-voice` | Phrase-matched music tempo | Music whose bar length lands on Margot's phrase endings. | easy |
| `edt-pattern-interrupt-at-30s` | Overhead mode change | After a run of eye-level work footage, a 2 s overhead shot of the same workbench resets attention. | easy |
| `edt-reaction-shot-insert` | Reaction insert | A homeowner's relieved face (real customer footage only) after the reveal. | easy |
| `edt-cut-count-budget` | Cut-count QA | QA guide: compare the film's cut count with a typical range (about 15 to 20 per minute for montage, fewer for narration). | easy |
| `edt-sound-first-edit` | Testimonial radio edit | A real customer's testimonial is cut into a clean, short story by ear before any picture is laid. | easy |
| `edt-ducking-sidechain` | Music ducks under Margot | Music dips under Margot whenever she speaks and returns smoothly. | easy |
| `edt-micro-hold-on-number` | Micro-hold on a number | Camera settles for 18 frames on a meter reading so it can be read. | easy |
| `edt-parallel-action-cross-cut` | Cross-cut two timelines | Cut between the homeowner waiting and the van arriving, intercut every 2 s. | medium |
| `edt-lower-third-timing` | Lower-third timing | Name/place lower-thirds appear for 2.5 s, enter in 8 frames, exit in 6. | easy |
| `edt-jump-cut-progress` | Progress jump cuts | Locked-off camera, jump cuts show a technician at five stages of the job. | easy |
| `edt-chapter-marker-edit` | YouTube chapter-aligned edit | Each chapter starts with a clear new location or action so chapter thumbnails differ. | easy |
| `edt-audio-swell-transition` | Reverse swell into cut | A reverse cymbal swells for 1 s and peaks on the cut. | easy |
| `edt-loop-point-edit` | Seamless loop edit | The last frame matches the first so a social clip loops forever. | medium |
| `edt-rhythm-of-threes-tools` | Three two-beat tool inserts | Three tools shown in three two-beat inserts, then the result lands on beat n+6. | easy |
| `edt-delay-the-logo` | Delay the logo | The logo appears only after the story has paid off, in the last 3 s. | easy |
| `edt-visual-rhyme-bookend` | Visual rhyme bookend | The final shot repeats the opening framing with the problem fixed. | medium |
| `edt-dialogue-overlap-trim` | Tight gap trim | Silences over 0.4 s in narration are trimmed to 0.25 s. | easy |
| `edt-speed-ramp-reveal-slowmo` | Interpolated slow reveal | The sheet coming off the restored furniture plays at 40 percent speed, smoothly. | medium |
| `edt-cut-point-on-camera-move-end` | Cut as movement settles | Cuts happen as a camera move settles, never mid-pan unless matched. | medium |
| `edt-sfx-density-limit` | Sound-effect spacing QA | QA guide: featured sound effects are spaced so each one reads. | easy |
| `edt-action-continuity-cut` | Action continuity cut | A real technician starts lifting a hose in the wide; the close-up continues the lift from the same hand position without repeating it. | easy |
| `edt-elliptical-task-cut` | Ellipsis cut | The hose connector approaches its socket; the next shot shows the machine already running. | easy |
| `edt-offscreen-completion` | Off-screen completion | Picture leaves the valve before it closes; its sourced closing click lands over the next shot. | easy |
| `edt-cutback-for-verification` | Cut back to the meter | Wide extraction footage returns to the same meter close-up, now with a new real reading. | easy |
| `edt-full-demonstration-take` | Uncut procedure evidence | One uninterrupted real shot shows a trainer zeroing, placing and reading a meter. | easy |
| `edt-evidence-detail-sandwich` | Detail sandwich | A 2 s room view cuts to a 1 s defect close-up and back to the continuing wide, making the location clear. | easy |
| `edt-offbeat-tool-accents` | Offbeat insert accents | At 100 BPM, tool inserts change on the eighth-note offbeats, 0.3 s after each beat, against a steady pulse. | medium |

### story (59)

| ID | Name | Look | Difficulty |
|---|---|---|---|
| `sty-two-am-call` | The 2 am call | A phone lights up a dim bedroom (lifted, never black), a hand reaches for it, the story starts. | medium |
| `sty-customer-moment-first` | Customer moment first | Open on the homeowner's moment (feet in a wet hallway), not on the company. | easy |
| `sty-before-after-hold` | Same-frame before/after | Locked frame: the damaged room in motion, then the identical frame restored, moving, held 3 s. | medium |
| `sty-technicians-hands` | The technician's hands | Story told through a real technician's hands: gloves on, actual meter placement, documented notes, handover. | medium |
| `sty-earned-logo` | The earned logo | The logo appears only when the story resolves, as part of the final picture (on a van door or uniform). | hard |
| `sty-problem-in-one-image` | Problem in one image | One wide image says the whole problem (a living room under 20 cm of water). | easy |
| `sty-day-in-the-life` | Day in the life | A real technician's day in 8 beats: 6 am van, first job, meter, report, homeowner, lunch, last job, home. | medium |
| `sty-question-answer-structure` | Question then answer | Margot asks what the viewer is thinking; the film answers with pictures. | easy |
| `sty-the-reading-drops` | The reading drops | Real readings from the same marked point fall across dated visits until they reach the documented drying target for that material. | medium |
| `sty-one-object-journey` | One object's journey | Follow a single object (a family photo frame) from wet floor to restored shelf. | medium |
| `sty-insurer-to-homeowner` | Two-sided story | Same job told from the insurer's desk and the homeowner's kitchen, joined at the end. | medium |
| `sty-countdown-to-arrival` | Documented response timeline | Clock times from one documented incident run forward: call, van arrival, pumps on. | easy |
| `sty-trainee-to-pro` | Trainee to pro arc | The same learner shown nervous at day one, then confident on a real job. | medium |
| `sty-macro-world-mould` | Into the macro world | Camera dives from the room into an illustrative macro model of mould on timber and pulls back out. | hard |
| `sty-the-van-arrives` | The van arrives | The branded van pulls up in morning light; the logo is composited on its side. | hard |
| `sty-homeowner-relief-close` | Relief close | The film ends on the unoccupied, restored room as a real hand places the recovered family object back on its shelf. | easy |
| `sty-problem-agitate-solve` | Finding, consequence, remedy | Three verified acts: the photographed affected area, the actual inspection finding, the remedial action. | easy |
| `sty-tool-hero-shot` | Why this tool | An awkward measurement point, the real tool reaching it, and its verified reading. | medium |
| `sty-checklist-through-action` | Checklist as actions | A job checklist is told as actions (photo, meter, report, sign-off), each one ticking off. | easy |
| `sty-map-of-jobs` | Map of jobs | An inset map fills with real job locations over moving job footage as Margot speaks of reach. | medium |
| `sty-open-on-sound` | Sound-led still opening | The film opens on a bright still while three sourced drips sound; on the third drip the picture starts moving. | easy |
| `sty-show-the-standard` | Show the standard | A trainer demonstrates the right way next to the common wrong way, split screen. | easy |
| `sty-community-of-members` | Many hands | Eight real members close the same kind of equipment latch in matched close-ups. | easy |
| `sty-cold-open-mid-job` | Cold open mid-job | Start mid-action (extraction wand pulling water), then explain. | easy |
| `sty-three-homes-three-problems` | Three homes, one fix | Three different homes with three problems all solved by the same app or crew. | medium |
| `sty-future-proof-ending` | Next job handoff | The completed job closes in the real app, then real hands prepare the next work order, with the logo inside the moving final shot. | easy |
| `sty-expo-walk-in` | Walk into the hall | Viewer walks through the TradeHall doors and sees exhibitors light up. | hard |
| `sty-graduate-moment` | Certificate moment | A consented real graduate holds their genuine CARSI certificate, moving shot. | medium |
| `sty-smell-made-visible` | Illustrative odour haze | Smoke odour shown as soft visible haze that clears as treatment runs. | hard |
| `sty-trust-through-process` | Process as trust | Show each step in order with no skipping, so viewers trust the method. | easy |
| `sty-ambassador-bookends` | Margot bookends | Margot's voice opens and closes the film with the same line, changed by the story. | easy |
| `sty-seasonal-storm-hook` | Storm season opener | An opening on regional storm rain, labelled illustrative if generated, then the response. | easy |
| `sty-data-proof-ending` | Proof number ending | Final beat shows one real proof number (jobs completed) as part of the scene. | medium |
| `sty-customer-voice-only` | Attributed customer quote insert | Margot narrates; one consented customer quote is heard once over matching footage, with their name lower-third. | easy |
| `sty-microscope-to-house` | Scale jump | A planned continuous pull back from an illustrative microscope view to the room to the street. | hard |
| `sty-small-win-montage` | Small wins | Five real satisfying moments: target reading, clean extraction return, carpet pile lift, grout rinse, cover removal. | easy |
| `sty-mistake-to-mastery` | Common mistake fixed | One continuous real shot: the incorrect air-mover angle, the trainer repositions it, then the changed result. | easy |
| `sty-trade-pride-portrait` | The final reveal take | One real 4 s take: the technician checks the completed work, lifts the last protective cover and steps aside to reveal the result. | easy |
| `sty-synthex-behind-the-scenes` | Agency behind the scenes | A real Synthex run linked to this film is opened and its output preview plays. | easy |
| `sty-diagnosis-changes-plan` | Diagnosis changes the plan | A technician starts the expected treatment, finds a contradictory real reading and visibly changes the plan. | easy |
| `sty-trace-the-source` | Trace the water source | Successive inspection shots follow a wet patch through the building back to the failed fitting. | easy |
| `sty-missed-cause-second-fix` | The fix that was missed | A first intervention leaves the problem; a second diagnosis finds the missed cause and fixes it. | medium |
| `sty-permission-before-work` | Approval before disruption | A real finding leads to the homeowner approving the marked removal area before work begins. | medium |
| `sty-evidence-crosses-desk` | Evidence crosses the desk | A field photo is taken, reviewed by the real assessor, and the authorised next action follows. | medium |
| `sty-shift-handover` | Shift handover | A departing technician briefs the arriving colleague at the same marked work area. | easy |
| `sty-return-visit` | The return visit | A dated follow-up visit shows the restored home in ordinary use and repeats the inspection. | easy |
| `sty-work-nobody-sees` | The work nobody sees | Protection, containment and documentation are shown before the visible repair. | easy |
| `sty-booth-question` | Question at the booth | A real TradeHall visitor's question leads to an exhibitor demonstration and a follow-up. | medium |
| `sty-learner-explains-choice` | Learner explains the choice | A real CARSI learner chooses between two procedures, demonstrates and checks the result against the trainer's criterion. | easy |
| `sty-repair-declined` | The repair we declined | A documented inspection shows the damaged-looking item can be kept; the crew cleans and reinstalls the original. | easy |
| `sty-stop-at-the-boundary` | Stop at the boundary | A technician hits a documented safety trigger, stops, isolates the area and hands over to the specialist. | easy |
| `sty-life-goes-on-nearby` | Life goes on next door | A household routine carries on in an unaffected room while protected access lets the crew work nearby. | easy |
| `sty-sample-chain-of-custody` | Sample chain of custody | One labelled sample moves from collection through sealing and handover to its matching lab result. | medium |
| `sty-customer-chooses-option` | The customer chooses | Two approved repair options are shown on real samples; the customer's recorded choice decides what we see next. | easy |
| `sty-skill-weeks-later` | Skill weeks later | A learner returns weeks after training and completes the same assessed task unaided. | easy |
| `sty-record-prevents-repeat` | The record saves a step | An incoming technician finds a completed check in the real job record and moves straight to the next action. | easy |
| `sty-complaint-answered` | The complaint answered | A consented complaint names one defect; a return visit fixes it and the customer checks that exact point. | medium |
| `sty-test-before-buying` | Test before the order | A TradeHall visitor's compatibility question is answered by the exhibitor testing the real fitting. | easy |
| `sty-two-causes` | Two causes, two remedies | One damaged area traces to two documented sources; fixing the first leaves a problem that only goes after the second fix. | medium |

### vertical (42)

| ID | Name | Look | Difficulty |
|---|---|---|---|
| `vrt-safe-zone-template` | Platform safe-zone mask | All key subjects and captions stay clear of the TikTok/Reels/Shorts UI zones. | easy |
| `vrt-tracked-crop-opencv` | Tracked crop | A 9:16 window follows the technician across a 16:9 shot smoothly. | medium |
| `vrt-stacked-split-916` | Top/bottom stack | Top half shows the action, bottom half the result or the meter. | easy |
| `vrt-caption-burn-rules` | Caption burn-in | Short captions (max 4 words) burn in mid-frame, white with soft shadow, timed to Margot's words. | easy |
| `vrt-pattern-interrupt-hook` | Threshold creep hook | Frame one: a real vertical close-up of water creeping across a doorway threshold, held 1.5 s with sourced water sound. | easy |
| `vrt-pov-technician` | Technician POV | First-person view of arriving, opening the door, seeing the damage. | easy |
| `vrt-satisfying-macro-916` | Satisfying macro | Macro of extraction wand pulling dirty water, filling the vertical frame. | easy |
| `vrt-progress-bar-retention` | Thin progress line | A 6 px line along the top edge fills as the clip plays, cueing a payoff. | easy |
| `vrt-on-screen-reading-916` | Big reading | A large composited moisture reading sits in the centre third while the meter is used. | easy |
| `vrt-before-after-swipe-916` | Vertical swipe compare | A horizontal divider swipes down revealing after over before. | easy |
| `vrt-text-free-hook` | Sound-only hook | No caption in the first second; a striking sound and image do the work. | easy |
| `vrt-shorts-58s-cap` | Under-60 cut | Shorts version is 50 to 58 s with the payoff by 45 s. | easy |
| `vrt-comment-reply-format` | Reply-to-comment format | A real viewer question (screenshot of the actual comment) opens the clip, then the answer. | easy |
| `vrt-vertical-3d-orbit` | Vertical product orbit | Tall framing of a 3D equipment orbit, the unit filling the height. | medium |
| `vrt-thumb-stop-colour` | Thumb-stop contrast | The first frame uses one saturated brand colour against a bright neutral scene. | easy |
| `vrt-series-numbering` | Episode series | Each clip is part of a numbered series with the same opening frame layout. | easy |
| `vrt-audio-trend-safe` | Plucked 120 BPM process cut | A licensed 120 BPM plucked-percussion bed with four process cuts on 0, 2, 4 and 6 s. | easy |
| `vrt-split-second-hook-question` | Spoken question hook | Margot's first words are a two-word question delivered inside the first second. | easy |
| `vrt-vertical-whip-sequence` | Vertical whip chain | Shots joined by vertical whip pans, up and down, matching thumb scroll direction. | easy |
| `vrt-end-card-safe-cta` | Safe end card | A short end card (under 1 s of text) with the real logo, inside the safe zone, then a hold on the scene. | easy |
| `vrt-hdr-safe-export` | SDR delivery preset | A verified SDR BT.709 export that plays correctly on platform uploads. | easy |
| `vrt-stitched-reaction-own` | Self-stitch reaction | Our own older clip shown small at top while the new clip answers it below. | easy |
| `vrt-thumbnail-frame-design` | Cover-frame design | One frame designed to work as the clip's cover image. | easy |
| `vrt-one-tool-one-tip` | One tool, one tip | 15 s clip: one piece of equipment, one tip, one result. | easy |
| `vrt-silent-autoplay-legibility` | Muted legibility QA | QA guide: a reviewer watching muted can name the problem, the action and the result. | easy |
| `vrt-dual-ratio-shoot` | Shoot once, two ratios | Generated shots composed so both 16:9 and 9:16 crops work. | easy |
| `vrt-micro-chapters-916` | Micro chapters | A 45 s clip in three labelled parts, each starting with a strong new image. | easy |
| `vrt-pinned-logo-bug` | Small corner logo | A small real logo sits in the top-left safe zone at 60 percent opacity. | easy |
| `vrt-speed-up-boring-middle` | Fast-forward middle | The slow middle of a job plays at 4x with a visible cue, then normal speed for the result. | easy |
| `vrt-ceiling-to-skirting-tilt` | Ceiling-to-skirting tilt | One continuous vertical tilt follows a real water stain from the ceiling down the wall to damaged skirting. | easy |
| `vrt-hose-to-source-reveal` | Hose to machine reveal | The camera follows an extraction hose up the tall frame from the working head to its machine. | easy |
| `vrt-wand-width-overhead` | Wand-width overhead pass | Overhead framing puts the extraction head across the full portrait width while one pass leaves a clean track. | easy |
| `vrt-airflow-path-proof` | Airflow path check | A low vertical view shows the real air mover, outlet and clear airflow path, and the technician clearing a blockage. | easy |
| `vrt-sight-tube-evidence` | Sight-tube close-up | A tight vertical shot holds on the extraction sight tube as dirty liquid passes through, the operator's hand at the edge. | easy |
| `vrt-hands-to-face-testimonial` | Hands then face | A real customer's hands show the repaired surface before one upward tilt reveals them explaining the result. | easy |
| `vrt-full-height-jamb` | Full-height jamb check | A locked portrait shot holds one door jamb floor to lintel while a technician measures three marked heights without a cut. | easy |
| `vrt-meter-inset` | Meter display inset | The technician stays full-frame while a synchronised close-up of the real meter display sits in a small inset by the shoulder. | easy |
| `vrt-portrait-app-task` | One app task, start to finish | A genuine phone screen recording shows one RestoreAssist task from opening the job to attaching its evidence photo. | easy |
| `vrt-drain-witness` | Drain witness shot | One tall uninterrupted shot keeps the drain outlet above and the receiving container below as water travels between. | easy |
| `vrt-van-shelf-pick` | Van shelf pick | A fixed portrait view holds three van shelves as the technician picks the right equipment. | easy |
| `vrt-floor-level-corridor` | Floor-level corridor | A camera just above the floor looks down a bright narrow hallway as the extraction head approaches. | easy |
| `vrt-threshold-clearance` | Doorway clearance shot | A locked portrait doorway shot shows the real machine passing between both jambs. | easy |

### compositing (46)

| ID | Name | Look | Difficulty |
|---|---|---|---|
| `cmp-homography-van-door-logo` | Planar logo corner-pin | The real company logo sits on a moving van door, warping with the panel and catching the same sun. | medium |
| `cmp-shadow-catcher-logo-plane` | Logo plane on shadow catcher | A real logo stands as a thin sign in a generated room and drops a soft contact shadow on the floor. | medium |
| `cmp-grade-match-histogram` | Neutral-patch insert matching | An inserted capture or logo stops looking pasted because a neutral grey patch in it matches a neutral patch in the plate. | easy |
| `cmp-roto-tech-over-generated-site` | Rotoscoped tech over generated site | A real technician filmed against a wall is placed into a generated flooded hallway, edges clean, feet grounded. | hard |
| `cmp-seamlessclone-equipment` | Poisson-cloned equipment into scene | The real dehumidifier from our reference photo appears in a generated room, lighting blended at the edges. | medium |
| `cmp-inpaint-clean-plate` | Clean plate by inpainting | A site photo with a stray bucket and a passer-by becomes an empty clean plate for a before/after wipe. | easy |
| `cmp-window-replacement-daylight` | Brighter window replacement | A grey overcast window in the real photo becomes clear midday light spilling into the room. | medium |
| `cmp-sky-replace-storm-to-clear` | Storm sky clearing over the house | The sky above a damaged house rolls from storm grey to clear blue across the restoration story. | medium |
| `cmp-wet-floor-reflection-logo` | Logo mirrored in a wet floor | The real logo appears only as a rippling reflection in water on a tiled floor; the ripples settle and it steadies as the water drains. | medium |
| `cmp-glass-reflection-overlay` | Reflection laid on shop glass | Looking through the office window, the city street reflects faintly over the team inside. | easy |
| `cmp-light-wrap-edges` | Light wrap on cut-outs | A cut-out person or product picks up the background's brightness on its edges so it sits in the light. | medium |
| `cmp-contact-shadow-from-alpha` | Contact shadow from the alpha | Pasted kit and cases get a soft grounding shadow that matches the scene's light direction. | easy |
| `cmp-matched-lens-blur` | Lens-matched background defocus | A sharp generated background is given the same depth of field as the real foreground footage. | medium |
| `cmp-depth-map-fog` | Depth-map haze from a still | Steam or dust haze builds deeper in the room using a depth map, not a flat overlay. | hard |
| `cmp-logo-emboss-surface` | Logo embossed into a surface | The real logo appears pressed into a concrete or timber surface, lit by the scene's light. | medium |
| `cmp-wipe-on-matched-plates` | Locked-off before and after wipe | The same room, aligned to the pixel, wipes from water-damaged to restored along the line of a moving squeegee. | easy |
| `cmp-difference-matte-reveal` | Difference-matte change reveal | Only the parts that changed between before and after light up, then fill in. | medium |
| `cmp-screen-replace-phone-in-hand` | Real app into a filmed phone | A phone held by a real person shows the real RestoreAssist screen, tracked and with the right glare. | hard |
| `cmp-ground-plane-insert-grid` | Insert locked to the floor plane | A graphic floor marker (moisture zone outline) sticks to the floor as the camera moves. | medium |
| `cmp-split-time-same-frame` | Split time in one frame | The left half shows the room flooded at night, the right half the same room dry the next week, joined at a door frame. | easy |
| `cmp-photo-to-plate-relight` | Warm colour match | A daylight customer photo is shifted to match the warm late-afternoon colour of the rest of the film. | easy |
| `cmp-rain-on-glass-layer` | Rain droplets on foreground glass | Rain runs down a window in front of the scene, the room soft behind. | easy |
| `cmp-matte-from-seedance-depth` | Foreground holdout for signage | A real logo sign stands between foreground stalls and the back wall of a generated hall. | medium |
| `cmp-edge-chatter-temporal-smooth` | Temporal alpha smoothing | Cut-out edges stop flickering frame to frame. | easy |
| `cmp-hdri-reflection-match` | Approximate room reflection matching | A 3D-modelled carpet wand shows approximately the reflections of the room it is composited into. | medium |
| `cmp-cast-shadow-across-logo` | Window shadow across the logo | A slatted window shadow drifts across the composited logo on a wall, making it part of the room. | medium |
| `cmp-projected-logo-cookie` | Logo thrown by a spotlight | The real logo is projected as light onto the wall by a lamp, soft edged and warm. | medium |
| `cmp-tiled-screen-wall-composite` | Screen wall made of real captures | A wall of monitors in a generated control room shows real dashboard captures, each slightly different brightness. | medium |
| `cmp-object-removal-video` | Video clean plate via median | Passers-by vanish from a locked-off street shot so the van is alone. | easy |
| `cmp-motion-blur-match-insert` | Motion blur matched to plate | Logos and graphics moving with a whip pan blur as much as the footage does. | medium |
| `cmp-matched-noise-on-graphics` | Sensor noise on flat graphics | Flat vector overlays get the plate's sensor noise and slight softness so they do not look stuck on. | easy |
| `cmp-composite-qa-flicker` | Flicker-check difference view | A QA pass showing every pixel that changes between frames reveals bad mattes before Phill sees them. | easy |
| `cmp-photo-in-photo-frame` | Real photo in generated frame | A real team photo hangs in a frame on the wall of the generated office, with glass glare. | easy |
| `cmp-before-after-slider-in-room` | Physical divider sliding through room | A real sheet of plastic containment slides across the room, revealing the restored side behind it. | medium |
| `cmp-relit-logo-normal-map` | Normal-mapped logo relit live | A flat logo gets a normal map so a moving torch beam sweeps across it with real highlights. | hard |
| `cmp-duplicate-crowd-from-few` | Small crew multiplied safely | Two real staff members filmed in passes become a busy team on site without invented people. | medium |
| `cmp-screen-glow-on-face` | Screen light on the face | A tablet's real screen colour lights the user's face as it changes. | medium |
| `cmp-caustics-water-light` | Water caustic light on walls | Rippling caustic light from standing water dances across the walls of the flooded room. | hard |
| `cmp-matched-perspective-text-plate` | Perspective guides for inserts | Each insert is checked against the room's vanishing lines before render. | easy |
| `cmp-curved-hose-decal` | Decal wrapped on a hose | A real inspection sticker bends around a cylindrical hose instead of sitting flat. | medium |
| `cmp-wet-glass-refraction` | Room bent through wet glass | The real room behind a wet glass partition bends through thick droplets while dry areas stay clear. | hard |
| `cmp-waterline-partial-submersion` | Equipment crossing the waterline | A real equipment cut-out stands in flood water; the submerged part is refracted, tinted and wavering. | medium |
| `cmp-steam-in-front-and-behind` | Steam around the wand | Real extraction steam passes both behind and in front of the wand, keeping its silhouette. | medium |
| `cmp-mirror-replace-with-occluders` | Mirror shows the right room | A bathroom mirror shows the correct reflected room while taps and the technician stay in front of the glass. | hard |
| `cmp-fine-fibre-edge-recovery` | Carpet fibre edge recovery | Carpet fibres and brush bristles keep their strands against a new background without a pale fringe. | hard |
| `cmp-lens-distortion-matched-insert` | Insert curved with the lens | A composited wall sign near the frame edge curves with the wide-angle plate. | medium |

### screen-insert (36)

| ID | Name | Look | Difficulty |
|---|---|---|---|
| `scr-playwright-retina-capture` | Retina-true app capture | The app screen stays crisp in every push-in because it was captured at 3x device scale instead of screen-recorded. | easy |
| `scr-scripted-ui-states-sequence` | Scripted UI state sequence | The real app moves through five states (job created, photos added, moisture logged, report built, sent) as crisp stills that animate between. | medium |
| `scr-moire-safe-scale` | Moire-safe screen downscale | Fine UI lines and text do not shimmer when a 3x capture is shrunk into a small device frame. | easy |
| `scr-glare-sweep-tablet` | Real glare from the plate | The tablet's own filmed reflections of the window slide across the real app as it tilts. | easy |
| `scr-tap-ripple-real-finger` | Tap ring under a real finger | Each tap shows a small expanding ring exactly where the thumb lands, timed to a soft click. | easy |
| `scr-cursor-ease-human` | Recorded real pointer path | The cursor follows a real person's recorded mouse movement, with its natural pauses and corrections. | easy |
| `scr-ui-card-lifts-into-room` | Planar card transfer to wall | A moisture-reading card leaves the phone screen and lands flat on the real wall it measured. | medium |
| `scr-device-frame-flat-mockup` | Overhead device on workbench | A locked overhead shot of a real device on a bright workbench while real work happens beside it, the real app in its screen. | easy |
| `scr-scroll-real-page-smooth` | Smooth scroll of a real page | A long real webpage glides up at a steady reading speed, with tiny easing at the stops. | easy |
| `scr-notification-drop-real` | Real notification arrives | The phone's lock screen receives a real-looking push from the app with the real icon. | easy |
| `scr-split-device-sync` | Two devices in sync | The tablet in the van and the phone on site update at the same moment. | medium |
| `scr-screen-pixels-macro` | Simulated RGB pixel structure | A labelled illustrative close-up shows an RGB stripe pixel grid, then pulls back to the readable real number. | medium |
| `scr-form-fill-typing-real` | Form fills itself, real keystrokes | Fields in the real app fill with real job data character by character at human pace. | medium |
| `scr-photo-from-app-to-full` | App thumbnail grows to full photo | A tiny job photo thumbnail in the app expands smoothly into the full-frame real photo. | medium |
| `scr-website-in-a-tv-showroom` | Website on a showroom TV | The client's real site plays on a big TV in a bright generated showroom, viewed from the side. | easy |
| `scr-screen-content-parallax` | Parallax inside the screen | Layers of the real UI (header, cards, background) shift a few pixels as the phone tilts, giving depth. | medium |
| `scr-cursor-highlight-ring` | Soft highlight halo on cursor | A pale circle follows the cursor so viewers can track it on small screens. | easy |
| `scr-report-pages-fan-out` | Report sheets leave the tablet | The real PDF report rendered by the app fans out of the tablet as physical sheets on the desk. | medium |
| `scr-loading-honest-skip` | Honest time skip on loading | Instead of faking speed, a small clock icon and hard cut shows that processing takes 30 s. | easy |
| `scr-ui-elements-become-objects` | Meter icon dissolves to equipment | The app's moisture meter icon dissolves into the real meter on the workbench at the same size and position. | medium |
| `scr-browser-chrome-minimal` | Minimal browser frame | Websites appear in a light, thin browser frame with the real URL, no fake tabs. | easy |
| `scr-screen-wipe-to-paper` | Screen becomes printed paper | The on-screen report turns into the same report printed on paper in a person's hand. | medium |
| `scr-phone-cam-viewfinder` | Phone camera viewfinder of the damage | We see the job through the app's camera viewfinder as the technician frames the damaged wall. | medium |
| `scr-screen-time-lapse` | Stepped timeline of a job day | The app's real job timeline steps through a working day in 4 s, one verified state at a time. | easy |
| `scr-hover-states-real` | Real hover and press states | Buttons show their actual hover and pressed styles, captured from the live app. | easy |
| `scr-screen-dust-texture` | Fingerprints and dust on glass | A faint smudge texture on the screen glass makes the device feel physically present. | easy |
| `scr-annotation-pen-on-screen` | Pen annotation on the real photo | A stylus circles the water stain on the job photo in the app, ink drawn live. | easy |
| `scr-rolling-shutter-insert-skew` | Insert skews with rolling shutter | During a quick handheld turn the inserted UI shears with the filmed phone instead of staying rigidly pasted. | hard |
| `scr-focus-matched-screen` | Insert follows a real focus pull | The composited app softens and sharpens with the filmed bezel during a rack focus. | medium |
| `scr-exposure-matched-glass` | Insert washed by real daylight | In bright reflected daylight the real UI loses contrast while its white level stays consistent with the filmed device. | medium |
| `scr-screen-light-on-fingertips` | Screen light on fingertips | A real bright screen change gives a small matching brightness change on the nearby fingers. | medium |
| `scr-partial-edge-reveal` | Clipboard passes over the device | A moving foreground clipboard briefly hides half the device, then reveals the real app still running beneath. | medium |
| `scr-oblique-screen-legibility` | Readable steep-angle tablet | A steeply angled tablet keeps its real text readable without halos. | easy |
| `scr-stylus-ink-latency` | Real stylus ink with lag | A filmed stylus leaves the app's genuine annotation stroke a few frames behind its tip, as the device really draws. | medium |
| `scr-lens-distorted-screen-edge` | Screen bent by the wide lens | A replacement screen near the edge of a wide-angle frame bends with the bezel. | medium |
| `scr-privacy-masks-follow-content` | Redactions that follow scrolling | Opaque redaction blocks stay attached to customer details as the real page scrolls. | easy |

### type-in-world (39)

| ID | Name | Look | Difficulty |
|---|---|---|---|
| `typ-stencil-on-case` | Stencilled on the equipment case | A word is spray-stencilled on the hard case of the drying kit, already worn. | easy |
| `typ-water-written-floor` | Written in water on tiles | A word appears as a wet trace on a dry tiled floor and evaporates. | medium |
| `typ-condensation-glass` | Wiped in condensation | A finger wipes a short word in a fogged bathroom mirror; the reflected room shows clear inside the letters. | medium |
| `typ-site-signage-real` | On the site safety sign | The message is on the real site signage, a yellow A-frame by the door. | easy |
| `typ-meter-lcd-number` | Real moisture meter reading | The real meter's LCD reads the real job reading as the probe touches the wall. | medium |
| `typ-van-door-tagline` | Tagline sliding past on a van | A van drives through frame with the tagline lettered on its side, readable for about 1 s. | medium |
| `typ-chalk-on-site-board` | Chalked on a job board | A trade's whiteboard on site shows the day's jobs appearing in marker strokes, then a pass of the eraser. | medium |
| `typ-tape-measure-words` | Words on a tape measure | A tape measure pulls out and the printed blade carries the message instead of numbers for one stretch. | medium |
| `typ-shadow-numbers-floor` | Numbers cast as a shadow | Solid metal numerals hung above the frame cast the real response-time figure as a dark shadow on the floor, sharpening as it lands. | medium |
| `typ-etched-glass-angle` | Etched on glass, angle-revealed | A word etched into a glass door only becomes visible as the camera swings and the reflection angle changes. | medium |
| `typ-brass-inlay-floor` | Brass inlay in the floor | Inlaid brass letters set into timber flooring catch light as the camera rises. | medium |
| `typ-anamorphic-plates` | Anamorphic sign from scattered plates | Scattered panels in a warehouse line up into a readable word from one camera position only. | hard |
| `typ-steam-revealed-word` | Steam reveals the word | Hot-water extraction steam drifts past a glass panel and leaves a word as condensation where it touched. | medium |
| `typ-embroidered-uniform` | Stitched onto the uniform | The tagline is embroidered on a technician's real uniform pocket in the shot. | hard |
| `typ-sticky-note-on-meter` | Note stuck on the equipment | A handwritten sticky note on the dehumidifier says the target in real hand font. | easy |
| `typ-receipt-printer-text` | Thermal job summary | A thermal printer feeds out the job summary line by line. | easy |
| `typ-light-leak-word-through-blinds` | Word drawn by light through blinds | Morning sun through venetian blinds lays a word across the carpet in light stripes. | medium |
| `typ-hard-hat-sticker` | Sticker on a hard hat | The business name sits as a scuffed sticker on a hard hat as the worker turns. | hard |
| `typ-dust-written-surface` | Wiped clean in dust | A wiping hand clears dust off a surface, and the clean path spells the word. | medium |
| `typ-tile-grout-word` | Word in tile grout lines | Freshly cleaned grout lines brighten in sequence, the brightened lines forming a short word. | medium |
| `typ-certificate-embossed-seal` | Embossed seal on the certificate | The CARSI certificate's raised seal catches light as it tilts, real name printed below. | medium |
| `typ-laser-level-line` | Laser line becomes underline | A real red laser level line sweeps the wall and sits under a short word painted on the wall. | easy |
| `typ-number-on-moisture-map` | Readings written on the wall map | Moisture readings appear in grease pencil on the real wall where they were taken. | medium |
| `typ-ink-stamp-approved` | Real stamp impression on form | A real rubber stamp presses the actual form and lifts away, leaving an uneven ink impression registered to the paper. | easy |
| `typ-headlight-wall-word` | Headlights reveal wall lettering | Van headlights sweep across a garage wall and reveal a painted word as they pass. | medium |
| `typ-frosted-window-sticker` | Window decal on the shopfront | The real business window decal, white vinyl on glass, with the street reflected over it. | easy |
| `typ-cut-paper-headline` | Cut-paper headline lift | The headline is cut out of a paper layer that lifts away to reveal the photo below. | easy |
| `typ-caption-on-object-edge` | Caption riding an object edge | A short lower caption rides along the top edge of the drying fan as it rotates into view. | medium |
| `typ-ruler-in-photo-scale` | Scale ruler printed in the shot | An evidence-style photo scale bar sits on the floor with the real measurement. | medium |
| `typ-door-hanger-message` | Door hanger on the handle | A printed door hanger on the client's door handle carries the 'we were here' message. | easy |
| `typ-signwriting-brush-reveal` | Signwriter brush reveal | A sign is painted by a brush stroke reveal on a timber board, the real business name. | medium |
| `typ-lettering-around-a-corner` | Lettering wraps a corner | One painted phrase wraps across two perpendicular walls; its second half reads as the camera rounds the corner. | medium |
| `typ-refraction-through-sample-jar` | Label bent through a sample jar | A printed label behind a clear water sample jar bends and magnifies through the water. | medium |
| `typ-waterline-splits-lettering` | Waterline crosses the word | A falling waterline crosses a word painted on the wall; letters below it waver and refract. | medium |
| `typ-vinyl-transfer-peel` | Vinyl transfer tape peel | A filmed hand peels transfer tape off a door, leaving the real vinyl lettering stuck on. | medium |
| `typ-rack-focus-finds-message` | Rack focus finds the message | Lettering on a foreground glass door resolves from blur as focus leaves the technician working behind it. | easy |
| `typ-retroreflective-lettering` | Retroreflective lettering flare | Safety lettering on a vest flashes bright only when the torch beam lines up with the camera, then returns to normal. | medium |
| `typ-roller-buries-old-notice` | Roller paints over old notice | A real paint roller crosses an old wall notice, burying its letters under the reinstatement coat. | easy |
| `typ-hinged-partition-splits-word` | Folding partition splits the word | Lettering spans a folding partition; opening the panels physically separates and foreshortens the word. | medium |

### data-physical (37)

| ID | Name | Look | Difficulty |
|---|---|---|---|
| `dat-water-line-room` | Dated moisture marks on wall | Dated marks beside each real probe location on the wall step down a labelled WME scale as the room dries. | medium |
| `dat-certificate-stack` | Completions as stacked certificates | Real certificate sheets stack up on a desk, one per graduate, the stack height matching the real count. | medium |
| `dat-tool-clock-response` | Response time clock made of tools | A clock face built from wrenches and probes sweeps to the real average response time. | hard |
| `dat-bucket-litres` | Litres extracted as buckets | The water extracted from a real job fills a row of buckets on the driveway. | medium |
| `dat-map-pins-physical` | Jobs pinned on a map | Coloured pins push into a printed map of the city, one per real job this month. | medium |
| `dat-rope-bar-chart` | Bar chart from rope lengths | Ropes hanging from a beam form a bar chart, each rope length a real figure. | medium |
| `dat-timber-ruler-growth` | Growth as a carpenter's ruler | A folding carpenter's ruler unfolds segment by segment to show year-on-year growth. | medium |
| `dat-dehumidifier-tank-gauge` | Tank level gauge in real time | The dehumidifier's tank window shows the logged water level rising, with drops where it was emptied. | easy |
| `dat-thermometer-wall` | Calibrated dial gauge | A large old-style hygrometer on the wall needle-swings to today's real RH. | easy |
| `dat-floor-heatmap-real` | Moisture heatmap on the real floor | The floor of the real photo glows from blue-wet to neutral-dry as the readings fall. | medium |
| `dat-tape-line-progress` | Progress measured in floor tape | Hazard tape unrolls across the floor, its length the percentage of the job complete. | easy |
| `dat-crate-volume` | Deployment volume in crates | Pallets of crates show the amount of equipment deployed in a storm event, scaled by real counts. | medium |
| `dat-pie-from-carpet-sample` | Pie chart cut from carpet | A round carpet sample is cut into slices showing the real breakdown of job types. | hard |
| `dat-rain-gauge-storm` | Storm rainfall in a rain gauge | A rain gauge fills to the real rainfall of the storm the job came from (BoM data). | medium |
| `dat-calendar-pages-days` | Calendar pages flip and fall | Dated calendar sheets flip over and drop, one per drying day, to the real total. | medium |
| `dat-air-movers-count` | Equipment count laid out | The real number of air movers on a job laid out in neat rows on the driveway, shot from above. | medium |
| `dat-weight-scale-waste` | Waste removed on a scale | Bagged waste lands on a platform scale whose display reads the real kilograms. | easy |
| `dat-thread-network` | Member network as threads | Pins with threads connect member businesses across a corkboard map. | medium |
| `dat-mould-spore-count` | Spore counts as petri dishes | Real lab spore-count results shown as petri dishes with dot density matching each sample. | medium |
| `dat-rating-stars-physical` | Reviews as brass stars | Brass stars pressed into a plaque show the real Google rating to one decimal. | easy |
| `dat-energy-meter-dial` | Drying energy on a meter | An old spinning-disc power meter shows the real kWh of a drying setup per day. | medium |
| `dat-bar-chart-cleaning-solution` | Dilution in measuring vessels | Equal-volume measuring jugs fill with the product and water volumes of each real dilution ratio. | easy |
| `dat-before-after-sensor-graph` | Logger graph drawn on the wall | The real data-logger humidity graph is drawn by a marker across the wall tape in the room. | medium |
| `dat-shrinking-wet-area` | Wet area outline shrinking | The taped wet-area outline on the carpet steps smaller with each dated inspection until none remains. | medium |
| `dat-wall-section-penetration` | Moisture depth in a wall cutaway | A cutaway beside the real wall shows measured moisture at each sampled depth; unsampled material stays neutral. | medium |
| `dat-cleaning-pass-coverage` | Wand pass coverage trace | Tracked wand passes leave a temporary translucent footprint showing covered floor and missed strips. | medium |
| `dat-material-swelling-section` | Swelling measured on a sample | A calibrated cross-section of the actual material expands to its recorded wet thickness then shrinks to the final measurement. | easy |
| `dat-probe-depth-target` | Probe reading beside drying target | A probe enters a real material sample while a calibrated depth strip beside it shows the reading and the material's drying target. | medium |
| `dat-salvage-vs-skip` | Salvaged material beside the skip | Measured removed and retained building sections sit beside the actual skip, showing avoided waste. | medium |
| `dat-survey-uncertainty-bands` | Survey marks with uncertainty bands | Real damage survey marks carry narrow or wide translucent bands matching recorded positional uncertainty. | easy |
| `dat-crack-width-feeler-gauge` | Crack width by feeler blades | An owned feeler gauge fans open beside a real crack to the measured width at each dated inspection. | medium |
| `dat-hose-flow-slugs` | Extraction flow in a clear hose | A labelled illustrative cutaway of the vacuum hose shows water slugs passing at the logged litres per minute. | medium |
| `dat-core-treatment-depth` | Treatment depth on a material core | A real material core turns beside a cutaway whose coloured band matches the documented treatment depth. | easy |
| `dat-lux-matched-patches` | Patches compared at measured lux | Under a technician's real lamp at a recorded lux level, a cleaned and an untreated patch sit side by side. | easy |
| `dat-gps-route-to-job` | Real route traced to the job | The van's actual GPS track draws across a light map from depot to site with the real elapsed time. | medium |
| `dat-airflow-ribbons-rated` | Air mover airflow ribbons | Thin ribbons stream from an air mover across the floor at a speed set from its rated airflow. | hard |
| `dat-pile-height-gauge` | Carpet pile height restored | A pile gauge on the real carpet shows matted and restored pile heights from measurements. | easy |

### grade (45)

| ID | Name | Look | Difficulty |
|---|---|---|---|
| `grd-clinical-white` | Clinical white restoration | True neutral whites on plaster and tile with a slightly lifted, clean midtone; nothing tinted. | easy |
| `grd-classroom-daylight` | Warm classroom daylight | Soft window-light warmth, lifted shadows, skin a touch golden; feels like a friendly training room at 10 am. | easy |
| `grd-coastal-pavilion` | Coastal pavilion light | High-key sea-light: pale aqua shadows, warm sand highlights, airy and open. | easy |
| `grd-wet-to-dry-shift` | Wet-to-dry colour shift | The grade itself recovers: a damp cyan-grey look warms to clean neutral as the room dries. | medium |
| `grd-day-for-night-bright` | Bright day-for-night | Blue-hour storm-night feel that stays readable: every frame mean luma at least 55, highlights cool, windows warm. | medium |
| `grd-generated-to-real-match` | Match generated clip to real footage | Seedance inserts sit inside phone footage without a colour jump: same white point, contrast and saturation. | medium |
| `grd-hydro-blue-accent` | Tracked subject colour hold | Background gently desaturated while the tracked hero subject (water, a tool, the phone) keeps its original colour. | medium |
| `grd-carpet-fibre-pop` | Carpet fibre micro-contrast | Each carpet tuft separates crisply; colour of the pile looks rich and freshly cleaned. | easy |
| `grd-mould-honest-neutral` | Honest neutral for damage | Damage shown truthfully: no added grunge, no dark vignette, colours accurate so the mould is identifiable. | easy |
| `grd-printed-manual-warm` | Printed manual warmth | Pages, swatches and course notes look like a well-lit printed handbook: warm paper, deep but not black ink. | easy |
| `grd-golden-hour-lift` | Golden-hour exterior lift | Late sun on brick and roofline, long warm highlights, shadows held open and slightly teal. | easy |
| `grd-skin-safe-sat` | Skin-safe saturation | Gear and signage colours pop while faces stay natural, no orange skin. | medium |
| `grd-film-stock-bright` | Bright negative stock emulation | Soft highlight roll-off, gentle green-cyan shadows, fine grain, but high-key overall. | easy |
| `grd-halation-highlights` | Red halation on window highlights | Bright window edges bleed a thin warm-red halo like film, only on the hottest highlights. | medium |
| `grd-exposure-ramp-reveal` | Exposure ramp reveal | Scene starts overexposed white and settles into correct exposure, like eyes adjusting as the door opens. | easy |
| `grd-phone-footage-rescue` | Phone footage rescue grade | Dim, warm-tinted phone clips brought to bright neutral so they sit beside pro shots. | easy |
| `grd-sodium-lamp-neutralise` | Warm-lamp neutralise | Footage under broad-spectrum warm lamps turned to believable neutral evening. | easy |
| `grd-thermal-palette` | Thermal camera false colour | Calibrated wall temperatures shown with a fixed heat palette. | easy |
| `grd-blueprint-tint` | Blueprint tint pass | Site footage turned into blue-white plan-sheet tones with thin white edge lines. | easy |
| `grd-high-key-white-sweep` | High-key white limbo | Product on a near-white soft sweep with a clean contact shadow, no grey background. | medium |
| `grd-agx-punchy` | AgX punchy render grade | Blender renders that look photographic: natural highlight roll-off, rich but not neon colour. | easy |
| `grd-match-3d-to-plate` | Match 3D insert to live plate | Blender object composited into real footage with matching black level, white level and grain. | hard |
| `grd-ochre-heritage` | Heritage ochre warmth | Muted terracotta and gum-leaf greens for older homes and Australian heritage builds. | easy |
| `grd-bleach-bypass-light` | Light bleach-bypass for grit | Silvery, slightly desaturated contrast for the hard work moments, still bright. | easy |
| `grd-deflicker-generated` | Generated clip deflicker | Removes the exposure pulse seedance clips sometimes have frame to frame. | easy |
| `grd-sky-replace-bright` | Overcast sky swap to clear | Flat white sky behind a restored home replaced with a real owned blue sky plate. | hard |
| `grd-bright-noir-contrast` | Open-shadow side-light grade | Footage already lit from one side gets firm contrast while shadows stay open and readable. | easy |
| `grd-pastel-app-ui` | Pastel UI-friendly grade | Footage softened so a bright app screen insert sits naturally on top without clashing. | medium |
| `grd-chroma-subsample-safe` | Brand-colour-safe export | Logo and UI edges stay as clean as possible after platform compression. | easy |
| `grd-eucalyptus-green-balance` | Australian foliage green balance | Greens that read as gum and saltbush (grey-green) rather than saturated European green. | easy |
| `grd-night-window-glow` | Lit-window evening | Restored house at dusk, interior lights warm and inviting, sky deep blue but bright. | medium |
| `grd-print-cmyk-limit` | Print-like limited gamut | Colours compressed toward print, slightly chalky, like a brochure brought to life. | easy |
| `grd-hdr-window-pull` | Window pull for interiors | Interior and the view out the window both correctly exposed, no blown white window. | hard |
| `grd-frosted-lowlight-lift` | Shadow lift for crawlspace | Dark subfloor and roof-space footage lifted to readable with clean noise. | easy |
| `grd-brand-palette-clamp` | Brand palette clamp | Every graphic colour in frame is snapped to the client's brand palette, nothing off-brand. | easy |
| `grd-mixed-light-correction` | Mixed-light room correction | A daylight window area and a tungsten-lit bench both read neutral in the same frame. | medium |
| `grd-fluoro-green-removal` | Fluorescent green removal | Workshop whites lose their green cast while skin and genuinely green equipment keep colour. | easy |
| `grd-hdr-phone-to-sdr` | HDR phone to bright SDR | iPhone HDR highlights roll smoothly into a bright SDR picture without washed mids. | medium |
| `grd-highlight-chroma-taper` | Highlight chroma taper | Bright coloured reflections ease toward white instead of clipping into flat colour blobs. | medium |
| `grd-red-ppe-shoulder` | Red PPE detail hold | Red overalls and warning labels keep their folds and printed detail instead of turning into flat red. | easy |
| `grd-tracked-face-lift` | Tracked face exposure lift | A backlit trainer's face gains readable detail while windows and room keep their exposure. | medium |
| `grd-chroma-noise-clean` | Chroma-only shadow clean-up | Coloured blotches vanish from lifted inspection footage while fine texture stays. | easy |
| `grd-wall-deband` | Wall gradient debanding | Broad painted walls and pale skies keep smooth gradients after YouTube compression. | easy |
| `grd-black-offset-fix` | Sensor black-offset correction | A camera's magenta or green shadow bias is removed before the creative grade. | easy |
| `grd-wet-reflection-control` | Wet reflection highlight control | Hot reflections on wet tiles are compressed locally while grout and the room stay bright. | medium |

### motion (33)

| ID | Name | Look | Difficulty |
|---|---|---|---|
| `mot-weighted-tool-drop` | Weighted tool drop | A real equipment cut-out drops into frame and settles with one small rebound, feeling heavy. | easy |
| `mot-phase-table-sting` | Phase-table character sting | A small mascot or icon acts out enter, notice, act, react, settle in under 5 s, looping cleanly. | medium |
| `mot-path-draw-pipe-route` | Pipe-route path draw | A line traces the hidden pipe route through a floor plan from the leak to the wet area. | easy |
| `mot-dot-travels-path` | Dot travels the path | A small water droplet icon moves along the drawn route and slows at the wall where damage is. | medium |
| `mot-three-phone-orbit` | 3D phone orbit | A 3D phone carrying the real RestoreAssist screen recording turns 30 degrees and settles facing camera. | hard |
| `mot-icon-morph-drop-tick` | Droplet-to-tick morph | A water droplet icon morphs smoothly into a tick when the room reads dry. | medium |
| `mot-logo-assembly-real` | Real logo assembly | The real client logo (SVG) builds from its own parts, each shape settling in order, then holds still. | medium |
| `mot-kinetic-lower-third` | Kinetic lower third | Name and role slide in as two short bars, text unmasked by the bar, out in 0.4 s. | easy |
| `mot-split-screen-slide` | Sliding split reveal | Frame divides along a diagonal, before slides left, after slides in right. | easy |
| `mot-ticker-strip-jobs` | Live-feel ticker strip | A thin strip of real suburb names and job types scrolls steadily along the bottom. | easy |
| `mot-map-pin-drops` | Map pin drops across Australia | Pins drop onto a clean map of Australia, one per real member location, with a tiny squash on landing. | medium |
| `mot-progress-ring-drying` | Drying schedule ring | A ring fills around a room photo to show elapsed drying schedule time, with day labels switching at real inspection times. | easy |
| `mot-word-sync-highlight` | Word-synced caption highlight | Captions show one short phrase at a time, the current word slightly bolder, timed to Margot. | medium |
| `mot-checklist-ticks` | Checklist ticks in sequence | Three short steps appear and tick off one by one, each tick drawing as a stroke. | easy |
| `mot-liquid-fill-glass` | Illustrated extraction tank | A clearly illustrated tank beside the footage fills to the real litres extracted, with a gently moving surface. | hard |
| `mot-type-on-surface-track` | Tracked label on a surface | A small label sticks to the wall in a moving shot, tracking perfectly. | hard |
| `mot-ripple-from-tap` | Ripple from a tap | A tap on the app screen sends a soft circular ripple across the footage behind it. | medium |
| `mot-isometric-room-build` | Isometric room build | An isometric room assembles tile by tile: floor, walls, then equipment placed in. | medium |
| `mot-exploded-view` | Exploded equipment view | A dehumidifier separates into its main parts in the air, then reassembles. | hard |
| `mot-elastic-zoom-callout` | Elastic zoom callout | A circular magnifier pops onto a detail (a meter display) and enlarges it 2.5x. | easy |
| `mot-text-mask-footage` | Footage inside a word | One short word (the business name is NOT model-rendered, set in the brand font) is filled with moving job footage. | easy |
| `mot-tilt-shift-model` | Tilt-shift miniature | A street of houses looks like a tabletop model as crews move between them. | medium |
| `mot-hand-drawn-arrow` | Hand-drawn arrow annotation | A single marker-style arrow draws itself to point at the moisture stain, slightly wobbly like a real marker. | easy |
| `mot-count-up-litres` | Measured extraction tally | A small corner tally steps through the real cumulative litres as the extraction footage plays. | easy |
| `mot-geometry-nodes-grow` | Illustrative damp-stain spread | A labelled illustrative stain spreads across a bright wall surface to show the cost of waiting. | hard |
| `mot-pile-grid-deform` | Carpet pile deformation grid | A fine grid over stabilised carpet footage bends with the apparent image motion of each extraction pass. | hard |
| `mot-vibration-outline` | Machine vibration outline | A thin tracked outline follows a running machine's small shake while the room is stabilised. | hard |
| `mot-airflow-streamlines` | Documented airflow arrows | Short restrained arrows flow across a filmed room along the air mover's documented airflow direction. | medium |
| `mot-occluded-wall-label` | Label behind a passing worker | A wall label disappears naturally behind a technician walking past, then reappears. | hard |
| `mot-uncertainty-band` | Rolling humidity variability | A humidity line from the real logger draws with a shaded band showing local variability. | medium |
| `mot-contact-shadow-slide` | Contact shadow travel | An equipment cut-out slides across filmed flooring while its shadow tightens and darkens as it settles. | medium |
| `mot-inspection-date-strip` | Dated inspection strip | A slim strip of real inspection dates under the footage, its marker advancing only when a new dated photo appears. | easy |
| `mot-witness-mark-align` | Witness-mark alignment | Two inspection recordings lock to the same mark on the wall, then their damage outlines alternate in place. | medium |

### sound (43)

| ID | Name | Look | Difficulty |
|---|---|---|---|
| `snd-loudnorm-youtube` | Two-pass loudness to -14 LUFS | Final mix measured to our chosen YouTube delivery target of -14 LUFS with true peak under -1 dBTP. | easy |
| `snd-tap-leads-cut` | Tap leads the cut | A soft UI tap lands 1 to 2 frames before the picture cut, so the cut feels caused by the tap. | easy |
| `snd-whoosh-peak-after` | Whoosh peaks after the cut | A short air whoosh builds before a transition and peaks 2 to 4 frames after it, carrying motion across. | easy |
| `snd-dehumidifier-room-tone` | Dehumidifier bed as room tone | A steady low machine hum sits under the drying scenes, so silence never sounds empty. | easy |
| `snd-air-mover-spin-up` | Air mover spin-up hit | The moment the air mover switches on, a rising motor whirr punctuates the cut to the drying shot. | easy |
| `snd-wet-vac-gulp` | Wet vac extraction foley | Close, satisfying sound of a carpet extractor drawing water through the wand. | easy |
| `snd-drip-countdown` | Drip as clock | Single drips land faster and faster as tension builds before the call for help. | easy |
| `snd-silence-before-reveal` | Music steps back for the last pass | Room ambience stays, the music drops away, and the final extraction sound is heard clearly before the dry-room shot. | easy |
| `snd-music-hit-on-logo` | Music button on the logo | The track ends with its own final hit exactly on the logo frame, no fade-out. | medium |
| `snd-hopeful-acoustic-bed` | Music leaves the homecoming | The music thins and lowers before the door opens, leaving the family's real greeting and house sounds exposed. | easy |
| `snd-bright-pulse-tech-bed` | Percussion leaves the explanation | The drums drop out while Margot explains the feature, then return just after her final word. | easy |
| `snd-classroom-room-tone` | Classroom room tone | A faint murmur and paper rustle so training scenes feel like a real room. | easy |
| `snd-storm-to-calm` | Storm to calm transition | Rain and wind roar through the opening and dissolve into birdsong when the house is restored. | medium |
| `snd-meter-beep-sync` | Moisture meter beep sync | The meter's real beep lands as the reading appears on screen. | easy |
| `snd-camera-shutter-evidence` | Shutter for evidence photos | A soft camera shutter on each photo freeze in a documentation sequence. | easy |
| `snd-tape-and-plastic` | Containment foley | Plastic sheeting rustle and tape rip as a containment zone goes up. | easy |
| `snd-van-arrival-diegetic` | Van arrival | Tyres on gravel, handbrake, door slam: the crew has arrived. | easy |
| `snd-voice-eq-margot` | Margot voice polish chain | Margot sounds close, clear and present on phone speakers. | easy |
| `snd-margot-settings-calm` | Margot calm-authority settings | Margot reads steady and reassuring for emergencies. | easy |
| `snd-margot-settings-bright` | Margot bright-teacher settings | Margot sounds friendly and energetic for course promos. | easy |
| `snd-line-per-file-retime` | One line per file for retiming | Narration lines can be moved to fit cuts without re-generating. | easy |
| `snd-music-edit-on-bar` | Music edit on the bar line | Track shortened to fit the film with an invisible edit. | medium |
| `snd-stem-strip-under-voice` | Thin the music under voice | The harmonic accompaniment eases back while Margot speaks, leaving drums and air. | medium |
| `snd-satisfying-scrub` | Satisfying scrub foley | Brush bristles and foam squeak on tile, crisp and close. | easy |
| `snd-ambience-continuity` | Ambience bridge across cuts | The next scene's ambience starts 10 frames before its picture, so cuts feel smooth. | easy |
| `snd-trade-show-crowd` | Trade show hall ambience | Gentle crowd murmur and footsteps in a large hall. | easy |
| `snd-coastal-air` | Coastal air bed | Distant waves and light wind give the Coastal Pavilion its place. | easy |
| `snd-keyboard-soft-ui` | Soft keyboard typing | Short, soft key presses when a technician types notes into RestoreAssist. | easy |
| `snd-music-switch-act` | Music switch at the turn | Track changes from tense minimal to warm full at the story's turning point. | medium |
| `snd-diegetic-to-score` | Diegetic radio becomes score | A job-site radio playing becomes the film's music, opening up to full fidelity. | medium |
| `snd-noise-floor-clean` | Gentle steady-noise reduction | Steady hum and hiss in customer phone audio are reduced without making the voice watery. | easy |
| `snd-stereo-pan-motion` | Pan sound with motion | A passing van or moving cursor pans left to right with the picture. | medium |
| `snd-course-bell-chapter` | Chapter bell for course modules | A light bell marks each module change in a CARSI course trailer. | easy |
| `snd-door-occlusion` | Doorway occlusion on machines | An air mover drops in level and loses its top end as a visible door closes, corridor ambience stays. | medium |
| `snd-wand-distance` | Distance-matched extractor | The extractor sounds close and detailed in the close-up and pushed back into the room in the wide. | easy |
| `snd-shutdown-tail` | Machine shutdown tail | The motor winds down on the switch press, leaving a short hose drain and the quiet room. | easy |
| `snd-respirator-voice` | Respirator-muffled instruction | A real worker's short instruction sounds muffled through their visible respirator while Margot stays clear. | easy |
| `snd-threshold-footsteps` | Surface-matched footsteps | Footsteps change from gravel crunch to hard-floor taps exactly as the technician crosses the threshold. | medium |
| `snd-room-tone-patch` | Room-matched interview gaps | Pauses between interview phrases keep the same room sound instead of dropping to digital silence. | easy |
| `snd-music-yields` | Music yields to the machine | The score dips for an equipment start-up so the viewer hears the machine take over the room. | easy |
| `snd-handling-detail` | Close handling detail | Glove stretch, buckle clicks and tool-case latches give close, crisp detail during preparation. | easy |
| `snd-consonant-gap` | Effects wait for key words | A tape rip or shutter waits until Margot finishes a key word, so the word stays clear. | medium |
| `snd-drip-to-dry-room` | Drip to dry-room ambience | Matched before and after shots move from audible dripping to the quiet of a verified dry room, no sting. | easy |

### generation (40)

| ID | Name | Look | Difficulty |
|---|---|---|---|
| `gen-hero-first` | Hero image first | One approved hero still sets the world's light, palette and lens; every other shot is derived from it. | easy |
| `gen-equipment-reference-lock` | Equipment reference lock | Generated equipment matches the real product exactly: shape, controls, colour, how it is held. | easy |
| `gen-seedance-camera-verb` | Seedance camera-verb grammar | Image-to-video clips with one clear, controlled camera move instead of wandering motion. | easy |
| `gen-start-end-frame` | Start and end frame control | A generated move guided by approved opening and closing compositions, so cuts line up. | medium |
| `gen-before-after-pair` | Matched before and after pair | Damaged and restored versions of the same room, identical camera and furniture. | medium |
| `gen-character-sheet-consistency` | Real crew in generated sets | A recurring real technician appears across generated settings and always looks like themselves. | medium |
| `gen-location-plate-reuse` | Crop coverage from a wide plate | Closer shots of the same generated room cut from one high-resolution wide, so geography holds exactly. | easy |
| `gen-scene-builder-angles` | 3D scene builder coverage | Many camera angles of one consistent 3D scene, like real coverage on set. | hard |
| `gen-glb-to-blender` | Generated mesh into Blender | A product turned into a 3D model that can be lit and animated precisely. | medium |
| `gen-outpaint-reframe` | Outpaint for vertical | A 16:9 shot extended to 9:16 without cropping the subject. | easy |
| `gen-upscale-final` | Upscale finals only | Generated clips upscaled to 4K only after the edit is locked, saving credits. | easy |
| `gen-no-text-prompt-guard` | No-text prompt guard | Generated frames contain no fake signage, letters or logos. | easy |
| `gen-logo-composite-plate` | Clean plate for logo composite | A generated van or shirt left blank so the real logo can be placed on it. | hard |
| `gen-bright-light-prompt` | Bright-light prompt anchors | Generated images come out high-key and readable, not moody. | easy |
| `gen-motion-transfer-real` | Motion from real footage | A generated scene follows the action of a real recorded move. | hard |
| `gen-object-replace-genjutsu` | Object replacement in footage | Swap a competitor-branded unit in real footage for our client's real product. | hard |
| `gen-last-frame-chain` | Last-frame chaining | Long moves built from several generated clips, cut where their motion lines up best. | medium |
| `gen-variant-batch-rank` | Three-variant batch and rank | Each shot generated in three variants and the best picked by a reviewer. | easy |
| `gen-lens-language-prompt` | Lens language in prompts | Consistent focal lengths across a film: 24 mm wides, 50 mm mids, 100 mm macro. | easy |
| `gen-macro-texture-shots` | Macro texture inserts | Extreme close-ups of carpet fibres, water beads, dry timber grain. | easy |
| `gen-time-of-day-set` | Time-of-day set from one plate | Same location at morning, noon and evening for a passage-of-time montage. | medium |
| `gen-artlist-3d-model` | Artlist 3D props | Simple props (buckets, signs, tools) as 3D models for set dressing. | easy |
| `gen-matte-painting-extend` | Set extension by outpaint | A tight real photo of a job extended to show the whole house and street. | medium |
| `gen-bg-remove-cutout` | Clean product cut-out | The real product photo on transparent background for compositing. | easy |
| `gen-relight-to-hero` | Relight to match the hero | Inserted real photos relit to match the film's light direction. | medium |
| `gen-crowd-free-spaces` | Empty spaces, real people later | Generated rooms and halls without invented people; real people composited in. | medium |
| `gen-drone-style-establish` | Aerial establishing from a still | An illustrative rising aerial move over the suburb, built from a real aerial still. | easy |
| `gen-water-physics-real` | Controlled floor-flow simulation | Water spreads across a sloping floor toward the drain in a believable, controllable way. | medium |
| `gen-seed-lock-variation` | Masked region revision | One thing changes (a colour, a prop) while the rest of the image stays pixel-identical. | easy |
| `gen-speed-ramp-generated` | Stepped speed change | A generated move plays slow, fast, slow for emphasis into and out of a cut. | medium |
| `gen-locked-leak-onset` | Locked-frame leak onset | In a fixed bright room view, a small ceiling leak starts while everything else stays still. | medium |
| `gen-extraction-strip` | Single extraction pass close-up | A reference-matched extraction head passes once over wet carpet, leaving a visibly drier strip. | medium |
| `gen-containment-bow` | Negative-pressure containment bow | A clear plastic containment doorway gently bows inward while the room stays still. | easy |
| `gen-cavity-section` | Illustrative wall cavity section | A clean cross-section of a wall shows a damp region shrinking toward a drying outlet. | medium |
| `gen-real-gauge-live-bg` | Real gauge, moving surround | An owned meter photo and its genuine reading stay intact while a generated background moves softly behind it. | medium |
| `gen-product-shadow-place` | Contact-shadow product placement | An owned equipment cut-out sits convincingly on a generated floor with a matched soft contact shadow. | easy |
| `gen-material-wetting` | Training sample wetting | Water slowly darkens a small material sample in a bright close-up, making absorption visible. | easy |
| `gen-waterline-recession` | Waterline recession hold | An illustrative flooded room holds its camera while the waterline drops and reveals the same floor. | medium |
| `gen-laptop-screen-real-ui` | Real UI on a generated laptop | A real Playwright capture of RestoreAssist plays on a blank generated laptop screen. | medium |
| `gen-hose-settle` | Reference-built hose settle | A hose on reference-matched equipment drops and settles naturally onto the floor without sliding through fittings. | hard |

### character (38)

| ID | Name | Look | Difficulty |
|---|---|---|---|
| `chr-eye-only-emotion` | Emotion through eyes only | A mascot with no mouth shows curiosity, surprise and joy only by eye direction, blinks and a small hop. | easy |
| `chr-pixel-grid-mascot` | Pixel-grid mascot | A chunky pixel sprite on a 36x36 grid, no anti-aliasing, crisp edges, one flat body colour. | medium |
| `chr-seamless-offscreen-loop` | Seamless offscreen re-entry loop | The character exits one side and enters from the other so the loop has no visible seam. | easy |
| `chr-squash-stretch-landing` | Squash and stretch landing | An icon drops, squashes 20 percent on landing, stretches back, settles. | easy |
| `chr-anticipation-before-move` | Anticipation crouch | Before jumping, the mascot dips down a few pixels, making the jump read as intentional. | easy |
| `chr-prop-pixel-matrix` | Prop as pixel matrix | Props (a mop bucket, a meter, a certificate) drawn as small pixel arrays with a white highlight pixel. | easy |
| `chr-particle-burst-key-beat` | Droplets from the contact point | Six water droplets spray from the exact point where the extraction tool meets the carpet, then fall away. | easy |
| `chr-speech-bubble-reaction` | Wordless bubble reaction | A small bubble with a symbol (exclamation, question, heart) pops over the mascot. | easy |
| `chr-idle-breathing` | Idle breathing loop | The mascot gently rises and falls 1 to 2 px so it never looks frozen during holds. | easy |
| `chr-droplet-mascot-restoreassist` | Droplet character | A water droplet character built from a simple vector shape, wobbling as it moves. | medium |
| `chr-badge-mascot-carsi` | Course badge that comes alive | A CARSI-style course badge (real composited badge) gets small eyes and hops when a lesson is complete. | easy |
| `chr-margot-voice-waveform` | Margot spectrum bars | Margot is present as a row of soft rounded bars that move with her voice frequencies, never as an invented face. | easy |
| `chr-margot-word-sync-pulse` | Word-synced accent pulse | A small accent dot pulses exactly on Margot's stressed words. | medium |
| `chr-tool-as-character` | Tool as character | A real moisture meter (from owned photo) gets two eyes and reacts to readings, without changing its shape. | easy |
| `chr-follow-through-antenna` | Follow-through on appendages | Antennae, a hose or a tail keep moving a few frames after the body stops. | easy |
| `chr-walk-cycle-4-frame` | Eight-pose pixel walk | A pixel walk cycle with alternating legs: contact, down, pass, up for each foot. | medium |
| `chr-look-at-target` | Gaze leads action | The mascot's pupils shift toward an object and hold for a beat before the body moves to it. | easy |
| `chr-character-in-real-photo` | Mascot on real job footage | A small mascot walks across real job video and stops beside the wet patch. | easy |
| `chr-shadow-puppet-mascot` | Shadow puppet silhouette | A mascot cut-out casts a crisp shadow on a bright wall, the shadow tells the story. | medium |
| `chr-bounce-count-celebration` | Recoil when the machine starts | The mascot leans on a real hose, then recoils when the technician starts the extraction unit: a 6 px hop back, or a full cell back with an exclamation bubble for bigger surprises. | easy |
| `chr-sleep-zzz-loop` | Wakes for the incoming call | A closed-eye mascot opens its eyes over 3 frames and turns toward a real incoming-call screen. | easy |
| `chr-swap-prop-gag` | Prop swap gag | The mascot reaches for a mop and pulls out a modern extraction wand instead. | easy |
| `chr-mascot-grade-match` | Mascot lit to the scene | A flat mascot over footage picks up the scene's colour temperature so it sits in the shot. | medium |
| `chr-logo-companion-not-logo` | Companion beside the real logo | The mascot walks up to the real composited logo and sits next to it at the end. | easy |
| `chr-voxel-mascot-3d` | Voxel mascot in 3D | The pixel mascot extruded into chunky voxels and lit in 3D, rotating slightly. | medium |
| `chr-crowd-of-icons` | Crowd of small icons | Dozens of tiny mascot copies with offsets fill the frame to show scale (members, jobs). | easy |
| `chr-lip-free-talk-bounce` | Word-timed body bob | While Margot speaks, the mascot bobs slightly on chosen stressed words instead of lip sync. | easy |
| `chr-sticker-mascot-outline` | Sticker outline mascot | The mascot has a thick white sticker outline and a slight peel shadow, sitting on footage. | easy |
| `chr-behind-real-equipment` | Mascot passes behind equipment | A small mascot walks behind a real extraction unit and reappears, a tracked mask keeping believable depth. | medium |
| `chr-boot-avoid-pause` | Pause for the passing boot | The mascot stops as a real technician's boot crosses its path, then carries on once it clears. | medium |
| `chr-brace-before-lift` | Brace before the lift | The mascot plants its feet and leans back before a heavy prop finally rises, showing effort. | easy |
| `chr-pinned-feet-reach` | Pinned feet reach | The mascot reaches toward a real meter while its feet stay planted and the body counterbalances. | easy |
| `chr-wet-floor-reflection` | Reflection on the wet floor | As the mascot crosses real wet flooring, a flipped reflection appears inside the puddle and fades with distance. | medium |
| `chr-floor-perspective-walk` | Walks into the corridor | The mascot walks away along a real corridor, shrinking and following the floor plane. | medium |
| `chr-shared-load-pair` | Two mascots tilt a shared load | Two mascots carry opposite ends of a rigid object; it tilts when one pauses and levels when both move. | medium |
| `chr-grip-real-prop` | Grips a real prop | A real photographed handle sits between the mascot's back and front claw layers so it visibly holds it. | easy |
| `chr-airflow-catches-cloth` | Air mover catches the cloth | The mascot's small cape streams away from the air mover's outlet while its body stays planted. | easy |
| `chr-earned-nod` | One nod after the result | The mascot watches a real technician finish a visible task and gives one small nod after the result appears. | easy |

### texture (34)

| ID | Name | Look | Difficulty |
|---|---|---|---|
| `tex-fine-35mm-grain` | Fine 35 mm grain | A light, even film grain that sits in the mid-tones without dirtying highlights. | easy |
| `tex-grain-match-generated` | Grain match for generated shots | Generated clips get the same grain as real footage so they cut together invisibly. | medium |
| `tex-gate-weave` | Gentle gate weave | Picture drifts by a fraction of a pixel like film in a projector gate. | easy |
| `tex-paper-texture-overlay` | Paper fibre texture | A real paper fibre texture under graphics so flat colours feel printed. | easy |
| `tex-riso-misregistration` | Risograph misregistration | Two-colour print look with slightly offset colour layers and grainy fills. | medium |
| `tex-crt-screen-insert` | CRT scanlines on screen inserts | A retro screen insert with soft scanlines and slight barrel curve. | medium |
| `tex-chromatic-edge-subtle` | Subtle lens fringing | A one-pixel colour fringe at frame edges only, like a real lens. | medium |
| `tex-vignette-light` | Light vignette only | A faint edge darkening of no more than 10 percent to draw the eye, never moody. | easy |
| `tex-lens-breathing-fake` | Lens breathing on focus pulls | Image scales by 1 to 2 percent as focus changes, like a real cine lens. | easy |
| `tex-dust-scratches-light` | Light dust and scratches | A few faint white dust specks and a thin scratch, only for archive-style moments. | easy |
| `tex-motion-blur-true` | True motion blur on fast moves | Fast moving graphics and renders carry natural blur, no strobing. | medium |
| `tex-anamorphic-squeeze-crop` | Warm widescreen mattes | A 2.39:1 frame inside a 16:9 delivery with warm off-white mattes instead of black bars. | easy |
| `tex-bloom-free-glow-control` | Controlled highlight roll-off | Highlights roll off softly to white instead of clipping hard. | easy |
| `tex-cel-paper-boil` | Line boil on drawn layers | Hand-drawn lines wobble slightly every two frames, alive but steady. | medium |
| `tex-print-ink-bleed` | Ink bleed on edges | Flat graphics with slightly soft, spreading edges like ink on uncoated paper. | easy |
| `tex-cyanotype-blueprint` | Cyanotype tone | Images toned in bright Prussian blue and white like a cyanotype print. | easy |
| `tex-photocopy-xerox` | Photocopy grit | High contrast black and white with toner speckle, for 'old paperwork' beats. | easy |
| `tex-film-burn-free-transition` | Practical amber leak plate | A single real warm light leak, shot through an amber sheet, crosses one transition. | easy |
| `tex-sharpen-for-phone` | Phone-safe sharpening | A gentle sharpen that keeps fine detail readable on phone screens without halos. | easy |
| `tex-watercolour-wash` | Watercolour wash | Footage or stills softened into watercolour bleeds with paper showing through. | medium |
| `tex-chalkboard-line` | Chalk line on board | Diagrams appear as chalk lines on a bright green-grey board. | easy |
| `tex-kraft-cardboard` | Torn corrugated cardboard | An owned macro of torn corrugated cardboard, exposed flutes and a rough edge, as a base for cut-out graphics. | easy |
| `tex-fibre-macro-texture` | Fabric texture backdrop | A real carpet or upholstery macro photo used as a subtle backdrop texture. | easy |
| `tex-dither-pixel-gradient` | Ordered dither gradient | Gradients drawn as visible pixel dither patterns, matching pixel mascots. | easy |
| `tex-posterise-bands` | Posterised flat bands | Five flat luma bands with the colour retained, like a screen print (or five real colours via palette remap). | easy |
| `tex-bright-overexposed-clean` | High-key clean finish | A bright, almost white high-key finish for clean, hygienic outcomes. | easy |
| `tex-raking-carpet-nap` | Raking light on carpet nap | A low side light shows individual fibres and the alternating nap stripes left by extraction passes. | easy |
| `tex-condensation-wipe-reveal` | Wipe through condensation | Small droplets on a foreground pane give way to one clear wiped patch revealing the work beyond. | medium |
| `tex-grout-residue-macro` | Residue in grout lines | Fine residue stays in grout recesses while the raised tile faces come up clean. | easy |
| `tex-foil-crease-highlights` | Foil blanket highlights | A real protective foil sheet carries narrow moving highlights along its folds. | easy |
| `tex-protective-film-peel` | Protective film peel | A translucent protective film lifts from a restored surface, revealing a sharper reflection underneath. | medium |
| `tex-drywall-section-detail` | Drywall cut edge | A cut plasterboard edge shows paper skins and the granular gypsum core beside the painted face. | easy |
| `tex-water-beading-test` | Water beading test | Droplets bead on a treated surface beside a spreading patch on untreated material. | easy |
| `tex-squeegee-clear-strip` | Squeegee clear strip | A rubber blade leaves a crisp clear strip through a film of water on glass. | easy |


# generation: Codex critique changes (fork D)

Critic: Codex CLI 0.163.0, ChatGPT subscription login, config model gpt-6.1-sol (self-reports GPT-6), sandbox read-only, prompt in lib/critique.sh.

## Round 1
- Entries reviewed: 38; verdicts: vague 14, ok 11, impossible 11, rule 2
- unchanged: 10; fixed: 20; dropped: 8; added: 11; total after: 41
- Dropped: gen-reference-pack-first, gen-story-shot-list, gen-five-second-rule, gen-ugc-style-ad, gen-virality-check, gen-video-analysis-reference, gen-prompt-ledger, gen-credit-budget-plan
- Added: gen-locked-leak-onset, gen-extraction-strip, gen-containment-bow, gen-cavity-section, gen-real-gauge-live-bg, gen-window-reflection-keep, gen-product-shadow-place, gen-material-wetting, gen-waterline-recession, gen-laptop-screen-real-ui, gen-hose-settle

## Round 2
- Entries reviewed: 41; verdicts: ok 23, vague 11, impossible 4, rule 3
- unchanged: 23; fixed: 18; dropped: 0; added: 0; total after: 41
- Dropped: none
- Added: none

## Example changes Codex caused (draft -> final)

- gen-seedance-camera-verb
  - before: generate_video model seedance_2_5, input = approved still; prompt pattern: '<one camera verb: slow dolly in | lateral track left | crane up | orbit 20 degrees right>, <one subject action>, <what stays still>, steady, natural motion, no text'; 5 s clips; one verb per clip.
  - after: generate_video model seedance_2_5, medias:[{role:'start_image', value:<approvedStillId>}], duration:5, generate_audio:false (discard any generated audio; sound comes from Artlist); prompt: '<one camera verb: slow dolly in | lateral track left | crane up | orbit 20 degrees right>, <one subject action>, <what stays still>, steady, natural motion, no text'.
- gen-character-sheet-consistency
  - before: Higgsfield character-sheet workflow (get_workflow_instructions workflow 'character-sheet'), built from a consenting real staff photo; reuse the sheet as reference in each generate_image; never invent a hero person without a real source.
  - after: Film the consenting staff member (or shoot cut-out stills) on bright green; key with chromakey and composite into generated sets with matched light and contact shadows; no generated performances of real staff.
- gen-speed-ramp-generated
  - before: ffmpeg setpts with piecewise expression or minterpolate=fps=60:mi_mode=mci before setpts='if(lt(T,1),PTS*1.5,PTS*0.6)'; check for warping artefacts.
  - after: ffmpeg minterpolate=fps=60:mi_mode=mci,settb=AVTB,setpts=PTS-STARTPTS,setpts='if(lt(T,1),1.25*PTS,if(lt(T,2),1.25/TB+0.5*(PTS-1/TB),1.75/TB+1.25*(PTS-2/TB)))',fps=60 for 0.8x, 2x, 0.8x; check for warping.
- gen-last-frame-chain
  - before: Extract the final frame (ffmpeg -sseof -0.04 -i a.mp4 -frames:v 1 last.png), feed as the start image of the next seedance clip with the same camera verb; join with a 4-frame crossfade.
  - after: Decode clip A with OpenCV and use its last frame as clip B's start image (same camera verb, plus about 1 s of overlap handle); compare structural landmarks and optical flow across the overlap, cut on the best-aligned frame, remove the duplicated boundary frame; if speed or perspective resets remain, treat it as a visible cut, not seamless.

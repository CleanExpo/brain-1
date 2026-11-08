# grade: Codex critique changes (fork D)

Critic: Codex CLI 0.163.0, ChatGPT subscription login, config model gpt-6.1-sol (self-reports GPT-6), sandbox read-only, prompt in lib/critique.sh.

## Round 1
- Entries reviewed: 44; verdicts: ok 15, vague 11, impossible 11, rule 6, copy 1
- unchanged: 15; fixed: 23; dropped: 6; added: 10; total after: 48
- Dropped: grd-signalstats-gate, grd-vectorscope-check, grd-monochrome-plus-one, grd-split-tone-before-after, grd-scope-contact-sheet, grd-dust-motes-light
- Added: grd-mixed-light-correction, grd-fluoro-green-removal, grd-hdr-phone-to-sdr, grd-highlight-chroma-taper, grd-red-ppe-shoulder, grd-tracked-face-lift, grd-chroma-noise-clean, grd-wall-deband, grd-black-offset-fix, grd-wet-reflection-control

## Round 2
- Entries reviewed: 48; verdicts: ok 26, rule 10, vague 6, dup 3, impossible 3
- unchanged: 25; fixed: 20; dropped: 3; added: 0; total after: 45
- Dropped: grd-lut-from-hero, grd-shot-to-shot-wb, grd-temperature-story-arc
- Added: none

## Example changes Codex caused (draft -> final)

- grd-thermal-palette
  - before: Convert a luminance or real thermal capture to false colour: ffmpeg -vf "format=gray,pseudocolor=preset=heat"; only use with a real thermal reading as source, never invent readings.
  - after: From the thermal camera's scalar temperature export (radiometric data, not its colourised JPEG) mapped to 8-bit grey with fixed endpoints (for example 15 to 30 C): ffmpeg -vf "format=gray,format=yuv444p,pseudocolor=preset=heat"; composite the temperature scale and the real moisture-meter reading as separate overlays; never invent readings.
- grd-exposure-ramp-reveal
  - before: ffmpeg -vf "eq=brightness='0.5*max(0,1-t/1.2)':eval=frame" over the first 1.2 s.
  - after: ffmpeg -vf "eq=contrast='min(1,t/0.6)':brightness='1-min(1,t/0.6)':eval=frame" for a 0.6 s white-to-picture adaptation; test on a ramp to confirm the start frame is white.
- grd-halation-highlights
  - before: ffmpeg filter_complex: split; [b] lutyuv=y='if(gt(val,225),val,0)',gblur=sigma=12,colorchannelmixer=rr=1:gg=0.25:bb=0.1 [h]; [a][h] blend=all_mode=screen:all_opacity=0.35.
  - after: OpenCV per frame: RGB to 0-1, Y=0.2126R+0.7152G+0.0722B, M=clip((Y-0.88)/0.12,0,1), H=max(GaussianBlur(M,sigmaX=6)-M,0); screen H tinted (1,0.15,0.03) over the source at 0.25 strength (1080p). Pipe frames back to ffmpeg.
- grd-wet-to-dry-shift
  - before: Split the clip at the turn; grade A with colorbalance=bs=0.08:ms=0.05 and eq=saturation=0.8, grade B neutral; blend across 48 frames with xfade=transition=fade:duration=2 so the colour, not the picture, transitions.
  - after: Continuous: split the clip into two synchronised branches, A = colorbalance=rs=-0.05:bs=0.08,eq=saturation=0.8, B = neutral; blend=all_expr='A*(1-min(max((T-4)/2,0),1))+B*min(max((T-4)/2,0),1)' (2 s from 4 s; 48 frames at 24 fps). Stepped alternative for a whole film: grade each act with fixed colortemperature=temperature=7500, 6500, 5600, 5000 (mix=0.5) and concat.

# sound: Codex critique changes (fork D)

Critic: Codex CLI 0.163.0, ChatGPT subscription login, config model gpt-6.1-sol (self-reports GPT-6), sandbox read-only, prompt in lib/critique.sh.

## Round 1
- Entries reviewed: 45; verdicts: ok 21, impossible 10, vague 9, slop 5
- unchanged: 21; fixed: 16; dropped: 8; added: 10; total after: 47
- Dropped: snd-reverse-swell-transition, snd-sub-thump-impact, snd-phone-speaker-check, snd-sfx-density-limit, snd-audio-sync-audit, snd-heartbeat-urgency-light, snd-waveform-review-sheet, snd-music-licence-log
- Added: snd-door-occlusion, snd-wand-distance, snd-shutdown-tail, snd-respirator-voice, snd-threshold-footsteps, snd-room-tone-patch, snd-music-yields, snd-handling-detail, snd-consonant-gap, snd-drip-to-dry-room

## Round 2
- Entries reviewed: 47; verdicts: ok 29, impossible 6, vague 6, slop 5, rule 1
- unchanged: 28; fixed: 18; dropped: 1; added: 0; total after: 46
- Dropped: snd-logo-sting-sound
- Added: none

## Example changes Codex caused (draft -> final)

- snd-drip-countdown
  - before: Artlist search_sfx 'single water drop drip'; place drips on intervals 1.2, 1.0, 0.8, 0.6, 0.45 s; cut to black-free bright interior on the last drip; no music under it.
  - after: Artlist search_sfx 'single water drop drip'; trim one drip, asplit=6, branches adelay=0:all=1, adelay=1200:all=1, adelay=2200:all=1, adelay=3000:all=1, adelay=3600:all=1, adelay=4050:all=1, then amix=inputs=6:normalize=0; no music under it.
- snd-silence-before-reveal
  - before: Mute all tracks for 0.4 s using volume=enable='between(t,T,T+0.4)':volume=0; then Artlist search_sfx 'soft reverse swell'; peak on the reveal frame.
  - after: Lower only the music 9 dB over 100 ms (volume='if(lt(t,T0),1,max(0.355,1-(t-T0)/0.1*0.645))':eval=frame with T0 substituted) 12 frames (12/fps s) before the reveal; keep room ambience continuous; let the last extractor pass (Artlist search_sfx matched to the pictured unit) carry into the dry-room cut.
- snd-stem-strip-under-voice
  - before: Use dynamic EQ approximation: duplicate music, bandpass 300-3000 Hz copy is sidechain-compressed by Margot (ratio 6), other copy untouched; amix both.
  - after: Artlist search_music(requireStems=true), get_track(songIds=[id], includeStems=true); licensed stems obtained through the Artlist download workflow; harmonic stem through sidechaincompress=threshold=0.03:ratio=6:attack=15:release=250 keyed by Margot; amix with the other stems (not the full mix), normalize=0.
- snd-wet-vac-gulp
  - before: Artlist search_sfx 'wet vacuum water suction' plus 'water gurgle drain'; layer at -6 dB difference; sync onset to first frame wand touches carpet; light aecho=0.6:0.3:20:0.2 for room size if outdoors-dry.
  - after: Artlist search_sfx 'carpet extractor wand water suction' or 'wet vacuum extraction'; keep its continuous motor bed; align suction changes to visible wand passes; add a gurgle only where water or hose behaviour is in shot; no echo.

# data-physical: Codex critique changes (fork C)

Critic: Codex CLI 0.163.0 on ChatGPT login, config model gpt-6.1-sol (self-reports GPT-6), read-only sandbox, via critique.sh.

## Round 1
- Reviewed: 38; verdicts: {'ok': 7, 'slop': 7, 'impossible': 3, 'vague': 14, 'copy': 3, 'rule': 3, 'dup': 1}
- ok: 7; fixed: 18; dropped: 13; added: 15; result: 40 entries

## Round 2
- Reviewed: 40; verdicts: {'slop': 1, 'vague': 20, 'ok': 13, 'impossible': 3, 'dup': 3}
- ok: 13; fixed: 24; dropped: 3; added: 0; result: 37 entries

## Example changes Codex caused (before -> after)
- dat-water-line-room: moisture shown as a flood water level -> dated WME ticks at real probe locations, no water volume
- dat-ladder-ranking: logo climbs a ladder to an integer rank -> dropped: stock cliche, and GSC average position is not a rank
- dat-hose-flow-slugs: v*A/s (wrong units) -> v = Q*0.001*s/(60*A*ell)
- dat-floor-heatmap-real: scipy griddata across gaps -> interpolate only valid quads, hatch the rest, fixed legend
- dat-shrinking-wet-area: lerp between contours -> hard cuts between dated measured contours, no forced shrink

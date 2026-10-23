# compositing: Codex critique changes (fork C)

Critic: Codex CLI 0.163.0 on ChatGPT login, config model gpt-6.1-sol (self-reports GPT-6), read-only sandbox, via critique.sh.

## Round 1
- Reviewed: 51; verdicts: {'ok': 12, 'impossible': 14, 'rule': 2, 'copy': 3, 'vague': 15, 'slop': 3, 'dup': 2}
- ok: 12; fixed: 31; dropped: 8; added: 9; result: 52 entries

## Round 2
- Reviewed: 52; verdicts: {'impossible': 12, 'ok': 34, 'vague': 3, 'dup': 2, 'slop': 1}
- ok: 34; fixed: 16; dropped: 2; added: 0; result: 50 entries

## Example changes Codex caused (before -> after)
- cmp-grade-match-histogram: fixed black points colorlevels rimin=0.04 (clipped shadows) -> measured neutral-patch RGB curves with 0 kept at 0
- cmp-shadow-catcher-logo-plane: Alpha Hashed blend mode, camera background assumed to render -> is_shadow_catcher + film_transparent, still loaded in compositor
- cmp-matched-lens-blur: dblur (directional) used as lens defocus -> three gblur copies merged by depth masks
- cmp-tilt-shift-model-world: band-masked gblur, saturation boost, double speed -> renamed 'Elevated overview, one site sharp', normal speed, no boost
- cmp-homography-van-door-logo: logo corners paired with arbitrary tracked features -> Ht @ Hlogo composition, plate framerate on PNG input

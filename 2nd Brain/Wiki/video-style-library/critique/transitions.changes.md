# transitions: Codex critique changes

Critic: Codex CLI (codex exec, ChatGPT subscription login, config model gpt-6.1-sol, self-reports GPT-6), read-only sandbox.

Round 0 draft: 50 entries.

## Round 1
- Verdicts: {'vague': 9, 'ok': 15, 'impossible': 12, 'dup': 5, 'copy': 3, 'rule': 3, 'slop': 3}
- Non-ok entries: 35; rewritten 27, dropped 11, added 8 (mostly from Codex's missing list)

## Round 2
- Verdicts: {'ok': 20, 'vague': 10, 'slop': 7, 'copy': 4, 'impossible': 4, 'dup': 1, 'rule': 1}
- Non-ok entries: 27; rewritten 17, dropped 11, added 9 (mostly from Codex's missing list)

Final: 45 entries. Round 2 fixes were applied without a third critique.

## Example changes Codex caused
- trn-xfade-smoothleft-handoff: xfade=transition=smoothleft (a feathered wipe, not a push) -> xfade=transition=slideleft with inputs normalised to one size, fps and timebase
- trn-xfade-custom-expr-water-line: custom expr that started on B and ended on A -> expr='if(gt(Y,(H+24)*P-12+12*sin(X/40+P*20)),B,A)' so B rises from below
- trn-minterpolate-morph-cut: minterpolate on a 2-frame bridge (too little context) -> bidirectional Farneback flow + cv2.remap over a 6-frame replaced window
- trn-split-before-after-slider: crop with t in w (not evaluated per frame), copies cinetic -> dropped
- trn-door-frame-wipe: tracked occluder wipe -> dropped in round 2 as a restatement of cinetic 'Motion-masked swap'

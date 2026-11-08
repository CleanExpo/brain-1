# vertical: Codex critique changes

Critic: Codex CLI (codex exec, ChatGPT subscription login, config model gpt-6.1-sol, self-reports GPT-6), read-only sandbox.

Round 0 draft: 35 entries.

## Round 1
- Verdicts: {'copy': 3, 'ok': 16, 'impossible': 7, 'rule': 3, 'slop': 2, 'vague': 4}
- Non-ok entries: 19; rewritten 15, dropped 4, added 7 (mostly from Codex's missing list)

## Round 2
- Verdicts: {'vague': 8, 'dup': 1, 'ok': 28, 'impossible': 1}
- Non-ok entries: 10; rewritten 9, dropped 1, added 8 (mostly from Codex's missing list)

Final: 45 entries. Round 2 fixes were applied without a third critique.

## Example changes Codex caused
- vrt-tracked-crop-opencv: CSRT tracker (needs opencv-contrib) -> LK optical flow median displacement, clamp, sendcmd crop@follow
- vrt-before-after-swipe-916: crop height with t (not evaluated per frame) -> xfade=wipedown plus a Remotion divider overlay
- vrt-thumb-stop-colour: huesaturation hue used as a selector -> colors band selects the hue; other colours via OpenCV HSV mask
- vrt-blur-fill-letterbox: blurred-copy fill -> dropped as stock filler
- vrt-higgsfield-reframe-916: separate reframe entry -> merged into the tracked-crop entry in round 2

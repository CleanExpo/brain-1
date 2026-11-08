# texture: Codex critique log (model: Codex CLI 0.163.0 on ChatGPT login, config model gpt-6.1-sol)

Round 0 draft: 34 entries. Final: 42 entries.

## Round 1 verdicts: {'vague': 9, 'impossible': 10, 'copy': 1, 'ok': 11, 'rule': 2, 'dup': 1}; Codex suggested 10 missing techniques.
Applied: unchanged 11, fixed 22, dropped 1, added 9.

## Round 2 verdicts: {'ok': 25, 'impossible': 7, 'vague': 7, 'rule': 3}; Codex suggested 8 more (not added).
Applied: unchanged 25, fixed 17, dropped 0, added 0.

## Example changes Codex caused

- tex-fine-35mm-grain (vague): before: ffmpeg: noise=alls=6:allf=t+u, then to protect highlights blend with the original using a luma mask; simpler: -vf noise=c0s=7:c0f=t+u (luma only). -> after: ffmpeg 8-bit YUV: split=3[o][n][m]; [n]noise=c0s=7:c0f=t+u:c1s=0:c2s=0[nz]; [m]lutyuv=y='255*max(0,1-abs(val-128)/80)'[mask]; [o][nz][mask]maskedmerge (noise only in the mid-tones, highlights stay clean).
- tex-grain-match-generated (impossible): before: Measure real footage noise with signalstats (YDIF average) on a flat patch; add ffmpeg noise to generated clips until YDIF matches within 10 percent. -> after: OpenCV/numpy on motion-free luma patches: p = patch.astype(np.float32); r = p - cv2.GaussianBlur(p, (0,0), sigmaX=2); sigma = np.median(np.abs(r - np.median(r)))/0.6745; measure the real footage the same way, then search integer N in ffmpeg noise=c0s=N:c0f=t o
- tex-soft-halation (vague): before: ffmpeg: split; on one branch lutyuv to keep only highlights above 200, gblur=sigma=12, colorchannelmixer to red-orange; blend=all_mode=screen:all_opacity=0.25. -> after: numpy: rgb = img.astype(float32)/255; E = clip((max(rgb) - 200/255)/(55/255), 0, 1); H = cv2.GaussianBlur(E, (0,0), 12); edge halo H = maximum(H - E, 0); h = H[...,None]*[1, 80/255, 20/255]; out = 1 - (1 - rgb)*(1 - 0.25*h); clip and convert back to uint8.
- tex-gate-weave (impossible): before: ffmpeg: scale to 102 percent then crop=iw/1.02:ih/1.02:x='(iw-ow)/2+1.2*sin(t*5)':y='(ih-oh)/2+0.8*sin(t*3.7)'. -> after: OpenCV per frame on an oversized frame (2 percent larger): warpAffine with dx = 0.6*sin(5t), dy = 0.4*sin(3.7t), INTER_LINEAR, BORDER_REFLECT_101, then a fixed centre crop to delivery size (sub-pixel drift that ffmpeg crop cannot do).
- tex-halftone-dot-screen dropped (copy): Drop: the entry directly occupies the supplied 'Halftone shading' technique. Merely renaming it or adding attribution does not establish a distinct technique.

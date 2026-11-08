---
title: OpenShorts GPU renderer — conditional NVIDIA qualification, 29/10/2026
created: 2026-10-29
source: capture
---

UNI-3094 research-only update. Exact OpenShorts3e45b458867c1d90df8fbb824f7d09ab9b499bc7 adds osrender (introduced f5cdf5ceefac9ba4d09395d1bbae5b7da8975e4e): Python JSON plan to Rust NVDEC/CUDA/NVENC single-pass video compositor. DOCUMENTED static source/tests only, no execution or measured speed gain. CPU/unsupported path falls back per code; not Metal/MacBook acceleration. Tests use GPU-gated video-only SSIM>=0.97/framecount; caller separately copies original audio, so any CARSI/RestoreAssist/TradeHall interview trial must explicitly verify audio presence/sync, label readability, fallback, memory/time and zero outbound APIs. Existing authorised NVIDIA hardware only, availability unverified; no purchase. Root/Cargo MIT does not clear FFmpeg native/transitive or pinned ultralytics AGPL terms. Wider Gemini dependencies remain. No software installation/trial authorised. Sources: https://github.com/mutonby/openshorts/blob/3e45b458867c1d90df8fbb824f7d09ab9b499bc7/osrender/README.md and gpu_render.py, tests/test_gpu_render_equivalence.py, osrender/Cargo.toml; caller at https://github.com/mutonby/openshorts/commit/f5cdf5ceefac9ba4d09395d1bbae5b7da8975e4e. No production or readiness promotion.

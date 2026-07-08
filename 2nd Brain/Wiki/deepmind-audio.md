---
type: wiki
updated: 2026-07-08
description: "Google DeepMind audio & speech systems (WaveNet neural audio synthesis, Universal Speech Model 300+ languages, PaLM 2 multilingual reasoning) — technique, source, correlations to our projects. Part of [[deepmind-research]]."
---

# DeepMind Audio & Speech

WaveNet, the Universal Speech Model, and PaLM 2 form a pipeline: raw-audio synthesis at scale, transcription/translation across 300+ languages, and multilingual reasoning grounded in text. Part of [[deepmind-research]]; correlations consolidated in [[deepmind-project-correlations]].

## WaveNet
- **What it is:** Generative model that predicts speech one sample at a time at 24,000 samples/sec, producing natural synthetic voices; its first deployment halved the human–computer voice-quality gap.
- **Core technique:** Dilated causal convolutions over the raw waveform, autoregressive sample-by-sample generation. Knowledge distillation later made it ~1,000× faster (50ms per second of speech); the WaveRNN sibling reached on-device deployment.
- **Source:** https://deepmind.google/research/wavenet/
- **Correlations to our projects:**
  - **Video/audio pipeline** — WaveNet is the ancestor of the neural-TTS stack behind HeyGen avatar voices, faceless-video narration, and brand-video voiceover (ElevenLabs today); the direct lineage for our narration surface.
  - **Pi-Dev-Ops** — the CFO/6-pager voice-compose surface (ElevenLabs today) is the low-latency synthetic-speech feedback loop WaveNet's real-time descendants enable.

## Universal Speech Model (USM)
- **What it is:** 2B-param speech-recognition family trained on 12M hours + 28B sentences across 300+ languages; sub-30% average WER on 73 YouTube-caption languages; beats Whisper by 32.7% relative WER on comparable subsets with far less labelled data.
- **Core technique:** Pre-train the encoder on massive unlabelled multilingual audio, then fine-tune on scarce labelled data per language; the encoder generalises to under-represented languages for ASR and speech translation.
- **Source:** https://sites.research.google/usm/
- **Correlations to our projects:**
  - **Unite-Group** — Plaud voice-recording intake and Margot's conversation-OS voice layer need multilingual transcription; USM's low-resource-language accuracy widens the addressable intake.
  - **RestoreAssist / CARSI** — training-content delivery and field-staff support in non-English markets gain from robust multilingual ASR/translation.

## PaLM 2
- **What it is:** Language-model family (Gecko→Unicorn, mobile to data-centre) with strong multilingual reasoning and coding, trained on 100+ languages plus scientific, mathematical, and source-code corpora; behind 25+ Google products at launch.
- **Core technique:** Architecture + training strategy over scale — a size-family design (offline-capable Gecko to data-centre Unicorn) with improved logic, math, and multilingual depth.
- **Source:** https://blog.google/innovation-and-ai/products/google-palm-2-ai-large-language-model/
- **Correlations to our projects:**
  - **Pi-Dev-Ops** — a concrete non-Anthropic reasoning option for provider_router fallback when Anthropic quotas constrain; comparative benchmarking across multilingual/coding/math tasks informs routing.
  - **DR-NRPG / CCW-CRM** — reasoning depth for multi-step triage and compliance reasoning on those surfaces.

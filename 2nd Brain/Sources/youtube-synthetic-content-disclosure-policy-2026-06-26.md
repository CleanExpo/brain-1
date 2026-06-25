---
title: "YouTube — Disclosing use of altered or synthetic content (AI disclosure policy)"
source: "https://support.google.com/youtube/answer/14328491"
source_secondary: "https://blog.youtube/news-and-events/disclosing-ai-generated-content/"
captured: "2026-06-26"
credibility: tier-1
publisher: "YouTube / Google (official Help)"
topic_tags: [youtube, ai-disclosure, synthetic-content, compliance, publishing]
tags: [clippings, source-ingest, compliance]
---

# YouTube AI / Altered-or-Synthetic Content Disclosure — official policy

Tier-1 compliance source for every AI-assisted upload. Captured via `source-ingest` from YouTube Help (official).

## The test
Disclose when **realistic** content — "content a viewer could easily mistake for a real person, place, scene, or event" — is made with altered/synthetic media (incl. generative AI). Non-realistic or minor/aesthetic edits do NOT require disclosure.

## REQUIRES disclosure (YouTube's own examples)
- **AI-generated music** — explicitly must be disclosed.
- Synthetic footage of a **real place** presented as real (e.g. fake travel B-roll of Maui).
- Making a **real person** appear to say/do something they didn't (deepfakes, fabricated advice).
- **Realistic fabricated events** (e.g. a tornado hitting a real city that didn't happen).

## Does NOT require disclosure
- **Clearly unrealistic / animated / cartoon** content (e.g. a fully-animated scene).
- **Cloning one's OWN voice** for voiceover/dubs (self-clone exempt).
- **Production assistance** — AI-generated/improved script, outline, title, thumbnail, infographic, ideas.
- Minor aesthetic edits that don't mislead about what happened.

## How / where to disclose
YouTube Studio → during upload → **Attributes** section → **"AI use"** → select **Yes** if it meets the requirement. YouTube then adds a "How this content was made" label (shown in the description; for sensitive topics, more prominently on the video).

## Consequences + cost
- **Disclosing does NOT limit audience or monetization** (YouTube's explicit statement) — so YES is costless.
- Consistently failing to disclose realistic AI content → manual label, content removal, or YPP suspension. Under-disclosure carries penalty; over-disclosure does not.

## Decision rule for our pipeline
Set disclosure = **YES** whenever a video contains **AI-generated music** OR a **synthetic voice that is not the creator's own clone** OR any realistic AI imagery/footage of real people/places/events. Animation/doodles alone do NOT trigger it, but the music/voice usually will. Default to YES when any of these are present — it's free. Separately, set **"Made for kids" = Yes** only for child-directed content (e.g. childcare STORY mode), per COPPA.

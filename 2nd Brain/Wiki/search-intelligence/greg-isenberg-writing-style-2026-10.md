---
type: wiki
title: Greg Isenberg writing style — corpus analysis behind the greg-style-writer skill (Oct 2026)
description: How Greg Isenberg writes and speaks (measured from 20 video transcripts and 20 newsletter essays): sentence and paragraph dials, rhythm moves, spoken vs written lexicon, formats, and the guardrails for Phill writing in this style without copying Greg's identity
updated: 2026-10-16
tags: [writing, voice, greg-isenberg, skill, content]
---

# Greg Isenberg writing style — corpus analysis (16/10/2026)

**Why:** Phill asked to write in Greg Isenberg's style. Skill: Synthex `.claude/skills/greg-style-writer/` (branch `feature/synthex-ree-phase2`, commit dfff3256), also installed at `~/.claude/skills/greg-style-writer/` on Phill's Mac. Related: [[argon-writing-and-agent-ready-web-2026-10]].

## Corpus

- **Talk:** 20 YouTube transcripts from @GregIsenberg (Oct 2026 uploads, ~125k words), fetched read-only via the Mac. Includes "$30M Writer: Never write AI slop again" (with Nicolas Cole) and the Gemini 4 Argon episode.
- **Write:** 20 "Greg's Letter" essays from latecheckout.substack.com/feed (May–Oct 2023, ~19k words). His newer written work (X posts) was not retrievable this round.

## Measured dials (essays)

- Median sentence 11 words (p75 17, p90 23); median paragraph 14 words; 67% of paragraphs ≤ 20 words.
- About 3 numbered list items and 8 questions per essay; ~1.7 numbers per 100 words; "I" 1.8 and "you" 2.5 per 100 words.
- Spoken signature: "by the end of this episode, you're going to…" (35×), "a lot of people" (58×), "the way I think about it", "the reality is", "here's how"; heavy "basically", "super", "cool", "incredible", "huge", "insane".
- Written signature: "boring" as a compliment (31×), niche, cash, playful self-aware asides, old-vs-new contrasts, a named concept per essay, a "Be well" sign-off.

## Guardrails for using it

- Style, not identity: never reuse his coined names or sign-off as Phill's own.
- Raw material first: Phill's real stories, numbers and opinions. Cole's point on the podcast: AI slop is commodity content, sentences anyone could have written.
- Google-facing pieces still follow Google's people-first and non-commodity guidance.

## Next

Add Phill's own transcripts and writing to the skill's raw-material bank so the output blends Greg's structure with Phill's voice.

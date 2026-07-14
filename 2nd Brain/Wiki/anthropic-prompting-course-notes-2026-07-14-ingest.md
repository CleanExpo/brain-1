---
type: wiki
updated: 2026-07-14
source: Sources/Completed/(21) Ajit kumar on X "Anthropic just released a 4-hour course to getting a $500k AI engineering job  0015 - The right way to prompt Claude 3321 - What makes Claude act dumber on your code 013339 - How Anthropic use Claude every day 025056 - The
---

# Anthropic's Free 4-Hour AI Engineering Course — Pointer + Chapter Map

## Why this matters

Anthropic released a free video course (3:46:20) covering official prompting technique, code-context pitfalls, internal usage patterns, and loop engineering — the same territory the vault already covers from secondhand sources, now from the primary source. The source note is a pointer post, not the course content: the chapter map below is the durable part; the techniques themselves must be extracted by watching the course.

## The course

- Free, published by Anthropic; total runtime 3:46:20 (~4 hours).
- Watch via the sharing post: https://x.com/ajitcodes/status/2076501882319810994 (embedded video; framed as "the course that gets you a $500k AI engineering job" — that framing is the poster's hook, not Anthropic's claim).
- Poster's assessment: replaces roughly 10 paid engineering courses.
- Timing note from replies: dropped right after major Claude updates, so content reflects current model behaviour.

## Chapter map (jump points)

- **00:15 — The right way to prompt Claude.** Official prompting doctrine; compare against [[prompting-claude-fable-5]] and [[research-anthropic-engineers-prompting-2026-07-05]] for drift.
- **33:21 — What makes Claude act dumber on your code.** Code-context anti-patterns that degrade output quality.
- **1:33:39 — How Anthropic use Claude every day.** Internal dogfooding workflows, including delegating non-coding tasks to Fable 5 (per a course-watcher reply).
- **2:50:56 — The fix that makes Claude way smarter.** The course's headline remediation technique.

## Loop engineering

- The post's thread positions "building loops" as the course's practical core, with a step-by-step loop-building guide accompanying the video.
- A watcher singles out the loop-engineering section as the standout — workflows that delegate whole task classes (beyond coding) to the model in a loop. Directly adjacent to [[prompt-loop-engineering-2026-06]] and the shipping-via-loops pattern in [[fable-5-loops-ship-75-prs-rasmic-2026-07-11-ingest]].

## Follow-up

- The actionable next step is a proper ingest of the course itself (watch or transcript-pull the four chapters), then reconcile against [[research-anthropic-engineers-prompting-2026-07-05]] — this page only captures the map, not the territory.

## Full course ingested (follow-up closed 2026-07-14)

The four chapters are now distilled: [[anthropic-course-ch1-prompting-2026-07-14-ingest]], [[anthropic-course-ch2-code-context-2026-07-14-ingest]], [[anthropic-course-ch3-internal-usage-2026-07-14-ingest]], [[anthropic-course-ch4-loop-fix-2026-07-14-ingest]].

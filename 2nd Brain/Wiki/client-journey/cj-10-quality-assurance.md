---
title: "CJ-10 — Quality assurance"
type: framework
stage: "10"
owner_system: "Synthex"
captured: "2026-10-22"
tags: [client-journey, framework]
---

# CJ-10 — Quality assurance

Quality assurance is the automated gate between Synthex's production agents and any human or client seeing the work. It checks the deliverable against measurable, pre-agreed bars: performance budgets, WCAG 2.2 accessibility, broken links, visual regression, brand compliance against the persona, factual and claim checks, AU English, Australian Consumer Law (no misleading claims), real-images-only provenance and platform upload specs. It ends with a critic that is independent of the builder. "Done" here is a QA report that is either PASS on every required check, or a precise list of failures routed back to production. A check that did not run is reported as NOT RUN, never as passed. The client only sees work that has passed.

## What it looks like
1. `production.ready_for_qa` arrives with the bundle: preview URL or files, copy, and the provenance manifest.
2. **Deterministic checks run first, in parallel** (cheap, repeatable): build and render succeed; Lighthouse budgets; axe-core/pa11y accessibility; link crawl; visual diff against approved baselines; media spec probe (resolution, aspect ratio, codec, frame rate, loudness, caption file present); AU English and banned-word lint; provenance check that every image and clip maps to an owned source.
3. **Judgement checks run second**: an independent critic model (different model family from the builder, with no access to the builder's reasoning) scores brand voice against the persona, flags every factual or comparative claim, and checks each claim against the approved-claims list and sources.
4. **Legal screen**: claims about price, "best", "guaranteed", testimonials, before-and-after results and comparisons are flagged for ACL risk; any unsupported claim fails.
5. **Verdict.** All required checks PASS: emit `qa.passed` with the report. Any FAIL: emit `qa.rejected` with findings mapped to modules; production fixes and QA re-runs on the new build only (the old report is void). Three rejections in a row: escalate to an operator.
6. **What the client sees on the phone**: "Quality checks: 11 of 11 passed" with a plain-English list, then the preview. If something failed they see nothing new, only "We're fixing a few things".

## How to build it
- **Check runner.** One QA job per build ID (the exact commit or render hash). Every check writes a typed result: `pass | fail | not_run | error`, the evidence (report file, screenshot, score) and the tool version. The verdict is PASS only if every required check is `pass`; `not_run` and `error` block.
- **Website checks.** Playwright drives the preview; Lighthouse CI asserts budgets (for example performance at or above the agreed score, LCP and CLS limits); axe-core rules for WCAG 2.2 A and AA via Playwright, pa11y as a second runner; linkinator crawls internal and external links; BackstopJS (or Playwright screenshots) for visual regression against the approved design baseline.
- **Accessibility honesty.** Automated tools cover only part of WCAG (Deque reports about 57% of issues by volume). The report must say which criteria were not machine-checked (for example 3.3.8 Accessible Authentication, 2.5.7 Dragging Movements need manual or scripted interaction tests).
- **Video checks.** ffprobe for container, codec, resolution, frame rate, bitrate and audio sample rate against platform targets (YouTube recommends MP4, H.264 High Profile, upload at recorded frame rate, 48 kHz audio, 8 Mbps for 1080p SDR at 24 to 30 fps); 9:16 at 1080x1920 for Shorts and Reels; captions present and aligned to the WhisperX transcript; loudness measured.
- **Copy checks.** Vale with an AU English style and the persona's banned/required terms; reading-level target; a claims extractor lists every factual claim, then each is matched to the approved-claims list or a cited source; unmatched claims fail.
- **Provenance.** Every visual's hash must appear in the owned-asset library; optionally embed or read C2PA Content Credentials with c2patool so provenance travels with the file. Any asset without a matching owned source fails, which enforces real-images-only.
- **Independent critic.** A separate eval harness (promptfoo or DeepEval) runs the critic with a fixed rubric, a different model family from the builder, randomised order, and calibration against a small set of human-labelled good and bad examples. Research shows judges favour their own and same-family outputs, so builder and critic must differ.
- **Events.** In: `production.ready_for_qa`. Out: `qa.passed`, `qa.rejected` (findings per module), `qa.not_run` (tool unavailable, blocks), `qa.escalated`.
- **Failure states.** Preview unreachable, tool crashed, baseline missing (first run needs an approved baseline, so the verdict is BLOCKED, not PASS), critic API down (verdict NOT RUN). None of these may default to pass.

## Who already does it
- **Chromatic** — snapshots UI in real browsers and compares over time to catch layout shifts, font issues and colour mismatches. Worth copying: per-component baselines with review-and-accept of each diff — https://www.chromatic.com/ [VERIFIED]
- **Percy (BrowserStack)** — all-in-one visual testing and review platform. Worth copying: visual review as a gate in CI — https://www.percy.io/ [VERIFIED]
- **Applitools** — Visual AI catching visual and functional bugs with one check, positioned as deterministic and aimed at helping coding agents fix UI. Worth copying: give the fixing agent a structured diff, not a screenshot — https://applitools.com/ [VERIFIED]
- **Siteimprove** — one report covering SEO, accessibility and content quality, with brand-voice governance agents. Worth copying: a single client-readable quality report across disciplines — https://www.siteimprove.com/ [VERIFIED]
- **QA Wolf** — AI agents plus human QA engineers create and maintain end-to-end tests and triage real bugs versus stale tests. Worth copying: classify each failure as real defect or broken test before routing it — https://www.qawolf.com/ [VERIFIED]
- **Frontify** — machine-readable brand guidelines that live with assets so teams and AI agents stay compliant; brand rules locked into templates. Worth copying: the persona as machine-readable rules the checker reads — https://www.frontify.com/en/ [VERIFIED]
- **Writer** — enterprise AI writing platform known for enforcing brand voice and style rules (product page returned 404; third-party description only) — https://sacra.com/chat/h/9d8609f1-71c1-4f76-87de-ac76fc331a0f/ [UNCONFIRMED]
- **Markup AI** — separates hard pass/stop guardrails from agents that score and rewrite weak passages before human review. Worth copying: hard rules block, soft rules suggest — https://markup.ai/blog/how-to-set-up-ai-brand-voice-guardrails-for-consistency/ [UNCONFIRMED]
- **C2PA / Content Credentials** — open standard to trace where content came from and how it changed, described as a nutrition label for digital content. Worth copying: provenance carried inside the file — https://c2pa.org/ [VERIFIED]
- **W3C WCAG 2.2** — the accessibility bar, with nine new criteria in 2.2 (for example 2.5.8 Target Size Minimum, 3.3.8 Accessible Authentication) — https://www.w3.org/TR/WCAG22/ [VERIFIED]
- **YouTube recommended upload encoding settings** — official container, codec, frame-rate and bitrate targets used as the video spec check — https://support.google.com/youtube/answer/1722171?hl=en [VERIFIED]
- **ACCC false or misleading claims guidance** — the ACL bar for advertising claims (page returned 403 to the fetcher; not read this run) — https://www.accc.gov.au/business/advertising-and-promoting-your-business/false-or-misleading-claims [UNCONFIRMED]
- **Rainforest QA** — no-code AI test automation (not fetched this run) — https://www.rainforestqa.com/ [UNCONFIRMED]

## Open-source candidates
- **microsoft/playwright** — browser driver for every web check (screenshots, axe injection, flows) — Apache-2.0, 98,230 stars, last push 2026-10-21 — https://github.com/microsoft/playwright [VERIFIED]
- **dequelabs/axe-core** — accessibility rules engine, low false-positive design — MPL-2.0 (file-level copyleft, fine to use unmodified), 7,679 stars, last push 2026-10-21 — https://github.com/dequelabs/axe-core [VERIFIED]
- **pa11y/pa11y** — CLI accessibility runner, second opinion to axe — LGPL-3.0 (use as a tool, do not modify and redistribute without care), 4,580 stars, last push 2026-10-19 — https://github.com/pa11y/pa11y [VERIFIED]
- **GoogleChrome/lighthouse-ci** — performance budgets asserted per commit — Apache-2.0, 7,116 stars, last push 2026-10-19 — https://github.com/GoogleChrome/lighthouse-ci [VERIFIED]
- **JustinBeckwith/linkinator** — broken-link crawler for CI — MIT, 1,277 stars, last push 2026-10-21 — https://github.com/JustinBeckwith/linkinator [VERIFIED]
- **garris/BackstopJS** — visual regression with approved baselines — MIT, 7,188 stars, last push 2026-10-10 — https://github.com/garris/BackstopJS [VERIFIED]
- **lost-pixel/lost-pixel** — open-source Percy/Chromatic alternative, but the repo is ARCHIVED (read-only); do not adopt — MIT, 1,680 stars, last push 2026-04-22 — https://github.com/lost-pixel/lost-pixel [VERIFIED]
- **errata-ai/vale** (now vale-cli/vale) — prose linter for AU English, banned words and persona terms — MIT, 6,272 stars, last push 2026-10-16 — https://github.com/errata-ai/vale [VERIFIED]
- **contentauth/c2patool** — CLI to read and add C2PA manifests — Apache-2.0, 151 stars, last push 2026-10-21 — https://github.com/contentauth/c2patool [VERIFIED]
- **contentauth/c2pa-rs** — Rust SDK for C2PA; GitHub API reports NOASSERTION, check LICENSE files before embedding — 435 stars, last push 2026-10-19 — https://github.com/contentauth/c2pa-rs [VERIFIED]
- **promptfoo/promptfoo** — declarative LLM eval and red-team runner for the independent critic and claim checks in CI — MIT, 26,245 stars, last push 2026-10-21 — https://github.com/promptfoo/promptfoo [VERIFIED]
- **confident-ai/deepeval** — LLM evaluation framework (G-Eval style rubrics), alternative critic harness — Apache-2.0, 19,020 stars, last push 2026-10-19 — https://github.com/confident-ai/deepeval [VERIFIED]

## Community signals
- Deque's own study (vendor, not independent) says automated testing covered about 57% of accessibility issues by volume, against the usual 20 to 30% belief; so automated PASS is not WCAG conformance — https://www.deque.com/blog/automated-testing-study-identifies-57-percent-of-digital-accessibility-issues [VERIFIED]
- Research finds GPT-4o and Claude 3.5 Sonnet systematically score their own outputs higher, and favour same-family outputs; the critic must be a different family from the builder — https://arxiv.org/abs/2508.06709v1 [VERIFIED]
- Practitioner write-ups recommend swapping candidate order and validating judges against human labels (search summary only) — https://memx.app/blog/llm-as-a-judge-biases-and-fixes/ [UNCONFIRMED]

## What we have
- S humanness scorer quality gate, video quality gates, campaign quality gate and brand consistency scorer. [UNCONFIRMED]
- U content quality gate (POET score) before campaign publish. [UNCONFIRMED]
- S about 967 test files. [UNCONFIRMED]

Read from Synthex `3f399d12c` and Unite-Group `origin/main` `e4d92d8ff` on 22/10/2026 by a read-only inventory agent; lines marked [VERIFIED] were re-checked by the coordinator with grep, the rest are [UNCONFIRMED]. Full list: [[cj-gap-register]].

## Gap
Several gates exist but none is an independent, different-model critic tied to the scope's acceptance criteria. No accessibility or visual-regression gate for client websites was found. [INFERENCE] (from the What we have list above and this note's research)

## Voice angle
QA has almost no client voice input by design: the client should never be asked to QA. What voice adds is plain-English explanation. The client can ask the phone agent or Nexus chat "Is my site ready?" or "Why is it late?" and the agent reads the QA report: "Two links were broken and one photo was missing its source, we're fixing them now." It must read the current report for the exact build, not summarise from memory, and must say "a check didn't run" when that is true. Candidate voice stacks (Vapi, Retell, ElevenLabs Agents, OpenAI Realtime over Twilio) are named for the coordinator but not researched this run [UNCONFIRMED].

## Human checkpoint
- **Operator: first-run baselines.** Visual regression needs an approved baseline; a human approves the first one per site or template. Later runs can auto-compare.
- **Operator or founder: legal claims.** Any claim flagged as an ACL risk (price comparisons, "guaranteed", testimonials, before/after results) needs a human decision. Automated checks can block, but should not approve legal risk. Could be partly automated later with a client-approved claims register and a strict "unmatched claim fails" rule.
- **Operator: manual WCAG criteria.** Criteria tools cannot test (keyboard flows, authentication, dragging alternatives) need a scripted or human pass before claiming AA.
- **Operator: critic calibration.** A human labels a small sample each month to check the critic agrees with people; disagreement freezes auto-pass.
- **Client: final approval and publishing.** QA PASS does not authorise publishing in the client's name; that stays with the client in the next stage.

## Sources
1. https://www.chromatic.com/
2. https://www.percy.io/
3. https://applitools.com/
4. https://www.siteimprove.com/
5. https://www.qawolf.com/
6. https://www.frontify.com/en/
7. https://sacra.com/chat/h/9d8609f1-71c1-4f76-87de-ac76fc331a0f/
8. https://markup.ai/blog/how-to-set-up-ai-brand-voice-guardrails-for-consistency/
9. https://c2pa.org/
10. https://www.w3.org/TR/WCAG22/
11. https://support.google.com/youtube/answer/1722171?hl=en
12. https://www.accc.gov.au/business/advertising-and-promoting-your-business/false-or-misleading-claims
13. https://www.rainforestqa.com/
14. https://github.com/microsoft/playwright
15. https://github.com/dequelabs/axe-core
16. https://github.com/pa11y/pa11y
17. https://github.com/GoogleChrome/lighthouse-ci
18. https://github.com/JustinBeckwith/linkinator
19. https://github.com/garris/BackstopJS
20. https://github.com/lost-pixel/lost-pixel
21. https://github.com/errata-ai/vale
22. https://github.com/contentauth/c2patool
23. https://github.com/contentauth/c2pa-rs
24. https://github.com/promptfoo/promptfoo
25. https://github.com/confident-ai/deepeval
26. https://www.deque.com/blog/automated-testing-study-identifies-57-percent-of-digital-accessibility-issues
27. https://arxiv.org/abs/2508.06709v1
28. https://memx.app/blog/llm-as-a-judge-biases-and-fixes/

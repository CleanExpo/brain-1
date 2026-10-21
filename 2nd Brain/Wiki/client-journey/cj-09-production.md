---
title: "CJ-09 — Production"
type: framework
stage: "09"
owner_system: "Synthex"
captured: "2026-10-22"
tags: [client-journey, framework]
---

# CJ-09 — Production

Production is where Synthex's agents turn the frozen scope and the client's brand persona into the actual deliverable: a website, a scripted and edited video cut from the client's own footage (YouTube long-form plus Shorts), SEO articles, social posts or ads. It must run with as little human hands-on work as possible, but it must never invent imagery (real, owned photos and footage only), never drift outside the frozen scope, and never call its own work finished. "Done" for the client at this stage is not delivery: it is a build artefact that meets measurable finish targets (performance, length, word count, platform spec, brand rules) and is handed to CJ-10 Quality assurance. The client sees progress, not drafts, until QA passes.

## What it looks like
1. **Scope lock arrives.** Nexus emits `scope.frozen` with the job ID, service type, brand persona version, asset inventory (owned photos, footage, logos) and finish targets. The client's phone shows "Your project is in production" with a progress bar and expected date (DD/MM/YYYY).
2. **Planner agent decomposes.** One orchestrator agent writes a production plan: a list of modules (site sections, video scenes, articles, post sets), each tied to a scope line item and a finish target. Nothing outside the scope list may be planned.
3. **Assets are bound before generation.** Every module that needs visuals is mapped to specific owned assets. If a module has no owned asset, it is marked BLOCKED and the client gets one phone prompt: "We need 3 photos of your team at work. Tap to upload or record now."
4. **Template first, free generation second.** Agents fill tested modules (a website section library, video templates in code, article outlines) rather than generating layouts from scratch. Free generation is limited to copy and to choosing among tested modules.
5. **Service lanes run in parallel.**
   - Website: coding agent assembles pages from the section library on the chosen starter (Next.js or Astro), content into a headless CMS, preview deployment per build.
   - Video: transcribe the client's footage, auto-cut silences and bad takes, select the story beats against the script, render branded edits via code templates (intro, lower thirds, captions, end card), then cut Shorts (9:16) from the long-form.
   - SEO content and social: briefs from the keyword plan, drafts in the persona voice, platform-sized variants.
6. **Self-check loop.** Each module runs its own cheap checks (build passes, render completes, length/word-count/aspect-ratio targets met) and retries up to a fixed limit; after that it escalates to an operator instead of looping.
7. **Hand-off to QA.** When every module meets its finish target, the bundle (preview URL, rendered files, copy, provenance manifest of which owned asset went where) is emitted as `production.ready_for_qa`. The client's phone shows "Checking quality", not the work itself.

## How to build it
- **Orchestrator.** A planner agent (Claude) produces a typed plan (JSON) from `scope.frozen`; worker agents claim modules from a queue; each module has an idempotency key, attempt count and cost meter per organisation. Hard caps: retries per module, spend per job (founder-set), wall-clock timeout.
- **Inputs read.** Frozen scope, brand persona (voice, colours, typography, banned words, claims allowed), asset inventory with provenance (owner, licence, capture date), keyword plan, platform targets.
- **Outputs written.** Git branch plus preview deployment (website), MP4 masters and Shorts plus SRT captions (video), Markdown/MDX articles, post copy per platform, and a provenance manifest linking every visual to an owned source file.
- **Events.** In: `scope.frozen`, `asset.uploaded`, `qa.rejected` (with findings, routes back to the module). Out: `module.started`, `module.blocked` (missing asset or ambiguity), `module.done`, `production.ready_for_qa`, `production.escalated`.
- **Which AI does what.**
  - Website: coding agent (OpenHands, Aider or Claude Code style) edits a starter repo using a component library; a headless CMS (Payload) holds copy so later edits do not need code. AI site builders (Relume, Framer, Durable) are reference patterns for the sitemap-wireframe-page pipeline but lock output into their hosting.
  - Video: WhisperX for word-level transcript and speaker labels; auto-editor for silence cuts; an LLM picks segments against the script; Remotion, Revideo or Motion Canvas render branded templates from code; a hosted render API (Shotstack, Creatomate) is the alternative if self-hosted rendering is too slow.
  - Copy: the persona-prompted writer model, constrained to approved claims.
  - Images: only through the existing grounded entry point (real owned references). Tools that generate avatars, "AI B-roll" or stock B-roll conflict with the real-images-only rule and must have those features off.
- **Finish targets (measurable, set at scope freeze).** Examples: Lighthouse mobile performance at or above the agreed budget, every page in the sitemap present, zero placeholder text; video length within plus or minus 10% of brief, captions on every spoken line, 9:16 at 1080x1920 for Shorts, encode to the platform's recommended settings; article word count band and keyword coverage.
- **Failure states.** Missing owned asset (BLOCKED, client prompt), render failure (retry, then escalate), scope ambiguity (escalate to operator, never guess), cost cap reached (stop, escalate to founder), third-party tool outage (fail visibly, never substitute stock or AI imagery).

## Who already does it
- **B12** — AI drafts the site from a description, then the client refines by chat, with a marketplace of human designers, copywriters and SEO specialists on hand. Worth copying: AI first draft plus optional named human expert as a paid escalation, not a default — https://www.b12.io/how-it-works/ [VERIFIED]
- **Relume** — turns a short brief into a sitemap, wireframes and a publishable marketing site assembled from a 1,000+ component library built by its designers. Worth copying: generation picks from tested components rather than inventing layouts — https://www.relume.ai/ [VERIFIED]
- **Framer AI** — an in-project agent creates editable pages, sections, copy and visuals, manages CMS collections and reviews the site before publishing. Worth copying: the agent edits the same canvas a human can edit afterwards — https://www.framer.com/ai/ [VERIFIED]
- **Durable** — one-prompt small-business website with SEO and analytics built in. Worth copying: speed to a first live draft; weakness for us is lock-in to their hosting — https://durable.com/ [VERIFIED]
- **Hostinger AI website builder** — prompt-generated site with a manual drag-and-drop mode and an agentic chat mode. Worth copying: two modes, chat for the client, editor for the operator — https://www.hostinger.com/ai-website-builder [VERIFIED]
- **v0 (Vercel)** — prompt-to-code agent producing real code and full-stack apps with one-click deploy. Worth copying: output is real code in a repo we own, with preview deploys — https://v0.app/ [UNCONFIRMED]
- **Descript** — edit video by editing the transcript; the Underlord agent produces a tightened cut from raw footage. Worth copying: transcript as the edit surface, so an LLM can edit video by editing text — https://www.descript.com/ [VERIFIED]
- **Gling** — removes bad takes, silences and filler words for YouTubers, generates titles and chapters, exports to Premiere/Resolve/Final Cut. Worth copying: YouTube-specific outputs (chapters, titles) and NLE export for an operator touch-up — https://www.gling.ai/ [VERIFIED]
- **OpusClip** — picks highlight moments from long video and turns them into captioned, reframed shorts. Worth copying: long-form to Shorts as one automated step — https://www.opus.pro/ [VERIFIED]
- **Vizard** — long-form to short clips with vertical reframing and a branding editor — https://www.vizard.ai/ [VERIFIED]
- **Shotstack** — AI video editing API and white-label editor for automating production at scale. Worth copying: JSON timeline as the contract between the agent and the renderer — https://shotstack.io/ [VERIFIED]
- **Creatomate** — reusable templates rendered via REST with replacement values, or media built entirely from JSON. Worth copying: template ID plus variables as the unit of video work — https://creatomate.com/ [VERIFIED]
- **Captions** — captions, B-roll, eye-contact fix; also generates new footage and AI avatars, which conflicts with real-images-only — https://www.captions.ai/ [VERIFIED]
- **Submagic** — short-form captions, silence removal and automatic B-roll insertion; the source of that B-roll is not stated, so treat as a real-images-only risk — https://www.submagic.co/ [VERIFIED]
- **Riverside** — records local 4K multi-track footage, text-based editing, clips; also offers AI-generated B-roll (conflict) — https://riverside.com/ [VERIFIED]

## Open-source candidates
- **remotion-dev/remotion** — React-based programmatic video, the strongest fit for branded templates in our TypeScript stack. Source-available, not open source: the free licence covers "a for-profit organization with up to 3 employees", commercially, and larger companies need a paid Company Licence (API reports NOASSERTION). Unite Group is Phill and Rana (stated by Phill, 22/10/2026), so it fits the free licence today and may render client videos with it. Recheck if headcount passes 3 or another group entity runs it; the licence text does not define "employee" (for example, whether contractors count) [UNCONFIRMED]. The free licence also bars reselling a modified Remotion, 66,031 stars, last push 2026-10-21 — https://github.com/remotion-dev/remotion/blob/main/LICENSE.md [VERIFIED]
- **redotvideo/revideo** (now midrender/revideo) — code-to-video fork of Motion Canvas with headless rendering; MIT avoids the Remotion licence question — MIT, 4,126 stars, last push 2026-07-15 — https://github.com/redotvideo/revideo [VERIFIED]
- **motion-canvas/motion-canvas** — code-driven animation for explainers and branded motion — MIT, 19,419 stars, last push 2026-07-02 — https://github.com/motion-canvas/motion-canvas [VERIFIED]
- **All-Hands-AI/OpenHands** — autonomous coding agent to assemble sites from a starter repo — MIT, 91,491 stars, last push 2026-10-21 — https://github.com/All-Hands-AI/OpenHands [VERIFIED]
- **Aider-AI/aider** — terminal AI pair programmer, good for small scoped edits on a site repo — Apache-2.0, 49,687 stars, last push 2026-05-22 (slower recently) — https://github.com/Aider-AI/aider [VERIFIED]
- **payloadcms/payload** — Next.js-native headless CMS so delivered sites stay editable without code — MIT, 45,399 stars, last push 2026-10-21 — https://github.com/payloadcms/payload [VERIFIED]
- **withastro/astro** — content-site framework and starter themes for fast static marketing sites; GitHub API reports NOASSERTION (monorepo), check the LICENSE file before use — 63,368 stars, last push 2026-10-21 — https://github.com/withastro/astro [VERIFIED]
- **WyattBlue/auto-editor** — automatic silence and dead-air cutting from real footage, exports to NLE timelines — Unlicense, 5,582 stars, last push 2026-10-21 — https://github.com/WyattBlue/auto-editor [VERIFIED]
- **m-bain/whisperX** — word-level timestamps and diarization, the backbone for transcript-driven editing and captions — BSD-2-Clause, 24,758 stars, last push 2026-10-18 — https://github.com/m-bain/whisperX [VERIFIED]
- **OpenCut-app/OpenCut** — open-source CapCut-style editor, a possible operator touch-up surface — MIT, 95,582 stars, last push 2026-09-24 — https://github.com/OpenCut-app/OpenCut [VERIFIED]
- **HF openai/whisper-large-v3** — transcription model used under WhisperX — apache-2.0 — https://huggingface.co/openai/whisper-large-v3 [VERIFIED]
- **HF pyannote/speaker-diarization-3.1** — speaker labels for interviews and podcasts; MIT but access-gated (accept terms on Hugging Face) — https://huggingface.co/pyannote/speaker-diarization-3.1 [VERIFIED]

## Community signals
- Practitioner reviews of OpusClip report it gives "good ideas" but often skips the strongest segment and cuts before the payoff; implies a script-aware selector plus human taste check on Shorts, not blind auto-clipping — https://www.eesel.ai/blog/opusclip-reviews [VERIFIED]
- Reviews of Relume describe it as strong for a first draft but asking no clarifying questions, so the prompt must carry every requirement; supports feeding a fully frozen scope rather than a chat prompt — https://saascrmreview.com/?p=14284 [UNCONFIRMED]
- Agency write-ups converge on AI for first drafts and layout, human design for final quality (search summary only; no first-hand Reddit thread fetched) — https://d3.harvard.edu/platform-digit/submission/relume-web-designers-get-a-massive-productivity-boost-in-the-no-code-generative-ai-era/ [UNCONFIRMED]

## What we have
- S `lib/ai-websites/generate-for-org.ts` → `lib/site-generator/pipeline.ts`: website generation from a source site or GBP. [UNCONFIRMED]
- S `generateImage` in `lib/services/ai/image-generation.ts`: the only sanctioned, real-reference-grounded image entry. [UNCONFIRMED]
- S video production pipeline with `video-production`, `social-cut-render` and `video-social-derivation` crons; HeyGen, Artlist and ElevenLabs TTS wrappers. [UNCONFIRMED]
- U campaign copy and image generation, studio visuals and a `brand-video-dispatch` cron. [UNCONFIRMED]

Read from Synthex `3f399d12c` and Unite-Group `origin/main` `e4d92d8ff` on 22/10/2026 by a read-only inventory agent; lines marked [VERIFIED] were re-checked by the coordinator with grep, the rest are [UNCONFIRMED]. Full list: [[cj-gap-register]].

## Gap
Production engines exist. Missing: driving them from a frozen SFC scope, and a measurable finish target per deliverable. [INFERENCE] (from the What we have list above and this note's research)

## Voice angle
The client does not direct production by voice step by step; they answer the few things production cannot decide alone. A phone voice agent (for example Vapi, Retell, ElevenLabs Agents or the OpenAI Realtime API on a Twilio number, all [UNCONFIRMED] for current features and AU pricing) or the Nexus chat asks only BLOCKED questions: "Which of these three intro lines sounds like you?", "Can you film 20 seconds showing the van?" The client can reply by voice note; the voice note is transcribed (WhisperX) and, if it is footage or a photo upload, it enters the owned-asset library with provenance. Status questions ("where is my site up to?") are answered from module events, never from the agent's memory. The voice agent cannot approve scope changes; it logs them as a change request for Nexus.

## Human checkpoint
- **Operator: scope ambiguity and escalations.** When a module exhausts retries or the scope is unclear, an operator decides. Could be reduced later with better templates, but never removed, because guessing silently ships the wrong thing.
- **Operator or founder: taste on video story beats and Shorts selection.** Community evidence says auto-clippers miss the best moment. Keep a human pick until an independent critic's choices match human picks on a measured sample.
- **Founder: spend.** Hosted render APIs and paid AI site builders are new direct cost and remain founder-gated. Remotion is free at today's 2-person headcount; a Company Licence becomes a founder spend decision only if Unite Group grows past 3 employees. Per-job cost caps stop the run; they do not approve more spend.
- **Client: missing real assets.** Only the client can supply owned photos and footage. The system must block, not substitute stock or AI imagery.
- **Nothing in Production publishes.** Publishing in the client's name happens only after QA (CJ-10) and client approval in a later stage.

## Sources
1. https://www.b12.io/
2. https://www.b12.io/how-it-works/
3. https://www.relume.ai/
4. https://www.framer.com/ai/
5. https://durable.com/
6. https://www.hostinger.com/ai-website-builder
7. https://v0.app/
8. https://www.descript.com/
9. https://www.gling.ai/
10. https://www.opus.pro/
11. https://www.vizard.ai/
12. https://shotstack.io/
13. https://creatomate.com/
14. https://www.captions.ai/
15. https://www.submagic.co/
16. https://riverside.com/
17. https://github.com/remotion-dev/remotion/blob/main/LICENSE.md
18. https://github.com/redotvideo/revideo
19. https://github.com/motion-canvas/motion-canvas
20. https://github.com/All-Hands-AI/OpenHands
21. https://github.com/Aider-AI/aider
22. https://github.com/payloadcms/payload
23. https://github.com/withastro/astro
24. https://github.com/WyattBlue/auto-editor
25. https://github.com/m-bain/whisperX
26. https://github.com/OpenCut-app/OpenCut
27. https://huggingface.co/openai/whisper-large-v3
28. https://huggingface.co/pyannote/speaker-diarization-3.1
29. https://www.eesel.ai/blog/opusclip-reviews
30. https://saascrmreview.com/?p=14284
31. https://d3.harvard.edu/platform-digit/submission/relume-web-designers-get-a-massive-productivity-boost-in-the-no-code-generative-ai-era/
32. https://support.google.com/youtube/answer/1722171?hl=en

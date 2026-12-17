---
type: creator-intel
handle: Chase-H-AI
name: Chase AI
channel_id: UCoy6cTJ7Tg0dqS-DI-_REsA
youtube: https://www.youtube.com/@Chase-H-AI
x: "not found on channel page (no candidate)"
read: 2026-12-15
videos_read: 6
---

# Chase AI (@Chase-H-AI)

**Who:** YouTube creator who teaches Claude Code and agent tooling to non-engineers; says he has spent hundreds of hours in Claude (his own statement, UNVERIFIED).
**Focus:** Claude Code basics, skills, open-source repos for design and research.
**Useful for Synthex:** Medium. Concrete skill and repo lists a marketing agency can pull in (social research skill, design repos), but the beginner material is generic.

## Videos read
| Date | Title | URL | Read via |
|---|---|---|---|
| 2026-12 (exact date not captured) | I Will Make You a Top 1% Claude User in 10 Minutes | https://www.youtube.com/watch?v=-g_mz75HR7o | Exa crawl at 60,000 chars, full transcript |
| 2026-12 (not captured) | Claude Can Finally Scrape Social Media With This Skill | https://www.youtube.com/watch?v=kNdxa1iu-pM | Exa crawl at 60,000 chars, full transcript (short video) |
| 2026-12 (not captured) | 5 Repos That Turn Claude Into a Design Genius | https://www.youtube.com/watch?v=PtCDQusJCyc | Exa crawl at 60,000 chars, full transcript (short video) |
| 2026-12-07 | The #1 Claude Video Editing Workflow Just Dropped | https://www.youtube.com/watch?v=EYzW3slyG24 | Exa crawl at 60000-char limit, full transcript (about 24k chars) |
| 2026-12-14 | GPT 6.3 Astra + C++ = Disgustingly Good AI Videos | https://www.youtube.com/watch?v=ezoixH2YtUQ | Exa crawl 2026-12-15, full transcript (about 18k chars, 14:07 video) |
| 2026-12-12 | 10 Ways You're Making Claude Code Worse (According to Anthropic) | https://www.youtube.com/watch?v=YqFgQoJkxuE | Exa crawl 2026-12-15, full transcript (short, 2:59 video) |

## Practices worth copying
Timestamps are rough, by position in the transcript (the crawl carries no time codes).
| # | Practice | Video (URL + rough timestamp) | Fits which project |
|---|---|---|---|
| 1 | Three-part prompt: goal, context, questions. Always end major prompts by telling the model to ask clarifying questions before it starts. | -g_mz75HR7o, ~2:00-4:00 (prompting section) | Synthex, Unite-Group |
| 2 | Wrap repeatable jobs (e.g. daily inbox brief plus draft replies) in a skill so output is guard-railed instead of re-prompted each day. | -g_mz75HR7o, ~4:30-5:30 (skills section) | Synthex, RestoreAssist |
| 2a | Skill extraction: talk to Claude by voice for 10-15 minutes about everything you do daily and weekly, then ask which skills it could create; turn those into scheduled tasks that run at a fixed time (e.g. a 7am report). | -g_mz75HR7o, ~5:30-6:30 | Synthex (agent job inventory), Unite-Group |
| 2b | Ask the agent itself to find connectors, MCPs or CLIs that suit the current task, then install them. | -g_mz75HR7o, ~6:30-7:30 (CLI/MCP section) | All projects |
| 2c | Verification by independent agents: spin up a second fresh-context session of the same model to review a deliverable, or call a different vendor's model (needs that vendor's subscription), optionally multi-round with a shared markdown file. | -g_mz75HR7o, ~8:00-9:00 (advanced section) | Unite-Group (matches the non-builder review gate) |
| 2d | Replace paid apps with self-built ones: he describes an own "agentic OS" dashboard of social metrics working with Claude Code and Codex, plus an AI video editor inside Claude. | -g_mz75HR7o, ~9:00-10:00 | Synthex (internal marketing dashboard), business-card films |
| 3 | Social-proof research skill ("Last 30 Days"): searches Reddit, X, TikTok and ranks by votes, to see what real people say about a topic. Free, open source. | kNdxa1iu-pM, whole video (~1 min) | Synthex (audience and topic research), CARSI |
| 4 | Design-quality stack to avoid generic AI look: React Bits components via a shadcn MCP, a site-clone skill, an awards-style site skill with a "jury" skill that grades and forces rewrites, Hallmark templates, an "awesome design" repo of deconstructed design languages. | PtCDQusJCyc, whole video (~1 min) | Synthex (landing pages), business-card films, CARSI |
| 5 | Grader-loop pattern: a second skill scores the output and triggers a rewrite until it passes. | PtCDQusJCyc, "awards and jury" item | Synthex (content QA) |
| 6 | Staged video pipeline (setup, rough cut, storyboard, edit, sound, render) so each creative choice is fixed at the cheapest stage; lock timing on audio before any graphics exist | EYzW3slyG24, overview, first third | Synthex, CARSI |
| 7 | Storyboard as still frames per beat, built in parallel with the rough cut; fix looks per beat before any frames are rendered | EYzW3slyG24, storyboard section | Synthex, CARSI |
| 8 | Render every beat as its own clip so a change re-renders one beat, not the whole video | EYzW3slyG24, edit section | Synthex |
| 9 | A fresh sub-agent that did not build the edit checks the rendered frames before the human sees them | EYzW3slyG24, edit section | Synthex |
| 10 | Review in a browser player with a beat timeline; leave timed notes, then tell the agent to apply them in one batch | EYzW3slyG24, edit section | Synthex |
| 11 | Use a curated library of sound effects (an open repo), trimmed to 10 to 15 approved sounds via an audition player, rather than agent-generated sound | EYzW3slyG24, sound design section | Synthex, CARSI |
| 12 | Ask the agent to check the machine's hardware and research the best render path before a long render; save the approved look as a template and upgrade it each run | EYzW3slyG24, render and closing sections | Synthex |
| 13 | Cheapest-stage-first video: shot list in a table, then a rough low-detail "gray box" motion guide, then reference images, then the video-model prompt; make every change at the earliest stage because text is cheaper than render. Repeats #6 for staging; adds the rough-guide idea | ezoixH2YtUQ, steps 1 to 4 (about 4 to 10 min) | Synthex, CARSI |
| 14 | Draft low, finish high: generate a low-resolution draft first, fix only the bad shots, regenerate just those and stitch them back with a free tool, then upgrade resolution | ezoixH2YtUQ, step 5 (about 10 to 12 min) | Synthex |
| 15 | Tell the video model to treat the rough guide as framing, cut, scale and timing only, not to copy it frame by frame; give audio its own instructions because the guide does not carry sound | ezoixH2YtUQ, step 4 | Synthex |
| 16 | Timed bake-off: run the same brief and the same edit round through three build routes and log time and estimated cost for each, then keep the cheapest | ezoixH2YtUQ, opening | Synthex (tool choice) |
| 17 | Prompt audit: give the model a goal and a picture of success, not a script of every step; drop rules whose reasons no longer hold; do not force sub-agents, add a reviewer to every step, or add "double-check" and "think step by step" lines; do not use severity words to raise effort (use the effort setting); tell it the time, usage or token budget and make the budget realistic. Run the built-in prompt audit command to find these | YqFgQoJkxuE, whole video | Synthex, all projects (CLAUDE.md and skill review) |
| 18 | Give agents broad general tools (version control and a database) instead of narrow purpose-built ones once the model is strong enough | YqFgQoJkxuE, opening | Synthex (routine design) |

## Tools, models and MCPs named
| Name | What they use it for | Claim tag |
|---|---|---|
| Claude plans $20 / $100 / $200 a month | He recommends starting on the $100 plan | VERIFIED that these tiers exist (https://claude.com/pricing: Pro $20 monthly, Max $100, Ultra $200); his advice on which to pick is opinion |
| Claude Code desktop app | Main working environment | UNVERIFIED |
| "Opus 5.5" at medium effort as daily driver; "Fable" for harder tasks | Model choice rule of thumb | UNVERIFIED (Fable is listed on the pricing page, but his model guidance is not checked) |
| Last 30 Days skill | Social research (Reddit, X, TikTok) | UNVERIFIED (repo not opened; star count of 78,000 is his claim) |
| React Bits, shadcn MCP, site-clone, awards, jury, Hallmark, awesome-design repos | Design stack | UNVERIFIED |
| Claude Code desktop app with built-in browser pane | Native video-edit player, no outside MCP | UNVERIFIED (creator statement) |
| Hyperframes | Code-driven motion graphics engine; has a public catalogue of effects | UNVERIFIED (creator statement) |
| Faster Whisper, Playwright, FFmpeg | Word-timed transcripts, screenshot checks, cutting and joining | UNVERIFIED (creator statement) |
| Earshot (open sound-effect repo) | Sound library for edits | UNVERIFIED (creator statement) |
| Chase AI Plus / master class (48 modules) | His paid course | UNVERIFIED, sponsor claim (own product) |
| GPT-6.3 Astra (OpenAI), Codex | Builds the C++ renderer and runs the video workflow; used on Fast mode | UNVERIFIED (creator statement) |
| C++ starter kit (his GitHub repo cpp-motion-guide) | Lightweight 3D rough-guide renderer | UNVERIFIED (repo not opened) |
| Higgsfield and its MCP | Video and image model access (he names HappyWan, Seedance) | UNVERIFIED, sponsor claim (affiliate link in description, up to 75 percent off) |
| HappyWan, Seedance | AI video generators fed by the rough guide | UNVERIFIED, sponsor-adjacent |
| Nano Banana 3, GPT Images, Seedream | Image models for reference images | UNVERIFIED (creator statement) |
| Blender, Three.js, FFmpeg | Alternative rough-guide routes; stitching clips | UNVERIFIED (creator statement) |
| Antigravity | Alternative host for the workflow | UNVERIFIED (creator statement) |
| Claude Code prompt-audit command (/doctor prompt-audit) | Audits a setup against current model guidance | UNVERIFIED (creator statement; Anthropic article named, not opened) |
| Anthropic article "unhobbling agent harnesses" (claude.dev blog) | Source of the ten habits | UNVERIFIED (vendor page not opened this run) |

## Claims to check
- Last 30 Days has over 78,000 GitHub stars and is free: UNVERIFIED.
- React Bits has over 200 animated components: UNVERIFIED.
- Hundreds of hours of personal use: UNVERIFIED.
- Skill descriptions come from the video; he gates the full guide behind a comment keyword (lead capture), not checked.
- "Edited over 100 videos in the last month" with this workflow: UNVERIFIED, self-reported. His exact skill and templates are paid (Chase AI Plus).
- Claude Code desktop app has a native video-editor pane needing no outside MCP: UNVERIFIED.
- C++ route against Blender: 10m 16s and 6.07 dollars against 16m 30s and 12.86 dollars; Three.js 14m 27s and 9.45 dollars; 38 percent faster and 53 percent cheaper than Blender; C++ build with Astra 81 percent faster and 46 percent cheaper than with Opus 5.5. The renderer was built before the clock started; video generation credits excluded. All UNVERIFIED, one run, self-reported.
- Fable 5.2 is far costlier and slower than Astra and uses about half of Claude usage allowance; his usage "barely drops" on the $100 plan: UNVERIFIED.
- Anthropic guidance claims (from a short video, source article not opened): prompt cut of 80 percent in Claude's own system prompt with no drop; forced sub-agents +55 percent cost; reviewer on every step +89 percent; "double-check" +23 percent; 6K versus 40K token budget changes results (the description adds 41 percent against 100 percent resolved); Fermat's last theorem formalised twice with Fable 5.1 then 5.2: all UNVERIFIED second-hand.

## Not adopted
- Beginner install and plan-choosing advice: Unite-Group already runs Claude Code.
- Site-clone skill: copying other sites raises rights and brand questions for client work.
- His paid Claude Code masterclass (48+ modules, per his pitch): sales pitch, not evidence.
- Comment-to-get-link funnel: his own marketing tactic, not something to copy into agent behaviour.
- Recolouring one video into five Instagram trial reels so they pass the similar-content filter: not adopted; it works around a platform control.
- ezoixH2YtUQ: AI-generated reference images and AI-generated film clips as brand or client visuals: not adopted (real-images-only rule). The workflow is a method reference only; his Higgsfield affiliate link and paid course are promotion.
- Paid master class and templates: not needed; the method is described in the practices above.

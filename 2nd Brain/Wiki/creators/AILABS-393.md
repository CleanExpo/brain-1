---
type: creator-intel
handle: AILABS-393
name: AI LABS
channel_id: UCelfWQr9sXVMTvBzviPGlFw
youtube: https://www.youtube.com/@AILABS-393
x: none found (no candidate on channel page)
read: 2026-12-15
videos_read: 5
---

# AI LABS (@AILABS-393)

**Who:** Describes itself in the videos as a software company running this channel. UNVERIFIED beyond that.
**Focus:** Claude Code and Codex workflows, agent setup, AI-built website design.
**Useful for Synthex:** High. Agent-cost and design-quality material applies directly to running an internal marketing agent fleet and to brand-consistent output.

## Videos read
| Date | Title | URL | Read via |
|---|---|---|---|
| 2026-12-02 (channel latest) | Stripe's Designer Revealed How To Actually Design Using Claude Code | https://www.youtube.com/watch?v=lF2SJeaDHFI | Exa crawl at maxCharacters 60000, full transcript (sponsor segment: Test Sprite) |
| not captured | Anthropic Says You Don't Need Agents Anymore (Do This Now) | https://www.youtube.com/watch?v=c23zV72oegc | Exa crawl at 60000, full transcript (sponsor segment: Stape) |
| not captured | 3 Insane Ways To Actually Build Beautiful Websites Using Codex | https://www.youtube.com/watch?v=GWbUQIov-dU | Exa crawl at 60000, full transcript (creator says it is partnered with OpenAI) |
| 2026-12-08 | Google's New Way Of Using Claude Code Is Actually Insane | https://www.youtube.com/watch?v=X1M1ceOcGjs | Exa crawl at 60000-char limit, full transcript (about 16k chars; sponsor segment: Webshare) |
| 2026-12-13 | Insane GitHub Repos You Need To Use Right Now | https://www.youtube.com/watch?v=qFO7XklwjQ4 | Exa crawl 2026-12-15, full transcript (about 20k chars, 14:05; sponsor segment: Vayne.io) |

## Practices worth copying
| # | Practice | Video (URL + rough timestamp) | Fits which project |
|---|---|---|---|
| 1 | Write a one-page "point of view" (who the product is to users, what it must never become) into CLAUDE.md so agents check it instead of guessing; or have Claude interview you one question at a time and write it | lF2SJeaDHFI, step 1 | Synthex (brand voice rules), all |
| 2 | Defeat "zombie UI": models default to the most common training-data design and polish hides weak thinking, so a human taste standard must be written down and used to grade | lF2SJeaDHFI, intro and step 1 | Synthex, CARSI, RestoreAssist |
| 3 | A "vision" skill that reads project history, drafts a vision, then asks hard "what if" feature questions before building | lF2SJeaDHFI, step 1 | Unite-Group |
| 4 | Prefer one well-set-up main agent over chains of subagents: each subagent re-reads files and uses its own usage; handoffs lose detail ("telephone"); custom agents sprawl and get mis-picked; one customer reportedly saw a single agent run about twice as fast | c23zV72oegc, first half | Synthex agent fleet |
| 5 | Test each custom agent for whether it earns its keep; keep descriptions short and merge near-duplicates | c23zV72oegc, "agent sprawl" section | Synthex agent fleet |
| 7 | Click-through prototype skill: build one clickable prototype of all page types and flows, review it with a background subagent, then build real pages by copying from it so new pages never drift from the design; add new page types to the prototype first | lF2SJeaDHFI, step 2 | Synthex, CARSI, RestoreAssist |
| 8 | Fresh-eyes tester: a subagent blocked from reading code runs the app in a browser as a first-time user on a temporary database, reports dead ends by severity; run once per user type and track key paths red/yellow/green | lF2SJeaDHFI, step 3 | RestoreAssist, CARSI |
| 9 | Worst-case data pass: fill every screen with messy data (very long names, thousands of rows) using a "break UI" skill and a normal/bad toggle | lF2SJeaDHFI, step 3 | RestoreAssist |
| 10 | Tune by eye: have the agent build a slider tool for the few values you keep changing (blur, grain, motion), then copy back chosen values, rather than prompting "make it softer" | lF2SJeaDHFI, step 4 | Synthex, business-card films |
| 11 | Split subagents only when (a) main context is overloaded, (b) parallel independent jobs, (c) tool or instruction clashes; split by area of the app, not by task type; merge tightly coupled pairs; keep reviewer separate | c23zV72oegc, middle | Synthex agent fleet |
| 12 | Give each subagent only the one skill it needs, leave project rules out if unneeded, use a cheaper model for simple jobs, and use a fork when the job needs the main session's context | c23zV72oegc, middle | Synthex agent fleet |
| 13 | Hard rules via permission deny rules or hooks for irreversible actions (deleting work, leaking secrets); CLAUDE.md is only guidance. Test: could you undo it? | c23zV72oegc, late | Unite-Group (matches our existing safety envelope) |
| 14 | Before and after any workflow change, run the same 10 tasks several times and compare; audit skills for cost and non-use (a skill-doctor command and a prompt-audit command are named) and trim CLAUDE.md lines the model would infer anyway | c23zV72oegc, late | Synthex |
| 15 | Screen-recording a reference site and rebuilding its motion (not its look) with a reanimation skill, then swapping in your own generated objects (our image-generation rules would apply: owned references only) | GWbUQIov-dU, method 3 | Synthex (with real-images-only caveat) |
| 6 | Motion-video-to-landing-page: have an agent render a code-made motion video, extract frames with FFMPEG, find the one "carrying idea", then build a scroll-driven page with a marketing surface (motion) and an information surface (clarity), ending on a quote-request conversion step | GWbUQIov-dU, method 1 | Synthex landing pages, business-card films |
| 7 | Front-end design skill rules: one coherent look derived from the business, banned stock patterns, and a mandatory screenshot self-check at laptop and phone size before the page counts as done (one SKILL.md file, installed per project) | X1M1ceOcGjs, first third | Synthex, CARSI, RestoreAssist |
| 8 | Modern-web-guidance skill: the agent searches a bundled set of 200+ browser-vendor guides by keyword, applies and then checks against them; add two lines to CLAUDE.md or AGENTS.md telling it to consult the skill, since it was used in 1 of 3 runs without them and 3 of 3 with them | X1M1ceOcGjs, middle | Synthex, CARSI, RestoreAssist |
| 9 | Use the browser dev-tools MCP for measured page speed (aim: main content in about 2.5 s) with throttling, instead of a screenshot-only check | X1M1ceOcGjs, second half | Synthex, CARSI, RestoreAssist |
| 10 | Extract a design file from an existing site (real colours, fonts, spacing; unknowns marked unknown) and lint it before building from it | X1M1ceOcGjs, final section | Synthex (client brand pages we are allowed to copy from, with rights) |
| 16 | Run noisy commands outside the agent's context: a plugin runs the command, saves the full output locally and returns only the part asked for; later questions search the saved output and a short work note survives compaction | qFO7XklwjQ4, 0:47 (about 6%) | Synthex, all (fits our context ceiling) |
| 17 | AI-writing cleanup pass on page text using a published list of AI-writing patterns (26 named), with a check that the rewrite still says everything the original did; optional match to your own sample voice | qFO7XklwjQ4, 1:22 (about 10%) | Synthex (internal copy drafts), CARSI |
| 18 | Persona testers across devices: several browser agents each play a visitor type (hurried user on an old phone, non-native speaker, desktop), then one report with biggest problems first and screenshots; steps are saved so the check can be replayed later without model usage | qFO7XklwjQ4, 6:48 (about 48%) | Synthex, CARSI, RestoreAssist |
| 19 | AI-search visibility audit: write the questions customers would ask, ask each in a fresh chat, check whether the brand is mentioned and whether anything stated is wrong (such as price), check AI crawlers can read the site, compare with who gets picked instead, then rank fixes; paste packs let a human run the same questions in other chat tools | qFO7XklwjQ4, 9:43 (about 69%) | Synthex (AI search visibility for our brands) |
| 20 | Requirement traceability: copy the request word for word, number each sentence, build, then a separate checker that never saw the plan tries each sentence and marks done, partly done or missing; cost and time estimate shown before the build | qFO7XklwjQ4, 11:12 (about 80%) | Synthex, Unite-Group |
| 21 | Keep a plain-English map of every page and feature with a change board of what the agent changed and why, updating only changed parts | qFO7XklwjQ4, 8:38 (about 61%) | RestoreAssist, Unite-Group |

## Tools, models and MCPs named
| Name | What they use it for | Claim tag |
|---|---|---|
| Claude Code subagents | Delegated work; each costs its own usage | VERIFIED: https://code.claude.com/docs/en/sub-agents (page says subagents send own requests counting toward same usage limits; warns when descriptions exceed 15,000 tokens) |
| Codex | Website building (sponsored context) | UNVERIFIED |
| FFMPEG | Convert video to frames for the model to read | UNVERIFIED |
| "Take One" video skill | Code-made motion videos | UNVERIFIED |
| Stape GTM / GA4 / Google Ads MCP servers | Tag Manager and analytics from Claude (sponsor segment) | UNVERIFIED, sponsor claim |
| Gemini front-end design skill (Google repo; also a deep-research skill) | Design rules for agents | UNVERIFIED (creator statement) |
| Modern Web Guidance skill (Chrome team, with Edge and Firefox input) | 200+ web build guides | UNVERIFIED (creator statement) |
| Chrome DevTools MCP | Agent-driven performance measurement | UNVERIFIED (creator statement) |
| extractdesign.md skill and design.md lint | Copy a site's look into a design file | UNVERIFIED (creator statement) |
| Webshare proxies | Rotating proxies for scraping agents (code AI Labs 20) | UNVERIFIED, sponsor claim |
| context-mode (github.com/mksglu/context-mode) | Keeps command output out of agent context; stats, doctor, upgrade commands | UNVERIFIED (creator statement; repo not opened) |
| humanizer (github.com/blader/humanizer) | Rewrites AI-sounding text | UNVERIFIED (creator statement) |
| ego-lite (github.com/citrolabs/ego-lite) | Agent browser that copies logins and works in its own space | UNVERIFIED (creator statement) |
| web-agent-testers (github.com/pierridotite/web-agent-testers) | Seven persona testers, combined report | UNVERIFIED (creator statement) |
| floorplan (github.com/haydenschmitty/floorplan) | App map and change board | UNVERIFIED (creator statement) |
| OpenAEO (github.com/wespreadjam/openaeo) | Checks whether AI chats recommend an app | UNVERIFIED (creator statement) |
| briefproof (github.com/dmitribogatenkov/briefproof) | Sentence-by-sentence build checker | UNVERIFIED (creator statement) |
| Vayne.io (LinkedIn and Sales Navigator data, MCP server, work-email finder) | Lead lists | UNVERIFIED, sponsor claim |
| Autometa | The channel owner's own software-build service | UNVERIFIED, sponsor claim (own promotion) |

## Claims to check
- Stripe head of design Katie Dill gave the talk and described "zombie UI": UNVERIFIED (second-hand).
- Anthropic published a comparison of agent setups across companies with the "one main agent" recommendation: UNVERIFIED, source article not opened.
- Single agent about twice as fast as a multi-agent setup: UNVERIFIED.
- "A team of three can now do what took about 30": UNVERIFIED.
- Stape pricing "from $17 a month": UNVERIFIED sponsor claim.
- Google's own tests: Claude Code got details right 54% of the time without the modern-web-guidance skill and 94% with it (stated as run on "Opus 5.5"); a developer expert saw the skill used 1 of 3 runs without CLAUDE.md lines and 3 of 3 with them: all UNVERIFIED.
- Main content in about 2.5 seconds as Google's target for a good page: UNVERIFIED here. Webshare 20% code: UNVERIFIED sponsor claim.
- qFO7XklwjQ4: context-mode "hit number one on GitHub trending" and cut a 619 KB output to 457 bytes (99.9%); floorplan "number two on trending"; humanizer "top trending": all UNVERIFIED creator statements, repos not opened.
- qFO7XklwjQ4: Vayne.io claims to find work emails and pull live Sales Navigator profiles: UNVERIFIED sponsor claim.
- His own tests found the Google design skill made sites look alike (large central headline, same font); he sells a modified version in his paid community.

## Not adopted
- Sponsor segments (Stape, Test Sprite, OpenAI partnership) and the AI Labs Pro community pitch: advertising, treat as non-neutral. Test Sprite claim (test standard from a PRD that the agent cannot edit) is a sound idea but vendor-asserted: UNVERIFIED.
- 3D landing pages via Three.js (method 2): not needed for internal marketing output.
- Construction-company demo page: proof of concept only.
- The design skill's step that has the agent generate site pictures with Gemini's image tool: not adopted; Synthex pictures come from the real-photo library. Proxy-rotation sponsor (Webshare) for scraping: not adopted.
- Vayne.io LinkedIn lead scraping and work-email finding (qFO7XklwjQ4 sponsor): privacy and platform-terms risk; not adopted.
- ego-lite copying the user's logins into an agent browser (qFO7XklwjQ4): credential handling is outside agent authority here; not adopted. Installing unreviewed third-party plugins from a list video: review each repo first before any install.

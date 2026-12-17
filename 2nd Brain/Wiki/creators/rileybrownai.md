---
type: creator-intel
handle: rileybrownai
name: Riley Brown
channel_id: UCMcoud_ZW7cfxeIugBflSBw
youtube: https://www.youtube.com/@rileybrownai
x: "rileybrown (candidate, UNVERIFIED: link on channel page, name matches)"
read: 2026-12-15
videos_read: 5
---

# Riley Brown (@rileybrownai)

**Who:** AI content creator who says he runs most of his business by messaging agents (his own words in the videos); anything further is UNVERIFIED.
**Focus:** Agent-run business, video made by agents, agent tooling.
**Useful for Synthex:** Medium-High. Cross-model video critique and "responsibilities for agents" map straight onto Synthex routines.

## Videos read
| Date | Title | URL | Read via |
|---|---|---|---|
| 2026-12-02 | How Smart People Will Use AI in 2027 | https://www.youtube.com/watch?v=bkPkPmwCaU0 | Prior ingest: ..\model-intel\wiki\riley-brown-smart-people-ai-2027-ingest.md (full transcript read there; not re-crawled) |
| 2026-12 (exact date not in extract) | Gemini for business is agentic (#GoogleCloudPartner, sponsored) | https://www.youtube.com/watch?v=S7Ar2X7iVDE | Exa crawl at 60000-char limit, full transcript (short, Arabic) |
| 2026-12 (exact date not in extract) | My AI Agent Can Log In Without Seeing My Password (sponsored by 1Password) | https://www.youtube.com/watch?v=UzEKDRBFUOM | Exa crawl at 60000-char limit, full transcript (short) |
| 2026-12-09 | Gemini 4 Neon Changed His Company in a Week | https://www.youtube.com/watch?v=VwKJVavqmqA | Exa crawl at 60000-char limit, partial (about 40k chars; the tool returns at most 40,000 bytes per call, so the last part of the interview was cut off) |
| 2026-12-12 | I Spent 100 Hours Using GPT-6.3 Astra (This is AGI) | https://www.youtube.com/watch?v=-V4VI0UIfO0 | Exa crawl 2026-12-15, full transcript (about 18k chars, 20:25 video) |

## Practices worth copying
| # | Practice | Video (URL + rough section) | Fits |
|---|---|---|---|
| 1 | Cross-model video critic loop: Claude builds the video in code, Gemini 4 Neon watches/listens and returns timed fixes, loop until both agree | bkPkPmwCaU0, "Make AI check AI" section (see wiki row 6) | Synthex |
| 2 | "ROCKETS" responsibilities: write each agent routine as Responsibility, Operations/scope, Cadence/triggers, Key result, Engagement, Term, Status in one shared list | bkPkPmwCaU0, "agents as employees" section (wiki row 8) | Synthex, Unite-Group |
| 3 | One shared "content factory" (files + skills + systems) that every team member's agent reads; improve it once and everyone benefits; admin controls who sees which skills (editors get editing skills, finance restricted) | S7Ar2X7iVDE, middle section | Synthex |
| 4 | Approval-gated credential handoff: agent hits a login screen, asks the password manager, human taps approve on phone, agent never sees the password or 2FA code; approvals expire after 30 days | UzEKDRBFUOM, whole video | Synthex, RestoreAssist ops |
| 5 | Daily self-built feed (X bot plus Exa podcast search) to feed research | bkPkPmwCaU0 (wiki row 7) | Synthex |
| 6 | Morning routine: niche social media scraped and summarised, every inbound email pre-drafted, contracts tracked until paid | UzEKDRBFUOM, opening | Synthex, Unite-Group |
| 7 | A model that works silently can be told to "communicate intermediate progress" so the operator sees what it is doing | VwKJVavqmqA, guest talk, middle | Synthex |
| 8 | Pick one measurable goal and let agents loop on it (his guest ran nine rounds of autonomous optimisation) instead of prompt, wait, prompt; a "meta harness" builds the loop for you | VwKJVavqmqA, guest talk, middle | Synthex (campaign metrics), Unite-Group |
| 9 | Agent-to-agent hand-off: one agent spots a bug, another fixes and ships it when set criteria are met. Our version stays draft-only; merge and release remain Phill's | VwKJVavqmqA, guest talk, late middle | none (release authority stays human) |
| 10 | Voice-driven inbox triage: tell the agent bluntly to list 10 archivable emails or 5 urgent ones; the agent writes the polite wording | VwKJVavqmqA, second half | Synthex, Unite-Group (draft only, never send) |
| 11 | Editing video as code, headless, rather than through an editing-app MCP; he says models do better this way | VwKJVavqmqA, near the end | Synthex |
| 12 | Versioned video review: every cut is stored as a numbered version with the prompt that made it; the human leaves timed comments in a player, then one prompt tells the agent to resolve all comments and produce the next version. The agent also reports independent audio-review scores and flags what still needs a human ear | -V4VI0UIfO0, opening to about 5 min | Synthex, CARSI |
| 13 | Watch-then-judge edit loop: the edit step is followed by a "watch the video" step, a pass/fail evaluation, and a return to editing on fail; the loop runs as long as the token budget allows. Needs a model that takes video and sound together | -V4VI0UIfO0, about 6 to 8 min | Synthex (repeats #1 in spirit; adds the explicit pass/fail gate and spend cap) |
| 14 | Session manager: a personal always-on agent starts and supervises several coding-agent sessions at once (one drafts a redesign PR with screenshots, one writes a short-form script, one cuts clips) and returns links to each thread; risky steps wait for approval | -V4VI0UIfO0, about 16 to 19 min | Synthex (routine fan-out; our version stays draft-only) |
| 15 | Render heavy 3D (Blender Cycles) on a rented GPU through an agent skill instead of the local machine; keep the asset library as game or video parts | -V4VI0UIfO0, about 8 to 11 min | none for now (needs 3D work and spend approval; RunPod already listed) |
| 16 | Ask the agent for something beyond your known ability to find where its limit is ("increase your ambition") | -V4VI0UIfO0, closing | none (mindset, no concrete method) |

## Tools, models and MCPs named
| Name | What they use it for | Claim tag |
|---|---|---|
| Claude Code, Opus 5.5 | Video editing in code | UNVERIFIED (existence checked in wiki) |
| Gemini 4 Neon | Watches and listens to video | VERIFIED in wiki: https://aistudio.google.com/docs/models/gemini-4-neon (opened in earlier task, not this one; treat as UNVERIFIED here) |
| RunPod MCP | Rent GPUs | VERIFIED this task: https://docs.runpod.io/get-started/mcp-servers (page exists, hosted MCP at mcp.runpod.io) |
| Exa podcast search | Episode search | VERIFIED in part this task: https://exa.ai/docs/changelog lists podcasts in index coverage; "3.2M transcripts" figure UNVERIFIED here |
| 1Password for the Grok bot | Approval-gated logins | UNVERIFIED (sponsor; vendor page not opened) |
| Gemini (Google Cloud agent) | Shared team agent across Docs/Sheets/Gmail | UNVERIFIED (sponsor; "available when released") |
| Gemini 4 family (Hydrogen smallest, Neon middle, Argon and Carbon large) | Model tiers described by a Google DeepMind guest | UNVERIFIED (creator and guest statement) |
| Antigravity, AI Studio, Gemini app "tasks" | Surfaces for the Gemini models, in order of task complexity | UNVERIFIED (guest statement) |
| Paseo (open-source agent client with mobile app) | Switch between models and harnesses, remote sessions | UNVERIFIED (guest statement) |
| Nano Banana 3 | Image model said to release the next day | UNVERIFIED (statement near the end, past the cut-off) |
| GPT-6.3 Astra (OpenAI) | Main model in the video: video editing, 3D, games, apps; picked in the ChatGPT app model selector, run at extra high effort | UNVERIFIED (creator statement; vendor page not opened) |
| Codex app, GPT sites ("@sites"), ChatGPT "dot" 24/7 agent | Build and publish games and landing pages; the always-on agent starts and manages Codex sessions on his own computer | UNVERIFIED (creator statement) |
| v2.video (his own product) | Stores every version of a video with its prompt, comments, free to use | UNVERIFIED, own-product promotion |
| DaVinci Resolve and Premiere Pro MCPs | Agent edits inside a traditional editor | UNVERIFIED (creator statement) |
| Blender driven by Codex; RunPod skill | 3D models and renders on rented GPU; he says RunPod is not sponsored | UNVERIFIED (creator statement) |

## Claims to check
- Gemini 4 Neon is "best AI model in the world": UNVERIFIED, sponsor video.
- 1Password approvals expire after 30 days: UNVERIFIED.
- Google Cloud Gemini agent integrates with Docs, Sheets, Slides, Gmail and lets admins pick allowed skills: UNVERIFIED.
- Gemini 4 Neon moved a five-person inference company's work "within a week"; one guest's GPU-kernel and 5x speed-up results; "model of the year": all UNVERIFIED, one guest's testimony, not benchmarked by us.
- Guest suspicion that another lab withholds a stronger internal model: UNVERIFIED speculation, the Google guest declined to comment. Do not rely on it.
- GPT-6.3 Astra is "the best AI model ever released" and the first OpenAI model with native video and sound understanding; he used it a week with early access and spent "thousands of dollars": all UNVERIFIED creator statements.
- Edit of one intro took 14 minutes at extra high effort; version 2 audio reviews scored 9.1 and 9.2 of 10: UNVERIFIED, self-reported.
- A historically accurate Blender render of a bathhouse destroyed in 1966, and a game made in three prompts: both second-hand examples from other people: UNVERIFIED.
- A one-prompt mobile app for v2.video to be submitted to App Store review next week: UNVERIFIED.
- Gemini 4 tier names and positions (Hydrogen, Neon, Argon, Carbon), Antigravity remote and mobile access "coming soon": UNVERIFIED.

## Not adopted
- Hardware hacking, giving software away, games as lead magnets: not an internal marketing agency's work.
- Two of three videos are paid sponsorships; treat product claims as marketing.
- Agents that deploy to production on their own once criteria pass: not adopted; merge and release stay with Phill. Nano Banana 3 and other AI image generation: not adopted, Synthex uses real images only.
- GPT-6.3 Astra video (-V4VI0UIfO0): AI-made B-roll and Blender scenes as brand visuals, one-prompt games and apps pushed live through GPT sites, and an always-on agent with permanent control of his computer: not adopted (real-images-only rule, release gates, and standing computer access is outside the safety envelope). Hype framing ("this is AGI") and his own v2.video and newsletter promotion are marketing, not evidence.

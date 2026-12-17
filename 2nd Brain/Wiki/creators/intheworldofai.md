---
type: creator-intel
handle: intheworldofai
name: WorldofAI
channel_id: UC2WmuBuFq6gL08QYG-JjXKw
youtube: https://www.youtube.com/@intheworldofai
x: "intheworldofai (candidate, UNVERIFIED; matches channel name). Other candidates Woaibench, atomic_chat_hq, gmi_cloud look like sponsor or project accounts."
read: 2026-12-15
videos_read: 5
---

# WorldofAI (@intheworldofai)

**Who:** Daily AI news channel; all three videos are long "AI NEWS" roundups with sponsor reads (Miro, GoHighLevel, Dex).
**Focus:** Model leaks, releases, benchmarks, coding-agent feature news.
**Useful for Synthex:** Low to Medium. Mostly rumour and release tracking; a few Claude Code and Antigravity feature items and sponsor-demo workflows are usable.

Coverage: all three crawled at 60,000 characters and read in full (about 22k, 26k, 32k characters). Auto-captions garble some names.

## Videos read
| Date | Title | URL | Read via |
|---|---|---|---|
| not in crawl | Gemini 5 Preview HUGE Leak, MiniMax M4, NEW Claude Opus & Sonnet Next Checkpoint | https://www.youtube.com/watch?v=LZspKhOyqCM | Exa crawl, full transcript |
| not in crawl | 8 NEW Gemini Models Incoming, Amazon Ergo, Claude Sonnet 5.6 | https://www.youtube.com/watch?v=qDBTP5VFO9o | Exa crawl, full transcript |
| not in crawl | Claude 6 DELAYED, Qwen 4 35B, Grok 4.8, Opus 5.6 Nerf | https://www.youtube.com/watch?v=ZlJ_oq47eXg | Exa crawl, full transcript |
| 2026-12-09 | Claude Opera 5.6 LEAK? GPT-6.3 Astra Incoming, Nano Banana 3 & Gemini 4 Krypton! AI NEWS | https://www.youtube.com/watch?v=Ha6MDD5Bl10 | Exa crawl at 60000-char limit, partial (about 14k of 29.6k chars read; remainder is more news) |
| 2026-12-14 | Gemini 4 Krypton Will Be HUGE! GPT-6.5 Astra LEAKED?! Claude Opus Next & DeepSeek V5! AI NEWS | https://www.youtube.com/watch?v=fpUuCtIBUW0 | Exa crawl 2026-12-15, full transcript (about 33k chars, 33:04; sponsor segment: Printify) |

## Practices worth copying
| # | Practice | Video (URL + rough timestamp) | Fits which project |
|---|---|---|---|
| 1 | Shared-board agent planning (sponsor demo): agent writes the plan as editable diagrams and docs on a team board via MCP, team comments, then a coding agent reads the board and comments as context to build. | LZspKhOyqCM, 12-18% | Synthex (campaign planning), Unite-Group |
| 2 | Planner/executor model split in Antigravity: strongest model as planner, a cheaper model or Sonnet as executor, set in orchestrator settings. | LZspKhOyqCM, 58-70% | Synthex (cost routing) |
| 3 | One-shot build with sub-agents at extra-high effort, then a second prompt to add a feature (multiplayer) rather than one giant prompt. | LZspKhOyqCM 30-47%; qDBTP5VFO9o 61-70% | Synthex (landing-page and tool prototypes) |
| 4 | Same-prompt model bake-off recording time, cost and error count, not only benchmark score (PCB design test: about 2x faster, 11x cheaper in the claim). | qDBTP5VFO9o, 22-52% | Synthex (model routing evals) |
| 5 | Call a second agent's headless CLI as a tool or sub-agent from your own agent (Antigravity via ACP). | qDBTP5VFO9o, 5-16% | Unite-Group |
| 6 | Serve docs as markdown plus llms.txt for cheaper agent retrieval. | qDBTP5VFO9o 76-90%; ZlJ_oq47eXg 72-90% | Synthex (our own docs and sites) |
| 7 | Claude Code Projects: split a big task into parallel cloud threads that keep running after the laptop closes (beta, Team/Enterprise). | ZlJ_oq47eXg, 56-72% | Synthex, Unite-Group |
| 8 | Security plugin as a GitHub Action that reviews PRs and can block merges (beta, token-heavy, no subscription auth in Actions). | ZlJ_oq47eXg, 56-72% | Synthex (our repos) |
| 9 | Keep full 1M context in Claude Code with /autocompact 1m or /config (default compaction 400K). | qDBTP5VFO9o, 70-76% | Unite-Group |
| 10 | Missed-call text-back, auto booking, text/email/WhatsApp follow-up and automatic review requests (GoHighLevel sponsor pitch). | qDBTP5VFO9o, 16-22% | Unite-Group client businesses |
| 11 | Draft-only meeting follow-up: connect the agent to notes, Gmail and Slack through an automation MCP so it drafts the email and posts a summary, with a human reviewing drafts before anything is sent | Ha6MDD5Bl10, sponsor segment, about a third in | Synthex, Unite-Group (draft-only, human sends) |
| 12 | Persistent-mode agents: give a goal, let the agent keep working, check in, give feedback and redirect; the agent sleeps only when waiting on something external and updates its task notes before sleeping (reported for ChatGPT and Codex, wanted for Claude and Antigravity) | fpUuCtIBUW0, about 22-25% and 52% | Synthex, Unite-Group |
| 13 | Put a time budget in the prompt: a developer says GPT-6.3 Astra responds to time-based constraints on how long to work on each kind of task | fpUuCtIBUW0, about 80% (xQc segment) | Synthex (agent briefs) |
| 14 | Source-only grounding switch: turn web search off in a notebook tool so answers stay tied to uploaded sources, on when extra context is wanted | fpUuCtIBUW0, 22:14 (about 67%) | CARSI (course source material), Synthex |

## Tools, models and MCPs named
| Name | What they use it for | Claim tag |
|---|---|---|
| Miro MCP server | Agents read and write boards | VERIFIED https://miro.com/ai/mcp/ (page opened this task; says agents create editable diagrams and docs, Claude among connectors) |
| GoHighLevel | CRM, funnels, missed-call text-back | UNVERIFIED (sponsor) |
| Antigravity (ACP, headless CLI, Colab CLI) | Agent harness, sub-agent calls | UNVERIFIED |
| Firecrawl Rust crawler | Open-source fast crawler | UNVERIFIED |
| Amazon "Ergo", Gemini 4/5 family, MiniMax M4, Qwen 4, Step 5, Grok 4.8, Opus/Sonnet 5.5/5.6 checkpoints, Mistral multimodal embed | Models in the news | UNVERIFIED |
| Devin with GPU | Game play-testing | UNVERIFIED |
| Dex | AI talent agent for engineers (sponsor) | UNVERIFIED |
| Zapier MCP | Connects Claude to 9,000+ apps | sponsor claim |
| Printify (print-on-demand to Etsy, Shopify, TikTok Shop) | Side-hustle sponsor segment | UNVERIFIED, sponsor claim |
| WoAI Bench (woaibench.ai), WorldofAI Skool, Patreon | Creator's own benchmark and paid communities | UNVERIFIED, own promotion |
| Gemini 4 Krypton, Neon, Carbon, Argon; Google Antigravity persistent mode and mobile remote app | Google model tiers and agent app | UNVERIFIED (creator statement, leaks) |
| GPT-6.3 Astra, GPT-6.5 Astra (rumoured), Codex persistent mode and sleeping badge | OpenAI model and agent mode | UNVERIFIED (creator statement) |
| Claude Opus Next, Sonnet Next, Fable Next; Claude chat and Claude Code merge; Claude Science | Anthropic items | UNVERIFIED (creator statement, leaks) |
| DeepSeek V5, Grok 4.8 and Grokbot, MiniMax M4 high-speed, Minico M2, Inkling 2 mini base, Hermes desktop app, Gemini Notebooks | Other models and apps in the news | UNVERIFIED (creator statement) |
| TRACE Act (US House bill, 9 December) | Know-your-customer rules for downloading some open models | UNVERIFIED (creator statement) |
| Nano Banana 3 (Google) | Image model with layers and transparent backgrounds | (creator statement) UNVERIFIED |
| Gemini 4 Krypton, GPT 6.3 Astra, GPT Marigold/Saffron, Opus 5.6 / Opera | Unreleased or leaked models | (creator statement) UNVERIFIED |

## Claims to check
- Amazon Ergo: 1.1T MoE, 55B active, $1 per million input and $3 per million output tokens, 74.2% DeepSWE, 400+ tokens per second on Bedrock. UNVERIFIED.
- Anthropic delayed next-model pre-training at least six weeks (November to January), moved 100+ staff, fixed 18,000+ security issues. UNVERIFIED.
- Firecrawl crawler 20x faster, 100 pages in 550 ms. UNVERIFIED.
- Seed TTS 3.0 at $20 per million input characters; Qwen Audio 3.1 about $27.59 per million. UNVERIFIED.
- Google share of OpenRouter spend from about 30% to over 50%. UNVERIFIED.
- GoHighLevel: plans from $97 per month, 7.3 billion leads, 179 million appointments. UNVERIFIED (sponsor).
- Reports that Opus 5.6 checkpoint is slower and less creative. UNVERIFIED.
- Codename Opera seen in a CLI model registry below Mythos 5.2; he guesses it is an Opus 5.6 checkpoint - UNVERIFIED.
- Sonnet 4.6 deprecation date and routing to Sonnet next / Opus next checkpoints - UNVERIFIED.
- Nano Banana 3: 8K upscaling, hex and font control, about 5 cents per edit, based on Gemini 3.8 - UNVERIFIED.
- Zapier MCP in 14-day free trial of Professional plan - UNVERIFIED.
- fpUuCtIBUW0: Gemini 4 Neon processed 4.4 trillion tokens in a week on OpenRouter, up 261%; OpenAI internal red-team tests on a stronger model on 22-24 Nov and 2-7 Dec; GPT-6.5 pushed from December to next year; ECI score 171.8 for GPT-6.3 Astra, about 13.2 points a year for OpenAI versus 32.3 for Anthropic's internal figure. All UNVERIFIED.
- fpUuCtIBUW0: Codex Plus allowance for GPT-6.3 Astra 18-150 messages per 5 hours versus 6-50 before; Minico M2 1.7B parameters, 1.1 GB, about 99 tokens per second; OpenAI 12 maths papers (extended Riemann hypothesis, ABC conjecture claimed). All UNVERIFIED, and the maths claims need expert review.
- fpUuCtIBUW0: TRACE Act would require name, country, employer, verified email and phone before downloading covered models; fines up to 50,000 per violation. UNVERIFIED.
- fpUuCtIBUW0: Printify calculator projection of 140 sweatshirts a day and about 690 dollars a month: UNVERIFIED, sponsor claim (the segment itself calls it a projection).
- fpUuCtIBUW0: Blender WALL-E recreation in 6 hours for 30 dollars of render cost: UNVERIFIED.

## Not adopted
- Rumour and leak tracking as a workflow (he himself flags fake benchmark sets).
- OpenAI funding, IPO odds, stock moves: no operational value.
- GoHighLevel stack replacement and Dex recruiting: sponsor content.
- Nano Banana 3 or any AI-made brand imagery: conflicts with the real-images-only rule.
- Leak and rumour tracking, funding and legislation news: no operational value.
- Printify print-on-demand side hustle (fpUuCtIBUW0 sponsor): outside our businesses.
- Streamer vibe-coding clip, Grokbot finance and restaurant booking, agent doing banking: entertainment or money and credential handling outside agent authority.
- Blender 3D recreation demo: AI-invented visuals, not relevant to real-images-only work.


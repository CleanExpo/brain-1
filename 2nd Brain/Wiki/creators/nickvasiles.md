---
type: creator-intel
handle: nickvasiles
name: Nick Vasilescu
channel_id: UC5tjZ-hUXI4jz5btDsqx04Q
youtube: https://www.youtube.com/@nickvasiles
x: "not found on channel page (no candidate)"
read: 2026-12-15
videos_read: 5
---

# Nick Vasilescu (@nickvasiles)

**Who:** Builder who says he is co-founder of Orgo and in a YC batch (his statements, UNVERIFIED); makes videos recreating well-known AI products with agents.
**Focus:** Cloning agent products, agent swarms on cloud computers, design-first builds, voice-first agents.
**Useful for Synthex:** Medium. The parallel-tester swarm, feature-inventory method and two-model design comparison are reusable; cloning commercial products and invented AI imagery are not.

## Videos read
All three crawled at 60,000 chars (full transcripts, 491 lines in total). Because of size, the transcripts were read by a delegated reader agent that returned a structured extraction; I did not read the raw text myself.
| Date | Title | URL | Read via |
|---|---|---|---|
| 2026-11 (latest video 2026-11-22; exact dates not captured) | I Built Samantha From "Her" (It's Real Now) | https://www.youtube.com/watch?v=1p4VB9uC2_w | Exa crawl, full transcript (via reader agent) |
| 2026-11 | Manus Got Too Expensive... So I Built My Own (Open Source) | https://www.youtube.com/watch?v=HR0N2iWKpSM | Exa crawl, full transcript (via reader agent) |
| 2026-11 | My AI Swarm Reverse Engineered Higgsfield So You Don't Have To | https://www.youtube.com/watch?v=OEqm3w_7ACg | Exa crawl, full transcript (via reader agent) |
| 2026-12-07 | point your coding agent at whatever app you have | https://www.youtube.com/watch?v=ark4AaZNQ5k | Exa crawl at 60000-char limit, description only (about 0.4k chars; a short clip with no transcript returned) |
| 2026-12-14 | I Tested 5 Personal AI Agents So You Don't Have To | https://www.youtube.com/watch?v=0F-RwB1l4pA | Exa crawl 2026-12-15, full transcript (about 13 minutes, not cut) |

## Practices worth copying
Positions are rough fractions of each video.
| # | Practice | Video (URL + rough timestamp) | Fits which project |
|---|---|---|---|
| 1 | Design before code: do the UI in a design tool with an MCP first, feeding references and screenshots, then build. | 1p4VB9uC2_w, ~15-25% in; HR0N2iWKpSM, ~20-40% | Synthex landing pages, RestoreAssist UI |
| 2 | Run two models on the same design brief, compare, give the winner the loser's best screenshots; have each model critique the other's plan and pick the simpler. | 1p4VB9uC2_w, ~45-60% | Synthex (creative QA), Unite-Group |
| 3 | Write a feature inventory of the target product, then a feature-to-component mapping table before building. | HR0N2iWKpSM, ~5-20% and ~45-55% | RestoreAssist (scoping), Synthex |
| 4 | Use the strongest model at maximum effort for the long overnight build; have it ask clarifying questions first and put the spec in the ticket tool. | HR0N2iWKpSM, ~55-65% | Unite-Group |
| 5 | Parallel tester swarm: save a template computer (Claude Code installed, logged in) and clone it about 15 times, one agent per feature or page of a target app; merge the findings into one spec (about 5,500 lines in 25 minutes, his figures). | OEqm3w_7ACg, ~15-25% and ~60% | RestoreAssist (parallel QA), Synthex (audit of our own sites) |
| 6 | The orchestrator's model matters more than the executors'. | OEqm3w_7ACg, ~55% | Synthex agent design |
| 7 | Route image and video models through one gateway rather than separate vendor integrations. | OEqm3w_7ACg, ~20% | Synthex (note: must still follow the real-images-only rule) |
| 8 | AI-generated video as marketing for founders who will not film. | OEqm3w_7ACg, ~10-15% | Synthex, business-card films (idea only; conflicts with Synthex's real-images-only rule if used for brand imagery) |
| 9 | Run the agent on a cloud Linux computer so it keeps going overnight; parallel threads each save a report for the main thread. | 1p4VB9uC2_w, ~70% | All projects |
| 10 | Voice-first agent with generated UI, modelled on a film. | 1p4VB9uC2_w, whole video | RestoreAssist (hands-free field use, idea only) |
| 11 | Design the UI first in a design tool through an MCP, then hand the design to the coding agent to build; test the result with a computer-use agent against the original app. (Short clip; method not shown, only the claim and a cloned-app demo.) | ark4AaZNQ5k, whole clip | Synthex (landing pages), RestoreAssist UI (reinforces practice 1) |
| 12 | Use a consumer personal agent only as the front-end orchestrator; it hands real work to coding-agent command-line tools (Codex, Claude Code, Cursor, others), so the model behind the work can change without changing the front end. | 0F-RwB1l4pA, ~15-35% | Unite-Group (agent harness design) |
| 13 | Give all agents one shared work computer that you own or rent, holding the projects, files and knowledge base, so switching agent or lab does not mean starting over. Vendor-hosted agent computers sleep or get removed to save cost. | 0F-RwB1l4pA, ~30-50% and ~85% | Unite-Group |
| 14 | Keep memory and connectors portable: ask each agent to export its memory, and connect tools once through a connector hub (he names Composio) that the next agent can reuse. | 0F-RwB1l4pA, ~93-98% | Unite-Group, Synthex |
| 15 | Fall back to a second model lane automatically when one runs out of credits (his demo: Claude credits ended, orchestrator switched to Codex). Repeats the lane idea in #9 only loosely. | 0F-RwB1l4pA, ~45% | Unite-Group (note: our rule is subscription lanes only) |

Failure modes shown in the Samantha demo (useful as test cases): invents the user's name, wrongly says Gmail is not connected, screen-switching mismatches voice commands. Higgsfield demo: video generation failed behind a paywall; one agent stopped at a CAPTCHA.

## Tools, models and MCPs named
| Name | What they use it for | Claim tag |
|---|---|---|
| Orgo | Cloud computers for agents; he says he co-founded it | VERIFIED exists as "cloud computers for AI agents" with API, SDK and hosted MCP server (https://www.orgo.ai); co-founder claim UNVERIFIED |
| T3, Paper (design MCP), Cursor, Hermes harness, Fish Audio, Composio, Linear, Supabase, Vercel, Stripe, ElevenLabs, AgentMail, AgentPhone, Wispr Flow, Cua-driver | Build stack across the three videos | UNVERIFIED |
| Higgsfield, Manus | Products being cloned | UNVERIFIED |
| Hermes Agent (open source, successor to OpenClaw per him), GrokBot, Meta Muse, Claude Duet, OpenAI Dot, Meta pendant and Ray-Ban glasses, Orgo cloud computers (his own company; sponsor-style plug), Codex, Claude Code, Antigravity, Cursor and OpenCode CLIs, Composio | Personal agents and orchestration stack compared | UNVERIFIED (creator statement); Orgo plug UNVERIFIED, sponsor claim |
| Paper MCP, computer-use testing; target app named in captions as a "Brock Bot" clone (name may be garbled) | Design-first clone of an existing app | UNVERIFIED (creator statement) |
| "Opus 5.5", "Fable 5.2", Gemini "Neon 4", DeepSeek fallback, Seedance, Veo 3.1, Grok Imagine | Models named | UNVERIFIED (the reader agent noted names may be mis-transcribed) |

## Claims to check
- Manus is a four billion dollar company; clone built in under a day: UNVERIFIED (the build ran about 6+ hours overnight per the video).
- Phase one of the Higgsfield teardown took about 25 minutes and 31 dollars: UNVERIFIED.
- Neon 4 beats Opus 5.5; Anthropic reverse-engineers apps internally with swarms: UNVERIFIED.
- The design-first clone is described as exact: UNVERIFIED, only a self-reported demo; no steps shown.
- Pledge of 1,000 free Orgo subscriptions if his repo reaches 1,000 stars: UNVERIFIED, promotional.
- OpenAI removed the cloud computer from Dot and replaced it with a browser; labs auto-sleep agent computers for cost: UNVERIFIED.
- Meta Muse is the best personal agent and Meta holds data rivals lack; Hermes is hardest to set up; Claude Duet voice mode is weakest: UNVERIFIED opinion.
- Meta pendant cost about $300 with a return window to the new year: UNVERIFIED.

## Not adopted
- Buying wearables or consumer personal-agent products for the agency: no business case; personal agents are not part of our operating stack.
- Hosting our agents on his company's cloud computers: sponsor plug, and our rules prefer our own machines and subscription accounts.
- Cloning commercial products and opening the source: legal and brand risk; he admits a one-to-one clone invites trouble.
- Cloned voice from film audio: rights risk.
- Baking logged-in cookies into agent templates: credential-custody risk.
- AI-generated video as brand imagery: conflicts with Synthex real-images-only rule.
- Buying a lookalike domain to launch a clone: not a practice to copy.
- Pointing an agent at someone else's app to produce an exact replica (ark4AaZNQ5k): copyright and brand risk; use the method on our own apps only.

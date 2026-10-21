---
type: wiki
updated: 2026-10-22
tags: [catalogue, ai-services, tools-radar, github, huggingface, x]
---
# AI tools radar — GitHub, Hugging Face, X (snapshot 22/10/2026)

An ideas catalogue of what others are publicly building, collected for Unite-Group's AI-assisted marketing services (website redesign, SEO/AEO, content, social, brand) that Synthex fulfils. **Everything here is a Tier 3 lead, not a verified fact.** What each item says it does comes from its own README, description or post, so it is the builder's claim. No tool was installed or run.

How it was pulled (21–22/10/2026):
- **GitHub:** `gh search repos … --sort stars` (about 40 queries across five themes). For anything marked **meta✓**, I confirmed stars, last push and SPDX licence with `gh api repos/<owner>/<repo>` in this session. For the rest, the numbers come from the same GitHub search API response. I kept only repos pushed within the last 12 months (after 22/10/2025).
- **Hugging Face:** public `api/models` and `api/spaces` search endpoints, read through WebFetch. Its small summariser model relayed the numbers, so treat download and like counts as approximate.
- **X:** `search_posts_all` limited to posts since 22/09/2026, English, no retweets or replies. Posts are paraphrased. One short quote at most.
- **Screenshots:** Playwright viewport captures (1440×900) of eight landing pages. No logins, no cookie acceptance, no downloads.

Tier key: **3** = lead only. **3 meta✓** = lead whose stars, last push and licence I read from the GitHub API myself. The capability claims are still unverified. "Fit" columns are my [INFERENCE] and have not been tested.

---

## 1. AI website redesign / site generation from an existing site

| Item | Source | Signal (stars/likes, last update) | What it does | Licence | Unite-Group fit (which service, how) | Tier |
|---|---|---|---|---|---|---|
| [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill) | GitHub | 100,431★, pushed 20/10/2026 | Agent skills that add art direction, reference images and a browser check, so pages stop looking generic | MIT | Redesign: [INFERENCE] a candidate anti-slop layer in Synthex's redesign agent; compare against the existing `impeccable` / `anti-ai-slop` skills | 3 meta✓ |
| [pbakaus/impeccable](https://github.com/pbakaus/impeccable) | GitHub | 84,331★, pushed 21/10/2026 | A "design language" skill set (polish/distill/clarify style commands) for AI harnesses | Apache-2.0 | Redesign: already installed locally as the `impeccable` skill. [INFERENCE] Check whether upstream has moved ahead of our copy | 3 meta✓ |
| [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | GitHub | 138,412★, pushed 15/10/2026 | Design-intelligence skill for professional UI/UX across platforms | MIT | Redesign: already installed locally as `ui-ux-pro-max`. [INFERENCE] Same upstream-drift check | 3 meta✓ |
| [VoltAgent/awesome-design-md](https://github.com/VoltAgent/awesome-design-md) | GitHub | 122,716★, pushed 14/10/2026 | Collection of DESIGN.md files analysing popular brand design systems; site getdesign.md | MIT | Redesign: [INFERENCE] reference library of style directions to offer a client during the brief (see theme 3) | 3 meta✓ |
| [abi/screenshot-to-code](https://github.com/abi/screenshot-to-code) | GitHub | 80,599★, pushed 09/10/2026 | Screenshot, mockup, Figma or screen recording turned into HTML/Tailwind/React/Vue code. README does not mention URL input | MIT | Redesign: [INFERENCE] fast "current site as code" baseline before restyling | 3 meta✓ |
| [JCodesMore/ai-website-cloner-template](https://github.com/JCodesMore/ai-website-cloner-template) | GitHub | 37,112★, pushed 19/10/2026 | "Clone any website with one command using AI coding agents" | MIT | Redesign: [INFERENCE] clone-then-improve scaffold for a client's own site. Clone only sites the client owns | 3 (search API) |
| [firecrawl/open-lovable](https://github.com/firecrawl/open-lovable) | GitHub | 28,766★, pushed 09/10/2026 | Clones and recreates a website as a React app via chat. Needs a Firecrawl key, an LLM key and a sandbox (Vercel/E2B) | MIT | Redesign: [INFERENCE] closest public match to "rebuild my existing site, improved". Note the paid Firecrawl dependency | 3 meta✓ |
| [google-labs-code/design.md](https://github.com/google-labs-code/design.md) | GitHub | 28,449★, pushed 16/10/2026 | Format spec for describing a visual identity to coding agents (Stitch DESIGN.md) | Apache-2.0 | Redesign + Brand: [INFERENCE] adopt as the standard output format of brand extraction, which gives one hand-off file per client | 3 meta✓ |
| [onlook-dev/onlook](https://github.com/onlook-dev/onlook) | GitHub | 26,971★, pushed 25/08/2026 | Open-source visual editor: style and edit real code with AI | Apache-2.0 | Redesign: [INFERENCE] operator or client "tweak it visually" step after generation | 3 meta✓ |
| [alchaincyf/huashu-design](https://github.com/alchaincyf/huashu-design) | GitHub | 25,661★, pushed 17/10/2026 | HTML-native design skill: prototypes, slides, animation, 5-dimension review, MP4 export (mostly Chinese docs) | MIT | Redesign / pitch: [INFERENCE] its 5-dimension review rubric could inform our design critic | 3 (search API) |
| [dyad-sh/dyad](https://github.com/dyad-sh/dyad) | GitHub | 22,024★, pushed 21/10/2026 | Local open-source app builder (v0/Lovable/Bolt alternative) | **Other / NOASSERTION**: read LICENSE before any use | Redesign: [INFERENCE] reference only, because the licence is unclear | 3 meta✓ |
| [Trystan-SA/claude-design-system-prompt](https://github.com/Trystan-SA/claude-design-system-prompt) | GitHub | 2,005★, pushed 06/07/2026 | Reverse-engineered design system prompt and skill library, accessibility-aware, "AI-slop-resistant" | MIT | Redesign: [INFERENCE] prompt ideas only. Provenance of "reverse-engineered" content is uncertain | 3 (search API) |
| [AThevon/genjutsu](https://github.com/AThevon/genjutsu) | GitHub | 622★, pushed 05/10/2026 | Motion and micro-interaction skills that propose an "interaction thesis" for approval before writing code | **Other**: check | Redesign: [INFERENCE] the approve-the-direction-first pattern fits client sign-off | 3 (search API) |
| [Ilm-Alan/frontend-design](https://github.com/Ilm-Alan/frontend-design) | GitHub | 147★, pushed 26/09/2026 | Eight "aesthetic anchors", each locking palette, type and texture to CSS tokens | MIT | Redesign + Onboarding: [INFERENCE] eight anchors map neatly to eight style flashcards | 3 (search API) |
| [NowSquare/VoxelSite](https://github.com/NowSquare/VoxelSite) + [VoxelSwarm](https://github.com/NowSquare/VoxelSwarm) | GitHub | 23★ / 16★, pushed 20/10 and 13/06/2026 | Self-hosted AI site builder (PHP) plus a multi-client provisioning layer | AGPL-3.0 / MIT | Redesign: [INFERENCE] multi-client hosting pattern idea. AGPL limits closed reuse | 3 (search API) |
| [Tesslate UIGEN models](https://huggingface.co/Tesslate) (e.g. Tesslate/UIGENT-30B-3A-Preview) | Hugging Face | ~195 downloads, 22 likes (UIGENT-30B). GGUF quants of UIGEN-X-32B ~2.1k downloads | Open-weight UI-generation LLMs | apache-2.0 on some, none listed on others | Redesign: [INFERENCE] local or cheap UI generation option. Quality unknown | 3 |
| [SALT-NLP/Design2Code-18B-v0](https://huggingface.co/SALT-NLP/Design2Code-18B-v0) | Hugging Face | 42 likes, ~0 recent downloads | Research model: screenshot to HTML (Design2Code benchmark) | apache-2.0 | Redesign: [INFERENCE] the benchmark could serve as an evaluation bar more than as a tool | 3 |
| [enzostvs/deepsite](https://huggingface.co/spaces/enzostvs/deepsite) | HF Space | ~16.6k likes (gallery space ~940) | Prompt-to-website Space (Docker) | not listed | Redesign: [INFERENCE] popular demo of one-shot site generation. Useful as a quality baseline to beat | 3 |
| [victor/website-designer](https://huggingface.co/spaces/victor/website-designer) | HF Space | ~23 likes | Static website designer demo | not listed | Low fit | 3 |

## 2. Brand persona extraction and automated website audit / scoping reports

| Item | Source | Signal | What it does | Licence | Unite-Group fit | Tier |
|---|---|---|---|---|---|---|
| [dembrandt/dembrandt](https://github.com/dembrandt/dembrandt) | GitHub | 3,770★, pushed 11/10/2026 | CLI and MCP server that extracts colours, type, spacing, borders, shadows, motion, components and breakpoints. Exports DTCG tokens, DESIGN.md, Tailwind v4, shadcn theme, HTML report, brand-guide PDF | MIT | Brand + Redesign: [INFERENCE] strongest single candidate for "brand persona from URL" (visual half). Pair with an LLM tone-of-voice pass | 3 meta✓ |
| [dembrandt/dembrandt-skills](https://github.com/dembrandt/dembrandt-skills) | GitHub | 143★, pushed 21/10/2026 | UX and design-system knowledge skills for agents | MIT | Redesign: [INFERENCE] companion rules | 3 (search API) |
| [bergside/design-md-chrome](https://github.com/bergside/design-md-chrome) | GitHub | 3,046★, pushed 25/05/2026 | Chrome extension: extract a site's styles into DESIGN.md and design skills | MIT | Brand: [INFERENCE] operator-side quick capture during a sales call | 3 meta✓ |
| [Railly/tinte](https://github.com/Railly/tinte) | GitHub | 625★, pushed 08/08/2026 | Extract an identity from a reference, emit SKILL.md and tokens.css, lint code that bypasses tokens | MIT | Brand + QA: [INFERENCE] "token-bypass lint" is a neat guard so Synthex output stays on-brand | 3 meta✓ |
| [Paidax01/web-to-design-md](https://github.com/Paidax01/web-to-design-md) | GitHub | 437★, pushed 18/04/2026 | Convert a website into a design.md document | **No licence**: all rights reserved by default | Idea only | 3 meta✓ |
| [AgriciDaniel/claude-seo](https://github.com/AgriciDaniel/claude-seo) | GitHub | 19,537★, pushed 04/10/2026 | SEO skill with 26 sub-skills and 19 sub-agents. Outputs FULL-AUDIT-REPORT.md, GEO and local-SEO reports, PDF/Excel | MIT | Audit/scoping: [INFERENCE] its report structure is a template for a client-facing "site scoping report" | 3 meta✓ |
| [JeffLi1993/seo-audit-skill](https://github.com/JeffLi1993/seo-audit-skill) | GitHub | 769★, pushed 17/06/2026 | Beginner and advanced technical SEO audit skill | MIT | Audit | 3 (search API) |
| [AgriciDaniel/jev-seo](https://github.com/AgriciDaniel/jev-seo) | GitHub | 695★, pushed 22/09/2026 | Live SEO audit from one homepage URL, with PDF/XLSX/Markdown reports | MIT | Audit/lead magnet: [INFERENCE] "one URL in, report out" matches a pre-sales audit | 3 (search API) |
| [seo-skills/seo-audit-skill](https://github.com/seo-skills/seo-audit-skill) | GitHub | 640★, pushed 15/10/2026 | CLI with 332 audit rules in 20 categories | MIT | Audit: [INFERENCE] rule catalogue to diff against Synthex's checks | 3 (search API) |
| [StJudeWasHere/seonaut](https://github.com/StJudeWasHere/seonaut) | GitHub | 818★, pushed 08/10/2026 | Open-source SEO crawler and audit tool | MIT | Audit (crawler layer) | 3 (search API) |
| [kemalai/FreeCrawl-SEO-Tool](https://github.com/kemalai/FreeCrawl-SEO-Tool) | GitHub | 149★, pushed 17/10/2026 | Screaming Frog-style crawler with 200+ checks | MIT | Audit | 3 (search API) |
| [houtini-ai/seo-audit](https://github.com/houtini-ai/seo-audit) | GitHub | 78★, pushed 17/10/2026 | MCP server merging Search Console, crawl, DataForSEO and Majestic into one prioritised audit | Apache-2.0 | Audit: [INFERENCE] data-merge pattern. Metered third-party APIs | 3 (search API) |
| [bzsasson/pre-launch-audit-skill](https://github.com/bzsasson/pre-launch-audit-skill) | GitHub | 9★, pushed 09/05/2026 | Pre-launch audit: AI accessibility, technical and on-page SEO, security, performance | MIT | Redesign QA gate before go-live of a client site | 3 (search API) |
| [likeahuman-ai/branding-pitch](https://github.com/likeahuman-ai/branding-pitch) | GitHub | 2★, pushed 24/04/2026 | "Visual DNA" extraction then a pitch landing page with images and video (uses Krea and impeccable) | none listed | Idea: brand-pitch flow. Image generation must go through Synthex's real-images-only pipeline instead | 3 (search API) |
| [google/mood-palette](https://huggingface.co/spaces/google/mood-palette) | HF Space | ~138 likes | Mood or text to colour palette | not listed | Onboarding: [INFERENCE] palette suggestion from a client's words | 3 |
| [multimodalart/logo-in-context](https://huggingface.co/spaces/multimodalart/logo-in-context) | HF Space | ~391 likes | Place a logo into scenes | not listed | Brand mock-ups. Real-images-only rule applies | 3 |
| [artificialguybr/LogoRedmond-LogoLoraForSDXL-V2](https://huggingface.co/artificialguybr/LogoRedmond-LogoLoraForSDXL-V2) | HF Model | ~696 downloads, 82 likes | SDXL LoRA for logos | **creativeml-openrail-m** (use restrictions) | Low fit: invented logos conflict with real-images-only | 3 |
| [BAAI/BGE-VL-Screenshot](https://huggingface.co/BAAI/BGE-VL-Screenshot) | HF Model | ~258 downloads, 22 likes | Screenshot embedding model | mit | Audit: [INFERENCE] similarity search over site screenshots (e.g. "find sites that look like this") | 3 |

## 3. Client onboarding / intake flows for agencies

GitHub has little purpose-built tooling for this theme. Most "agency client intake" repos have 0 stars. The useful pieces are general form engines plus the style libraries from theme 1.

| Item | Source | Signal | What it does | Licence | Unite-Group fit | Tier |
|---|---|---|---|---|---|---|
| [formbricks/formbricks](https://github.com/formbricks/formbricks) | GitHub | 13,131★, pushed 21/10/2026 | Open-source survey and form platform (Qualtrics alternative) | **NOASSERTION**: open core. [INFERENCE] AGPL plus an enterprise folder; verify | Onboarding: branching intake survey engine | 3 meta✓ |
| [baptisteArno/typebot.io](https://github.com/baptisteArno/typebot.io) | GitHub | 10,570★, pushed 21/10/2026 | Self-hostable chatbot or conversational form builder | **Conflicting**: README badge says AGPLv3, licence section says Functional Source License | Onboarding: [INFERENCE] chat-style, choice-based brief. Licence must be resolved first | 3 meta✓ |
| [OpnForm/OpnForm](https://github.com/OpnForm/OpnForm) | GitHub | 3,860★, pushed 21/10/2026 | Open-source form builder | **NOASSERTION**: check | Onboarding: simple structured sign-up | 3 meta✓ |
| [Ilm-Alan/frontend-design](https://github.com/Ilm-Alan/frontend-design) (8 anchors) + [awesome-design-md](https://getdesign.md) + [alonsarias/impeccable-worlds](https://github.com/alonsarias/impeccable-worlds) (6★, MIT, pushed 20/10/2026) | GitHub | see above | Named, previewable style directions | MIT | Onboarding: [INFERENCE] **style flashcards**. Show 6–8 directions and let the client pick or reject, which yields a choice-based brief that maps straight to a DESIGN.md | 3 |
| [by-yeesheen/Agency-Client-Intake](https://github.com/by-yeesheen/Agency-Client-Intake) | GitHub | 0★, pushed 30/03/2026 | Intake-to-proposal acquisition flow | MIT | Idea only (intake to proposal) | 3 (search API) |
| [Manirider/ai-conversational-form-builder-json-schema](https://github.com/Manirider/ai-conversational-form-builder-json-schema) | GitHub | 3★, pushed 02/07/2026 | Natural language to JSON-Schema form via an LLM | MIT | Idea: generate intake questions per industry | 3 (search API) |

## 4. AEO/GEO (answer-engine optimisation) and local SEO automation

| Item | Source | Signal | What it does | Licence | Unite-Group fit | Tier |
|---|---|---|---|---|---|---|
| [onvoyage-ai/gtm-engineer-skills](https://github.com/onvoyage-ai/gtm-engineer-skills) | GitHub | 1,329★, pushed 11/10/2026 | AEO/GEO skill: 16 foundational checks, 6 dimensions, framework-specific fixes | MIT | AEO service: [INFERENCE] checklist to diff with our `seo-geo` / `geo-optimization` skills | 3 meta✓ |
| [Auriti-Labs/geo-optimizer-skill](https://github.com/Auriti-Labs/geo-optimizer-skill) | GitHub | 1,142★, pushed 21/10/2026 | AEO/GEO audit, optimisation and citation tracking. CLI, Python, MCP | MIT | AEO service | 3 meta✓ |
| [elmohq/elmo](https://github.com/elmohq/elmo) | GitHub | 479★, pushed 21/10/2026 | Self-hostable tracker of how ChatGPT, Claude, Perplexity, Gemini, AI Overviews and others mention and cite a brand | MIT | AEO reporting: [INFERENCE] monthly "AI share of voice" line in client reports. Engine queries carry their own cost | 3 meta✓ |
| [yaojingang/GEORank](https://github.com/yaojingang/GEORank) | GitHub | 506★, pushed 21/10/2026 | GEO ranking platform | Apache-2.0 | AEO | 3 (search API) |
| [ai-search-guru/getcito…](https://github.com/ai-search-guru/getcito-worlds-first-open-source-aio-aeo-or-geo-tool) | GitHub | 496★, pushed 28/09/2026 | AI-visibility tracking tool | **Other**: check | AEO | 3 (search API) |
| [cxcscmu/AutoGEO](https://github.com/cxcscmu/AutoGEO) | GitHub | 231★, pushed 14/06/2026 | ICLR'26 research: learns engine preferences and rewrites content | MIT | Content: [INFERENCE] research basis for AEO rewrites | 3 (search API) |
| [mverab/eGEOagents](https://github.com/mverab/eGEOagents) | GitHub | 205★, pushed 19/10/2026 | GEO/AEO content optimisation toolkit. CLI and MCP | MIT | Content | 3 (search API) |
| [AI2HU/gego](https://github.com/AI2HU/gego) | GitHub | 106★, pushed 23/07/2026 | Track GEO across LLMs | **GPL-3.0** (copyleft) | AEO | 3 (search API) |
| [unifapi-agent/agents](https://github.com/unifapi-agent/agents) | GitHub | 597★, pushed 05/09/2026 | Marketing agents plugin: SEO audits, GEO, local SEO, social listening over MCP | MIT | AEO + local | 3 (search API) |
| [seranking/seo-skills](https://github.com/seranking/seo-skills) | GitHub | 181★, pushed 25/06/2026 | Claude skills for the SE Ranking MCP: briefs, AI search share of voice, audits | MIT | Needs a paid SE Ranking account | 3 (search API) |
| [lhitches/claude-seo-skills](https://github.com/lhitches/claude-seo-skills) | GitHub | 21★, pushed 06/10/2026 | 29 SEO/AI-search skills from Hawk Academy / StudioHawk ([INFERENCE] an Australian SEO agency) | MIT | AU peer benchmark | 3 (search API) |
| [deepakness/google-ai-search-optimization](https://github.com/deepakness/google-ai-search-optimization) | GitHub | 140★, pushed 16/05/2026 | Unofficial skill based on Google guidance for AI Overviews and AI Mode | none listed | AEO reference | 3 (search API) |
| [hamid-digitalmarketer/geo-visibility-lab](https://github.com/hamid-digitalmarketer/geo-visibility-lab) | GitHub | 1★, pushed 12/10/2026 | Local-SEO and GBP 5×5 geo-grid rank tracker, NAP drift, review velocity | MIT | Local SEO idea (geo-grid). Low maturity | 3 (search API) |

GitHub search found no substantial (>50★) open-source local-SEO or Google Business Profile automation repo. The results were mostly agency portfolio pages.

## 5. AI agents for marketing ops

| Item | Source | Signal | What it does | Licence | Unite-Group fit | Tier |
|---|---|---|---|---|---|---|
| [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) | GitHub | 55,799★, pushed 19/10/2026 | Marketing skills for agents: CRO, copywriting, SEO, analytics, growth | MIT | Content machine: [INFERENCE] diff against Synthex's `marketing-*` skills for gaps | 3 meta✓ |
| [ethanplusai/harvey](https://github.com/ethanplusai/harvey) | GitHub | 1,953★, pushed 21/10/2026 | Autonomous sales agent on a Claude or Codex subscription: finds businesses, reads their sites, writes and sends cold email, handles replies. Default approval Outbox; needs opt-out line, postal address and a warmed domain | MIT | Outreach: [INFERENCE] the approval-gated Outbox is the right pattern. Australian Spam Act consent rules apply before any use | 3 meta✓ |
| [filip-michalsky/SalesGPT](https://github.com/filip-michalsky/SalesGPT) | GitHub | 2,789★, **last push 17/09/2024** | Context-aware sales agent | MIT | Excluded: stale (>12 months) | — |
| [pipecat-ai/pipecat](https://github.com/pipecat-ai/pipecat) | GitHub | 16,694★, pushed 21/10/2026 | Open-source framework for voice and multimodal agents (Daily) | BSD-2-Clause | AI receptionist: [INFERENCE] build base for an after-hours call answerer for trades clients | 3 meta✓ |
| [livekit/agents](https://github.com/livekit/agents) | GitHub | 14,881★, pushed 21/10/2026 | Realtime voice AI agent framework | Apache-2.0 | AI receptionist (alternative base) | 3 meta✓ |
| [WordPress/mcp-adapter](https://github.com/WordPress/mcp-adapter) | GitHub | 1,868★, pushed 20/10/2026 | Official adapter exposing WordPress abilities over MCP (replaces Automattic/wordpress-mcp) | GPL-2.0 | WordPress management: [INFERENCE] first-party route for agent-driven client WP sites | 3 meta✓ |
| [msrbuilds/elementor-mcp](https://github.com/msrbuilds/elementor-mcp) | GitHub | 752★, pushed 16/10/2026 | WordPress/Elementor MCP: 234 free tools (547 with Pro) for pages and content | GPL-2.0 | WP page building for Elementor clients | 3 meta✓ |
| [gobuildwp/wordpress-mcp-ai-gobuildwp](https://github.com/gobuildwp/wordpress-mcp-ai-gobuildwp) | GitHub | 69★, pushed 13/10/2026 | WP MCP with safety profiles, human approval and undo | GPL-2.0 | WP: [INFERENCE] approval and undo pattern worth copying | 3 (search API) |
| [AgriciDaniel/wp-mcp-ultimate](https://github.com/AgriciDaniel/wp-mcp-ultimate) | GitHub | 167★, pushed 04/08/2026 | WordPress MCP server with 58 abilities | GPL-2.0 | WP | 3 (search API) |
| [gochapachi/Autonomous-AI-Website-Builder-n8n-Coolify-Wordpress-Gemini-3-](https://github.com/gochapachi/Autonomous-AI-Website-Builder-n8n-Coolify-Wordpress-Gemini-3-) | GitHub | 79★, pushed 24/11/2025 | n8n workflow that deploys, designs and populates a Dockerised WordPress site | none listed | Idea: end-to-end WP provisioning | 3 (search API) |
| [dom-ran/voice-receptionist-ai](https://github.com/dom-ran/voice-receptionist-ai) | GitHub | 2★, pushed 25/03/2026 | Retell + Claude + n8n + Twilio receptionist template | MIT | Idea only | 3 (search API) |

---

## X posts worth following

All paraphrased. Engagement numbers are as returned by the X API on 21–22/10/2026.

| Author | Date | Post | One-line paraphrase |
|---|---|---|---|
| @Abmankendrick | 23/09/2026 | [link](https://x.com/Abmankendrick/status/2102704809434390596) | Shows "HyperDesign", which turns a pasted URL into a DESIGN.md with colours, type and spacing (478 likes, 698 bookmarks) |
| @cesargomz29 | 07/10/2026 | [link](https://x.com/cesargomz29/status/2107838809610068289) | "Aura Build", a free tool that extracts a full design system from any URL |
| @AK956043 | 22/09/2026 | [link](https://x.com/AK956043/status/2102460845527892450) | Lists a DESIGN.md stack: Refero Styles, DesignMD (URL to DESIGN.md), domain-generated DESIGN.md |
| @dembrandtcom | 11/10/2026 | [link](https://x.com/dembrandtcom/status/2109293169003352403) | Dembrandt is now listed in the official MCP Registry and can check design-system drift from chat |
| @DanKornas | 26/09/2026 | [link](https://x.com/DanKornas/status/2103801514896601413) | Spotlights dembrandt-skills as UX judgement for agents building UI |
| @0xal0ke | 04/10/2026 | [link](https://x.com/0xal0ke/status/2106862132465910268) | Five design repos to stop "purple-gradient" agent UI (onlook, huashu-design, …) |
| @jurlycat | 11/10/2026 | [link](https://x.com/jurlycat/status/2109181324410200339) | InstaLanding: 20 free single-file landing pages to feed agents as design references |
| @khawar_dev | 13/10/2026 | [link](https://x.com/khawar_dev/status/2109960375697576252) | Workflow: gather references, extract a design system, then redesign with it |
| @0xClodex | 30/09/2026 | [link](https://x.com/0xClodex/status/2105274543631642790) | Multi-agent live rebuild of an outdated website, one agent per section (hero, nav, type) |
| @agentpads | 04/10/2026 | [link](https://x.com/agentpads/status/2106795777536524395) | Spotlights ai-website-cloner-template (one-command site clone, runs on Claude) |
| @stretchcloud | 17/10/2026 | [link](https://x.com/stretchcloud/status/2111359809266028726) | Describes "geo-audit-skill", a Python CLI and Claude skill scoring whether AI engines can read and quote a site |
| @bhardwajshash | 30/09/2026 | [link](https://x.com/bhardwajshash/status/2105348562918015206) | yMedia launches a URL-in AEO/GEO audit showing how ChatGPT and Perplexity read a site |
| @ericosiu | 11/10/2026 | [link](https://x.com/ericosiu/status/2109418826995503377) | 21 agency bot use cases, including an AEO topic miner and a content gate that flags invented stats (221 bookmarks) |
| @Pulkitgarg25 | 09/10/2026 | [link](https://x.com/Pulkitgarg25/status/2108458622766436516) | Launches AgentSDR, an MIT open-source AI SDR, bring-your-own-keys, replacing a multi-tool outreach stack |
| @Bilal7Dev | 17/10/2026 | [link](https://x.com/Bilal7Dev/status/2111515059356831890) | BrisVox, a Rust voice-agent engine claiming 430 concurrent calls on 4 vCPU versus 10 for Pipecat (claim not reproduced) |

Quote (one, under 15 words), from @Aenaef, 09/10/2026: "otherwise the brief dies in email chains". The post argues client moodboards need real-time co-editing.

---

## Discord communities referenced (not visited)

- Onlook: https://discord.gg/hERDfFZCsH (from the onlook README). Not visited.
- Pipecat: https://discord.gg/pipecat (from the pipecat README). Not visited.
- Elmo (AEO tracker): https://discord.gg/s24nubCtKz (from the elmo README). Not visited.
- Typebot: https://typebot.io/discord (redirect link in README, invite not shown). Not visited.
- Non-Discord communities seen: LiveKit Slack (https://livekit.io/join-slack), Dyad subreddit r/dyadbuilders, claude-seo author's Skool groups (skool.com/ai-marketing-hub, /ai-marketing-hub-pro). Not visited.
- README Discord links were checked only for onlook, dyad, pipecat, claude-seo, open-lovable, screenshot-to-code, dembrandt, livekit, typebot, elmo and harvey. Other repos were not checked.

## Screenshots

Viewport captures, 1440×900, taken 22/10/2026 (Playwright, no login):

- open-lovable (GitHub README top): ![[screenshots/ai-service-ideas/open-lovable.png]]
- ai-website-cloner-template (GitHub README top): ![[screenshots/ai-service-ideas/ai-website-cloner-template.png]]
- Impeccable (impeccable.style): ![[screenshots/ai-service-ideas/impeccable.png]]
- Taste Skill (tasteskill.dev): ![[screenshots/ai-service-ideas/taste-skill.png]]
- Dembrandt (dembrandt.com): ![[screenshots/ai-service-ideas/dembrandt.png]]
- awesome-design-md (getdesign.md): ![[screenshots/ai-service-ideas/awesome-design-md.png]]
- Onlook (onlook.com): ![[screenshots/ai-service-ideas/onlook.png]]
- Google design.md spec (GitHub README top): ![[screenshots/ai-service-ideas/google-design-md.png]]

## Gaps / not searched

- **Discord:** not joined or browsed, by instruction. I recorded links only from the READMEs checked above.
- **X:** only five searches, each limited to 22/09–22/10/2026. Results were noisy (crypto and Microsoft Copilot news filtered out by hand). The onboarding/moodboard search returned only 3 posts, so theme 3 has almost no X signal. I did not open threads, replies or linked videos. Products named in posts (HyperDesign, Aura Build, DesignMD, Refero Styles, AgentSDR, OpenSDR, BrisVox, geo-audit-skill, Attendra, PulseAEO) were **not looked up** on GitHub or their own sites.
- **Hugging Face:** numbers came through a summarising fetch model, not raw JSON. I did not open model cards to confirm licences. The "web design" and "website" Space searches were mostly zero-like personal pages. No dedicated brand-voice or tone-extraction models were found in the queries tried (screenshot, uigen, design2code, logo, webui; Spaces: screenshot-to-code, website, web design, logo, palette, deepsite).
- **GitHub:** the queries "design tokens extract website", "frontend design skill claude", "open source lovable bolt alternative", "brand voice tone extraction llm", "website style guide extractor", "client portal agency open source", "website audit ai report", "ai visibility tracking llm brand mentions", "ai sdr outreach agent", "voice agent framework realtime" and "ai content marketing agent social media automation" each returned **zero results**. Multi-word queries are strict, so this is not evidence that such tools don't exist. Local-SEO/GBP and agency-onboarding searches surfaced only low-star or portfolio repos.
- **Licences unresolved:** dyad (Other), formbricks, OpnForm (NOASSERTION), typebot (AGPL badge vs FSL text), genjutsu and getcito (Other), plus several repos with no licence. Read each LICENSE before reuse.
- **Not done:** I installed, ran and benchmarked none of these tools. No output quality was compared against Synthex's existing skills (`impeccable`, `ui-ux-pro-max`, `anti-ai-slop`, `seo-*`, `geo-optimization`, `marketing-*`). JCodesMore's README returned 404 on `main`, so its details rest on its GitHub description and one X post.

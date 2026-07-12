---
type: wiki
updated: 2026-06-30
tier: tier-3
tags: [source-ingest, ingested-2026-06-30]
---

# Claude Skills — usage patterns (June 2026)

⚠️ Tier-3 (YouTube/blog clippings) — directional signal only, figures not citable as fact.

## $333,080.07 From One YouTube Channel Using Claude AI — Just Copy Me

**Source:** `Sources/Completed/$333,080.07 From One YouTube Channel Using Claude AI — Just Copy Me.md` — tier-3 — ingested 2026-06-30

**Relevance:** Reinforces the Pi-CEO faceless-video/brand-video thesis: leverage is custom Claude Skills + human-in-loop direction, not raw prompts; the 'holy trifecta', voice-trained script skill, and YAP-session patterns map onto existing video-script-writer/source-ingest skills.

### Summary
YouTuber Shane Hummus walks through an 8-step content-production system (idea → title → thumbnail → intro → script → pre-production → record → upload) in which custom-trained Claude Skills do the heavy lifting at every stage except recording. The core durable idea is "human as director, AI as tool": Claude is steered by proven-winner research ("Icon method"), voice-cloned script skills trained on the creator's own transcripts, and a "holy trifecta" skill that scores title/thumbnail/intro for congruence. He stresses that fully-automated AI slop gets demonetized/banned by YouTube, and that the leverage is the system of custom skills, not the raw model. The $333,080.07 AdSense figure and coaching-program testimonials are unverifiable sales hooks. Much of the video is a funnel for his paid Content Growth Engine program.

### Key facts
- Claimed $333,080.07 in AdSense from one channel in a year, spending under 4 hours/week (often ~1.5 hrs/week)
- Demonstrates the 'fake guru' currency-switch trick: same AdSense shown as $10M New Taiwan dollars or $52M Jamaican dollars vs ~$333K USD
- A single video titled 'nine boring but high-paying online jobs always hiring' — title written by Claude — made $62,000 in AdSense; still gets ~1,500 views/day
- A faceless video on his channel got over 1.4 million views and made over $7,800, still ~1,000 views/day after 3+ years
- 8-step system: idea, title, thumbnail, intro, script, pre-production, post-production, upload — each driven by a custom Claude Skill or refined prompt
- 'Icon method' (named after Carl Icahn): have Claude find proven outlier videos vs 3-4 channels' averages, then make a better version
- 'Holy trifecta' skill scores title/thumbnail/intro options for click potential and congruence
- Script skill trained on creator's own transcripts/voice; uses a 'YAP session' via Whisper Flow dictation to feed source-of-truth content
- 'Anti-fragile scripting': ask for 15 list items when you want 10, then keep your favorite 10
- Claude weakness called out: it makes bad thumbnails — recommends ChatGPT, then Nano Banana, or pixels/oneof10.com; Canva templates for manual
- Tools named: Claude (primary), ChatGPT, Nano Banana, Whisper Flow, Descript (editing + audio cleanup), Google Docs/Sheets for editor briefs
- Explicit anti-pattern: 100% AI-generated mass-produced 'slop' + voice clones/HeyGen avatars = demonetization/ban; record your own face/voice
- Program testimonials: Josh over $185,000 in a month; Nicole 85 subs to $80,000/month; Sean to over $500,000 in a month (unverifiable, sales)

### Entities
Shane Hummus, Content Growth Engine, Claude, ChatGPT, Nano Banana, Whisper Flow, Descript, Canva, HeyGen, ElevenLabs, Carl Icahn (Icon method namesake), Whiz of Ecom, Nurse Jen, pixels, oneof10.com, YouTube AdSense

## How Anthropic Employees ACTUALLY Use Claude Skills

**Source:** `Sources/Completed/How Anthropic Employees ACTUALLY Use Claude Skills.md` — tier-3 — ingested 2026-06-30

**Relevance:** Directly reinforces the Pi-CEO skill-library architecture — verifier-first design, one-skill-one-category, gotcha logs as a moat, and trigger-as-description all map to our existing qa-lead/opus-adversary verifiers and skills/index.md routing.

### Summary
Austin Marchese (YouTube creator/agency founder) distills Anthropic's published internal guidance on Claude Skills into five lessons. He reframes Anthropic's nine skill categories into four functional types — utility, verification, data-enrichment, and orchestration — and argues each skill should fit cleanly into exactly one type. The core durable claims are sourced to Anthropic: verification skills had the most measurable impact on output quality internally; skills are folders (scripts + assets/templates + setup config) not just markdown; the "gotcha" section is the highest-signal content; and the description field is a trigger condition (who it serves + when it fires), not a summary. The rest is creator self-promotion (BuildPartner.ai, The Incubator, $25M startup framing).

### Key facts
- Anthropic broke skills into 9 categories; the video re-buckets them into 4 types: utility, verification, data-enrichment, orchestration
- Anthropic quote: verification skills have had the most measurable impact on Claude's output quality internally; can be worth an engineer spending a week making them excellent
- Claude Code creator quote: 'If you give Claude a way to verify, it will 2 to 3x the quality of the output'
- Two verification modes: verify for correctness (facts/numbers/app runs) and verify for quality (meets the bar)
- Built-in Claude Code verification skills: /verify (runs app to confirm a change works) and /run (launches app so Claude sees its work)
- Good verifiers need an objective output: pass/fail or a grade out of 10
- Skills are folders containing scripts, assets, data — not just text files; scripts let Claude spend turns on composition not boilerplate, partitioning deterministic vs non-deterministic workflows
- Setup components: config.json (asks for missing values on first run, then stores them), ask-user-question tool for multiple-choice, and an arguments field at top of SKILL.md
- Anthropic quote: 'Most of our best skills began with a few lines and a single gotcha' then grew as Claude hit new edge cases; only add gotchas you actually observed
- Description field is a trigger, not a summary — names who it serves and when it fires; example cited is Anthropic's front-end-design skill
- Orchestration skills reference other skills by name and the model invokes them if installed; updating a utility skill auto-updates orchestration skills that call it
- Amol Agrawal (Anthropic head of growth) built a weekly verification skill simulating his manager Army Arora's feedback from her public writing + Slack
- Channel at 50K subscribers; gives away a Claude Max subscription per video

### Entities
Anthropic, Claude Skills, Claude Code, Austin Marchese, BuildPartner.ai, The Incubator, Amol Agrawal, Army Arora, front-end-design skill, /verify, /run

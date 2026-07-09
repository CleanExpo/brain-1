---
type: wiki
source: "Fable 5 Is Back. Use It To Print With These $10K Websites — Nick Saraev / LeftClick (YouTube: https://www.youtube.com/watch?v=h6G9R4UxR6g, pub 2026-07-08)"
integrated: 2026-07-08
tags: [fable-5, get-out-of-the-way, autonomous-batch, sub-agents, verification-loop, prompt-design, model-arbitrage]
updated: 2026-07-08
---

# Fable 5 — "Get Out of the Model's Way" (25 Websites, One Prompt)

**Tier 3** — creator experiment. Nick Saraev let Fable 5 design **25 fundamentally different
websites autonomously** from a single prompt, no framework, ~1 minute per site via parallel
sub-agents. The load-bearing lesson is a doctrine, not a technique.

## Thesis

You don't need a 4–5-step framework. **Design the prompt that designs all the sites** — then stop
interfering with the model's intelligence. The operator's job is (1) articulate the desire clearly,
(2) give it tools, (3) give it a way to verify its own work, (4) give it a goal to keep it working.
Everything else — motion design, video, image, layout, taste — the model does better than you would.
"Why would I impose my own top-down belief when its taste is better than mine?"

## The prompt design (read verbatim in source)

Structure that produced the whole batch:
- **Intent + audience** — "build 25 websites… to demonstrate extreme web-design capability… this
  will be seen by 500,000 people, I'll credit you fully — go nuts."
- **Freedom over instruction** — "each fundamentally different… high-quality 3D, otherworldly
  animations, exceptional palettes, novel fonts, and whatever you deem fit… many workflows."
- **Tool grants** — download from Pinterest for inspiration; generate images with GPT-image-2 (keys
  provided); animate with Higgsfield MCP (Kling etc.); borrow advanced motion/dissolve styles.
- **Self-verification built in** — "do at least **3 iteration passes**" (revisit each finished site
  with a fine-tooth comb for design problems + chances to complexify).
- **A hosted goal** — "put all 25 on Netlify, serve me the links, add a `/guide` route explaining
  how." A goal is "nothing special — just a way to encourage it to keep working autonomously."
- **The autonomy line** — "work completely autonomously and do not ask me for anything until done."

## How it ran

- Fable **spawned distinct sub-agents to parallelize** → ~20–25 min total, **~1 minute per site**.
- Outputs went far past static scroll: a **3D particle swarm**, real **shaders running on-device**,
  variable-font-weight titles, an audio-reactive site, a fly-through procedural cityscape, and an
  actual **playable mini-video-game with generated sprites/assets**. "Websites are becoming
  experiences."
- Cost ≈ **$5–10 per site** of token spend — he's giving the outputs + prompts away so others
  **arbitrage his spend** by pasting the same prompt into a cheaper/dumber model.

## Verification: give it eyes

Because he ran in a bare terminal (Ghostty) with no built-in preview, he attached **Chrome DevTools
MCP** so the model can open pages and inspect its own work. In the **Claude desktop app** you don't
need this — it spins up a live demo next to you and self-verifies automatically. Rule: *as long as
some form of verification is wired in, let the model go nuts.*

## Why it matters to the estate

Direct external confirmation of the estate's own instinct and a sharp counterweight to
over-engineered skill scaffolds: for open-ended creative generation, **fat prompt + tools +
self-verification + goal > multi-step framework**. Mirrors the [[nexus-prompt]] "act on enough info /
closed verify loop" gates and the `/goal` completion-loop pattern. The **model-arbitrage** move
(design once on Fable, run on a cheaper model) is the same economic logic as
[[fable-5-usage-cost-cheat-codes-chase-2026-07-08-ingest]] and Herk's routing table
([[opus-fable-mode-skill-model-routing-herk-2026-07-08b-ingest]]). Caution: shaders/games are
"experiences," not performant production sites — impressive ceiling, not a delivery standard.

## Related

- [[fable-5-animated-website-skill-zapier-mesarich-2026-07-08b-ingest]]
- [[fable-5-one-prompt-builds-puru-2026-07-08-ingest]]
- [[opus-fable-mode-skill-model-routing-herk-2026-07-08b-ingest]]
- [[nexus-prompt]]
- [[prompting-claude-fable-5]]

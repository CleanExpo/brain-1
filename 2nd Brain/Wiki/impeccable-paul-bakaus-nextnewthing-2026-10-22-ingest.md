---
type: wiki
source: "Your AI Website Looks Like Slop. Here's the Free Fix. — The Next New Thing (YouTube EUavfcfHtu4, published 2026-10-12, 18:22)"
integrated: 2026-10-22
creator: The Next New Thing
guest: "Paul Bakaus"
tags: [catalogue, ai-services, next-new-thing, website, design, design-critique, open-source, claude-code]
service_ideas:
  - {name: "AI design critique / anti-slop review", category: "design", how_they_sell: "Free open-source agent skill; a paid cloud PR-review version is in closed beta", unite_group_fit: "Strong: the 'initial review' step of the website redesign, plus a quality gate before handover (our suggestion)"}
  - {name: "Visual direction picker ('worlds') with one-click build", category: "website", how_they_sell: "Part of the free tool; the agent shows several generated directions and the user clicks Build it", unite_group_fit: "Strong: same shape as Unite-Group's style flashcards the client ticks (our suggestion)"}
  - {name: "Impeccable Pro subscription", category: "design", how_they_sell: "Announced as coming: faster, more worlds, team features", unite_group_fit: "Low as a service; possible internal tool for Synthex"}
tools: ["Impeccable", "Impeccable Live", "Claude Code", "Codex", "Cursor", "design.md", "npx impeccable install", "Rust detection engine (hooks)", "Zapier"]
updated: 2026-10-22
---
# Impeccable: free open-source fix for generic AI website design (Paul Bakaus)

| Field | Value |
|---|---|
| URL | https://www.youtube.com/watch?v=EUavfcfHtu4 |
| Channel | The Next New Thing (host Andrew Warner) |
| Guest | Paul Bakaus, creator of Impeccable; now runs a startup he calls Renaissance Geek (spelling unclear in transcript) |
| Published | 12/10/2026 |
| Length | 18:22 |
| Evidence tier | Tier 3 creator content. Presented by Zapier. The guest is demonstrating his own tool, which is free, while his startup is preparing paid tiers. |

## What the video actually is
- A live product demo of Impeccable, an agent skill and toolkit that critiques and redesigns AI-made sites so they look less generic.
- It shows three modes: "worlds" (choosing a visual direction), Live (visual editing on the dev server) and critique.
- It finishes with a look at the repo and a before/after gallery.
- The demo used a deliberately weak model, and some steps needed manual nudging.

## Playbook / method as taught
1. **00:25** Spot the common AI look: beige backgrounds, italic serif fonts, stacked cards, emojis. The result is serviceable but obviously AI-made.
2. **00:54** Ask the agent to redesign with Impeccable. It asks clarifying questions first and can keep a before/after copy.
3. **01:02** "World building": the agent generates several visual directions with image generation and opens a picker. Each shows its palette, the decisions behind it and a Build it button.
4. **02:06** The model's default output is boring on purpose. The worlds are hundreds of bundled visual challenges that push the model towards divergent options. The recommended option explains what the challenges improved.
5. **04:21** Run `/impeccable live` for a picker bar on your own dev server (the live site, not a mock-up).
6. **06:18** If the project has a `design.md`, Live renders the design system (fonts, colours) so you can judge it.
7. **06:45** Pick mode: select an element, then ask for free-form variants or a named command (quieter, more colour, fix layout, adapt for mobile, animate).
8. **07:21** Edit copy inline, use voice, draw arrows or marks on the page, or add comments. The marks are sent to the agent as events.
9. **08:18** Choose how many variants to generate, click through them, and accept one to write production code.
10. **09:27** Insert mode: draw a box and describe a new section, for example a case study.
11. **10:48** Before anything else, ask it to critique the site, a page or a section. The critique scores usability heuristics, then runs an "is this AI slop?" test and lists priority issues with suggested fix commands.
12. **12:36** For new designs it interviews you about the audience first. His example: a kids' reading app landing page aimed at parents or at children.
13. **15:44** The repo ships agent-specific versions (Claude, Codex) and a Rust engine that detects common slop patterns in under 10 ms, installed as hooks, with no LLM involved.
14. **16:30** Install with `npx impeccable install` in the repo, or give the GitHub URL to your agent.
15. **17:47** The restaurant before/after makes the point that design must be functional: opening hours, phone and address at the top.

## Offers, pricing and numbers claimed
- Impeccable is free and will stay free. Claimed by Paul Bakaus.
- A paid cloud service running design critique on every pull request is in closed beta, and an Impeccable Pro subscription is coming. Claimed by Paul Bakaus. No prices given.
- "Hundreds" of bundled worlds. Claimed by Paul Bakaus.
- The detector runs in under 10 milliseconds. Claimed by Paul Bakaus.

## Tools, repos and links named
- Impeccable: https://github.com/pbakaus/impeccable (from the description)
- Zapier: https://zapier.com/ (sponsor)
- Named in the transcript: Impeccable Live, `design.md`, Claude Code, Codex, Cursor, the ChatGPT browser annotation feature (for comparison), `npx impeccable install`.

## What to reuse for Unite-Group
- **Website-redesign intake:** borrow its audience interview. Ask "who exactly is this page for?" before any design work (our suggestion).
- **Site scan / brand persona:** write the extracted colours, fonts and style to a `design.md`-style file per client, so tools like this can render and enforce it (our suggestion).
- **Initial review:** run an Impeccable-style critique on the client's current site: heuristic scores, an AI-slop verdict, and priority fixes in plain English. That is a ready-made deliverable for this step (our suggestion).
- **Flashcards:** the worlds picker is the same pattern as our flashcards: several distinct directions, each with its palette and rationale, then one click to choose. Show the inspiration behind each card and mark one recommended option (our suggestion).
- **Build:** use Live-style pick, insert and annotate on the dev server for revision rounds, so feedback becomes precise. Use the deterministic slop detector as a pre-handover gate (our suggestion).
- **AEO/SEO and content:** not covered.
- **Sales:** before/after pairs from the same prompt make strong sales collateral (our suggestion, only with client permission and our own builds).

## Cautions
- This is a founder demo on a sample site. The quality of output on real client sites with real content is unproven.
- Paid tiers are coming, so the free scope may change. Check the licence before building it into Synthex delivery.
- Worlds rely on image generation. In Synthex, all image generation must go through the sanctioned grounded pipeline (`lib/services/ai/image-generation.ts`) under the real-images-only rule. Do not let a third-party skill call image providers directly.
- "Less AI-looking" is a matter of taste. Final style acceptance stays with the client (flashcard tick).
- Quote (Paul Bakaus, 02:06): "by default, the models actually create something really boring."

Related: [[website-revamp-with-claude-tjin-2026-10-19-ingest]], [[ai-service-ideas-catalogue]], [[wpvibe-john-turner-nextnewthing-2026-10-22-ingest]], [[first-index-josh-pigford-nextnewthing-2026-10-22-ingest]]

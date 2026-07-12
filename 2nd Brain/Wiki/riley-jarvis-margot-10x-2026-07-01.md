---
type: wiki
updated: 2026-07-01
tier: tier-2
tags: [margot, pi-dev-ops, computer-use, voice-agent, skills, source-ingest]
source: "[[I Built a Real AI Jarvis That Controls My Computer]]"
repo: "https://github.com/rbrown101010/rileyjarvis"
---

# Riley Jarvis to Margot 10x

Riley Brown's Jarvis source proves a fast, consumer-friendly shape for a local desktop voice companion: Realtime voice, an animated face, an artifact panel, web search, image/thumbnail generation, local notes, and opt-in macOS control. The `rbrown101010/rileyjarvis` repo confirms the demo is an Electron + React + Vite + TypeScript app with a single Node/Electron main process brokering OpenAI Realtime, Exa search, GPT Image, local JSON state, and AppleScript/screencapture computer tools.

The useful lesson is not "clone the app." The useful lesson is the interaction shell: voice-first companion, visible artifact surface, explicit mode switch into computer control, and persistent visual workbench. Margot already has the higher-value substrate: [[margot-conversation-os]], [[pi-ceo-architecture]], [[computer-use-integration-2026-05-13]], the Brain-1 Wiki, and 131 Pi-Dev-Ops `SKILL.md` files.

## Source Capture

- YouTube Source: Riley Brown, "I Built a Real AI Jarvis That Controls My Computer", published 2026-07-01, captured in `Sources/I Built a Real AI Jarvis That Controls My Computer.md`.
- GitHub repo inspected live: `rbrown101010/rileyjarvis`, public MIT, one initial release commit, 18 files, Electron app.
- OpenAI docs checked current on 2026-07-01: Realtime sessions, WebRTC, Realtime function calling, Image generation, and Computer use.
- Exa docs checked current on 2026-07-01: Search endpoint supports web search plus extracted result contents.

## RileyJarvis Architecture

Observed repo structure:

- `electron/main.cjs` is the core. It loads `.env.local`, defines the system instructions, declares all tool specs, mints Realtime client secrets, executes tool calls, writes local `data/ricky-db.json`, calls Exa, calls OpenAI image endpoints, and drives macOS via `open`, `osascript`, and `screencapture`.
- `src/lib/realtime.ts` creates a browser WebRTC peer connection, captures microphone audio, opens the `oai-events` data channel, receives Realtime server events, executes function calls through Electron IPC, and returns `function_call_output`.
- `src/App.tsx`, `RickyFace.tsx`, `ArtifactPanel.tsx`, and `styles.css` implement the companion UI, mini computer-use mode, artifact panel, Mermaid rendering, note cards, and thumbnail board.

Important repo facts:

- README says features include Realtime voice, animated face, artifact panel, thumbnail board, Exa web search, local notes/records under `data/`, and optional macOS computer control.
- README quick-start has a likely stale clone URL: it says `https://github.com/rileybrown/rileyjarvis.git`; the live repo supplied by the Source is `https://github.com/rbrown101010/rileyjarvis`.
- Computer-control tools are gated by app mode, but the controls are local AppleScript/screencapture wrappers, not the first-party OpenAI `computer` tool.
- The app permits typing and Enter/Return without extra approval in computer mode, while risky clicks/deletes require confirmation in prompts or tool parameters.
- The implementation is demo-grade: no tests, no CI, no hardened action ledger, no domain allowlist, no permission broker, no multi-user auth, no queue/audit boundary beyond local files.

## Current Platform Grounding

OpenAI Realtime docs frame `gpt-realtime-2` as the voice-agent path for low-latency live audio. Realtime voice-agent sessions connect to `/v1/realtime`, can respond to the user, call tools, and manage conversation state. The WebRTC guide recommends WebRTC for browser or mobile client connections when using Realtime models directly.

The Realtime conversations docs support function calling by emitting `function_call` items with named arguments, then receiving tool outputs as conversation items. RileyJarvis matches that pattern: model calls tools, Electron executes local code, the client returns JSON output, and then asks Realtime to continue.

OpenAI image docs confirm `gpt-image-2` is the current state-of-the-art GPT Image model for generation and editing. RileyJarvis uses `/v1/images/generations` for standalone images and `/v1/images/edits` with one or more input images for thumbnail edits.

OpenAI Computer use docs explicitly advise isolated browsers or VMs, allowlists, and a human in the loop for purchases, authenticated flows, destructive actions, or hard-to-reverse actions. This is where Margot must be stricter than RileyJarvis.

Exa's Search endpoint lets an agent search the web and extract contents from results. RileyJarvis uses `https://api.exa.ai/search` with text extraction for short research briefs. For Margot, Exa-style search is useful only as one research lane behind source ranking, provenance, and wiki writeback.

## What Margot Should Absorb

Adopt these patterns:

- Voice-first companion shell: keep Margot conversational and interruptible, with visible work artifacts instead of hidden "I looked it up" summaries.
- Artifact panel as operating surface: research briefs, source links, diagrams, thumbnails, local notes, task progress, and decision packets should render in one persistent panel.
- Explicit computer-use mode: Margot should visually and logically switch into a constrained operator mode before GUI control.
- Persistent numbered media board: Riley's thumbnail board is a strong pattern for Synthex, Remotion, ad variants, and founder-video assets.
- Tool-menu affordance: "show me the menu" is a useful recovery phrase for discoverability without a landing page.
- Local-first runtime data: runtime notes, images, screenshots, and board state should stay local until deliberately promoted to Wiki, Linear, Supabase, or client deliverables.

Do not adopt these directly:

- Do not bypass Margot/Pi-CEO's existing [[computer-use-integration-2026-05-13]] audit and kill-switch path with raw unlogged AppleScript actions.
- Do not let typing/submitting into arbitrary apps become generally approval-free. Riley's demo optimises for flow; Margot optimises for trust.
- Do not treat Exa snippets as sufficient evidence for Wiki updates. Sources need source-tiering, provenance, and cross-checks.
- Do not store private founder/client media in an unclassified generic `data/` folder without lifecycle rules.
- Do not add another standalone companion repo before deciding whether this belongs in Pi-Dev-Ops, Unite-Group cockpit, Hermes, or Margot's own runtime.

## Margot 10x Design Direction

Margot 10x should be RileyJarvis plus the Unite-Group brain, skills, and safety model:

1. **Brain-backed voice shell:** Margot starts with [[knowledge-substrate-wrapper-protocol]], reads Brain-1 Wiki, uses source pointers, and only then opens external research.
2. **Skills-native tool menu:** the menu should be generated from Pi-Dev-Ops skill registry data, not hand-written static bullets. Top-level groups: Research, Build, Review, Computer Use, Media, Client Ops, Wiki, Linear, Calendar, Email, Security.
3. **Artifact workbench:** every significant Margot turn produces a visible artifact: source brief, decision packet, thumbnail board, diagram, Linear packet, or wiki draft.
4. **Governed computer use:** reuse the Hermes/Codex computer-use lane, audit every action, keep `TAO_SCREEN_DISABLED` style kill-switches, and require hard gates for public, costly, destructive, contractual, credentialed, or privacy-sensitive actions.
5. **Wiki writeback loop:** after research, Margot should produce durable wiki pages, update `Wiki/index.md`, append `Wiki/log.md`, and move Sources to Completed only after successful materialisation.
6. **Skill library amplification:** surface 131 local Pi-Dev-Ops skills as callable capabilities, with `agentskills-manifest` as the registry contract and [[building-great-agent-skills]] as the quality rubric.
7. **Media production lane:** adapt the numbered thumbnail board to Synthex/Remotion: reference images, generated variants, selected outputs, edit lineage, licence/source ledger, and publish approval state.
8. **Action-boundary judge:** before external action, route through the existing judge/evaluator pattern. Internal reversible drafting is autonomous; irreversible execution is gated.

## First Implementation Slice Later

This Source does not approve building yet. The clean later slice is:

- Create a Margot Companion shell spec, not a fork.
- Define a generated skill-menu contract from `skills/*/SKILL.md` plus `agentskills.json`.
- Add a local artifact workbench abstraction that can render Markdown, source briefs, Mermaid, media boards, and action packets.
- Bind computer-use calls to the existing audited [[computer-use-integration-2026-05-13]] path.
- Add a "promote to Wiki" command that writes draft pages through the existing wiki-ingest rules.

## Decision

**Adopt the pattern, not the codebase.** RileyJarvis is a strong proof of the human interface. Margot's advantage is not a nicer face; it is the combination of Pi-Dev-Ops skills, Brain-1 Wiki, audited computer use, source-grounded research, Linear/CRM routing, and hard action boundaries.

## Sources

- Source note: `Sources/I Built a Real AI Jarvis That Controls My Computer.md`
- GitHub: `https://github.com/rbrown101010/rileyjarvis`
- OpenAI Realtime: `https://developers.openai.com/api/docs/guides/realtime`
- OpenAI WebRTC: `https://developers.openai.com/api/docs/guides/realtime-webrtc`
- OpenAI Realtime conversations/function calling: `https://developers.openai.com/api/docs/guides/realtime-conversations#function-calling`
- OpenAI Images: `https://developers.openai.com/api/docs/guides/images-vision`
- OpenAI Computer use: `https://developers.openai.com/api/docs/guides/tools-computer-use`
- Exa Search: `https://exa.ai/docs/reference/search`

## Related

[[margot-conversation-os]] · [[pi-ceo-architecture]] · [[computer-use-integration-2026-05-13]] · [[building-great-agent-skills]] · [[agentic-engineering-harness-2026-05-21]] · [[knowledge-substrate-wrapper-protocol]]

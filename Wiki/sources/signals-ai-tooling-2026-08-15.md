---
type: wiki
updated: 2026-08-15
---

# AI tooling & agent-engineering signals — AI Labs channel ingest, 2026-08-15

First ingest from **AI Labs** (`@AILABS-393`, channel `UCelfWQr9sXVMTvBzviPGlFw`, ~1.1M-view
recent window). Diffed all 30 recent video IDs against the 678 YouTube IDs already in the
vault: **zero overlap** — this channel was a complete blind spot. Channel index and the
per-video table: [[ailabs-channel-2026-08-scan]].

**Method note.** Video *metadata* (titles, ages, view counts) is first-hand from YouTube's own
channel payload. Video *content* is not verified — watch pages returned HTTP 429 and no
transcript was captured. Every finding below was therefore re-derived from primary sources
(Anthropic, OpenAI, Google Cloud, Meta, Nous, Block) rather than from the videos.

## The headline: one of three "-engineering" disciplines is real

- **Loop engineering — official.** Anthropic blog 2026-06-30 + webinar 2026-07-24 + SDK
  cross-link. Four-type taxonomy (turn-based / goal-based / time-based / proactive) mapping
  1:1 to `/goal`, `/loop`, and proactive scheduling. [[anthropic-loop-engineering-getting-started]]
- **Graph engineering — community coinage.** Anthropic has never announced it. Emerged from X
  on 2026-07-18 (Steinberger, Husain). [[graph-engineering-community-coinage]]
- **Fleet engineering — community coinage**, attributed elsewhere to LangChain/LangSmith Fleet.
  "FleetView" appears only in user-filed GitHub issues; the official name is **agent view**.

Net: the channel's *pointers* are reliable, its *framing* is not. Ingest rule going forward —
**ingest a video only when it names a shipped feature**, then verify against the vendor.

## Shipped things worth acting on

- **Agent Skills is now a cross-vendor open standard** (agentskills.io) with ~40 named
  adopters incl. Codex, Cursor, Copilot, VS Code, Hermes. Six spec fields only; Claude Code's
  extra frontmatter is non-portable. Codex reads `.agents/skills/`, not `.claude/skills/`.
  [[agent-skills-open-standard]]
- **Dynamic workflows** (2026-05-28, v2.1.154+) — the plan lives in code, not context.
  16 concurrent / 1,000 agents per run; fan out across *many short* agents because resume
  re-runs everything after the first unfinished agent. [[anthropic-dynamic-workflows-claude-code]]
- **Cross-session messaging** (v2.1.224, ~2026-08-05) — sideways edges between independent
  sessions, with an explicit untrusted-input model worth copying.
  [[anthropic-cross-session-messaging]]
- **Google's Open Knowledge Format** (2026-06-12, v0.2 2026-07-24) — formalises the Karpathy
  LLM-wiki pattern *this vault already implements*, and adds filterable trust/freshness
  frontmatter (`generated`, `verified`, `stale_after`, `status`). Direct upgrade path.
  [[google-open-knowledge-format]]
- **Meta's Astryx** (2026-06-18, MIT) — first major design system built for agents rather than
  readers: MCP server, `--json` typed envelopes, `--dense` docs, agent-rule-file generation.
  [[meta-astryx-design-system]]
- **Claude Design `/design-sync`** (overhaul 2026-06-17) — design-system import + Claude Code
  handoff. Note: no documented Tailwind/React export. [[anthropic-claude-design]]
- **Claude Fable 5** (2026-06-09; suspended 06-12, restored 07-01) — best documented model for
  UI design; adaptive thinking always on; **prompts asking the model to "show your thinking"
  trigger refusals**. [[anthropic-prompting-claude-fable-5]]
- **GPT-5.6 Sol/Terra/Luna** (2026-07-09) — `gpt-5.6` alias defaults to Sol; official guidance
  says test one reasoning level *lower* on migration. [[openai-gpt-5-6-sol]]
- **Hermes Agent** (Nous, MIT) — agentskills.io-compatible skills; drives Claude Code via print
  mode. "Basically free" = local models (64K context floor), free hosted tiers, or Claude
  **Max** OAuth (Pro explicitly excluded). [[nous-hermes-agent]]
- **Buzz** (Block, 2026-07-21, Apache-2.0) — per-agent Nostr keypairs so every agent action is
  individually attributable and revocable. Approval gates unfinished; watch, don't deploy.
  [[block-buzz-agent-workspace]]

## Market signal
Forward Deployed Engineering is now a named, well-paid role at both Anthropic ($280–320K) and
OpenAI ($162–280K), and Anthropic's own JD names the artefacts that define the practice:
**MCP servers, sub-agents, and agent skills**. [[forward-deployed-engineering-2026]]

## Actions taken
- 14 new wiki notes under `Wiki/knowledge/agent-engineering/` (+ 2 in `ai-llm`, 1 in `business`).
- CARSI implementation plan written to the repo: `docs/agent-framework/AILABS_ADOPTION_PLAN_2026-08.md`.

## Open loop
No transcripts captured. The Obsidian Web Clipper path used for `Sources/Completed` notes
captures description + transcript directly and should be the collection method for this
channel going forward.

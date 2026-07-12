# Hermes Agent — Current State (2026-05-20)

**Version**: v0.14.0 (2026-05-16)  
**Status**: Up to date after `hermes doctor --fix`

## Key Fixes Applied (2026-05-20)

- ✅ Created missing symlink: `~/.local/bin/hermes → /Users/phill-mac/.hermes/hermes-agent/venv/bin/hermes`
- ✅ Profile `empire` remains healthy (config v23)
- ✅ All core tools available except those blocked by missing credentials

## Remaining Items Requiring Manual Action

1. Add `~/.local/bin` to your shell PATH (so `hermes` works from any terminal)
2. Run `hermes setup` to configure missing API keys (Anthropic, xAI, web search tools, etc.)
3. Run `hermes memory setup` (Honcho not yet configured)

## Current Tool Surface (Post-Fix)

**Fully Available**:
- browser, clarify, code_execution, computer_use, cronjob, terminal, delegation, file, image_gen, memory, moa, session_search, skills, todo, tts, vision, video, kanban (runtime-gated)

**Blocked / Partial**:
- web search (missing EXA, Tavily, Firecrawl, Parallel)
- x_search, discord, homeassistant, video_gen, browser-cdp
- Anthropic API (invalid key)

**Auth Status**:
- OpenAI Codex: ✅ Logged in
- Nous Portal, Gemini, MiniMax, xAI: Not logged in

## Integration Notes for Margot & Pi-CEO

- Hermes is now the primary conversational operating layer.
- The Nexus semantic layer (`semantic_search` RPC) should be exposed as a first-class Hermes tool.
- Any new Hermes skill or MCP update should be immediately documented in `Wiki/schema-layer.md` and `Wiki/hermes-agent-current-state-2026-05-20.md`.

## Related Pages

- [[schema-layer]]
- [[hermes-agent-current-state-2026-05-20]] (this page)
- [[nexus-semantic-search-pipeline]]

_Last updated: 2026-05-20 after `hermes doctor --fix`_
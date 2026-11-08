---
title: Claude–Codex–Hermes shared Second Brain MCP wiring — 19/07/2026
created: 2026-07-19
source: capture
---

Verified on Phill’s MacBook Pro on 19/07/2026:

- Shared MCP server root: /Users/phillmcgurk/2nd-brain
- Server: second-brain-mcp/server.py --all-wikis
- Codex config: ~/.codex/config.toml uses cwd = "/Users/phillmcgurk/2nd-brain", startup_timeout_sec = 120. Direct unite_group_health and search calls succeeded.
- Hermes config: ~/.hermes/config.yaml uses uv run --directory /Users/phillmcgurk/2nd-brain ... and connect_timeout: 60. Hermes loader returned 20 tools.
- Claude user config initially failed because its MCP entry omitted the working directory and resolved second-brain-mcp/server.py from /Users/phillmcgurk. Corrected command:
  /Users/phillmcgurk/.hermes/bin/uv run --directory /Users/phillmcgurk/2nd-brain --python 3.12 --with fastmcp>=2.0 second-brain-mcp/server.py --all-wikis
  After correction, claude mcp get/list reported Connected.
- Mac Mini Hermes was independently wired by the active Claude CLI using its machine-specific vault path /Users/phill-mac/2nd Brain and verified with 20 tools.
- Codex read-only tools search, find_similar, health, stats, skills are explicitly pre-approved; write tools remain gated.
- Important architecture boundary: all three agents now share repositories, MCP capability, and vault knowledge, but live chat/session context is not automatically shared. Use the Second Brain or a deliberate handoff note for durable cross-agent coordination.

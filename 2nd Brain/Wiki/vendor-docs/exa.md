---
type: wiki
updated: 2026-10-21
source: Unite-Group nexus-docs-watch, branch automation/nexus-docs-intelligence @ c6e4fe36f2 (fetched 2026-10-17)
baseline: 2026-07-12 (changes are cumulative since then)
---

# Exa — developer docs digest

## Changelog
Source: https://exa.ai/docs/changelog
- Sep 24, 2026: Agent Ultra. `effort: "ultra"` on an Exa Agent run for large list building and deep multi-source research. Metered at standard Agent rates, default cap $20 per run (`budget.maxCostDollars`); `budget.maxDurationSeconds` 5 minutes to 3 hours; `POST /agent/runs/{id}/stop` ends a run and keeps results so far.
- Aug 28, 2026: Dynamic Highlights (research preview) in the Contents API: returns the most useful information across a result set for agents and RAG.
- Jul 23, 2026: Publication research expanded (350M publications); query with the `publication` search category.
- Jul 1, 2026 and Jun 2026: Exa Agent and Exa Connect (premium data partners inside an Agent run) added to the hosted MCP server and API.
- Changelog restructured from monthly to dated entries; older entries (Instant search, Monitors, Deep revamp, pricing update) are carried over, bodies not re-diffed.

## Contents API
Source: https://exa.ai/docs/contents/quickstart.md
- Contents features are also available inside Search for returned URLs at no extra charge up to 10 results per search, then $1 per 1000 pages; Exa recommends Search with `contents: { highlights: true }` over Contents for web-search tool use.
- `POST /contents` with `ids` plus a `query` returns query-relevant highlights (SDK: `exa.get_contents(urls, highlights={"query": ...})`).

## Docs index
Source: https://exa.ai/docs/llms.txt
- Hosted MCP server: https://mcp.exa.ai/mcp (ChatGPT, Codex, Claude, Grok, Cursor and other MCP clients; search, page fetch, Exa Agent, Exa Connect).
- Agent skills: `npx skills add exa-labs/agent-skills` (Build with Exa, Exa Search, Exa Contents).
- Auth: `Authorization: Bearer $EXA_API_KEY` or `x-api-key`; SDKs `exa-py`, `exa-js` read `EXA_API_KEY`.
- Exa Connect partners listed: Fiber.ai, Similarweb, Baselayer, Polymarket, Macrobond, Affiliate.com, Particle, Financial Datasets.
- New data-index pages (news, code, companies and people, financial, research, legal, security, sports/weather/places) and Exa Snapshot (pin Search/Contents to a stored page version).

## Search API reference
Source: https://exa.ai/docs/reference/search
- 402 responses: standard error envelope when out of credits or over a spending budget; on x402-priced endpoints, requests without an API key get an `X402_PAYMENT_REQUIRED` challenge.
- Some request parameters are marked deprecated, no effect, ignored by the API.

## Watch next
- No dated retirements found in the retained diffs. The April 1, 2026 "API Deprecation Notice" entry exists in the changelog but its body was not in the diff.

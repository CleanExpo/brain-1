---
type: wiki
updated: 2026-10-21
source: Unite-Group nexus-docs-watch, branch automation/nexus-docs-intelligence @ c6e4fe36f2 (fetched 2026-10-17)
baseline: 2026-07-12 (changes are cumulative since then)
---

# Apify — developer docs digest

## API v2
Source: https://docs.apify.com/api/v2
- API doc version `v2-2026-10-08T073338Z`.
- Rate limits per resource: 35 req/s for request-queue batch add/delete and list-and-lock-head; 100 req/s for downloading key-value store records as ZIP and listing KV keys; 350 req/s for request lock prolong/delete.

## MCP integration
Source: https://docs.apify.com/mcp
- Coding agents (Claude Code, Cursor, Copilot, Codex) are steered to the Apify plugin, which installs the MCP server plus Agent Skills in one step.
- Recommended remote connection (https://mcp.apify.com) uses OAuth; an API token is only needed for the local stdio server or Bearer option. `apify mcp install <client>` writes client config.
- Default tool set: `actors` and `docs` categories, `apify/rag-web-browser`, `apify/web-fetch`, and `report-problem`.
- New: use without an Apify account via agentic payments (Skyfire works only with pay-per-event Actors; prepaid token via agentic payments as a Bearer token for limited-permission Actors).
- Earlier retained note: SSE transport removal was dated April 1, 2026; Streamable HTTP is the transport.

## Platform changelog
Source: https://apify.com/change-log?_format=html
- Oct 6, 2026: Store categories by use case (assigned by Apify; filter by industry, output type, target site, Actor type such as MCP server).

## JavaScript SDK changelog
Source: https://docs.apify.com/sdk/js/reference/changelog
- `Apify.metamorph()` is now a shortcut for `ApifyClient.task(taskId).metamorph(input, options)`, honouring `ACTOR_RUN_ID` from env vars.

## Watch next
- No upcoming dated retirements found (the SSE removal of 2026-04-01 has passed).

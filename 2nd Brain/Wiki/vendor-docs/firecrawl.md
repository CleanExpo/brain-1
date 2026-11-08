---
type: wiki
updated: 2026-10-21
source: Unite-Group nexus-docs-watch, branch automation/nexus-docs-intelligence @ c6e4fe36f2 (fetched 2026-10-17)
baseline: 2026-07-12 (changes are cumulative since then)
---

# Firecrawl — developer docs digest

## Docs index
Source: https://docs.firecrawl.dev/llms.txt
- Positioning: "web data API for AI agents" (search, scrape, interact). Firecrawl MCP supports keyless access, account sign-in, or API key.
- Enterprise features documented: SSO and SCIM, IP restrictions (allowlist/CIDR on API keys), Key restrictions (lock a key to formats and endpoints), Threat Protection (block risky URLs), SIEM audit logging (Microsoft Sentinel first). All enforced server-side.
- Billing pages: Billing, Rate Limits, Partner Credits (eligibility, expiration, plan limits).
- Scrape features: Faster Scraping via `maxAge` (stated up to 500% faster), Change Tracking, Enhanced Mode, Proxies, JSON mode, Batch Scrape. v2 docs are 221 pages.

## GitHub releases
Source: https://github.com/firecrawl/firecrawl/releases
- Retained diff is page chrome only; no release facts captured. UNPROVEN: check the repo for tags.

## Product changelog
Source: https://www.firecrawl.dev/changelog
- Banner: Alexandria launched with a $75M Series B (Alexandria is a provider marketplace; 200+ providers).
- Oct 15, 2026: Fireround, funding-data provider (hourly refresh); usable via Alexandria in ChatGPT/Claude, and via the Firecrawl API or MCP.
- Oct 13, 2026: Marketing Data Pack in Alexandria (Similarweb, Oriane, Firecrawl Trends, Particle, Icons Computer, Wayback Machine) through one Firecrawl connection.
- Oct 8, 2026: Universal Scrape: `/scrape` now also reads PDFs, images, Word, spreadsheets and presentations by URL, and routes to Alexandria providers (Apollo, FullEnrich, Data Legion, Fiscal.ai, Benzinga, Particle) using your Firecrawl key and credits.
- Oct 8, 2026: some providers need an org admin to accept provider terms before the first call; check docs for provider pricing.
- Oct 8, 2026: plugins for ChatGPT and Codex, Claude connector, and a Claude Code plugin.
- Oct 6, 2026: fantasy sports data live in Alexandria.

## Watch next
- No dated retirements found in the retained diffs.

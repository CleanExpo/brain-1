---
type: wiki
updated: 2026-11-25
---

# Shopify knowledge hub (start here)

The single entry point for everything Unite-Group holds on Shopify, built 25/11/2026 for the Bulcs and BEWG stores and for training our own agents to design and run Shopify stores. It has three layers: wiki pages written by us (summaries with sources), a full local copy of Shopify's own docs (for search and agent grounding), and live routes to always-current docs.

## Layer 1: wiki pages (our summaries, sourced and dated)

| Page | Covers |
|---|---|
| [[shopify-developer-reference]] | Hosting, themes, Admin GraphQL API, products and inventory, bulk import, webhooks, Dev MCP install |
| [[shopify-developer-docs-map-and-ai-skills]] | Map of every shopify.dev area, the official AI Toolkit skills, MCP endpoints for agents, API versioning, 2026 changelog highlights |
| [[shopify-selling-2026-2027]] | 2026 Editions, every way to sell (Online Store, Shop, POS, B2B, Markets, marketplaces, headless, agentic commerce), merchant AI tools, fit for a B2B equipment supplier |
| [[shopify-woocommerce-migration-go-live-au]] | Moving WooCommerce to Shopify in Australia, Shopify Payments owner details, DNS, redirects, launch checklist, AU legal basics |
| [[client-website-rebuild-intake-checklist]] | What to collect from any client before a rebuild, and the go-live path |
| [[bulcs-website-rebuild-requirements-2026-11-25]] | The Bulcs and BEWG specifics, decisions and the unsent request to Ivi |
| [[bulcs-stock-import-to-shopify-2026-11-25]] | Getting the Bulcs stock take into Shopify |
| [[zoho-developer-reference]] | Zoho, including Zoho Inventory's native Shopify sync |

Key facts checked against the source on 25/11/2026: current Admin API version 2026-10; new API versions every quarter, each supported at least 12 months (source: https://shopify.dev/docs/api/usage/versioning.md, seen 2026-11-25); Editions in 2026 were Winter '26 "Renaissance", Spring '26 "Everywhere" and Fall '26 "Exponential" (source: https://www.shopify.com/editions, seen 2026-11-25).

## Layer 2: full local copy of Shopify's docs

Location: `~/knowledge-cache/shopify/pages/` on the MacBook (not in git, not synced to Supabase).

- help.shopify.com: every English page in Shopify's Markdown sitemap, 2,685 pages (2,616 merchant manual, 66 partners, 3 affiliates). Shopify publishes these as Markdown specifically for AI agents and names `sitemap-markdown-en.xml` as "the preferred list for agent ingestion" (source: https://help.shopify.com/llms.txt, seen 2026-11-25).
- shopify.dev: 3,189 guide and overview pages (apps, themes, headless, Liquid, CLI, extensions, agents), each served as Markdown by adding `.md` to the URL (observed 2026-11-25). Left out: the per-object API reference pages (about 5,460 pages of Admin GraphQL, Storefront, Customer and Partner object, query and mutation entries), which agents should read live through the Dev MCP instead, and the paths shopify.dev's robots.txt disallows (shipping-partner-platform, shop-partners, shop-users, beta).
- Manifests with URL, status, size, SHA-256 and fetch time: `manifest-help.csv`, `manifest-dev.csv`. URL lists: `help-urls.txt`, `dev-urls.txt`. Refresh script: `mirror_shopify.py` (resumable; delete a page file to force a re-fetch).
- Search it with `grep -ril "<term>" ~/knowledge-cache/shopify/pages/help.shopify.com/en/manual/b2b`, or point an agent at the folder.

Why it is not in the wiki itself: the text is Shopify's, and the wiki is pushed to GitHub (brain-1) and copied into the Supabase `wiki_pages` corpus. About 5,900 copied pages would also swamp the roughly 816 pages of our own knowledge in search. The wiki holds our summaries and the links; the cache holds the full text for internal use.

Status of this mirror: see the "Mirror run" line at the end of this page.

## Layer 3: live, always-current routes

- Any Help Center page as Markdown: add `.md` to the English URL, for example `https://help.shopify.com/en/manual/b2b.md` (source: https://help.shopify.com/llms.txt, seen 2026-11-25).
- Any shopify.dev page as Markdown: add `.md` (observed 2026-11-25).
- Shopify AI Toolkit for coding agents (docs search, GraphQL and Liquid validation, store management through Shopify CLI): Claude Code install `claude plugin install shopify-ai-toolkit@claude-plugins-official` (source: https://shopify.dev/docs/apps/build/devmcp, seen 2026-11-25). Telemetry is on by default; opt out with `OPT_OUT_INSTRUMENTATION=true` (same source). Installing it on our machines goes through the skill-watch review, not straight in.
- Shopify Dev MCP server (local docs and schema search, no login): `claude mcp add --transport stdio shopify-dev-mcp -- npx -y @shopify/dev-mcp@latest` (same source).

## Using this to train our agents for Ivi (plan, not yet built)

The goal Phill set on 25/11/2026: use this knowledge to design and generate standout Shopify stores for Bulcs and BEWG. The working approach (lead session recommendation) is grounding, not model fine-tuning: our agents read the right pages at the moment they work, so answers stay current when Shopify changes.

1. Store-design agent: reads [[shopify-selling-2026-2027]], the theme docs in the cache (`shopify.dev/docs/storefronts/themes`) and the house design rules (Open Horizon, Niche Agentic Products v2.0 per the Nexus doctrine) to produce the Bulcs and BEWG store concepts.
2. Catalogue agent: turns the Bulcs stock take into Shopify product and inventory CSVs ([[bulcs-stock-import-to-shopify-2026-11-25]]), checking every row back to the source sheet.
3. Launch agent: works the go-live path in [[shopify-woocommerce-migration-go-live-au]] and [[client-website-rebuild-intake-checklist]].
4. Each agent cites the page it used; anything not found in the docs is labelled UNVERIFIED.

Before any of this is built it goes through /spm, so the spec and acceptance tests are written first.

## Unknowns (UNVERIFIED)

- Whether Shopify's terms allow the local mirror to be used beyond internal reference (the Help Center invites agent ingestion; redistribution was not assessed). Keep it internal.
- Whether the AI Toolkit's telemetry is acceptable for client work.
- Winter '27 Edition: not announced on https://www.shopify.com/editions as of 25/11/2026.

Cross-refs: [[bulcs-holdings]] · [[website-factory-plan-and-schedule-2026-10-24]]

Mirror run: 25/11/2026, finished without failures. Help Center 2,685 of 2,685 URLs fetched; shopify.dev 3,189 of 3,189 URLs fetched (2,851 new, 338 already on disk because several URLs resolve to the same page). Result: 5,538 unique Markdown files, 66 MB, in ~/knowledge-cache/shopify/pages/ (manifests list each URL with its SHA-256).

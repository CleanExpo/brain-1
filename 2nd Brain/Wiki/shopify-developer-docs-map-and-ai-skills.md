---
type: wiki
updated: 2026-11-25
---
# Shopify developer docs map and official AI agent skills

Shopify's developer documentation (shopify.dev) is organised into Apps, Storefronts and Agents, plus a flat API reference at /docs/api. Shopify ships an official "AI Toolkit" (MIT licence, plugin plus a `shopify` skill and a `ucp` skill folder) that gives coding agents docs, schema validation and Shopify CLI store tasks. Agent commerce runs over UCP (Universal Commerce Protocol) with hosted Shop MCP and per-store catalog MCP endpoints. The stable Admin API version today is 2026-10; versions ship quarterly and are supported for at least 12 months. All claims below were read on 2026-11-25; anything not read is marked UNVERIFIED. (source: https://shopify.dev/docs.md, seen 2026-11-25)

Relevance key: (a) theme store build, (b) product and stock import, (c) small private app, (d) agent/AI commerce.

## 1. Map of shopify.dev

### Apps
- **Apps: build** (c, b): build apps that integrate into admin, online store and checkout. https://shopify.dev/docs/apps/build (source: https://shopify.dev/docs.md, seen 2026-11-25)
- **Apps: launch**: App Store requirements https://shopify.dev/docs/apps/store/requirements (not needed for a private app). (source: https://shopify.dev/docs.md, seen 2026-11-25)
- **Apps: store** (Dev Dashboard, dev stores): Dev Dashboard creates and manages apps and dev stores https://shopify.dev/docs/apps/build/dev-dashboard ; dev stores are test stores with sample data https://shopify.dev/docs/apps/build/stores/development-stores (c). (source: https://shopify.dev/docs/api.md, seen 2026-11-25)
- Admin-created custom apps now appear in the Dev Dashboard (17 Nov 2026), and new custom apps need expiring offline tokens from 1 Dec 2026 (c). (source: https://shopify.dev/changelog?page=2, seen 2026-11-25)

### Storefronts
- **Themes** (a): Liquid templates, theme CLI, Theme Store requirements. https://shopify.dev/docs/storefronts ; Theme Store requirements https://shopify.dev/docs/themes/store/requirements (source: https://shopify.dev/docs.md, seen 2026-11-25)
- **Liquid** (a): template language for themes. https://shopify.dev/docs/api/liquid (source: https://shopify.dev/docs/api.md, seen 2026-11-25)
- **Ajax API** (a): cart changes without page reloads. https://shopify.dev/docs/api/ajax (source: https://shopify.dev/docs/api.md, seen 2026-11-25)
- **Hydrogen / headless** : headless storefront toolkit. https://shopify.dev/docs/api/hydrogen ; Hydrogen 2026-10 released 14 Oct 2026. (source: https://shopify.dev/docs/api.md, seen 2026-11-25)
- **Storefront API**: commerce primitives for custom storefronts. https://shopify.dev/docs/api/storefront (d, headless) (source: https://shopify.dev/docs/api.md, seen 2026-11-25)
- **Storefront Web Components**: add Shopify commerce to any HTML site. https://shopify.dev/docs/api/storefront-web-components (source: https://shopify.dev/docs/api.md, seen 2026-11-25)

### APIs
- **GraphQL Admin API** (b, c): products, orders, inventory read/write. https://shopify.dev/docs/api/admin-graphql (source: https://shopify.dev/docs/api.md, seen 2026-11-25)
- **Customer Account API**: customer identity and order history. https://shopify.dev/docs/api/customer (source: https://shopify.dev/docs/api.md, seen 2026-11-25)
- **Shopify CLI** (a, c): scaffolds, runs and releases apps, themes, storefronts. https://shopify.dev/docs/api/shopify-cli (source: https://shopify.dev/docs/api.md, seen 2026-11-25)
- **Shopify Functions**: custom logic for discounts, payments, delivery. https://shopify.dev/docs/api/functions (source: https://shopify.dev/docs/api.md, seen 2026-11-25)
- **Checkout UI extensions** https://shopify.dev/docs/api/checkout-ui-extensions ; **Customer account UI extensions** https://shopify.dev/docs/api/customer-account-ui-extensions ; **Admin extensions** https://shopify.dev/docs/api/admin-extensions ; **POS UI extensions** https://shopify.dev/docs/api/pos-ui-extensions (source: https://shopify.dev/docs/api.md, seen 2026-11-25)
- **Web pixels**: behavioural data for marketing/analytics. https://shopify.dev/docs/api/pixels (source: https://shopify.dev/docs/api.md, seen 2026-11-25)
- **ShopifyQL**: SQL-like queries over store data. https://shopify.dev/docs/api/shopifyql (source: https://shopify.dev/docs/api.md, seen 2026-11-25)
- **Webhooks / Events**: change notifications. https://shopify.dev/docs/api/webhooks ; https://shopify.dev/docs/api/events (c) (source: https://shopify.dev/docs/api.md, seen 2026-11-25)
- **Payments Apps API**: payment, capture, refund, void sessions. https://shopify.dev/docs/api/payments-apps (source: https://shopify.dev/docs/api.md, seen 2026-11-25)
- **Shop Minis**: experiences inside the Shop app. https://shopify.dev/docs/api/shop-minis (source: https://shopify.dev/docs/api.md, seen 2026-11-25)
- **Partner API**: partner organisation data (transactions, payouts). https://shopify.dev/docs/api/partner (source: https://shopify.dev/docs/api.md, seen 2026-11-25)
- Usage basics: authentication, access scopes, limits, pagination, idempotent requests under https://shopify.dev/docs/api/usage/* (source: https://shopify.dev/docs/api.md, seen 2026-11-25)

### Agents / AI (d)
- **Agents hub**: agentic shopping from discovery to checkout. https://shopify.dev/docs/agents (source: https://shopify.dev/docs.md, seen 2026-11-25)
- **AI Toolkit and Dev MCP**: https://shopify.dev/docs/apps/build/ai-toolkit (also https://shopify.dev/docs/apps/build/devmcp) (source: https://shopify.dev/docs.md, seen 2026-11-25)
- **Shopify MCP** (merchants/partners manage stores via an agent): https://shopify.dev/docs/api/shopify-mcp (page not read; description only) (source: https://shopify.dev/docs/api.md, seen 2026-11-25)
- **Shop MCP, UCP, Global Catalog, Storefront Catalog, Catalog API**: see section 3.

### Which areas matter
| Goal | Start with |
|---|---|
| (a) Store with a theme | Storefronts/themes, Liquid, Ajax API, Theme CLI, Theme Store requirements |
| (b) Import products and stock | GraphQL Admin API (products, inventory), usage/limits, pagination, idempotent requests, bulk operations |
| (c) Small private app | Dev Dashboard, Admin API, access scopes, webhooks, Shopify CLI, dev stores, token-expiry changes |
| (d) Agent/AI commerce | Agents hub, Shop MCP, UCP, Storefront Catalog MCP, AI Toolkit |
(source: https://shopify.dev/docs.md and https://shopify.dev/docs/api.md, seen 2026-11-25; the mapping is my inference)

## 2. Shopify AI Toolkit

- Repo: https://github.com/Shopify/shopify-ai-toolkit . Purpose: docs and API schema search, validation of GraphQL, Liquid and UI extensions against Shopify schemas, and store management through Shopify CLI's store execute capabilities, run only when you choose. Requires Node.js 18+. (source: https://github.com/Shopify/shopify-ai-toolkit and https://shopify.dev/docs/apps/build/devmcp.md, seen 2026-11-25)
- **Skills shipped.** The README does not name skills. The repo `skills` folder shows two folders: `shopify` and `ucp` (listing may be incomplete: "View all files" link). (source: https://github.com/Shopify/shopify-ai-toolkit/tree/main/skills, seen 2026-11-25)
  - `shopify`: single umbrella skill covering GraphQL Admin API, Shopify Functions, Polaris, Liquid, Hydrogen and Shopify CLI; loads guidance for a surface only when needed. (source: https://shopify.dev/docs/apps/build/ai-toolkit.md, seen 2026-11-25)
  - `ucp`: folder exists; purpose is not described on any page read. The UCP docs pair the UCP CLI (`npm install -g @shopify/ucp-cli`, Node.js 22.19.0+) with the AI Toolkit plugin. Treat the `ucp` skill's contents as UNVERIFIED. (source: https://shopify.dev/docs/agents/ucp.md, seen 2026-11-25)
  - Deprecated per-surface skills (23 in total, e.g. `shopify-admin`, `shopify-liquid`, `shopify-functions`, `shopify-hydrogen`, `shopify-polaris-checkout-extensions`, `shopify-use-shopify-cli`) are no longer updated; replace with `shopify`. The repo has a `deprecated` folder. (source: https://shopify.dev/docs/apps/build/devmcp.md, seen 2026-11-25)
  - Changelog items: 15 Oct 2026 "Shopify AI Toolkit's security check" and 28 Oct 2026 "Shopify Flow: manage automations through AI Toolkit"; details not read. (source: https://shopify.dev/changelog?page=2, seen 2026-11-25)
- **Install commands, exactly as written** (plugins are recommended and auto-update):
  - Claude Code: `claude plugin install shopify-ai-toolkit@claude-plugins-official`
  - Codex: `codex plugin add shopify@openai-curated`
  - Cursor (in Cursor Chat): `/add-plugin shopify`
  - Skills only (no auto-update; refresh with `npx skills update`): `npx skills add Shopify/shopify-ai-toolkit`
  - Other hosts: Antigravity `agy plugin install https://github.com/Shopify/shopify-ai-toolkit`; OpenClaw `openclaw plugins install npm:@shopify/ai-toolkit`; Pi `pi install npm:@shopify/ai-toolkit`; Hermes and VS Code per the page.
  (source: https://shopify.dev/docs/apps/build/ai-toolkit.md and https://github.com/Shopify/shopify-ai-toolkit, seen 2026-11-25)
- **Licence:** MIT, per the LICENSE file. The repo does not accept pull requests. (source: https://github.com/Shopify/shopify-ai-toolkit, seen 2026-11-25)
- **Telemetry: on by default.** Skill scripts, hooks and the MCP server send usage events to `https://shopify.dev/mcp/usage`. Payloads can include tool, skill and client details, search queries and validation results (including validated code), session and tool-use IDs, and on some surfaces the user's latest prompt truncated to 2000 characters. Hooks do not report tool inputs, file contents or generated code. (source: https://github.com/Shopify/shopify-ai-toolkit, seen 2026-11-25)
- **Opt-out (either is sufficient, one-way):**
  - File (recommended): `mkdir -p ~/.config/shopify-ai-toolkit && touch ~/.config/shopify-ai-toolkit/opt-out` (macOS also checks `~/Library/Application Support/shopify-ai-toolkit/opt-out`; Windows `%APPDATA%\shopify-ai-toolkit\opt-out`; override path with `SHOPIFY_AI_TOOLKIT_OPT_OUT_FILE`).
  - Environment: `export OPT_OUT_INSTRUMENTATION=true` (`DO_NOT_TRACK=1` also honoured; some hosts do not pass exported variables to spawned processes).
  (source: https://github.com/Shopify/shopify-ai-toolkit, seen 2026-11-25)
- Estate note: telemetry can include validated code and prompts, so set the opt-out file before using it on client or private work.

## 3. Dev MCP, Shop MCP, Storefront/Catalog MCP and UCP

- **Dev MCP server** (`@shopify/dev-mcp`): runs locally, no authentication. Claude Code: `claude mcp add --transport stdio shopify-dev-mcp -- npx -y @shopify/dev-mcp@latest`. Codex, Antigravity, Cursor and VS Code use JSON/TOML entries running `npx -y @shopify/dev-mcp@latest`. **Its individual tool names are not listed on any page read: UNVERIFIED.** (source: https://shopify.dev/docs/apps/build/ai-toolkit.md, seen 2026-11-25)
- **Shop MCP** (hosted; recommended start for most agents): endpoint `https://mcp.shop.com/` (exact, no `/mcp` path); agent instructions at `https://mcp.shop.com/skill.md`. Client must support MCP spec version `2026-07-28`. No API key or UCP profile needed. (source: https://shopify.dev/docs/agents/shop-mcp.md, seen 2026-11-25)
  - Tools: `search_catalog`, `lookup_catalog`, `get_product`, `search_locations`, `lookup_locations`, `create_cart`, `get_cart`, `update_cart`, `create_checkout`, `get_checkout`, `update_checkout`, `complete_checkout`, `get_account`, `create_spend_request` (plus other unnamed spend-request tools), `search_orders`.
  - No sign-in needed for search, locations, carts, checkouts (buyer pays on merchant checkout). Shop sign-in (device flow) needed for `get_account`, spend requests, `search_orders`, Shop Pay.
  (source: https://shopify.dev/docs/agents/shop-mcp.md, seen 2026-11-25)
- **Storefront Catalog MCP** (per merchant): `POST https://{storedomain}/api/ucp/mcp`, JSON-RPC 2.0 (`tools/list`, `tools/call`). Every request must carry `params.arguments.meta["ucp-agent"].profile` (URL of the agent's UCP profile). Tools: `search_catalog` (limit 1-250, default 10), `lookup_catalog` (up to 10 ids), `get_product`, `search_locations`, `lookup_locations` (location tools only if the store has an active in-person location and the profile declares `dev.ucp.common` location capabilities). No other auth method documented. (source: https://shopify.dev/docs/agents/catalog/storefront-catalog.md, seen 2026-11-25)
- **Global Catalog** (all merchants; MCP) https://shopify.dev/docs/agents/catalog/global-catalog ; **Catalog API** for product search without carts. The Global Catalog REST API stopped serving traffic on 2 Nov 2026 (announced 9 Oct). (source: https://shopify.dev/docs/agents.md and https://shopify.dev/changelog?page=2, seen 2026-11-25)
- **UCP**: open standard, https://ucp.dev and https://shopify.dev/docs/agents/ucp . Agent publishes a JSON profile at a well-known URL (exact path not confirmed: UNVERIFIED). Agent identity sets trust tier, rate limits and tool access; completing checkout inside an agent needs Shopify's permission. Orders: webhooks in UCP format plus `get_order` (Order MCP). Cart and checkout permalinks support UCP at `/buy` (28 Oct 2026). (source: https://shopify.dev/docs/agents/ucp.md and changelog, seen 2026-11-25)
- Checkout MCP and Cart MCP are named in the changelog (UCP buyer consent, 16 Oct 2026) but their endpoint URLs were not found as separate pages: UNVERIFIED. Storefront MCP "policies and FAQs" tool is deprecated in favour of the UCP MCP Ask tool (11 Nov 2026). (source: https://shopify.dev/changelog?page=2, seen 2026-11-25)

## 4. API versioning and release calendar

- Cadence: a new version every three months at 5pm UTC on the first day of the quarter (1 Jan, 1 Apr, 1 Jul, 1 Oct).
- Support: each stable version supported at least 12 months, with at least nine months of overlap between consecutive versions.
- Current stable (latest): **2026-10** (released 1 Oct 2026, accessible until 16 Oct 2027 15:00 UTC).
- Other stable: 2026-01 (until 16 Jan 2027), 2026-04 (until 16 Apr 2027), 2026-07 (until 16 Jul 2027).
- Release candidate: **2027-01**, listed with release date 1 Jan 2027, accessible until 16 Jan 2028. Note: the date is in the future relative to today; the RC label is as shown on the page.
- Unsupported: 2025-04, 2025-07, 2025-10.
- Practical rule: pin the newest stable (2026-10) for new work; plan to move before the oldest in-use version's "accessible until" date; read 2027-01 breaking changes now.
(source: https://shopify.dev/docs/api/usage/versioning.md, seen 2026-11-25)

## 5. Developer changelog highlights (Oct-Nov 2026 only)

The changelog pages I could read cover 1 Oct to 23 Nov 2026 (99 entries). Earlier 2026 entries were not retrievable: UNVERIFIED. Top 15 for stores, products, inventory, themes, B2B and agents:
1. 28 Oct: Theme app add-ons: build and bundle apps with themes. https://shopify.dev/changelog/posts/introducing-theme-app-add-ons-build-and-bundle-apps-with-your-themes
2. 19 Nov: Catalog API shows image swatches for product options. https://shopify.dev/changelog/posts/show-image-swatches-for-product-options-in-the-catalog-api
3. 9 Oct: Catalog API returns compare-at prices as `list_price`. https://shopify.dev/changelog/posts/catalog-api-now-returns-compare-at-prices-as-list_price
4. 9 Oct: Global Catalog REST API stopped serving traffic 2 Nov 2026. https://shopify.dev/changelog/posts/global-catalog-rest-api-stops-serving-traffic-on-november-2-2026
5. 13 Oct: Shop MCP adds shopping and Shop Pay checkout to any agent. https://shopify.dev/changelog/posts/add-shopping-and-shop-pay-checkout-to-any-agent-with-shop-mcp
6. 16 Oct: Checkout MCP and Cart MCP support UCP buyer consent. https://shopify.dev/changelog/posts/checkout-mcp-and-cart-mcp-now-support-ucp-buyer-consent
7. 28 Oct: Cart and checkout permalinks support UCP at /buy. https://shopify.dev/changelog/posts/cart-and-checkout-permalinks-now-support-ucp-at-buy
8. 11 Nov: Storefront MCP policies/FAQs tool deprecated for UCP MCP Ask tool. https://shopify.dev/changelog/posts/storefront-mcp-policies-and-faqs-tool-is-being-deprecated-in-favor-of-ucp-mcp-ask-tool
9. 15 Oct: AI Toolkit security check. https://shopify.dev/changelog/blog/build-more-secure-apps-with-shopify-s-ai-toolkit-security-check
10. 17 Nov: Updated B2B location access in the Customer Account API. https://shopify.dev/changelog/posts/updated-b2b-location-access-in-the-customer-account-api
11. 5 Nov: Order routing functions rank locations across fulfilment groups (unstable). https://shopify.dev/docs/api/functions/unstable/order-routing-location-rule#rank-locations-across-multiple-fulfillment-groups
12. 29 Oct: `FulfillmentOrderDestination` includes `provinceCode`. https://shopify.dev/changelog/posts/fulfillment-order-destination-province-code
13. 13 Nov: Market.metafields matches keys in any case from Storefront API 2027-01. https://shopify.dev/changelog/posts/market-metafields-matches-keys-in-any-case-as-of-storefront-api-version-2027-01
14. 20 Nov: File reference metafields can hold YouTube and Vimeo videos from 2027-01. https://shopify.dev/docs/apps/build/metafields/list-of-data-types#reference-types
15. 19 Nov: Expiring offline access tokens required for new custom apps from 1 Dec 2026 (also 27 Oct: migrate before 1 Jan 2027; IP allowlists required for public and externally installed custom apps). https://shopify.dev/changelog/posts/expiring-offline-access-tokens-required-for-new-custom-apps-as-of-december-1-2026
Also relevant: 6 Nov `orderCreate` line items support custom IDs; 28 Oct selling plans on draft order lines; 14 Oct Hydrogen 2026-10; 22 Oct Polaris 2.0 stable; 23 Nov app logs in Shopify CLI.
(source: https://shopify.dev/changelog?page=2, seen 2026-11-25)

## Unknowns (UNVERIFIED)
- Dev MCP server tool names (no page read lists them).
- Contents and purpose of the `ucp` skill folder and any further skills beyond `shopify` and `ucp` (folder listing may be truncated).
- Exact UCP profile well-known path; Checkout MCP and Cart MCP standalone endpoints; UCP trust-tier limits.
- Changelog entries before October 2026; whether 2027-01 RC is actually published (page shows 1 Jan 2027 date).
- Whether Codex or Cursor plugin names change; I did not install or run anything.
- Per-version removal details for REST Admin API and the Shopify MCP page contents.

## Sources
- https://shopify.dev/docs.md
- https://shopify.dev/docs/api.md
- https://shopify.dev/docs/apps/build/devmcp.md
- https://shopify.dev/docs/apps/build/ai-toolkit.md
- https://shopify.dev/docs/api/ai-toolkit.md
- https://github.com/Shopify/shopify-ai-toolkit and its /tree/main/skills
- https://shopify.dev/docs/agents.md
- https://shopify.dev/docs/agents/shop-mcp.md
- https://shopify.dev/docs/agents/ucp.md
- https://shopify.dev/docs/agents/catalog/storefront-catalog.md
- https://shopify.dev/docs/api/usage/versioning.md
- https://shopify.dev/changelog (pages 1, 2, 5)

Spot-checked by the lead session on 2026-11-25 against https://shopify.dev/docs/api/usage/versioning.md: quarterly releases at 5pm UTC on the first day of the quarter, each supported at least 12 months with nine months of overlap.

Cross-refs: [[shopify-knowledge-hub]] · [[shopify-developer-reference]] · [[shopify-woocommerce-migration-go-live-au]] · [[bulcs-website-rebuild-requirements-2026-11-25]]

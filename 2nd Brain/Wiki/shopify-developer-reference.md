---
type: wiki
updated: 2026-11-25
---

# Shopify developer reference (hosting, themes, Admin API, inventory, bulk import, webhooks, AI tooling)

Shopify hosts the store itself (storefront, themes, checkout) as part of the plan, so a founder does not need separate web hosting. You only need to host something yourself if you build a custom app, for example a small script that reads a supplier's stock list and updates Shopify through the Admin GraphQL API. For a one-off supplier stock-take, the admin's product CSV import followed by the inventory CSV import is enough and needs no code. For a recurring feed, either a small custom app (productSet plus inventorySetQuantities, or a bulk mutation) or an App Store sync app is the next step. Every claim below carries the page it came from. Anything I could not open or confirm is labelled UNVERIFIED.

## 1. Hosting

- Shopify's pricing page says hosting is included with the plan, with unlimited web hosting listed for every plan. AUD prices shown there: Basic $42/mo yearly or $56/mo monthly, Grow $114 or $149, Advanced $431 or $575, Plus from $3,700. (source: https://www.shopify.com/au/pricing, seen 2026-11-25)
- The Online Store is Shopify's built-in sales channel for webpages, blog and selling; selling needs Basic or higher. The help page does not itself state that hosting is included. (source: https://help.shopify.com/en/manual/online-store, seen 2026-11-25)
- App hosting: the app backend is hosted by the developer on a service of their choice. The deployment page names Vercel, Google Cloud Run, Fly.io and Render. Shopify CLI or the Dev Dashboard deploys app configuration and extensions to Shopify, not the backend. The page mentions no Shopify-managed backend hosting. (source: https://shopify.dev/docs/apps/launch/deployment, seen 2026-11-25)
- Hydrogen is Shopify's headless storefront toolkit. (source: https://shopify.dev/docs/storefronts/headless/hydrogen, seen 2026-11-25)
- Oxygen is the hosting platform for Hydrogen. Deploy by GitHub CI/CD (recommended), custom CI/CD or `npx shopify hydrogen deploy`. That page covers Hydrogen 2026-04 and earlier; 2026-10 and later have different docs. No pricing is stated on the page. (source: https://shopify.dev/docs/storefronts/headless/hydrogen/deployments, seen 2026-11-25)
- Headless is not needed for this use case; the standard Online Store with a theme is the simpler route. (inference, not a Shopify statement)

## 2. Themes

- Themes use Liquid, "Shopify's theme templating language". (source: https://shopify.dev/docs/storefronts/themes, seen 2026-11-25)
- Online Store 2.0 lets you "Add and remove sections from any template, and prepare your theme for app blocks" (migration guide description). (source: https://shopify.dev/docs/storefronts/themes, seen 2026-11-25)
- `shopify theme dev [flags]` uploads the current theme to a store as a development theme and serves a local preview at http://127.0.0.1:9292 with hot reload. Checkout customisations cannot be previewed locally. Development themes are deleted on `shopify auth logout`. (source: https://shopify.dev/docs/api/shopify-cli/theme/theme-dev, seen 2026-11-25)
- Theme Check is a linter for Liquid and JSON in themes and theme app extensions, runnable through Shopify CLI, in CI, or the Language Server. The exact `shopify theme check` command syntax was not shown on the page: UNVERIFIED. (source: https://shopify.dev/docs/storefronts/themes/tools/theme-check, seen 2026-11-25)
- Who hosts themes: the themes page does not say. See section 1 for plan-included hosting.

## 3. Admin GraphQL API

- Current version shown on shopify.dev today: 2026-10, labelled "Latest" on the release notes page. A release candidate 2027-01 is listed. (source: https://shopify.dev/docs/api/release-notes, seen 2026-11-25)
- The API reference page shows `api_version: 2026-10` and endpoint URLs under `/latest`. (source: https://shopify.dev/docs/api/admin-graphql, seen 2026-11-25)
- Requests carry an access token in the `X-Shopify-Access-Token` header. Apps request access scopes at install and should ask only for what they need. (source: https://shopify.dev/docs/api/admin-graphql, seen 2026-11-25)
- Auth grants documented: token exchange (apps embedded in the admin), authorization code grant (apps outside the admin), client credentials grant (server-side work with no merchant session; limited to stores in your organisation). Admin-created legacy custom apps: "You can no longer create these apps." A write scope also grants read. (source: https://shopify.dev/docs/apps/build/authentication-authorization, seen 2026-11-25)
- Dev Dashboard: apps built there for your own store are custom apps for your organisation's stores. A merchant opens it from Settings > Apps > Develop apps, or via the store name menu "View Dev Dashboard". No Partner organisation is needed. Client ID and secrets are Dev Dashboard settings, not in `shopify.app.toml`. (source: https://shopify.dev/docs/apps/build/dev-dashboard, seen 2026-11-25)
- Rate limits are cost-based (leaky bucket). Restore rates by plan: Standard 100 points/second, Advanced 200, Plus 1,000, enterprise (Commerce Components) 2,000. A single query cannot exceed 1,000 points. Each mutation has a default cost of 10. Bucket size per plan is not listed; read `extensions.cost.throttleStatus` at run time. Exceeding returns `THROTTLED`. (sources: https://shopify.dev/docs/apps/build/apis/graphql-admin/rate-limits and https://shopify.dev/docs/api/admin-graphql, seen 2026-11-25)
- Variant creation throttle: after a store reaches 500,000 variants, no more than 10,000 new variants per day (productCreate, productUpdate, productVariantsBulkCreate); 429 on breach; Plus stores exempt. (source: https://shopify.dev/docs/apps/build/apis/graphql-admin/rate-limits, seen 2026-11-25)

## 4. Products and inventory

- `productSet` creates or updates products in one request, designed for syncing from an external system. For list fields such as variants, entries missing from the input are deleted. Default `synchronous: true`; `synchronous: false` returns a `ProductSetOperation` to poll with `productOperation`. Inside a bulk operation it always runs synchronously. Default limit is 2048 variants per product. Needs `write_products`. (source: https://shopify.dev/docs/api/admin-graphql/latest/mutations/productSet, seen 2026-11-25; only the first 100,000 characters of that page were read)
- The sync guide says productSet replaces complete options and variants ("Any existing variants not included here will be deleted") and uses `identifier: { id: "gid://shopify/Product/1" }`; omitting identifier creates a product. It does not cover SKU or inventory. A `customId` identifier option is UNVERIFIED. (source: https://shopify.dev/docs/apps/build/product-merchandising/products-and-collections/sync-data, seen 2026-11-25)
- productSet variants can carry `inventoryQuantities` entries with `locationId`, `name` (examples use "available") and `quantity`. (source: https://shopify.dev/docs/api/admin-graphql/latest/mutations/productSet, seen 2026-11-25)
- Inventory model: `InventoryItem` and `InventoryLevel` are the core objects. Quantity states: `on_hand` is the sum of available, committed, reserved, damaged, safety_stock and quality_control; `incoming` is the only state not physically present. The Admin API cannot adjust or move `committed`. (source: https://shopify.dev/docs/apps/build/orders-fulfillment/inventory-management-apps, seen 2026-11-25)
- The mutation that sets absolute quantities is `inventorySetQuantities`: it sets the `on_hand` or `available` state to a given value. Use it only when acting for the system that is the source of truth; otherwise use `inventoryAdjustQuantities` (relative). Needs `write_inventory`. (sources: https://shopify.dev/docs/apps/build/orders-fulfillment/inventory-management-apps and https://shopify.dev/docs/api/admin-graphql/latest/mutations/inventorySetQuantities, seen 2026-11-25)
- `inventorySetQuantities` input: `name`, `reason`, `referenceDocumentUri`, `quantities` (each `inventoryItemId`, `locationId`, `quantity`, `changeFromQuantity`). From 2026-04, `changeFromQuantity` is required per entry (pass `null` to skip the check); a mismatch returns `CHANGE_FROM_QUANTITY_STALE`. Before 2026-04 the fields were `compareQuantity` and `ignoreCompareQuantity`. The `@idempotent(key: ...)` directive was optional in 2026-01 and is required from 2026-04. (source: https://shopify.dev/docs/api/admin-graphql/latest/mutations/inventorySetQuantities, seen 2026-11-25)
- `inventorySetOnHandQuantities` exists but is marked deprecated; the page recommends `inventorySetQuantities`. (source: https://shopify.dev/docs/api/admin-graphql/latest/mutations/inventorySetOnHandQuantities, seen 2026-11-25)
- Locations: every adjustment is per location; a location is needed to track inventory. (source: https://help.shopify.com/en/manual/products/inventory/setting-up-inventory/import-inventory, seen 2026-11-25)
- SKU matching: the `inventoryItems` query accepts a search `query` with filters `id`, `sku`, `created_at`, `updated_at`; example `inventoryItems(first: 1, query: "sku:'element-151'")`. Shopify does not document SKU as a unique key here; whether SKUs must be unique per store is UNVERIFIED. (source: https://shopify.dev/docs/api/admin-graphql/latest/queries/inventoryItems, seen 2026-11-25)

## 5. Bulk operations and CSV import

- `bulkOperationRunQuery` starts an asynchronous query returning a JSONL file. Up to five bulk queries per shop at once on 2026-01 and later; must finish within 10 days; at most five connections and two nesting levels. Result URLs expire after one week. (source: https://shopify.dev/docs/api/usage/bulk-operations/queries, seen 2026-11-25)
- `bulkOperationRunMutation` flow: write a JSONL file (one mutation input per line, not processed in order); reserve upload with `stagedUploadsCreate` (`resource: BULK_MUTATION_VARIABLES`, `mimeType: "text/jsonl"`, `httpMethod: POST`); call `bulkOperationRunMutation` with the mutation string and `stagedUploadPath`; wait for the `bulk_operations/finish` webhook or poll `bulkOperation(id:)`. Limits: JSONL file cannot exceed 100MB; 24 hours to finish; up to five concurrent bulk mutations per shop from 2026-01; any mutation except the two bulk ones, limited to one connection field. Dev Dashboard apps must enable bulk mutations first. (source: https://shopify.dev/docs/api/usage/bulk-operations/imports, seen 2026-11-25)
- Product CSV (admin > Products > Import): file cannot exceed 15 MB (split if it times out); no row limit stated. Only Title is required for new products; URL handle also needed for variants and updates. Headers are case-sensitive and must match the template. A matching handle is treated as the same product; ticking "Overwrite products with matching handles" replaces values in matching columns, and blank cells overwrite with blank. Once started an import cannot be cancelled. The "Inventory quantity" column applies only to single-location stores; use the inventory CSV for multiple locations. Template: https://help.shopify.com/cdn/shopifycloud/product-knowledge/production/csv/product_template.csv (the template's full column list was not opened: UNVERIFIED). (sources: https://help.shopify.com/en/manual/products/import-export/import-products and https://help.shopify.com/en/manual/products/import-export/using-csv, seen 2026-11-25)
- Inventory CSV (Products > Inventory > Import): file cannot exceed 15 MB; no row limit stated. Required columns: Handle, Location (case-sensitive, must match exactly), Option 1 Value (plus Option 2 and 3 if used). Main columns: On hand (current) and On hand (new); leave On hand (new) blank to leave a quantity alone. SKU is optional and does not update the variant's SKU, so matching is by Handle plus option values, not SKU. If both On hand columns are present and stock changed since the export, those rows are skipped and an email is sent; clearing On hand (current) bypasses that check. Whole numbers only; Incoming, Unavailable, Committed and Available are read-only. (source: https://help.shopify.com/en/manual/products/inventory/setup/inventory-csv, seen 2026-11-25)

## 6. Webhooks

- Subscriptions are declared in `shopify.app.toml` or through the GraphQL Admin API (`webhookSubscriptionCreate`). Destinations: HTTPS URL, Google Pub/Sub, or Amazon EventBridge. Delivery is not guaranteed; run reconciliation jobs. Example topics: `orders/create`, `products/create`, `products/update`. (source: https://shopify.dev/docs/apps/build/webhooks, seen 2026-11-25)
- TOML form: `[[webhooks.subscriptions]]` with `topics = ["products/update"]` and a `uri`; optional `filter`. The `inventory_levels/update` entry was my adaptation of the page's `orders/create` example, not text from the page. `orders/create` needs `read_orders`, which counts as protected customer data needing Dev Dashboard approval. Scopes for products/update and inventory_levels/update: UNVERIFIED. (source: https://shopify.dev/docs/apps/build/webhooks/subscribe/get-started, seen 2026-11-25)
- Inventory topics listed: `inventory_items/create|update|delete` and `inventory_levels/connect|disconnect|update`. Changes to committed, reserved, damaged, safety_stock and quality_control do not trigger webhooks. (source: https://shopify.dev/docs/apps/build/orders-fulfillment/inventory-management-apps, seen 2026-11-25)
- HMAC: each HTTPS delivery has a base64 HMAC-SHA256 in the `X-Shopify-Hmac-SHA256` header, computed over the raw request body with the app's client secret. Read the raw body before JSON parsing, compare in constant time, reject on mismatch. (source: https://shopify.dev/docs/apps/build/webhooks/subscribe/https, seen 2026-11-25)
- Mandatory compliance webhooks: every app distributed through the App Store must subscribe to `customers/data_request`, `customers/redact`, `shop/redact`, declared as `compliance_topics` in TOML; return 200-series, return 401 for a bad HMAC, complete the action within 30 days unless legally required to retain data. The page ties the requirement to App Store distribution; whether a private custom app for your own store must also subscribe is UNVERIFIED. (source: https://shopify.dev/docs/apps/build/compliance/privacy-law-compliance, seen 2026-11-25)

## 7. Official Shopify AI and agent tooling

- Shopify AI Toolkit (agent plugins; recommended by Shopify). Claude Code install, exactly as shown: `claude plugin install shopify-ai-toolkit@claude-plugins-official`. Codex: `codex plugin add shopify@openai-curated`. Cursor: `/add-plugin shopify`. MIT licence. It provides docs and schema search, code validation (GraphQL, Liquid, UI extensions) and store management through Shopify CLI. A telemetry hook is on by default; opt out with `OPT_OUT_INSTRUMENTATION=true` or the file `~/.config/shopify-ai-toolkit/opt-out`. (sources: https://shopify.dev/docs/apps/build/devmcp and https://github.com/Shopify/shopify-ai-toolkit, seen 2026-11-25)
- Agent skills alternative: `npx skills add Shopify/shopify-ai-toolkit`; update with `npx skills update`. The older per-surface skills (for example `shopify-admin`, `shopify-liquid`) are deprecated in favour of `shopify`. (source: https://shopify.dev/docs/apps/build/devmcp, seen 2026-11-25)
- Shopify Dev MCP server (`@shopify/dev-mcp`), runs locally, no authentication. Claude Code install, exactly as shown: `claude mcp add --transport stdio shopify-dev-mcp -- npx -y @shopify/dev-mcp@latest`. Generic config is `command: npx`, `args: ["-y", "@shopify/dev-mcp@latest"]`. The page does not list individual tools; third-party summaries disagree, so tool names are UNVERIFIED. Node 20 or higher was reported by a search summary, not an official page I opened: UNVERIFIED. (source: https://shopify.dev/docs/apps/build/devmcp, seen 2026-11-25)
- Storefront MCP at `https://{shop}/api/mcp` is documented as removed ("The catalog and cart tools ... were removed"). Replacement: Catalog MCP at `/api/ucp/mcp` with tools `search_catalog`, `lookup_catalog`, `get_product`; Checkout MCP (requests must be authenticated or signed); and the Universal Commerce Protocol (UCP) at `https://{shop}/api/ucp/mcp`, where each request must include an agent profile. These are for AI agents shopping a store, not for loading a supplier list. (source: https://shopify.dev/docs/apps/build/storefront-mcp, seen 2026-11-25)
- Sidekick is Shopify's AI assistant inside the admin; it presents changes for review before applying them, can create product descriptions and images, build Shopify Flow workflows and generate custom apps. The page does not mention products, inventory or bulk edits specifically, and gives no availability or cost. (source: https://help.shopify.com/en/manual/shopify-admin/productivity-tools/sidekick, seen 2026-11-25)

## 8. Recommended route for a supplier stock-take list (SKU, name, quantity, maybe cost and price)

Recommendation: start with (a), move to (b) only if the list arrives repeatedly. This route is my inference from the sources above, not a Shopify statement.

**(a) One-off, no code (recommended first).**
1. Back up current products (Shopify advises this before import). Source: https://help.shopify.com/en/manual/products/import-export/import-products
2. Map the supplier sheet to the product CSV template: Title, URL handle, Option1 name and value, Variant SKU, price, cost. Save as UTF-8, under 15 MB, headers exactly as the template. Source: same page plus https://help.shopify.com/en/manual/products/import-export/using-csv
3. Import products (leave "Overwrite" off for new items, on to update existing). A single-location store can use the Inventory quantity column.
4. For quantities, export the inventory CSV, put the supplier quantity into On hand (new), match rows by Handle, Location and Option 1 Value, and import. Source: https://help.shopify.com/en/manual/products/inventory/setup/inventory-csv
5. Because the inventory CSV does not key on SKU, the sheet needs a Handle for each SKU. Build a SKU-to-Handle lookup from the product export.

**(b) Recurring, small custom app.**
- Create a Dev Dashboard app for your own store (section 3), scopes `write_products` and `write_inventory`. For each row: `productSet` (identifier by Shopify product ID) for product and variant data, then `inventorySetQuantities` with `name: "available"` (or `on_hand`), a `locationId`, `changeFromQuantity`, and an idempotency key. Look up inventory items by SKU with `inventoryItems(query: "sku:...")`.
- Beware: productSet deletes variants omitted from the input, so send complete variant sets.
- For thousands of rows use `bulkOperationRunMutation` with JSONL (100MB cap, five concurrent per shop). The sources do not state whether `inventorySetQuantities` was validated inside bulk operations; it is not excluded by the page, but treat as UNVERIFIED until tested on a development store.
- The script needs a host you choose (section 1) or can run on your own machine on demand.

**(c) App Store sync apps (third-party, not Shopify products; vendor claims from search results, listing pages not opened, prices and ratings UNVERIFIED).** Names seen on apps.shopify.com: Stockfeed (https://apps.shopify.com/stockfeed), Stockeo (https://apps.shopify.com/stockeo), Sync Master (https://apps.shopify.com/sync-master), Stockistly Inventory Sync (https://apps.shopify.com/stockistly), syncX (https://apps.shopify.com/stock-sync), Products import Wizard (https://apps.shopify.com/xml-products-import), Prism Product Importer (https://apps.shopify.com/product-importer). Dropshipping supplier connectors also appear (SupplyMesh Connect, Drop-USA Retailer, Supply for Dropshipzone). None is necessary; option (a) works without any of them. (source: web search of apps.shopify.com, seen 2026-11-25)

## Unknowns (UNVERIFIED)

- Whether a private custom app for your own store must subscribe to the mandatory compliance webhooks (docs tie the rule to App Store distribution).
- Required scopes for `products/update` and `inventory_levels/update` webhooks.
- Whether `productSet` supports a `customId` identifier, and whether SKUs must be unique per store.
- Whether `inventorySetQuantities` runs inside `bulkOperationRunMutation` in practice (not tested).
- Full column list of the product CSV template; row limits for either CSV (none stated on the pages read).
- Exact `shopify theme check` command syntax; Dev MCP tool names; Node version requirement.
- Oxygen pricing; Sidekick availability and cost; any Shopify-managed app backend hosting (none mentioned on the deployment page).
- App Store listing details (pricing, ratings, current maintenance) for the third-party apps named.
- Several pages were summarised by a fetch tool and one (productSet) was only partly read, so wording not in quotation marks is a paraphrase; re-open the URL before relying on exact behaviour.
- Pages that returned 404 and were not used: shopify.dev/docs/apps/build/dev-mcp, shopify.dev/docs/api/admin-graphql/usage/rate-limits, shopify.dev/docs/storefronts/headless/hydrogen/deployment.

## Sources

- https://shopify.dev/docs/api/admin-graphql
- https://shopify.dev/docs/api/release-notes
- https://shopify.dev/docs/apps/build/apis/graphql-admin/rate-limits
- https://shopify.dev/docs/api/usage/limits
- https://shopify.dev/docs/apps/build/authentication-authorization
- https://shopify.dev/docs/apps/build/dev-dashboard
- https://shopify.dev/docs/apps/launch/deployment
- https://shopify.dev/docs/storefronts/headless/hydrogen
- https://shopify.dev/docs/storefronts/headless/hydrogen/deployments
- https://shopify.dev/docs/storefronts/themes
- https://shopify.dev/docs/storefronts/themes/tools/theme-check
- https://shopify.dev/docs/api/shopify-cli/theme/theme-dev
- https://shopify.dev/docs/api/admin-graphql/latest/mutations/productSet
- https://shopify.dev/docs/api/admin-graphql/latest/mutations/inventorySetQuantities
- https://shopify.dev/docs/api/admin-graphql/latest/mutations/inventorySetOnHandQuantities
- https://shopify.dev/docs/api/admin-graphql/latest/queries/inventoryItems
- https://shopify.dev/docs/apps/build/product-merchandising/products-and-collections/sync-data
- https://shopify.dev/docs/apps/build/orders-fulfillment/inventory-management-apps
- https://shopify.dev/docs/api/usage/bulk-operations/imports
- https://shopify.dev/docs/api/usage/bulk-operations/queries
- https://shopify.dev/docs/apps/build/webhooks
- https://shopify.dev/docs/apps/build/webhooks/subscribe/get-started
- https://shopify.dev/docs/apps/build/webhooks/subscribe/https
- https://shopify.dev/docs/apps/build/compliance/privacy-law-compliance
- https://shopify.dev/docs/apps/build/devmcp
- https://shopify.dev/docs/apps/build/storefront-mcp
- https://github.com/Shopify/shopify-ai-toolkit
- https://help.shopify.com/en/manual/products/import-export/import-products
- https://help.shopify.com/en/manual/products/import-export/using-csv
- https://help.shopify.com/en/manual/products/inventory/setup/inventory-csv
- https://help.shopify.com/en/manual/products/inventory/setting-up-inventory/import-inventory
- https://help.shopify.com/en/manual/online-store
- https://help.shopify.com/en/manual/shopify-admin/productivity-tools/sidekick
- https://www.shopify.com/au/pricing
- https://apps.shopify.com/stockfeed (and the other apps.shopify.com listings named in 8c, seen only as search results)

Spot-checked by the lead session on 2026-11-25 against the source pages: 2026-10 on the Admin GraphQL page, the deprecated mutation page pointing to inventorySetQuantities, the inventory CSV 15 MB limit and Option 1 Value column.

Cross-refs: [[zoho-developer-reference]] · [[bulcs-stock-import-to-shopify-2026-11-25]] · [[_archive-may-2026/research-agentic-platforms-2026-05-14]]

Start page for all Shopify knowledge: [[shopify-knowledge-hub]].

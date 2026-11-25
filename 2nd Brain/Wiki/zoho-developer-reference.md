---
type: wiki
updated: 2026-11-25
---
# Zoho developer reference (OAuth, CRM, Inventory, Books, MCP)

Zoho runs separate regional data centres, so an Australian account signs in at accounts.zoho.com.au and calls APIs on www.zohoapis.com.au, and every request must use the matching region. Access is by OAuth 2.0: you register a client in the API Console, exchange a short-lived code for an access token (1 hour) and a refresh token (does not expire), and send the scopes you need. Zoho CRM's current documented API is V8; Zoho Inventory and Zoho Books are v1 and v3, each requiring an organization_id on every call. Zoho Inventory has a native Shopify integration (items in, orders in, stock out). Zoho MCP is Zoho's official route for connecting AI tools such as Claude, and Zoho Books has a Claude connector. Catalyst by Zoho publishes official agent skills. Where a page could not be read or did not state a fact, it is listed under Unknowns.

## 1. Data centres and API domains
- Accounts server for Australia is https://accounts.zoho.com.au; other DCs: US accounts.zoho.com, EU accounts.zoho.eu, IN accounts.zoho.in, JP accounts.zoho.jp, CA accounts.zohocloud.ca, SA accounts.zoho.sa, UK accounts.zoho.uk. (source: https://www.zoho.com/accounts/protocol/oauth/multi-dc.html, seen 2026-11-25)
- That page does not state an API domain per DC; it says to read the API domain from the token response rather than hard-coding it, and publishes all server URLs as JSON at https://accounts.zoho.com/oauth/serverinfo. (source: https://www.zoho.com/accounts/protocol/oauth/multi-dc.html, seen 2026-11-25)
- Australian API base for Zoho Inventory is https://www.zohoapis.com.au/inventory/ (source: https://www.zoho.com/inventory/api/v1/introduction/, seen 2026-11-25)
- Australian API base for Zoho Books is https://www.zohoapis.com.au/books/ (source: https://www.zoho.com/books/api/v3/introduction/, seen 2026-11-25)
- CRM: the V8 page gives no AU domain. CRM multi-DC page shows EU and CN examples only (www.zohoapis.eu, www.zohoapis.com.cn); www.zohoapis.com.au for CRM is an inference, not stated. (source: https://www.zoho.com/crm/developer/docs/api/v8/multi-dc.html, seen 2026-11-25)

## 2. OAuth 2.0
- Register a client at https://api-console.zoho.com/ (GET STARTED, choose type, CREATE). Client types: Server-based, Client-based, Mobile-based, Non-browser based, Self client. Client ID and secret appear on the Client Secret tab. (source: https://www.zoho.com/accounts/protocol/oauth-setup.html, seen 2026-11-25)
- Self client flow: in the console's Generate Code tab enter comma-separated scopes and an expiry (default 3 minutes), copy the grant code, then POST client_id, client_secret, grant_type=authorization_code and code to {accounts-server}/oauth/v2/token. The response has access token, refresh token, api_domain, token type and expires_in. (source: https://www.zoho.com/accounts/protocol/oauth/self-client/authorization-code-flow.html, seen 2026-11-25)
- Access token lasts 1 hour (3600 s); refresh token does not expire; refresh by POSTing grant_type=refresh_token to the same endpoint. (source: https://www.zoho.com/accounts/protocol/oauth/self-client/authorization-code-flow.html, seen 2026-11-25)
- Call APIs on the api_domain returned in the token response. (source: https://www.zoho.com/accounts/protocol/oauth/self-client/authorization-code-flow.html, seen 2026-11-25)
- Scope formats: CRM ZohoCRM.modules.ALL or ZohoCRM.modules.{module}.{ALL|READ}. (source: https://www.zoho.com/crm/developer/docs/api/v8/get-records.html, seen 2026-11-25)
- Inventory scopes follow ZohoInventory.<resource>.<CREATE|READ|UPDATE|DELETE>; the page documents no ALL action in that pattern (its broad example is ZohoInventory.FullAccess.all). Resources include items, compositeitems, inventoryadjustments, salesorders, invoices, purchaseorders, settings. (source: https://www.zoho.com/inventory/api/v1/oauth/, seen 2026-11-25)
- Books scope example ZohoBooks.settings.READ (pattern ZohoBooks.<module>.<permission>). (source: https://www.zoho.com/books/api/v3/introduction/, seen 2026-11-25)
- Multi-DC: Inventory OAuth docs say to replace .com in OAuth URLs with your DC's domain (AU = .com.au, accounts.zoho.com.au). (source: https://www.zoho.com/inventory/api/v1/oauth/, seen 2026-11-25)
- The API Console page lists only the .com console URL; regional consoles are not documented there. (source: https://www.zoho.com/accounts/protocol/oauth-setup.html, seen 2026-11-25)

## 3. Zoho CRM API
- Current documented version is V8 ("Zoho CRM V8 APIs", paths /crm/developer/docs/api/v8/). (source: https://www.zoho.com/crm/developer/docs/api/v8/, seen 2026-11-25) Note the multi-DC page still shows v7 URLs, so older versions remain in use. (source: https://www.zoho.com/crm/developer/docs/api/v8/multi-dc.html, seen 2026-11-25)
- Records: GET {api-domain}/crm/{version}/{module_api_name} and .../{record_id}; scope ZohoCRM.modules.ALL or ZohoCRM.modules.{module}.READ; fields param mandatory when listing (max 50 names); per_page max and default 200. (source: https://www.zoho.com/crm/developer/docs/api/v8/get-records.html, seen 2026-11-25)
- COQL: body {"select_query": "..."}; LIMIT default 200, max 2,000 per call; up to 25 WHERE criteria; up to 100,000 records per criteria set via pagination; credits 1 (1-200), 2 (201-1,000), 3 (1,001-2,000). (source: https://www.zoho.com/crm/developer/docs/api/v8/COQL-Overview.html, seen 2026-11-25)
- Bulk Read: asynchronous job, poll or callback, result is a ZIP of CSV (or ICS for Events). (source: https://www.zoho.com/crm/developer/docs/api/v8/bulk-read/overview.html, seen 2026-11-25)
- Bulk Write: up to 25,000 records per call (insert, update, upsert); zipped CSV with API field names as header; upload returns file_id, then create job. (source: https://www.zoho.com/crm/developer/docs/api/v8/bulk-write/overview.html, seen 2026-11-25)
- Notifications (webhook-style): near real-time alerts on create, update, delete for a module, with optional channel expiry; enable, get, update, disable endpoints. (source: https://www.zoho.com/crm/developer/docs/api/v8/notifications/overview.html, seen 2026-11-25)
- API credits per rolling 24 hours: Free 5,000; Standard/Starter 50,000 + 250 per user (max 100,000); Professional 50,000 + 500 per user (max 3,000,000); Enterprise/Zoho One 50,000 + 1,000 per user (max 5,000,000); Ultimate/CRM Plus 50,000 + 2,000 per user (unlimited max). (source: https://www.zoho.com/crm/developer/docs/api/v8/api-limits.html, seen 2026-11-25)
- Concurrency per org: Free 5, Standard 10, Professional 15, Enterprise 20, Ultimate 25; sub-concurrency 10. (source: https://www.zoho.com/crm/developer/docs/api/v8/api-limits.html, seen 2026-11-25)
- Also listed: Metadata APIs and a Composite API. (source: https://www.zoho.com/crm/developer/docs/api/v8/, seen 2026-11-25)

## 4. Zoho Inventory API (v1)
- Base URL https://www.zohoapis.com/inventory/v1; AU: https://www.zohoapis.com.au/inventory/. (source: https://www.zoho.com/inventory/api/v1/introduction/, seen 2026-11-25)
- organization_id is required on every request; get it from GET /organizations (scope ZohoInventory.settings.READ) or the admin console Manage Organizations page. (source: https://www.zoho.com/inventory/api/v1/introduction/, seen 2026-11-25)
- Items: POST /items (scope ZohoInventory.items.CREATE; only name required; opening stock via locations[] initial_stock and initial_stock_rate); GET /items (scope ...items.READ; page, per_page default 200, sku filters); PUT /items/{item_id}. sku is unique per item. (source: https://www.zoho.com/inventory/api/v1/items/, seen 2026-11-25)
- Adjust stock: POST https://www.zohoapis.com/inventory/v1/inventoryadjustments, scope ZohoInventory.inventoryadjustments.CREATE; required date, reason, adjustment_type (quantity or value), line_items[] with item_id and quantity_adjusted (quantity type); optional location_id at top level and per line. (source: https://www.zoho.com/inventory/api/v1/inventoryadjustments/, seen 2026-11-25)
- Locations (warehouses): POST/GET /locations, enable via POST /settings/locations/enable; scopes ZohoInventory.settings.*; types general and line_item_only; one primary location. (source: https://www.zoho.com/inventory/api/v1/locations/, seen 2026-11-25)
- Composite items: POST/GET /compositeitems, PUT/DELETE /compositeitems/{id}, scopes ZohoInventory.compositeitems.CREATE/READ/UPDATE; assemblies under /bundles. (source: https://www.zoho.com/inventory/api/v1/compositeitems/, seen 2026-11-25)
- Rate limits: 100 requests per minute per organisation (HTTP 429 on excess); daily Free 1,000, Standard 2,000, Professional 5,000, Premium and Enterprise 10,000; concurrent 5 on Free, 10 on paid (soft; code 1070). (source: https://www.zoho.com/inventory/api/v1/introduction/, seen 2026-11-25)

### Native Shopify integration (Zoho Inventory help)
- Orders flow Shopify to Zoho Inventory ("all orders from Shopify will automatically sync"). (source: https://www.zoho.com/us/inventory/help/marketplaces/shopify.html, seen 2026-11-25)
- Items are fetched from Shopify into Zoho Inventory, with an item-mapping step. (source: https://www.zoho.com/us/inventory/help/marketplaces/shopify.html, seen 2026-11-25)
- Stock flows Zoho Inventory to Shopify when Sync Stock is enabled; Fetch Stock Counts pushes Zoho stock to Shopify once, at initial sync. (source: https://www.zoho.com/us/inventory/help/marketplaces/shopify.html, seen 2026-11-25)
- Prerequisites: same email ID for Shopify store and Zoho Inventory; enable Online Sales under Shopping Cart settings; choose an Import From date. (source: https://www.zoho.com/us/inventory/help/marketplaces/shopify.html, seen 2026-11-25)
- Stock is totalled across warehouses by default; Multiple Warehouse mapping links warehouses to Shopify Locations. Sync history is kept 1 month (success) or 2 months (failure). (source: https://www.zoho.com/us/inventory/help/marketplaces/shopify.html, seen 2026-11-25)
- Sync interval (about every 4 hours, adjustable 30 minutes to 4 hours) comes from the search summary of a help page and community answer, not a page I opened: UNVERIFIED. (source: https://www.zoho.com/ke/inventory/help/integrations/shopify.html, not opened)

## 5. Zoho Books API (v3)
- Base URL https://www.zohoapis.com/books/v3; AU https://www.zohoapis.com.au/books/. organization_id required, from GET /organizations (scope ZohoBooks.settings.READ). (source: https://www.zoho.com/books/api/v3/introduction/, seen 2026-11-25)
- Rate limits same as Inventory: 100 per minute per org; daily Free 1,000, Standard 2,000, Professional 5,000, Premium/Elite/Ultimate 10,000; concurrent 5 Free, 10 paid. (source: https://www.zoho.com/books/api/v3/introduction/, seen 2026-11-25)
- Items: POST/PUT/GET /items, GET /itemdetails, /items/{item_id}, active/inactive, plus item masters and variants; create scope shown as ZohoBooks.settings.CREATE. (source: https://www.zoho.com/books/api/v3/items/, seen 2026-11-25)
- Invoices: POST /invoices exists; scope and required fields not read (page truncated). (source: https://www.zoho.com/books/api/v3/invoices/, seen 2026-11-25)
- Shared items between Inventory and Books: not confirmed (the Inventory-Books help page returned 404). UNVERIFIED.

## 6. Official Zoho AI and agent tooling
- Zoho MCP (https://www.zoho.com/mcp/): model-agnostic MCP servers exposing Zoho app tools to AI agents; free sign-up; playground; lists CRM, Mail, Calendar, Desk, Cliq, Projects, WorkDrive, Books, Bigin, Creator, Expense, Billing, Survey and 500+ third-party integrations. Pricing and data centres not stated. (source: https://www.zoho.com/mcp/, seen 2026-11-25)
- Zoho MCP guide: create a server (progressive, custom or pre-configured), copy the MCP URL from the Connect section; in Claude.ai go to Connectors, add a web connector, paste the URL, Connect and authorise. Cursor, VS Code and ChatGPT also covered. Keep a server to about 300 tools; logs kept 30 days. The guide's console link is mcp.zoho.in. (source: https://help.zoho.com/portal/en/kb/mcp/implementation-guide/articles/zoho-mcp-implementation-guide, seen 2026-11-25)
- Zoho Books and Claude: Claude Customize > Connectors > + > Browse connectors, search Zoho Books, Connect, select the region where your account is hosted, Continue. Default connector supports only the actions on its Tools list; otherwise build a custom connector via Zoho MCP. Get admin approval before actions. (source: https://www.zoho.com/us/books/help/mcp/zoho-books-mcp.html, seen 2026-11-25)
- Zoho Inventory MCP: Zoho's blog says MCP lets AI tools interact with Inventory within existing permissions and approvals. No setup steps, data centres or tool list on that page. (source: https://www.zoho.com/blog/inventory/model-context-protocol-inventory-software.html, seen 2026-11-25)
- Catalyst by Zoho agent skills (Apache 2.0, 19 skills): `npx skills add catalystbyzoho/agent-skills`; Claude Code: `/plugin marketplace add catalystbyzoho/agent-skills` then `/plugin install catalyst-by-zoho@catalyst-by-zoho`. (source: https://github.com/catalystbyzoho/agent-skills, seen 2026-11-25)
- Catalyst Claude plugin: `/plugin marketplace add catalystbyzoho/claude-plugin` then `/plugin install catalyst-by-zoho@catalyst-by-zoho`; MCP is preconfigured at https://catalystbyzoho.zohomcp.com/mcp/message (US); for AU change the URL to the matching endpoint; authorise on first call. (source: https://github.com/catalystbyzoho/claude-plugin, seen 2026-11-25)
- github.com/zoho lists analytics-mcp-server (Zoho Analytics MCP, Python, MIT). (source: https://github.com/zoho, seen 2026-11-25)
- Zia: no official Zia agent or Claude skill page found; Catalyst has a catalyst-zia skill covering Zia services (from a search summary only). UNVERIFIED.

## 7. Importing a stock-take spreadsheet into Zoho Inventory
- Items import: Items > menu > Import Items > Upload File; optional Overwrite; encoding (default UTF-8); delimiter comma or semicolon; map fields (can be saved); choose unique match field (Item Name, Item ID or SKU) when overwriting; preview; Import. The page mentions only .csv. (source: https://www.zoho.com/us/inventory/help/items/items-overview.html, seen 2026-11-25)
- Opening stock is entered per warehouse; the page gives no separate opening-stock import layout. Serial numbers up to 200 and batches up to 100 per opening stock per warehouse. (source: https://www.zoho.com/us/inventory/help/items/items-overview.html, seen 2026-11-25)
- Adjustments import: Items > Inventory Adjustments > gear icon > choose adjustment type; accepts .csv or .tsv; sample file offered; upload, map, preview, Import. No size or record limits stated. (source: https://www.zoho.com/us/inventory/kb/items/item-import-adjustments.html, seen 2026-11-25)
- Size limit: "no limits to individual file size, but the total file size allowed for an import is 1MB." (source: https://www.zoho.com/us/inventory/kb/import-export/file-size.html, seen 2026-11-25)
- Practical route (inference, not a Zoho statement): import items first, then correct counts by inventory adjustment.

## Unknowns (UNVERIFIED)
- CRM AU API domain (www.zohoapis.com.au/crm) not stated on pages read.
- Whether Inventory and Books share the item list; Inventory-Books integration page 404.
- Whether XLS is accepted for Inventory item import (pages say CSV/TSV only).
- Row limit per import; sample column names for adjustments.
- Shopify sync interval; Shopify returns/refunds handling (forum claims only).
- Zoho MCP pricing, AU data-centre console URL, Inventory MCP tool list and setup.
- Books invoice scope and required fields; full Inventory scope ALL usage.
- Zia agent tooling. The Catalyst repos sit in the github.com/catalystbyzoho org, which is outside the strict allow-list but is linked from catalyst.zoho.com.
- Zoho developer portal landing pages (zoho.com/developer) were not opened.

## Sources
- https://www.zoho.com/accounts/protocol/oauth/multi-dc.html
- https://www.zoho.com/accounts/protocol/oauth-setup.html
- https://www.zoho.com/accounts/protocol/oauth/self-client/authorization-code-flow.html
- https://www.zoho.com/crm/developer/docs/api/v8/ (and /get-records, /COQL-Overview, /api-limits, /multi-dc, /bulk-read/overview, /bulk-write/overview, /notifications/overview .html)
- https://www.zoho.com/inventory/api/v1/ (introduction, oauth, items, inventoryadjustments, locations, compositeitems)
- https://www.zoho.com/books/api/v3/ (introduction, items, invoices)
- https://www.zoho.com/us/inventory/help/marketplaces/shopify.html
- https://www.zoho.com/us/inventory/help/items/items-overview.html
- https://www.zoho.com/us/inventory/kb/items/item-import-adjustments.html
- https://www.zoho.com/us/inventory/kb/import-export/file-size.html
- https://www.zoho.com/mcp/
- https://help.zoho.com/portal/en/kb/mcp/implementation-guide/articles/zoho-mcp-implementation-guide
- https://www.zoho.com/us/books/help/mcp/zoho-books-mcp.html
- https://www.zoho.com/blog/inventory/model-context-protocol-inventory-software.html
- https://github.com/catalystbyzoho/agent-skills
- https://github.com/catalystbyzoho/claude-plugin
- https://github.com/zoho

Spot-checked by the lead session on 2026-11-25 against the source pages: AU Inventory API domain, Fetch Stock Counts wording, 1MB import limit.

Cross-refs: [[shopify-developer-reference]] · [[bulcs-stock-import-to-shopify-2026-11-25]]

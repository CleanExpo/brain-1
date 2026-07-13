# UNI-2238 Evidence Ledger — Regenerated 2026-07-09

Reproduces the 2026-07-02 audit (source files lost). Cross-checks every Done ticket in the
Unite-Group Linear project (b62d9b14-9d9c-46c7-a3f4-05fbd49550ff) against merge evidence:
commit messages (`git log --all`, 1,365 commits in /Users/phill-mac/Unite-Group), merged PR
titles (`gh pr list --state merged`, 721 PRs), Linear `unverified-complete` label, and
Linear issue GitHub attachments (via `get_issue`, for the subset with no commit/PR/label hit).

Excluded (already adjudicated 2026-07-09, not counted below): UNI-141, UNI-140, UNI-1409,
UNI-1599, UNI-1587, UNI-1553, UNI-1512, UNI-1487.

Total Done tickets checked: 236

## EVIDENCED (74)

UNI-2341 | Nav hygiene: 3 orphaned command-centre sub-routes + Command… | EVIDENCED | PR#714
UNI-2340 | Cloud-persist the local-filesystem tile family — 5 flagship… | EVIDENCED | PR#721
UNI-2338 | Port #707 plan-usage bars + CMUX MoA routing from apps/empi… | EVIDENCED | commit: f616ec5b test(provider-usage): cockpit meter count covers UNI-2338 seat bars (5 
UNI-2309 | Console a11y follow-ups: split --cc-signal text/fill tokens… | EVIDENCED | PR#661
UNI-2308 | autopilot-runner: regression tests asserting the claude-son… | EVIDENCED | PR#642
UNI-2307 | Console polish batch: review LOW findings (GitHub fetch tim… | EVIDENCED | commit: 9e97c3e7 fix(command-centre): console polish batch — timeout, defensive cap, hon
UNI-2306 | Console: retire the duplicate /founder/dashboard — one cano… | EVIDENCED | PR#639
UNI-2305 | Mission Control: live Mesh Fleet tile in apps/web command-c… | EVIDENCED | commit: 72cf8de3 feat(command-centre): Mesh Fleet tile — live Railway Pi-CEO machine hea
UNI-2304 | Console: interactive Wiki Graph View (hover/drag/zoom, clic… | EVIDENCED | PR#636
UNI-2298 | Bookkeeper: accountant hand-off export pack (BAS summary + … | EVIDENCED | PR#632
UNI-2297 | Command Centre: single-source portfolio registry from .port… | EVIDENCED | PR#633
UNI-2296 | Command Centre: Margot health tile, team-activity (Rana) ti… | EVIDENCED | PR#655
UNI-2236 | [OM-3] Marketing skill↔cron bridge — turn 15+ manual skills… | EVIDENCED | attachment: PR CleanExpo/Pi-Dev-Ops#474
UNI-2233 | [AUTONOMY] Wire XERO_TENANT_ID_NRPG / DR_QLD env vars — DR/… | EVIDENCED | attachment: PR CleanExpo/Pi-Dev-Ops#475
UNI-2231 | [SECURITY] Add FORCE ROW LEVEL SECURITY to 5 new tables fro… | EVIDENCED | PR#651
UNI-2230 | [FAKE-DATA] Remove latent 60s Linear cache from gql() — for… | EVIDENCED | PR#619
UNI-2229 | [AUTONOMY/FAKE-DATA] OS Health tile reads local JSON dir — … | EVIDENCED | PR#715
UNI-2227 | [AUTONOMY] Evidence/knowledge layer writes to a Windows pat… | EVIDENCED | PR#720
UNI-2224 | [SECURITY] HeyGen webhook is at wrong path (auth-redirected… | EVIDENCED | PR#620
UNI-2223 | [Nexus audit] Dark/degraded connections: tables referenced … | EVIDENCED | PR#604
UNI-2222 | [Nexus audit] Dependency health: React-18 types on React-19… | EVIDENCED | PR#601
UNI-2221 | [Nexus audit] Silent-failure UX cluster + orphaned settings… | EVIDENCED | PR#602
UNI-2220 | [Nexus audit] Delete contact: no confirmation + swallowed e… | EVIDENCED | PR#603
UNI-2219 | [Nexus audit] HeyGen video pipeline stalls permanently at '… | EVIDENCED | PR#600
UNI-2218 | [Nexus audit] Campaign creation always 403s — user_organiza… | EVIDENCED | PR#597
UNI-2217 | [Nexus audit] Wiki command-centre section is dead — wiki_pa… | EVIDENCED | PR#598
UNI-2216 | [Nexus audit] Life Coach serves mock calendar/email as real… | EVIDENCED | PR#599
UNI-2176 | [AUTOPILOT SMOKE TEST] Add first-run smoke-test note | EVIDENCED | PR#381
UNI-2174 | [P1] Unite-Group platform alignment — shared model and gove… | EVIDENCED | PR#612
UNI-2155 | P1 Nexus: triage campaign/experiments WIP and extract merge… | EVIDENCED | PR#296
UNI-2154 | P1 Nexus: define and prove live provider policies for trans… | EVIDENCED | PR#615
UNI-2153 | P0 Nexus: complete live Gmail and Outlook OAuth import proof | EVIDENCED | PR#641
UNI-2152 | P0 Nexus: provision schema-synced non-production Supabase l… | EVIDENCED | PR#421
UNI-2151 | Mission Control continuous worker blocked: LINEAR_API_KEY m… | EVIDENCED | PR#257
UNI-2150 | Mission Control cleanup loop: close scoped Linear projects … | EVIDENCED | PR#243
UNI-2148 | Client onboarding packet: CRM client, Telegram destination,… | EVIDENCED | PR#254
UNI-2147 | Mission Control work generator: create routed Pi-CEO/Hermes… | EVIDENCED | PR#253
UNI-2146 | Mission Control provider usage cockpit for Claude, MiniMax,… | EVIDENCED | PR#242
UNI-2145 | Add Linear queue health surface and stale-loop alert | EVIDENCED | PR#236
UNI-2144 | Apply Linear label/project/state metadata when Command Cent… | EVIDENCED | attachment: PR Unite-Group/Unite-Group#234
UNI-2143 | Implement Linear autonomous claim loop for next pi-dev tasks | EVIDENCED | PR#235
UNI-2142 | Wire unite-group-sandbox Phase-2 env set for apps/web | EVIDENCED | attachment: PR Unite-Group/Unite-Group#234
UNI-2141 | Fix Unite-Group Vercel preview env: add FOUNDER_USER_ID | EVIDENCED | attachment: PR Unite-Group/Unite-Group#234
UNI-2139 | Integrate all portfolio projects into Unite Group system ma… | EVIDENCED | PR#618
UNI-2137 | Build visual dashboard for Unite Group agent activity monit… | EVIDENCED | PR#252
UNI-2136 | Design comprehensive Claude Playbook for agent governance | EVIDENCED | PR#295
UNI-2135 | Finalize and deploy Unite Group multi-agent orchestration p… | EVIDENCED | PR#279
UNI-2062 | Phase 4 · Port CRM list + Contact detail | EVIDENCED | PR#239
UNI-2058 | Phase 0 · Engineering review & adoption decision (replace /… | EVIDENCED | PR#240
UNI-2046 | Production Readiness & Future-Proofing Mandate - Nexus Sema… | EVIDENCED | attachment: PR CleanExpo/Synthex#282
UNI-2025 | P1 — Repair dead/unclear action surfaces in Command Center | EVIDENCED | PR#154
UNI-2024 | P1 — Credible data bindings across Command Center panels | EVIDENCED | PR#119
UNI-2023 | P0 — Margot voice failure-state repair (401/403/503/502 + E… | EVIDENCED | PR#97
UNI-2022 | P0 — Command Center access model parity (route + API) and n… | EVIDENCED | PR#96
UNI-2250 | Gitignore the 23 runtime-mutated .harness state files (merg… | EVIDENCED | attachment: PR CleanExpo/Pi-Dev-Ops#488, #214
UNI-1996 | [Nexus WhiteLabel] 6/6 — Logo auto-fetch integration in wiz… | EVIDENCED | PR#123
UNI-1995 | [Nexus WhiteLabel] 5/6 — Admin /empire/clients/new onboardi… | EVIDENCED | PR#143
UNI-1994 | [Nexus WhiteLabel] 4/6 — CSS custom properties for theming | EVIDENCED | PR#95
UNI-1993 | [Nexus WhiteLabel] 3/6 — Dynamic /clients/[slug] route from… | EVIDENCED | PR#121
UNI-1989 | [Nexus DataRoom] 7/7 — Admin UI + ZIP export endpoint | EVIDENCED | PR#109
UNI-1988 | [Nexus DataRoom] 6/7 — Incident history timeline | EVIDENCED | PR#108
UNI-1987 | [Nexus DataRoom] 5/7 — IP audit (GitHub repos + registered … | EVIDENCED | PR#107
UNI-1986 | [Nexus DataRoom] 4/7 — Vendor contract inventory | EVIDENCED | PR#106
UNI-1985 | [Nexus DataRoom] 3/7 — Financial summary generator (financi… | EVIDENCED | PR#105
UNI-1984 | [Nexus DataRoom] 2/7 — Cohort metrics generator (health_sna… | EVIDENCED | PR#104
UNI-1983 | [Nexus DataRoom] 1/7 — Supabase schema: data_room_documents… | EVIDENCED | PR#102
UNI-1982 | [Nexus Wave 4] M&A Data Room Auto-Generator (parent epic) | EVIDENCED | attachment: PR CleanExpo/Unite-Group#109
UNI-1971 | Adopt training/inference pipeline architecture (RA-1745) — … | EVIDENCED | attachment: PR CleanExpo/Unite-Group#92
UNI-1970 | Consolidate duplicate components/ dirs + remove stale backu… | EVIDENCED | attachment: PR CleanExpo/Unite-Group#7
UNI-1964 | [UI/UX] Unite-Group foundation consolidation + corporate-pl… | EVIDENCED | PR#3
UNI-1958 | [Pi-SEO][Security] Dangerous pattern: dangerouslySetInnerHT… | EVIDENCED | PR#145
UNI-1953 | [Pi-SEO][Security] Dangerous pattern: dangerouslySetInnerHT… | EVIDENCED | PR#101
UNI-1947 | [AUDIT] Sweep Unite-Group CRM frontend for surface-treatmen… | EVIDENCED | PR#120
UNI-1518 | [Phase 4] Obsidian vault bridge — Google Drive sync | EVIDENCED | attachment: https://github.com/CleanExpo/Unite-Hub/pull/45

## ALREADY-LABELLED (120)

UNI-2196 | Nexus dashboard: single-page status view showing active tic… | ALREADY-LABELLED | unverified-complete
UNI-2149 | Live Mission Control agent operations map from Pi-CEO, Herm… | ALREADY-LABELLED | unverified-complete
UNI-2134 | Unite-Group repo: pre-push hook fails on pre-existing TS111… | ALREADY-LABELLED | unverified-complete
UNI-2132 | ATO repo PR pileup: 5 duplicate "Pi CEO full analysis" PRs … | ALREADY-LABELLED | unverified-complete
UNI-2044 | Deploy Nexus Semantic Search RPC + Agent Wrappers | ALREADY-LABELLED | unverified-complete
UNI-2043 | Nexus Wave 3 - Sprint 2: Time-saved measurement dashboard | ALREADY-LABELLED | unverified-complete
UNI-2042 | Nexus Wave 3 - Sprint 2: Sandbox wizard + rollback enforcem… | ALREADY-LABELLED | unverified-complete
UNI-2041 | Nexus Wave 3 - Sprint 2: Weekly review surface integration | ALREADY-LABELLED | unverified-complete
UNI-2040 | Nexus Wave 3 - Sprint 2: $2B pathway tagging + scoring | ALREADY-LABELLED | unverified-complete
UNI-2039 | Nexus Wave 3 - Sprint 2: Continuous improvement engine loops | ALREADY-LABELLED | unverified-complete
UNI-2038 | Nexus Wave 3 - Sprint 1: Basic improvement suggestion card | ALREADY-LABELLED | unverified-complete
UNI-2037 | Nexus Wave 3 - Sprint 1: Natural language search endpoint | ALREADY-LABELLED | unverified-complete
UNI-2036 | Nexus Wave 3 - Sprint 1: Semantic ingest pipeline | ALREADY-LABELLED | unverified-complete
UNI-2035 | Nexus Wave 3 - Sprint 1: pgvector schema extension | ALREADY-LABELLED | unverified-complete
UNI-2027 | Hermes v0.14 rollout: stand up OAuth-backed hermes proxy fo… | ALREADY-LABELLED | unverified-complete
UNI-1992 | [Nexus WhiteLabel] 2/6 — Server-side brand_config fetcher +… | ALREADY-LABELLED | unverified-complete
UNI-1991 | [Nexus WhiteLabel] 1/6 — Typed brand_config schema + Supaba… | ALREADY-LABELLED | unverified-complete
UNI-1603 | [P3][FEAT] /founder/graph — implement knowledge graph or re… | ALREADY-LABELLED | unverified-complete
UNI-1602 | [P3][REFACTOR] Split google.ts (731 LOC) into gmail.ts, cal… | ALREADY-LABELLED | unverified-complete
UNI-1601 | [P3][REFACTOR] Migrate Modal.tsx usages to Radix Dialog, de… | ALREADY-LABELLED | unverified-complete
UNI-1600 | [P3][CHORE] Remove unused dependencies — react-dropzone, ne… | ALREADY-LABELLED | unverified-complete
UNI-1598 | [P2][OPS] GitHub Actions — pin @master tags to semver/SHA | ALREADY-LABELLED | unverified-complete
UNI-1596 | [P2][SEC] Rate limiter — switch to x-vercel-forwarded-for | ALREADY-LABELLED | unverified-complete
UNI-1595 | [P2][SEC] CSP hardening — remove unsafe-eval/inline, add no… | ALREADY-LABELLED | unverified-complete
UNI-1594 | [P2][DB] Add missing performance indexes — 5 tables | ALREADY-LABELLED | unverified-complete
UNI-1593 | [P2][SEC] Encrypt raw_xero_data in bookkeeper_transactions | ALREADY-LABELLED | unverified-complete
UNI-1592 | [P2][DB] ON DELETE CASCADE — fix 7 broken FK constraints | ALREADY-LABELLED | unverified-complete
UNI-1591 | [P1][FEAT] Advisory execute — implement Xero journal entry … | ALREADY-LABELLED | unverified-complete
UNI-1590 | [P1][DB] email_triage_results — complete RLS policies | ALREADY-LABELLED | unverified-complete
UNI-1589 | [P1][SEC] /api/social/reddit/connect — missing auth check | ALREADY-LABELLED | unverified-complete
UNI-1588 | [P1][SEC] Social channel disconnect — token deletion missing | ALREADY-LABELLED | unverified-complete
UNI-1554 | [Phase 4] MACAS — Multi-Agent Competitive Accounting System | ALREADY-LABELLED | unverified-complete
UNI-1517 | [Phase 4] Social OAuth — content calendar (FB, IG, LinkedIn… | ALREADY-LABELLED | unverified-complete
UNI-1516 | [Phase 4] Stripe — real MRR data for KPI cards | ALREADY-LABELLED | unverified-complete
UNI-1515 | [Phase 4] Linear API — Kanban bi-directional sync | ALREADY-LABELLED | unverified-complete
UNI-1514 | [Phase 4] Google Calendar — colour-coded events per business | ALREADY-LABELLED | unverified-complete
UNI-1513 | [Phase 4] Gmail API — business thread grouping | ALREADY-LABELLED | unverified-complete
UNI-1509 | [ORCHESTRATION] Build Deployment Pipeline Connections | ALREADY-LABELLED | unverified-complete
UNI-1508 | [ORCHESTRATION] Build Unite-Group Single-Interface Router | ALREADY-LABELLED | unverified-complete
UNI-1507 | [INTEGRATION] Enable Code Execution Sandbox | ALREADY-LABELLED | unverified-complete
UNI-1506 | [INTEGRATION] Enable Structured Outputs for Type-Safe Agent… | ALREADY-LABELLED | unverified-complete
UNI-1505 | [INTEGRATION] Enable Citations for Verifiable Agent Outputs | ALREADY-LABELLED | unverified-complete
UNI-1504 | [INTEGRATION] Enable Batch API for Cost Optimisation | ALREADY-LABELLED | unverified-complete
UNI-1503 | [INTEGRATION] Enable Web Search and Web Fetch Server-Side T… | ALREADY-LABELLED | unverified-complete
UNI-1502 | [INTEGRATION] Implement Memory Tool for Cross-Session Persi… | ALREADY-LABELLED | unverified-complete
UNI-1501 | [INTEGRATION] Implement Files API for Persistent Document S… | ALREADY-LABELLED | unverified-complete
UNI-1500 | [INTEGRATION] Implement MCP Connector Layer | ALREADY-LABELLED | unverified-complete
UNI-1488 | [ENG] E2E Testing Framework — Playwright All Projects | ALREADY-LABELLED | unverified-complete
UNI-1486 | [ENG] CRM Module — Lead Pipeline + Contact Management | ALREADY-LABELLED | unverified-complete
UNI-1485 | [ENG] OpenClaw Integration — Agent Orchestration | ALREADY-LABELLED | unverified-complete
UNI-1466 | Weekly competitor analysis CRON job for all projects | ALREADY-LABELLED | unverified-complete
UNI-1462 | [P0][PRE-PROD] Unite-Group — E2E Functional Tests (full use… | ALREADY-LABELLED | unverified-complete
UNI-1461 | [P0][PRE-PROD] Unite-Group — Smoke Tests (12 checks, automa… | ALREADY-LABELLED | unverified-complete
UNI-1459 | [P0][PRE-PROD] Unite-Group — SQL audit & cleanup (48 root S… | ALREADY-LABELLED | unverified-complete
UNI-1453 | [P0] Web Analytics — Install tracking across ALL sites, cen… | ALREADY-LABELLED | unverified-complete
UNI-1456 | [P1] Microsoft Clarity — heatmaps + session recordings for … | ALREADY-LABELLED | unverified-complete
UNI-1455 | [P1] Google Search Console — connect all sites + display ra… | ALREADY-LABELLED | unverified-complete
UNI-1454 | [P0] /founder/analytics — Unified analytics dashboard in Un… | ALREADY-LABELLED | unverified-complete
UNI-1458 | [P1] Automated weekly analytics report — Bron sends to Phil… | ALREADY-LABELLED | unverified-complete
UNI-1457 | [P1] Conversion tracking — Stripe + form submissions + enro… | ALREADY-LABELLED | unverified-complete
UNI-1437 | [Unite-Hub][P1] Obsidian Integration Phase E — AI-enhanced … | ALREADY-LABELLED | unverified-complete
UNI-1436 | [Unite-Hub][P1] Obsidian Integration Phase D — Knowledge Gr… | ALREADY-LABELLED | unverified-complete
UNI-1435 | [Unite-Hub][P1] Obsidian Integration Phase C — Phill OS Cap… | ALREADY-LABELLED | unverified-complete
UNI-1434 | [Unite-Hub][P1] Obsidian Integration Phase B — CRM contact … | ALREADY-LABELLED | unverified-complete
UNI-1433 | [Unite-Hub][P1] Obsidian Integration Phase A — vault-servic… | ALREADY-LABELLED | unverified-complete
UNI-1430 | [P1][NEXUS] Vault — password generator + strength checker | ALREADY-LABELLED | unverified-complete
UNI-1429 | [P0][NEXUS] Vault — agent API + Bron integration | ALREADY-LABELLED | unverified-complete
UNI-1428 | [P0][NEXUS] Vault — credential import wizard (CSV, 1Passwor… | ALREADY-LABELLED | unverified-complete
UNI-1427 | [P0][NEXUS] Vault — master password + auto-lock security la… | ALREADY-LABELLED | unverified-complete
UNI-1426 | [P0][NEXUS] Nexus Vault — unified credential management UI … | ALREADY-LABELLED | unverified-complete
UNI-1425 | [P0][NEXUS] Approval queue — Bron webhook integration | ALREADY-LABELLED | unverified-complete
UNI-1424 | [P0][NEXUS] Approval queue — Supabase migration + API routes | ALREADY-LABELLED | unverified-complete
UNI-1423 | [P0][NEXUS] Build /founder/approvals — Human-in-the-Loop ap… | ALREADY-LABELLED | unverified-complete
UNI-1412 | [P0][NEXUS 2.0] Strategy Room — Opus 4 deep thinking for bu… | ALREADY-LABELLED | unverified-complete
UNI-1411 | [P0][NEXUS 2.0] Semantic search across all pages and databa… | ALREADY-LABELLED | unverified-complete
UNI-1410 | [P0][NEXUS 2.0] Update Anthropic models to latest — Opus 4,… | ALREADY-LABELLED | unverified-complete
UNI-1408 | [P0][NEXUS 2.0] AI chat sidebar — Bron in every page (Sonne… | ALREADY-LABELLED | unverified-complete
UNI-1407 | [P0][NEXUS 2.0] AI autocomplete + slash commands (Haiku for… | ALREADY-LABELLED | unverified-complete
UNI-1406 | [P0][NEXUS 2.0] Sidebar navigation — Notion-style collapsib… | ALREADY-LABELLED | unverified-complete
UNI-1405 | [P0][NEXUS 2.0] Page editor route — /founder/page/[id] with… | ALREADY-LABELLED | unverified-complete
UNI-1404 | [P0][NEXUS 2.0] Supabase schema — nexus_pages + nexus_datab… | ALREADY-LABELLED | unverified-complete
UNI-1403 | [P0][NEXUS 2.0] Install Novel block editor + integrate into… | ALREADY-LABELLED | unverified-complete
UNI-1397 | [P0][NEXUS] Unite-Hub SDK — npm package for easy project in… | ALREADY-LABELLED | unverified-complete
UNI-1396 | [P0][NEXUS] /founder/connections — API key management UI (g… | ALREADY-LABELLED | unverified-complete
UNI-1395 | [P0][NEXUS] Build /api/project-connect — central API gatewa… | ALREADY-LABELLED | unverified-complete
UNI-1393 | [Unite-Hub][P0] Integrate Phill OS into Unite-Hub — /founde… | ALREADY-LABELLED | unverified-complete
UNI-1390 | [Unite-Hub][P1] Fix Linear Guardian cron — last run errored | ALREADY-LABELLED | unverified-complete
UNI-1389 | [Unite-Hub][P1] Review and merge 11 Dependabot PRs (Dec 202… | ALREADY-LABELLED | unverified-complete
UNI-1384 | [ALL][P0] 3-hour Strategic Review cron — automated market i… | ALREADY-LABELLED | unverified-complete
UNI-1376 | [UH][P0] Social Channel Manager UI — /founder/business-vaul… | ALREADY-LABELLED | unverified-complete
UNI-1375 | [UH][P0] Vault Proxy API — secure endpoint for OpenClaw to … | ALREADY-LABELLED | unverified-complete
UNI-1300 | [UNITE-HUB][P2] Phill OS — PWA manifest + service worker fo… | ALREADY-LABELLED | unverified-complete
UNI-1299 | [UNITE-HUB][P2] Phill OS — Conversation metadata tagging an… | ALREADY-LABELLED | unverified-complete
UNI-1298 | [UNITE-HUB][P2] Phill OS — Google Drive sync for data persi… | ALREADY-LABELLED | unverified-complete
UNI-1297 | [UNITE-HUB][P1] Phill OS — Kanban view (KANBAN.md sync) | ALREADY-LABELLED | unverified-complete
UNI-1296 | [UNITE-HUB][P1] Phill OS — Calendar with event system | ALREADY-LABELLED | unverified-complete
UNI-1295 | [UNITE-HUB][P1] Phill OS — Dashboard cards (real-time busin… | ALREADY-LABELLED | unverified-complete
UNI-1294 | [UNITE-HUB][P1] Phill OS — Video/photo capture and attachme… | ALREADY-LABELLED | unverified-complete
UNI-1293 | [UNITE-HUB][P1] Phill OS — Speech input (Web Speech API int… | ALREADY-LABELLED | unverified-complete
UNI-1292 | [UNITE-HUB][P1] Phill OS — Chat interface with OpenClaw gat… | ALREADY-LABELLED | unverified-complete
UNI-1291 | [UNITE-HUB][P0] Phill OS — Mobile command centre route at /… | ALREADY-LABELLED | unverified-complete
UNI-1081 | CRM-888c: Add trend charts to KPI cards — 30-day MRR sparkl… | ALREADY-LABELLED | unverified-complete
UNI-1080 | CRM-888b: Build KPI card components + /staff/dashboard data… | ALREADY-LABELLED | unverified-complete
UNI-1079 | CRM-889a: Build /staff/dashboard/[business] route — per-bus… | ALREADY-LABELLED | unverified-complete
UNI-1078 | CRM-889b: Add Linear issue count to each business drill-dow… | ALREADY-LABELLED | unverified-complete
UNI-889 | [UH][P1] Per-Business Drill-Down Pages — /staff/dashboard/[… | ALREADY-LABELLED | unverified-complete
UNI-888 | [UH][P0] Build Business Performance KPI Cards — 6 Business … | ALREADY-LABELLED | unverified-complete
UNI-868 | [UH-DASHBOARD-01] Build Unite-Hub cross-business dashboard … | ALREADY-LABELLED | unverified-complete
UNI-818 | [SEO-05] Unite-Hub: Audit and fix SaaS homepage SEO — metad… | ALREADY-LABELLED | unverified-complete
UNI-817 | [SEO-04] Unite-Hub: Integrate Semrush/DataForSEO via built-… | ALREADY-LABELLED | unverified-complete
UNI-816 | [AEO-01] Unite-Hub: Add FAQPage schema + content for top AI… | ALREADY-LABELLED | unverified-complete
UNI-813 | [SEO-02] Unite-Hub: Deploy regional city landing pages — Tr… | ALREADY-LABELLED | unverified-complete
UNI-812 | [SEO-01] Unite-Hub: Activate SEO Intelligence Platform API … | ALREADY-LABELLED | unverified-complete
UNI-149 | Testing — Unit, Integration, E2E, Load | ALREADY-LABELLED | unverified-complete
UNI-148 | Deployment & CI/CD — Vercel + Supabase | ALREADY-LABELLED | unverified-complete
UNI-147 | Founder Intelligence OS — 8 Agent System | ALREADY-LABELLED | unverified-complete
UNI-145 | Production Hardening — Security, Error Handling, SEO | ALREADY-LABELLED | unverified-complete
UNI-144 | Google OAuth & Search Console Integration | ALREADY-LABELLED | unverified-complete
UNI-143 | Linear Integration — API Client & Dashboard | ALREADY-LABELLED | unverified-complete
UNI-142 | Dashboard & UI — Design System Implementation | ALREADY-LABELLED | unverified-complete

## UNEVIDENCED-nonfunctional (28)

UNI-2138 | Enable agents to autonomously research and enhance project … | UNEVIDENCED-nonfunctional | none
UNI-2088 | SWAT: Cross-project deployment model analysis — Cloud vs Co… | UNEVIDENCED-nonfunctional | none
UNI-2045 | Epic: 2nd Brain 10x Wrapper + Agentic Retrieval | UNEVIDENCED-nonfunctional | none
UNI-2032 | Obsidian Source ingestion — unassigned queue triage pack (2… | UNEVIDENCED-nonfunctional | none
UNI-2031 | Indy Dev Dan tri-agent architecture spike (OpenAI + Qwen + … | UNEVIDENCED-nonfunctional | none
UNI-2030 | Obsidian Source ingestion — Unite-Group / Pi-CEO / Margot p… | UNEVIDENCED-nonfunctional | none
UNI-1990 | [Nexus Wave 4] White-Label Client Portal (parent epic) | UNEVIDENCED-nonfunctional | none
UNI-1952 | [Pi-SEO][Security] Dangerous pattern: dangerouslySetInnerHT… | UNEVIDENCED-nonfunctional | none
UNI-1791 | [Pi-SEO][Security] Dangerous pattern: dangerouslySetInnerHT… | UNEVIDENCED-nonfunctional | none
UNI-1498 | [FOUNDATION] Reset KANBAN.md — Clean Board | UNEVIDENCED-nonfunctional | none
UNI-1497 | [FOUNDATION] Rebuild DECISIONS-LOG.md — Backfill March 4-9 | UNEVIDENCED-nonfunctional | none
UNI-1496 | [FOUNDATION] Rebuild TOOLS.md — Full Tool Registry v2 | UNEVIDENCED-nonfunctional | none
UNI-1495 | [FOUNDATION] Rebuild CURRENT-STATE.md — March 9 2026 | UNEVIDENCED-nonfunctional | none
UNI-1494 | [FOUNDATION] Rebuild CONSTITUTION.md — System Rules v2 | UNEVIDENCED-nonfunctional | none
UNI-1483 | [ENG] Engineering Framework — Master Blueprint Setup | UNEVIDENCED-nonfunctional | none
UNI-1468 | Linear project consolidation — remove duplicates | UNEVIDENCED-nonfunctional | none
UNI-1460 | [P0][PRE-PROD] Unite-Group — Master Pre-Production Checklist | UNEVIDENCED-nonfunctional | none
UNI-1388 | [Unite-Hub][P0] Bron direct repo access — local clone verif… | UNEVIDENCED-nonfunctional | none
UNI-1374 | [UH][P0] Activate Founder Business Vault — populate all 6 b… | UNEVIDENCED-nonfunctional | none
UNI-1373 | [ALL][P0] Social media handle reservation — secure all hand… | UNEVIDENCED-nonfunctional | none
UNI-1372 | [ALL][P0] Social media master audit — ALL 6 businesses, ALL… | UNEVIDENCED-nonfunctional | none
UNI-1363 | [ALL][P0] Cross-pollination content engine — 4 brands feedi… | UNEVIDENCED-nonfunctional | none
UNI-1362 | [ALL][P0] Social media tool stack setup — Publer + Canva + … | UNEVIDENCED-nonfunctional | none
UNI-1082 | CRM-888a: Design KPI card schema — define what metrics each… | UNEVIDENCED-nonfunctional | none
UNI-887 | [UH][P0] Unite-Hub CRM Master Epic — Single Dashboard to Se… | UNEVIDENCED-nonfunctional | none
UNI-873 | [REVENUE-MASTER] 🚨 Revenue Activation Sprint — Get All 5 Pr… | UNEVIDENCED-nonfunctional | none
UNI-815 | [GEO-01] Unite-Hub: Create "AI CRM for Australian SMEs" aut… | UNEVIDENCED-nonfunctional | none
UNI-814 | [SEO-03] Unite-Hub: Run competitor keyword gap analysis via… | UNEVIDENCED-nonfunctional | none

## UNEVIDENCED-functional (14)

UNI-2343 | social_channels schema drift — analytics-sync and coaches/m… | UNEVIDENCED-functional | none
UNI-2232 | [SECURITY] Cap text + validate externalRef on signals/inges… | UNEVIDENCED-functional | none
UNI-2226 | [OPS/DB] Apply brand_video_jobs + strategy_insight_issues m… | UNEVIDENCED-functional | none
UNI-2225 | [OPS/DB] Apply wiki_pages migration to prod — /api/wiki/* 5… | UNEVIDENCED-functional | none
UNI-2048 | Lane 3 Overnight: Forward Autonomous Tasks - Synthetic Data… | UNEVIDENCED-functional | none
UNI-2034 | Nexus Wave 3: Progressive Search + Continuous Improvement E… | UNEVIDENCED-functional | none
UNI-2028 | Hermes v0.14 rollout: configure and validate x_search for m… | UNEVIDENCED-functional | none
UNI-2026 | Hermes v0.14 rollout: enable deliverable-mode artifact deli… | UNEVIDENCED-functional | none
UNI-1597 | [P2][OPS] CI build — add 5 missing environment variables | UNEVIDENCED-functional | none
UNI-1552 | [INFRA] Google Workspace CLI + Email Centralisation — 6 acc… | UNEVIDENCED-functional | none
UNI-1511 | [Phase 4] Integration Layer — Nexus 2.0 | UNEVIDENCED-functional | none
UNI-1510 | [ORCHESTRATION] Wire Macro Coaches | UNEVIDENCED-functional | none
UNI-1499 | [INTEGRATION] Enable Adaptive Thinking on Claude Opus 4.6 | UNEVIDENCED-functional | none
UNI-1432 | [P1] Fix OpenClaw model config warnings — gemini-3-flash-pr… | UNEVIDENCED-functional | none

## Counts

- EVIDENCED: 74
- ALREADY-LABELLED: 120
- UNEVIDENCED-nonfunctional: 28
- UNEVIDENCED-functional: 14
- TOTAL: 236

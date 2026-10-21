# L4-synthex-audit — Synthex Search-Intelligence

## TL;DR

- [VERIFIED] **PARTIAL:** There is substantial reusable code, but no demonstrated durable, end-to-end SEO/AEO/GEO agent fleet. Generic workflow execution has missing worker boot and next-step dispatch.
- [VERIFIED] **REAL:** GSC, PageSpeed, GBP, content generation, approval and publishing paths exist with relevant tests. This is code evidence, not proof of configured credentials or successful production runs.
- [VERIFIED] **STUB/SEED/DEMO:** The default Google AI Overview adapter never calls a provider. DataForSEO/SerpApi environment checks do not constitute an integration.
- [VERIFIED] **PARTIAL:** GEO/EEAT scores are content heuristics; GSC rankings are average positions; prompt testing queries one Claude model through OpenRouter. None establishes visibility across consumer answer engines.
- [VERIFIED] **PARTIAL:** GEO-score, IntentScape artifact storage, knowledge-graph writes and automation services still reach a retired client that throws.
- [VERIFIED] **PARTIAL:** Marketing jobs use a separate request-process queue with local locks and best-effort Redis persistence. Thirty-minute jobs need a persistent executor and recovery protocol.
- [VERIFIED] **REAL / STUB/SEED/DEMO:** Mission Control implements goal-to-approved-Linear-tickets; code, tests, PR/CI, deploy and role views are explicitly coming soon.
- [VERIFIED] **PARTIAL:** CI overrides coverage to 5%; integration tests are non-blocking. The dated controls snapshot lists only Build/Lint as required; current remote settings are unverified.
- [VERIFIED] **STUB/SEED/DEMO:** GEO-readiness returns labelled sample history/random trends on empty data; Sentinel's update feed is a static seed; brand-video scheduling is disabled with documented failures.
- [INFERENCE] **PARTIAL:** Repair execution, tenant boundaries and evidence integrity before expanding the fleet. Reuse existing models and gates; preserve CEO approval, real-image provenance and release constraints.

## Evidence and limits

[VERIFIED] **O, observed 16/10/2026.** Read-only audit of [/code/Synthex](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa//code/Synthex) at commit `83243588f2505c556a215dee6f275dcd10626caa` (commit date 14/10/2026). Only 50 commits are available; `.git/shallow` identifies a shallow boundary. No installs, tests, builds, network API calls, fetch, commits or pushes were performed. No secret environment file was opened. Repository status was clean when inspected. Only this report is created.

Every finding below inherits observation date **16/10/2026** and this snapshot. File links are source URLs pinned to that SHA; they were read locally, not fetched from GitHub. Publication dates of individual files are **unknown unless explicitly given**; the commit date is not a claim about their original publication. O = directly observed source; I = inference from cited O evidence. No vendor-policy validation or external research was performed.

**Status convention:** REAL = reachable implementation using an actual API/DB path, with relevant behavioural tests found; tests were read/listed, never executed. PARTIAL = implemented but incomplete, unproven, heuristic or broken dependency. STUB/SEED/DEMO = placeholder, seed, sample or inert implementation. DEAD = no runtime caller found in the searched application/library/component/script/service sources; type exports and tests do not count as runtime callers. No status certifies production health. Mixed rows explicitly separate sub-capabilities.

## Findings — search and visibility inventory

[VERIFIED] **O.** Paths in this table identify implementation, reachable API/UI and test evidence. A dash or stated test gap means no relevant behavioural coverage was established, not proof that none exists anywhere.

| Capability/status | What the code actually does; API/UI and evidence |
|---|---|
| **REAL — SEO audit/PageSpeed** | [lib/seo/pagespeed-service.ts](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/lib/seo/pagespeed-service.ts) calls PSI, distinguishes CrUX field metrics from Lighthouse lab metrics and returns unavailable results on failure. [app/api/seo/audit/route.ts](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/app/api/seo/audit/route.ts) persists SEOAudit; [app/api/seo/pagespeed/analyze/route.ts](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/app/api/seo/pagespeed/analyze/route.ts), history/trends and [app/dashboard/seo/pagespeed/page.tsx](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/app/dashboard/seo/pagespeed/page.tsx) expose it. Tests: [tests/unit/seo/pagespeed-service.test.ts](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/tests/unit/seo/pagespeed-service.test.ts), [tests/unit/api/seo-audit-history-route.test.ts](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/tests/unit/api/seo-audit-history-route.test.ts). |
| **PARTIAL — technical/schema SEO** | [lib/seo/technical-seo-service.ts](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/lib/seo/technical-seo-service.ts) fetches robots/mobile pages; [lib/seo/schema-markup-service.ts](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/lib/seo/schema-markup-service.ts) extracts/validates JSON-LD and supplies example templates. APIs under [app/api/seo/technical](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/app/api/seo/technical) and [app/api/seo/schema-markup](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/app/api/seo/schema-markup); UI under [app/dashboard/seo/technical](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/app/dashboard/seo/technical) and [app/dashboard/seo/schema](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/app/dashboard/seo/schema). SSRF regression test exists ([tests/unit/api/seo-schema-extract-ssrf.test.ts](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/tests/unit/api/seo-schema-extract-ssrf.test.ts)); full diagnostic accuracy not established. Template examples are **STUB/SEED/DEMO**, not site observations. |
| **REAL — GSC connector; PARTIAL — rank/displacement intelligence** | [lib/google/search-console-oauth.ts](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/lib/google/search-console-oauth.ts) implements analytics, inspection, indexing and sitemap operations; [lib/google/search-console.ts](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/lib/google/search-console.ts) supplies service-account fallback. [app/api/seo/search-console](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/app/api/seo/search-console) and [app/dashboard/seo/search-console](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/app/dashboard/seo/search-console) are wired. [tests/unit/lib/google/search-console.test.ts](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/tests/unit/lib/google/search-console.test.ts) exists. [lib/seo/rank-tracker.ts](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/lib/seo/rank-tracker.ts) snapshots up to 1,000 GSC query rows, with daily upsert; it is not a geographic SERP rank crawler. [lib/seo/competitor-displacement.ts](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/lib/seo/competitor-displacement.ts) explicitly uses manually entered competitor positions. APIs/UI: [app/api/seo/rankings](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/app/api/seo/rankings), [app/api/seo/displacement](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/app/api/seo/displacement), corresponding dashboard pages. |
| **PARTIAL — enhancement/scheduled audit** | [lib/seo/audit-scheduler.ts](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/lib/seo/audit-scheduler.ts) stores audit results; [app/api/cron/seo-audits/route.ts](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/app/api/cron/seo-audits/route.ts) schedules work. [lib/seo/enhancement-actions.ts](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/lib/seo/enhancement-actions.ts) submits sitemaps/indexing requests via GSC. [app/api/seo/enhancements/execute/route.ts](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/app/api/seo/enhancements/execute/route.ts) exposes actions; scheduled-audits UI exists. No end-to-end repair-and-remeasurement proof inspected. [app/api/seo/competitor/route.ts](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/app/api/seo/competitor/route.ts) is a template outline generator, **STUB/SEED/DEMO** as competitor research. |
| **REAL — AEO copy gate; PARTIAL — evidence lookups** | [lib/aeo/brand-voice-enforce.ts](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/lib/aeo/brand-voice-enforce.ts), `rules.ts`, `faq-schema.ts`, `tracking.ts` implement deterministic voice/FAQ rules and AeoGateRun persistence; tests in [__tests__/aeo](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/__tests__/aeo). Default canonical-NAP and mention-freshness lookups return null; supplying real lookups is caller-dependent. [app/dashboard/aeo/page.tsx](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/app/dashboard/aeo/page.tsx) aggregates gate/report data, not answer-engine visibility. No dedicated `/api/aeo` directory was found. |
| **PARTIAL — GEO; STUB/SEED/DEMO — empty-history fallback** | [lib/geo/geo-analyzer.ts](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/lib/geo/geo-analyzer.ts) scores text patterns, structure, citations and optional authority analysis. Platform scores are transformations, not Google/ChatGPT/Perplexity/Bing observations. APIs [app/api/geo](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/app/api/geo) and UI [app/dashboard/geo](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/app/dashboard/geo); schema-only tests in [tests/contract/seo-geo.contract.test.ts](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/tests/contract/seo-geo.contract.test.ts). [lib/seo/geo-readiness-service.ts](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/lib/seo/geo-readiness-service.ts) returns `isDemo:true` fixtures and random trends when DB history is empty; reachable through [app/api/seo/geo-readiness](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/app/api/seo/geo-readiness) and dashboard. |
| **STUB/SEED/DEMO — GEO citation fetch; PARTIAL — monitor** | [lib/geo-citation/ai-overview-adapter.ts](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/lib/geo-citation/ai-overview-adapter.ts) always returns configured=false. `run-weekly-monitor.ts` generates GBP-derived queries, writes GeoCitationEvent/errorReason, rate-limits and backs off. [app/api/cron/geo-citation-monitor/route.ts](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/app/api/cron/geo-citation-monitor/route.ts) invokes it; [tests/unit/lib/geo-citation-monitor.test.ts](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/tests/unit/lib/geo-citation-monitor.test.ts) uses injected fetchers. A stored false mention with an error is not a measured absence. |
| **PARTIAL — GEO-score dashboard** | [lib/geo-score/types.ts](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/lib/geo-score/types.ts) defines shapes only. [app/api/dashboard/geo-score/route.ts](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/app/api/dashboard/geo-score/route.ts) reads `client_geo_scores` through [lib/platform/noop-client.ts](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/lib/platform/noop-client.ts), which throws; authenticated requests enter the 500 catch. [app/dashboard/geo-score/page.tsx](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/app/dashboard/geo-score/page.tsx) and [components/geo/GeoScorePanel.tsx](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/components/geo/GeoScorePanel.tsx) exist but do not repair this dependency. |
| **PARTIAL — EEAT** | [lib/eeat/content-scorer.ts](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/lib/eeat/content-scorer.ts), `eeat-scorer.ts`, `ai-content-detector.ts` infer signals from text. [app/api/eeat/v2/audit/route.ts](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/app/api/eeat/v2/audit/route.ts) persists EEATAudit; assets API emits plans; [app/dashboard/eeat/page.tsx](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/app/dashboard/eeat/page.tsx) displays them. [tests/unit/eeat/digest-summary.test.ts](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/tests/unit/eeat/digest-summary.test.ts) covers digest logic, not empirical expertise or authorship detection. |
| **REAL — GBP read/reply integration; PARTIAL — service-area expansion** | [lib/google/business-profile.ts](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/lib/google/business-profile.ts) calls account/location, reviews/replies, posts, media and performance APIs; [app/api/google-business](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/app/api/google-business) and [app/dashboard/google-business](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/app/dashboard/google-business) expose them. Tests include [tests/integration/gbp-monitor-reply-sync.test.ts](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/tests/integration/gbp-monitor-reply-sync.test.ts), [tests/unit/api/gbp-locations-honesty.test.ts](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/tests/unit/api/gbp-locations-honesty.test.ts). [lib/gbp](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/lib/gbp) service-area PATCH/OAuth refresh has unit tests and an actual caller in [lib/nrpg-pipeline/handler.ts](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/lib/nrpg-pipeline/handler.ts); bootstrap is feature-gated and contains a placeholder phone ([app/lib/nrpg-pipeline-bootstrap.ts](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/app/lib/nrpg-pipeline-bootstrap.ts)). Default audit sink is no-op. |
| **PARTIAL — Bing Places** | [lib/bing-places/bing-api-client.ts](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/lib/bing-places/bing-api-client.ts) implements service-area GET plus XML bulk upload/polling; `bulk-upload-xml.ts` has tests ([tests/unit/bing-places-bulk-upload-xml.test.ts](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/tests/unit/bing-places-bulk-upload-xml.test.ts), `bing-places-sync.test.ts`). NRPG handler calls it. README/header still describe a future XML migration, contradicting code. Endpoint/auth validity and live partner access are **UNVERIFIED**; no dedicated Bing dashboard/API surface found. This is not Bing Webmaster. |
| **PARTIAL — backlinks** | [lib/backlinks/opportunity-finder.ts](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/lib/backlinks/opportunity-finder.ts) calls Google CSE; `domain-scorer.ts` calls OpenPageRank with heuristic fallback. [app/api/backlinks/analyze/route.ts](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/app/api/backlinks/analyze/route.ts) persists analyses/prospects; UI [app/dashboard/backlinks/page.tsx](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/app/dashboard/backlinks/page.tsx). This finds prospects, not a backlink index. [app/api/backlinks/outreach/route.ts](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/app/api/backlinks/outreach/route.ts) sets contacted/pitchSent but sends no email. Behavioural connector tests not established. |
| **PARTIAL — authority** | [lib/authority/authority-analyzer.ts](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/lib/authority/authority-analyzer.ts) extracts claims, queries connectors and persists AuthorityAnalysis/Citation. Connectors include Semantic Scholar, data.gov.au, Anthropic web search and static industry references. APIs [app/api/authority](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/app/api/authority); UI [app/dashboard/authority/page.tsx](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/app/dashboard/authority/page.tsx); [tests/unit/api/authority-sources.test.ts](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/tests/unit/api/authority-sources.test.ts) exists. Domain-based confidence and matching sources are not independent claim verification. |
| **PARTIAL — citation aggregation** | [lib/citation/aggregator.ts](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/lib/citation/aggregator.ts) combines GEOAnalysis, CitationMonitor, BrandMention, PromptTracker, EEATAudit, prospects and alerts. APIs [app/api/citation](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/app/api/citation); UI [app/dashboard/citation/page.tsx](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/app/dashboard/citation/page.tsx). Several read failures become zero/empty results. Aggregate scores inherit upstream missingness and heuristics; they are not direct multi-engine measurements. |
| **STUB/SEED/DEMO — algorithm intelligence; PARTIAL — Sentinel** | [lib/algorithm/algorithm-context.ts](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/lib/algorithm/algorithm-context.ts) injects static signal claims into advisor prompts. [lib/sentinel/algorithm-feed.ts](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/lib/sentinel/algorithm-feed.ts) upserts a curated 2024–early-2026 list, not a fetched update feed. `health-checker.ts` does fetch GSC/PSI and persist snapshots; alert engine persists alerts. APIs/UI [app/api/sentinel](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/app/api/sentinel), [app/dashboard/sentinel](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/app/dashboard/sentinel); daily cron; enumeration test [tests/unit/lib/sentinel/sentinel-all-users-enumeration.test.ts](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/tests/unit/lib/sentinel/sentinel-all-users-enumeration.test.ts). Seed claims were not externally verified. |
| **PARTIAL — sitemap** | [lib/sitemap](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/lib/sitemap) generates XML and submits legacy Google/Bing ping URLs; [lib/nrpg-pipeline/handler.ts](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/lib/nrpg-pipeline/handler.ts) calls it and repo writers. [tests/unit/sitemap-regen.test.ts](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/tests/unit/sitemap-regen.test.ts) covers generation. Separate [app/api/seo/sitemap/route.ts](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/app/api/seo/sitemap/route.ts) and dashboard exist; GSC sitemap submission is elsewhere. Successful XML generation is not successful discovery/submission; live ping acceptance unverified. |
| **PARTIAL — IntentScape** | API [app/api/intentscape/workspaces](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/app/api/intentscape/workspaces) exposes signals, expansion, approved goals, exports/work packets; [components/intentscape/IntentScapeWorkspace.tsx](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/components/intentscape/IntentScapeWorkspace.tsx) backs dashboard. Prisma repository, AI adapters and numerous [tests/unit/lib/intentscape](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/tests/unit/lib/intentscape) tests exist. Production artifact store in [lib/intentscape/markdown-store.ts](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/lib/intentscape/markdown-store.ts) uses the throwing retired client, breaking artifact writes/reads. [components/intentscape/demo-data.ts](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/components/intentscape/demo-data.ts) is **STUB/SEED/DEMO**, not evidence of persisted work. |
| **REAL — opportunity-map intake; PARTIAL — SEO prioritisation** | [app/api/opportunity-map/route.ts](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/app/api/opportunity-map/route.ts) validates origin/URL/rate limits, runs onboarding intelligence and persists OpportunityMapScan. Feedback/handoff routes and [components/opportunity-map/OpportunityMapExperience.tsx](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/components/opportunity-map/OpportunityMapExperience.tsx) exist; tests [tests/unit/api/opportunity-map.test.ts](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/tests/unit/api/opportunity-map.test.ts), [__tests__/opportunity-map](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/__tests__/opportunity-map). [lib/opportunity-map/index.ts](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/lib/opportunity-map/index.ts) builds an evidence-based proposal, not a recurring search-observation loop. |
| **PARTIAL — knowledge graph** | [lib/knowledge-graph/builder.ts](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/lib/knowledge-graph/builder.ts) reads real posts, reviews, authority/seasonal/performance data and generates embeddings, but entity/edge persistence uses the throwing retired client. Caller [app/api/internal/build-knowledge-graph/route.ts](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/app/api/internal/build-knowledge-graph/route.ts); no dedicated graph UI found. |
| **REAL — brand DNA/voice/BrandIQ; PARTIAL — entity monitoring** | [lib/brand-dna/extractor.ts](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/lib/brand-dna/extractor.ts) runs onboarding extraction and Prisma persistence; [lib/brand-voice/quality-scorer.ts](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/lib/brand-voice/quality-scorer.ts), [lib/brandiq/generateNextSteps.ts](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/lib/brandiq/generateNextSteps.ts) have tests under `tests/unit/lib/brand-*` and [tests/unit/api/brand-iq-next-steps.test.ts](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/tests/unit/api/brand-iq-next-steps.test.ts). Routes/UI include brand-dna, brand-profile, brand-iq, brand-voice, brand-presets. [lib/brand](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/lib/brand) queries Google KG, Wikidata, NewsData/GDELT and stores identity/mentions through [app/api/brand](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/app/api/brand); [app/dashboard/brand/page.tsx](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/app/dashboard/brand/page.tsx) displays them. Entity confidence remains heuristic; no live connector acceptance verified. |
| **REAL — YouTube publishing adapters; PARTIAL — production video orchestration** | [lib/youtube/parseVideoId.ts](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/lib/youtube/parseVideoId.ts) is merely a parser; real clients are [lib/social/youtube-service.ts](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/lib/social/youtube-service.ts), [lib/video/youtube-uploader.ts](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/lib/video/youtube-uploader.ts), reached through social/video publish routes. Connection-routing coverage: [tests/unit/lib/publish/youtube-tiktok-connectionid.test.ts](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/tests/unit/lib/publish/youtube-tiktok-connectionid.test.ts). [lib/video](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/lib/video) has scripts, capture, quality gates, companion pages, social cuts and cron handlers; `/api/video`, dashboard video and video-engine tests exist. Provider generation uses submit/webhook/sweep paths ([lib/services/ai/video/generation-service.ts](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/lib/services/ai/video/generation-service.ts)). No rendered-quality or production-success claim follows. |
| **PARTIAL — brand-video; DEAD — legacy videos functions** | [app/dashboard/brand-video/page.tsx](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/app/dashboard/brand-video/page.tsx), API jobs/generate and [lib/brand-video](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/lib/brand-video) exist. [scripts/brand-video-worker.ts](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/scripts/brand-video-worker.ts) calls `requireEnv()` without an argument and uses retired storage; [.github/workflows/brand-video-render.yml](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/.github/workflows/brand-video-render.yml) disables its schedule. [lib/videos/getClientVideos.ts](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/lib/videos/getClientVideos.ts) has only a type import from [components/schema/VideoObjectSchema.tsx](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/components/schema/VideoObjectSchema.tsx); its fetcher is unused and also uses retired storage. [lib/videos/generateCaseStudyScript.ts](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/lib/videos/generateCaseStudyScript.ts) has tests but no runtime caller found. `featuredProgramme.ts` is policy/helper code, not a renderer. |
| **REAL — report data/export; PARTIAL — async durability** | [lib/reports/report-generator.ts](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/lib/reports/report-generator.ts) gathers scoped Prisma data; PDF/CSV/JSON generation and scheduled APIs/UI exist ([app/api/reports](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/app/api/reports), [app/dashboard/reports](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/app/dashboard/reports)). Tests: [tests/unit/reports/report-generator-scope.test.ts](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/tests/unit/reports/report-generator-scope.test.ts), `report-attachments.test.ts`, [tests/unit/api/scheduled-reports-brand-scope.test.ts](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/tests/unit/api/scheduled-reports-brand-scope.test.ts). Ad hoc generation starts an unawaited promise after creating a pending record; no durable handoff there. |

### External API reality

[VERIFIED] **O.** **REAL** GSC, GBP, PSI/CrUX-in-PSI and YouTube paths are evidenced above; no separate CrUX History API client was found. **REAL** OpenAI completion adapter has [tests/unit/lib/ai/providers/openai-provider.test.ts](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/tests/unit/lib/ai/providers/openai-provider.test.ts). **PARTIAL** Anthropic, Gemini and OpenRouter adapters are selectable real network implementations in [lib/ai/providers](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/lib/ai/providers), but provider-specific live/contract acceptance was not established. [lib/prompts/prompt-tester.ts](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/lib/prompts/prompt-tester.ts) calls OpenRouter's Claude model with a prompt asking it to behave like an AI search engine; this is a **PARTIAL** model probe, not consumer ChatGPT, Copilot, Gemini or Perplexity search measurement.

[VERIFIED] **O.** **PARTIAL / absent integration:** searches of executable [lib](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/lib), [app/api](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/app/api), [services](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/services) found no Semrush, Bing Webmaster, Google Ads or Microsoft Ads API client. **STUB/SEED/DEMO:** DataForSEO/SerpApi are placeholders in the AI Overview adapter; vault type support is not execution. **PARTIAL:** CSE, OpenPageRank, Google KG, Wikidata, NewsData/GDELT, Semantic Scholar/data.gov.au, Firecrawl ([lib/ai/onboarding-pipeline.ts](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/lib/ai/onboarding-pipeline.ts)), GitHub and Linear provide adjacent search/research capabilities. No production credential availability was checked.

## Findings — execution, persistence and Mission Control

[VERIFIED] **O, PARTIAL — generic workflow.** [app/api/autonomous/parse/route.ts](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/app/api/autonomous/parse/route.ts) translates instructions; execute creates WorkflowExecution and queues step zero, injecting brand-voice validation. [lib/workflow/context-builder.ts](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/lib/workflow/context-builder.ts) reads prior StepExecution outputs. [lib/workflow/orchestrator.ts](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/lib/workflow/orchestrator.ts) stores state/confidence, pauses for approval, caps retries at two, and supports cancellation. However:

- `lib/queue/workers/index.ts:startAllWorkers` has no application/script boot caller. `workflow-step.worker.ts` hardcodes localhost Redis; its comment promising an override is not an override. `WORKFLOW_PARALLEL` has enqueue code but no consumer found.
- Successful `advanceToNextStep` updates the index without enqueueing. The worker calls advance once. Non-terminal StepResult failures are returned normally, so the worker's exception-only retry path does not handle them. `review-helpers.ts` does enqueue after approval; that does not repair normal progression.
- `step-executor.ts` races a 30-second timer without aborting the underlying work. Generic advancement has no atomic running-step claim. Gate threshold is hardcoded 0.85, despite template-configurability policy. `action-publish.ts` only records intent; `action-schedule.ts` creates a Post without a step-based deduplication key.

[INFERENCE] **I, PARTIAL — 30-minute failure model.** From those files: jobs may never start, stall after one successful step, stall after a recoverable failure, or repeat side effects after timeout/recovery. Cancellation can race an already executing step because result handling does not recheck cancellation. Starting these workers alone does not close these gaps.

[VERIFIED] **O, PARTIAL — second queue.** [lib/queue.ts](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/lib/queue.ts) uses a Map/Set, Redis copies with 24-hour TTL, swallowed persistence errors, unawaited `processNextJob`, timer retries and no distributed lease. Recovery is invoked by selected polling routes, not a demonstrated persistent worker boot. [lib/marketing-agency/agent/queue-handler.ts](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/lib/marketing-agency/agent/queue-handler.ts) registers this queue and sets one attempt; `/api/cron/marketing-agents` enqueues due agents. It does not supply durable execution. `lib/queue.ts:registerDefaultHandlers` includes a **STUB/SEED/DEMO** email handler returning sent=true without sending.

[VERIFIED] **O, REAL — bounded cron/publish substrate; PARTIAL — fleet durability.** [vercel.json](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/vercel.json) declares **55 crons**: marketing-agents every five minutes; GEO citations weekly; Hermes discover/draft daily and digest weekly; SEO audits daily; GSC monitor/index daily; GBP monitor/publish-scheduled every five minutes; rank/topic/visibility weekly; autopilot daily/learning weekly; reports hourly; Sentinel daily; approval reminders daily; video production/sweep/social-cut/canary and task-lifecycle sweeps. Routes commonly declare 60/300 seconds. Autopilot has deadline budgets, run finalisation and tests ([tests/unit/api/cron-autopilot-retry-budget.test.ts](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/tests/unit/api/cron-autopilot-retry-budget.test.ts), terminal-status suite). Publishing uses atomic claims/reclaim plus platform adapters ([app/api/cron/publish-scheduled/route.ts](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/app/api/cron/publish-scheduled/route.ts), [lib/publish/postPublishClaim.ts](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/lib/publish/postPublishClaim.ts)), history and backoff. This is reusable infrastructure, not permission to put thirty minutes into one cron request.

[VERIFIED] **O, PARTIAL — remaining substrate.** [lib/automation/rules-engine.ts](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/lib/automation/rules-engine.ts) and `content-optimizer.ts` use retired DB access. [lib/pipelines/runner.ts](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/lib/pipelines/runner.ts) retries callbacks but log persistence uses the retired client and catches failures; `track-cost.ts` separately uses real Prisma PipelineCostLedger. [lib/hermes](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/lib/hermes) persists configs/signals/gaps/proposals and calendar posts pending approval. Traffic detection depends on seeded metadata; competitor/regulatory detectors return empty arrays (**STUB/SEED/DEMO**). [lib/agents/insights-agent.ts](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/lib/agents/insights-agent.ts) uses AI/DB with a provider-wiring test; platform-specialist/social orchestrator adapt and schedule content. [lib/scheduling](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/lib/scheduling) supplies planning/CSV/payload helpers, not an executor.

[VERIFIED] **O, PARTIAL — long-running hosts.** Autonomous BullMQ worker explicitly requires a persistent host/Claude subprocess and is deliberately unbooted. Task-lifecycle cron verifies completion/stale jobs, not agent execution. [.github/workflows/brand-intelligence-cron.yml](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/.github/workflows/brand-intelligence-cron.yml) runs Python every six hours, timeout 90 minutes; [services/brand-intelligence/CLAUDE.md](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/services/brand-intelligence/CLAUDE.md) specifies filesystem outputs. Workflow uploads logs, not a demonstrated durable central checkpoint. Brand-video's 30-minute Actions runner is disabled as above. [routines/](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/routines/) contains prompt documents; [.claude/agents](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/.claude/agents) contains GSC/GBP/GA/orchestrator/reviewer definitions; [.claude/skills](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/.claude/skills) contains local-SEO, governance and build playbooks. These definitions do not establish scheduled runtime agents.

[VERIFIED] **O, REAL — approval/audit building blocks; PARTIAL — uniform enforcement.** ApprovalRequest/Notification routes/UI and [lib/approvals/sla-reminder.ts](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/lib/approvals/sla-reminder.ts) have tests. Workflow reviewer claims use status-guarded updateMany. [lib/audit/audit-logger.ts](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/lib/audit/audit-logger.ts) writes AuditLog; [lib/workflow/audit-trail.ts](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/lib/workflow/audit-trail.ts) projects persisted step history. Generic missing confidence auto-approves as deterministic; external-write approval cannot be inferred from a comment. Separate publisher gates exist, but must be verified per sink. Non-atomic SLA notification/stamp and best-effort audits are not an exactly-once audit contract.

[VERIFIED] **O, REAL — Mission Control Scene 1; STUB/SEED/DEMO — Scene 2.** [docs/specs/mission-control-scene-1.md](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/docs/specs/mission-control-scene-1.md), [lib/mission-control](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/lib/mission-control) and [components/mission-control](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/components/mission-control) implement goal → GitHub repository context → mandatory Linear project → AI/labelled heuristic draft tickets → explicit `approve:true` → Linear issue creation. Gate tests: [tests/unit/api/mission-control-gates.test.ts](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/tests/unit/api/mission-control-gates.test.ts), [tests/unit/mission-control/gates.test.ts](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/tests/unit/mission-control/gates.test.ts). `mission-store.ts` stores at most 50 missions in Organization.settings JSON. `ComingSoonStage.tsx` explicitly locks code generation, tests, PR/CI, merge/deploy and role views. Routes live under [app/api/mission-control](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/app/api/mission-control); dashboard page exists. **PARTIAL durability:** approve-tickets has no already-approved/idempotency guard; Linear calls precede final JSON persistence. Concurrent read/modify/write of settings can lose updates. These are code-derived risks, not observed production incidents.

## Findings — tests, CI and release reality

[VERIFIED] **O, PARTIAL.** [package.json](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/package.json): `test` uses Jest worktree config; `test:coverage` adds coverage; `test:integration` uses separate sandbox config/runInBand; `type-check` is tsc --noEmit; lint has zero-warning tolerance; `e2e` is Playwright; `release:check` chains DB verification, typecheck, lint, Jest, E2E and build. `build:vercel` runs migration/drift/build script. No command was executed.

[VERIFIED] **O, PARTIAL.** [config/jest/jest.worktree.cjs](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/config/jest/jest.worktree.cjs) has global 60/40/50/60 floors and per-path floors, but [.github/workflows/ci.yml](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/.github/workflows/ci.yml) passes a CLI override containing only 5% global statements. Tests under [lib/pipelines/__tests__](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/lib/pipelines/__tests__) are outside this config's test roots. [tests/unit/lib/workflow/orchestrator.test.ts](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/tests/unit/lib/workflow/orchestrator.test.ts) largely asserts locally recreated constants/objects rather than executing the orchestrator: its existence cannot prove progression.

[VERIFIED] **O, PARTIAL.** CI includes lint/typecheck/unit/build/auth-ratchet/pipeline-smoke; other workflows cover route safety, RLS, security, secrets, dependencies, E2E, review board, accuracy and control drift. Integration workflow explicitly has continue-on-error=true. Agent PR checks only activate their core path for feature/agent-* branches; their build step is non-blocking. Deployment uses the production environment, kill switch and SHA-bound production smoke ([.github/workflows/deploy.yml](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/.github/workflows/deploy.yml)). Environment protection is not verifiable from YAML alone.

[VERIFIED] **O, PARTIAL.** [.github/repo-controls.json](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/.github/repo-controls.json) is dated **16/08/2026** and records required Build/Lint, strict=false and stale-review dismissal=false. [.github/branch-protection.json](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/.github/branch-protection.json) disagrees (different check names/strictness). Current required checks are **UNVERIFIED**. Shallow history shows fixes for onboarding wait/sample-brief and alert routing; it does not contain CI run conclusions. [.github/workflows/brand-video-render.yml](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/.github/workflows/brand-video-render.yml) documents failures since 18/08/2026; worker defects remain in source. No current “tests pass”, “CI red” or deployed-SHA assertion is justified.

## Top 15 gaps — smallest closure, ranked

[INFERENCE] **I. Each item is PARTIAL** and follows the cited code observations; closures are proposals, not changes made.

| Rank | Gap → smallest closure; files |
|---|---|
| 1 | No generic executor boot → add one explicitly deployed persistent worker entrypoint using shared Redis config; readiness/heartbeat must prove it consumes. [lib/queue/workers/index.ts](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/lib/queue/workers/index.ts), `workflow-step.worker.ts`, `bull-queue.ts`. Hosting remains owner-gated. |
| 2 | Workflow progress/retry stalls → enqueue next step on committed success; enqueue typed recoverable failures; test real two-step, retry and approval flows. [lib/workflow/orchestrator.ts](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/lib/workflow/orchestrator.ts), worker, [tests/unit/lib/workflow/orchestrator.test.ts](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/tests/unit/lib/workflow/orchestrator.test.ts). |
| 3 | Duplicate/cancelled side effects → claim existing StepExecution atomically; check expected step/status; recheck cancellation; dedupe Post creation by persisted step output. `orchestrator.ts`, [lib/workflow/step-types/action-schedule.ts](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/lib/workflow/step-types/action-schedule.ts), [prisma/schema.prisma](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/prisma/schema.prisma). Any necessary schema extension needs approval. |
| 4 | Request-process queue loss/races → move marketing jobs onto the repaired durable consumer; fail enqueue on persistence failure, use stable cadence keys. [lib/queue.ts](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/lib/queue.ts), [lib/marketing-agency/agent/queue-handler.ts](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/lib/marketing-agency/agent/queue-handler.ts), marketing-agents cron. |
| 5 | Retired-client runtime failures → migrate only selected fleet dependencies to existing Prisma models/real storage; add authenticated non-mocked persistence tests. GEO-score route, [lib/intentscape/markdown-store.ts](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/lib/intentscape/markdown-store.ts), [lib/knowledge-graph/builder.ts](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/lib/knowledge-graph/builder.ts), [lib/automation](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/lib/automation), [lib/pipelines/runner.ts](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/lib/pipelines/runner.ts). |
| 6 | Timeouts do not stop work → pass AbortSignal through provider/tools and checkpoint each bounded step; reserve deadline for finalisation. [lib/workflow/step-executor.ts](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/lib/workflow/step-executor.ts), [lib/ai/providers](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/lib/ai/providers), report generator, GEO citation monitor. |
| 7 | Approval is not uniform at external sinks → require persisted human decision bound to exact artifact before schedule/publish/GBP/repo writes; preserve deny-by-default. [lib/workflow/step-types](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/lib/workflow/step-types), [lib/publish/safetyChecks.ts](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/lib/publish/safetyChecks.ts), [lib/nrpg-pipeline/handler.ts](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/lib/nrpg-pipeline/handler.ts), [lib/approvals](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/lib/approvals). |
| 8 | Tenant scope inconsistent → resolve effective organisation server-side for AEO aggregation, legacy user-only histories and scheduling campaign selection; add two-org isolation cases. [app/dashboard/aeo/page.tsx](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/app/dashboard/aeo/page.tsx), [lib/seo/geo-readiness-service.ts](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/lib/seo/geo-readiness-service.ts), [lib/workflow/step-types/action-schedule.ts](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/lib/workflow/step-types/action-schedule.ts). |
| 9 | No real AI Overview observations → owner selects provider; implement the existing fetcher signature, preserve raw evidence/error/locale/time; queue each query instead of sleeping inside one cron. [lib/geo-citation/ai-overview-adapter.ts](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/lib/geo-citation/ai-overview-adapter.ts), `run-weekly-monitor.ts`. |
| 10 | Scores conflate diagnostics and observations → return source/completeness/error labels, remove random history from operational charts, distinguish model probe from consumer search. [lib/seo/geo-readiness-service.ts](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/lib/seo/geo-readiness-service.ts), [lib/citation/aggregator.ts](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/lib/citation/aggregator.ts), [lib/prompts/prompt-tester.ts](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/lib/prompts/prompt-tester.ts), GEO UI. |
| 11 | Search measurement incomplete → first route rank/Sentinel through tenant OAuth and paginate GSC; then add one approved SERP/Bing connector with contract tests rather than a broad vendor suite. [lib/seo/rank-tracker.ts](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/lib/seo/rank-tracker.ts), [lib/sentinel/health-checker.ts](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/lib/sentinel/health-checker.ts), [lib/google/search-console-oauth.ts](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/lib/google/search-console-oauth.ts). |
| 12 | Stale/unsupported discovery → replace static algorithm seed with dated source ingestion; wire one real Hermes traffic source before adding more detectors. [lib/sentinel/algorithm-feed.ts](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/lib/sentinel/algorithm-feed.ts), [lib/hermes/discovery/sweep.ts](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/lib/hermes/discovery/sweep.ts). |
| 13 | Mission replay/data loss → reject/reconcile repeated approvals, persist each created Linear ID, serialise settings updates; expose execution links only after real executor integration. [lib/mission-control/mission-store.ts](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/lib/mission-control/mission-store.ts), `linear-projects.ts`, approve-tickets route. |
| 14 | Verification does not guard release reliably → remove coverage override, make repaired integration/recovery tests blocking, reconcile live required checks with owner; retain independent same-SHA review. [.github/workflows/ci.yml](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/.github/workflows/ci.yml), `integration-tests.yml`, [.github/repo-controls.json](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/.github/repo-controls.json). |
| 15 | Evidence/cost lineage incomplete → repair pipeline audit persistence, bind run/step/provider/output/approval IDs, separate missing from zero; correct GEO monitor AUD value passed as cost_usd. [lib/pipelines/runner.ts](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/lib/pipelines/runner.ts), `track-cost.ts`, [lib/geo-citation/run-weekly-monitor.ts](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/lib/geo-citation/run-weekly-monitor.ts), [lib/audit/audit-logger.ts](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/lib/audit/audit-logger.ts). |

## Playbook atoms and agent opportunities

[INFERENCE] **I, proposed PARTIAL capabilities.** Build on the cited inventory; these are repeatable contracts, not claims of existing autonomy.

| Agent/cadence | Input → action → output → verification | API/data and human gate |
|---|---|---|
| Search observer / daily | Verified property → fetch queries/pages → dated snapshots/deltas → reconcile totals and missing pages | GSC OAuth + existing snapshot models; read-only, no publishing approval needed. |
| Technical auditor / weekly + regression | Owned URLs → PSI/robots/schema checks → evidence-linked issue bundle → repeat same URL/device checks | Existing SEOAudit; human approval before site edits. |
| Local-profile steward / weekly | Eligible GBP + permissioned source data → compare NAP/hours/services → proposed patch → read back exact fields after approval | GBP + canonical brand records; CEO approval for profile/photo/reply output. |
| Citation observer / weekly | Frozen AU query cohort → provider fetch → raw response and citation evidence → distinguish absent, unavailable, blocked | GEO adapter requires implementation; provider/spend approval first. |
| Evidence editor / weekly | Approved opportunity + source packet → draft with voice/FAQ/real-photo gates → reviewable artifact → verify claims and visible schema match | Authority, AEO, owned library; approve exact public artifact. |
| Outcome reviewer / weekly/monthly | Published artifact ID + GSC/GBP/conversions → compare dated outcomes → keep/revise recommendation → evidence completeness check | Existing reports/ledger; no causal ranking promise; approval before revision. |

## Governance constraints, risks and open questions

[VERIFIED] **O, PARTIAL enforcement.** [docs/governance/CONSTITUTION.md](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/docs/governance/CONSTITUTION.md), `CLAUDE.md`, [.claude/rules](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/.claude/rules) require Supabase auth, org scoping, Zod mutations, no mock product data, layer boundaries, Linear traceability, two automatic retries, step isolation, confidence scores and human approval for external writes. Dependency additions require package/reason/bundle-impact justification; this session additionally prohibits installs. New tables require CEO approval under the requested discovery constraint: **the exact blanket wording was not located in the scanned local rules**, so do not invent a local citation. Production DDL is explicitly founder-gated in [.claude/rules/database/supabase-migrations.md](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/.claude/rules/database/supabase-migrations.md); reuse existing models first.

[VERIFIED] **O.** Governance drift: Constitution describes Prisma 6/91 models; package/database rules use Prisma 7. Development workflow still advertises db push while database rules and package script prohibit it. Stop affected release/schema actions until reconciled; do not follow the weaker instruction. Global user release law requires exact-final-SHA tests and independent second-agent PASS before push/PR, plus human merge. No release action occurs in this lane.

[VERIFIED] **O.** [.claude/memory/ceo-foundation.md](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/.claude/memory/ceo-foundation.md) requires human review of client-facing artifacts, eligible/verified GBP only, no artificial city/service profiles, audit-before-expansion, schema matching visible verified content, AI citations as directional snapshots and permissioned photos with metadata removal. [.claude/rules/real-images-only.md](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/.claude/rules/real-images-only.md) mandates sanctioned image/video services, owned references, BLOCKED when absent, and no ungrounded public outputs. [.claude/rules/fabel-evidence-standard.md](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/.claude/rules/fabel-evidence-standard.md) requires VERIFIED/INFERENCE/UNCONFIRMED tags; foundation gate changes require recorded source evidence, not assertions ([.claude/skills/foundation-keeper/SKILL.md](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/.claude/skills/foundation-keeper/SKILL.md), inspected as governance evidence, not invoked).

[INFERENCE] **I, risk register:** do not enable NRPG expansion with placeholder business details; do not interpret low heuristic scores as measured Google penalties; do not mark prospect outreach sent without delivery evidence; do not relabel failed provider queries “no citations”; do not use generated or seeded authority claims as publishable proof. Existing auto-publish paths must be reconciled with the foundation's artifact approval requirement before fleet expansion. Google/Bing policy URLs and current endpoint validity are **UNVERIFIED in this code-only lane**; the parent research lanes must supply official evidence. No fake profiles/reviews, PBNs, cloaking or scaled-spam tactic is recommended.

[UNCONFIRMED] **Open questions:** actual configured providers/tenant grants; deployed SHA and worker hosting; DB migration state; current GitHub protection/environment reviewers; observed production job recovery; approved source-of-truth datasets; Bing partner/API access; retention and budget policy across all job types. These require authorised runtime evidence, not more static confidence.

## Appendix — .env.example names only

[VERIFIED] **O, 16/10/2026.** The following are assignment names extracted from [.env.example](https://github.com/CleanExpo/Synthex/blob/83243588f2505c556a215dee6f275dcd10626caa/.env.example); no values are reproduced. Presence is documentation only, not proof of use or configuration. Comment-only examples are excluded. The file required tolerant decoding because it contains a non-UTF-8 byte.

- `ADMIN_API_KEY`
- `AFFILIATE_WEBHOOK_SECRET`
- `AI_PROVIDER`
- `ALERT_DISCORD_AVATAR_URL`
- `ALERT_DISCORD_MIN_SEVERITY`
- `ALERT_DISCORD_USERNAME`
- `ALERT_DISCORD_WEBHOOK_URL`
- `ALERT_EMAIL_API_KEY`
- `ALERT_EMAIL_FROM`
- `ALERT_EMAIL_FROM_NAME`
- `ALERT_EMAIL_MIN_SEVERITY`
- `ALERT_EMAIL_TO`
- `ALERT_SLACK_CHANNEL`
- `ALERT_SLACK_ICON_EMOJI`
- `ALERT_SLACK_MIN_SEVERITY`
- `ALERT_SLACK_USERNAME`
- `ALERT_SLACK_WEBHOOK_URL`
- `ALERT_WEBHOOK_AUTH`
- `ALERT_WEBHOOK_HEADERS`
- `ALERT_WEBHOOK_METHOD`
- `ALERT_WEBHOOK_MIN_SEVERITY`
- `ALERT_WEBHOOK_URL`
- `ANTHROPIC_API_KEY`
- `APIFY_API_TOKEN`
- `API_KEY_SALT`
- `API_URL`
- `APP_URL`
- `APP_VERSION`
- `AUDIT_LOG_RETENTION_DAYS`
- `AUTH_MONITORING_WEBHOOK`
- `AWS_SES_ACCESS_KEY_ID`
- `AWS_SES_REGION`
- `AWS_SES_SECRET_ACCESS_KEY`
- `AXIOM_DATASET`
- `AXIOM_TOKEN`
- `BAYESIAN_SERVICE_API_KEY`
- `BAYESIAN_SERVICE_URL`
- `BING_SITE_VERIFICATION`
- `CACHE_ENABLED`
- `CACHE_TTL_SECONDS`
- `CAMPAIGN_CONCEPT_IMAGE_MODEL`
- `CAMPAIGN_CONCEPT_IMAGE_QUALITY`
- `CAMPAIGN_CONCEPT_IMAGE_SIZE`
- `CAMPAIGN_CONCEPT_MAX_TOKENS`
- `CAMPAIGN_CONCEPT_TEXT_MODEL`
- `CAMPAIGN_STUDIO_RATE_LIMIT_PER_MINUTE`
- `COOKIE_DOMAIN`
- `CORS_ALLOWED_ORIGINS`
- `CORS_ORIGIN`
- `CRON_SECRET`
- `CRON_SECRET_VIDEO_SWEEP`
- `DATABASE_URL`
- `DEBUG`
- `DEBUG_TESTS`
- `DEMO_USER_EMAIL`
- `DEMO_USER_PASSWORD`
- `DEPLOYMENT_PROTECTION_BYPASS_SECRET`
- `DEV_EMAIL_LOG_ENABLED`
- `DEV_EMAIL_RECIPIENT`
- `DID_API_KEY`
- `DIRECT_URL`
- `ELEVENLABS_API_KEY`
- `ELEVENLABS_VOICE_ID`
- `EMAIL_ENABLED`
- `EMAIL_FROM`
- `EMAIL_FROM_ADDRESS`
- `EMAIL_FROM_NAME`
- `EMAIL_PROVIDER`
- `EMAIL_QUEUE_ENABLED`
- `EMAIL_RATE_LIMIT_MAX`
- `EMAIL_RATE_LIMIT_WINDOW_MS`
- `EMAIL_REPLY_TO`
- `EMAIL_RETRY_ATTEMPTS`
- `EMAIL_RETRY_DELAY_MS`
- `EMAIL_TEST_MODE`
- `EMAIL_TRACK_BOUNCES`
- `EMAIL_TRACK_CLICKS`
- `EMAIL_TRACK_OPENS`
- `EMAIL_WEBHOOK_SECRET`
- `EMAIL_WEBHOOK_URL`
- `ENABLE_AB_TESTING`
- `ENABLE_ADVANCED_ANALYTICS`
- `ENABLE_AI_CONTENT`
- `ENABLE_ATTRIBUTION_FOOTER`
- `ENABLE_AUTH_AUDIT`
- `ENABLE_COMPETITOR_ANALYSIS`
- `ENABLE_CORS`
- `ENABLE_ERROR_TRACKING`
- `ENABLE_HELMET`
- `ENABLE_PERFORMANCE_MONITORING`
- `ENABLE_PSYCHOLOGY_ANALYTICS`
- `ENABLE_RATE_LIMITING`
- `ENABLE_REQUEST_LOGGING`
- `ENABLE_REQUEST_SANITIZATION`
- `ENABLE_STRATEGIC_MARKETING`
- `ENABLE_WHITE_LABEL`
- `ENCRYPTION_KEY`
- `ENCRYPTION_KEY_V1`
- `ENCRYPTION_KEY_V2`
- `EXPORT_METRICS`
- `FACEBOOK_APP_ID`
- `FACEBOOK_APP_SECRET`
- `FACEBOOK_CLIENT_ID`
- `FACEBOOK_CLIENT_SECRET`
- `FACEBOOK_LOGIN_CONFIG_ID`
- `FACEBOOK_WEBHOOK_SECRET`
- `FACEBOOK_WEBHOOK_VERIFY_TOKEN`
- `FAL_API_KEY`
- `FAL_WEBHOOK_SECRET`
- `FIELD_ENCRYPTION_KEY`
- `FIRECRAWL_API_KEY`
- `GEMINI_API_KEY`
- `GITHUB_CLIENT_ID`
- `GITHUB_CLIENT_SECRET`
- `GITHUB_WEBHOOK_SECRET`
- `GNEWS_API_KEY`
- `GOOGLE_AI_API_KEY`
- `GOOGLE_API_KEY`
- `GOOGLE_APPLICATION_CREDENTIALS`
- `GOOGLE_CALLBACK_URL`
- `GOOGLE_CLIENT_ID`
- `GOOGLE_CLIENT_SECRET`
- `GOOGLE_CLOUD_PROJECT_ID`
- `GOOGLE_CLOUD_REGION`
- `GOOGLE_CSE_ID`
- `GOOGLE_CSE_KEY`
- `GOOGLE_INDEXING_SERVICE_ACCOUNT_JSON`
- `GOOGLE_KG_API_KEY`
- `GOOGLE_PAGESPEED_API_KEY`
- `GOOGLE_SITE_VERIFICATION`
- `GOOGLE_WEBHOOK_SECRET`
- `GUARDIAN_API_KEY`
- `HERMES_TELEGRAM_BOT_TOKEN`
- `HERMES_TELEGRAM_CHAT_ID`
- `HUNTER_API_KEY`
- `INSTAGRAM_CLIENT_ID`
- `INSTAGRAM_CLIENT_SECRET`
- `INSTAGRAM_LOGIN_CONFIG_ID`
- `INSTAGRAM_WEBHOOK_SECRET`
- `INTERNAL_API_KEY`
- `INTERNAL_WEBHOOK_SECRET`
- `JOURNEY_PIXEL_ACCEPT_UNSIGNED`
- `JOURNEY_PIXEL_SIGNING_KEY_PRIMARY`
- `JOURNEY_PIXEL_SIGNING_KEY_SECONDARY`
- `JOURNEY_PIXEL_TTL_DAYS`
- `JWT_SECRET`
- `LEAD_CAPTURE_HMAC_SECRET`
- `LINEAR_API_KEY`
- `LINEAR_WEBHOOK_SECRET`
- `LINKEDIN_ACCESS_TOKEN`
- `LINKEDIN_CLIENT_ID`
- `LINKEDIN_CLIENT_SECRET`
- `LINKEDIN_OAUTH_SCOPE`
- `LINKEDIN_ORGANIZATION_SOCIAL_ENABLED`
- `LINKEDIN_PERSON_ID`
- `LINKEDIN_WEBHOOK_SECRET`
- `LOG_LEVEL`
- `MAILGUN_API_KEY`
- `MAILGUN_DOMAIN`
- `MAILGUN_HOST`
- `MARKETING_AGENCY_SIGNAL_CAMPAIGN_ID`
- `MARKETING_AGENCY_SIGNAL_ORGANIZATION_ID`
- `MARKETING_LEADS_ORG_ID`
- `MAX_CONCURRENT_REQUESTS`
- `MAX_CPU_PERCENT`
- `META_BUSINESS_LOGIN_CONFIG_ID`
- `META_CLIENT_ID`
- `META_CLIENT_SECRET`
- `META_FACEBOOK_LOGIN_CONFIG_ID`
- `META_INSTAGRAM_LOGIN_CONFIG_ID`
- `META_WEBHOOK_SECRET`
- `META_WEBHOOK_VERIFY_TOKEN`
- `MINIMAX_API_KEY`
- `MINIMAX_DAILY_CEILING_USD`
- `MINIMAX_MONTHLY_CEILING_USD`
- `MINIMAX_WARN_THRESHOLD_PERCENT`
- `MONITOR_API_TOKEN`
- `NEWSDATA_API_KEY`
- `NEXT_PUBLIC_APP_DOMAIN`
- `NEXT_PUBLIC_APP_URL`
- `NEXT_PUBLIC_CRON_SECRET`
- `NEXT_PUBLIC_GA_ID`
- `NEXT_PUBLIC_INVITE_ONLY_MODE`
- `NEXT_PUBLIC_LANDING_ORG_ID`
- `NEXT_PUBLIC_STRIPE_PUBLISHABLE_KEY`
- `NEXT_PUBLIC_SUPABASE_ANON_KEY`
- `NEXT_PUBLIC_SUPABASE_URL`
- `NEXT_PUBLIC_VAPID_PUBLIC_KEY`
- `NEXT_PUBLIC_WS_URL`
- `NODE_ENV`
- `OAUTH_STATE_SECRET`
- `OBSIDIAN_API_KEY`
- `OBSIDIAN_BASE_URL`
- `OBSIDIAN_ENABLED`
- `OBSIDIAN_VAULT_PATH`
- `OLLAMA_BASE_URL`
- `OLLAMA_MODEL`
- `OPENAI_API_KEY`
- `OPENAI_MODEL_BALANCED`
- `OPENAI_MODEL_CODE`
- `OPENAI_MODEL_CREATIVE`
- `OPENAI_MODEL_FAST`
- `OPENAI_MODEL_FREE`
- `OPENAI_MODEL_PREMIUM`
- `OPENROUTER_API_KEY`
- `OPENROUTER_BASE_URL`
- `OPENROUTER_MODEL`
- `OPENROUTER_SITE_NAME`
- `OPENROUTER_SITE_URL`
- `OPEN_PAGE_RANK_API_KEY`
- `OWNER_EMAILS`
- `PAPER_BANANA_API_KEY`
- `PAPER_BANANA_SERVICE_URL`
- `PII_DETECTION`
- `PINTEREST_APP_ID`
- `PINTEREST_APP_SECRET`
- `PINTEREST_CLIENT_ID`
- `PINTEREST_CLIENT_SECRET`
- `PINTEREST_WEBHOOK_SECRET`
- `POSTMARK_API_KEY`
- `POSTMARK_MESSAGE_STREAM`
- `POSTMARK_SERVER_TOKEN`
- `PRISMA_LOG_QUERIES`
- `RATE_LIMIT_ENABLED`
- `RATE_LIMIT_MAX`
- `RATE_LIMIT_MAX_REQUESTS`
- `RATE_LIMIT_WINDOW_MS`
- `REDDIT_CLIENT_ID`
- `REDDIT_CLIENT_SECRET`
- `REDDIT_WEBHOOK_SECRET`
- `REDIS_HOST`
- `REDIS_PASSWORD`
- `REDIS_PORT`
- `REDIS_TOKEN`
- `REDIS_URL`
- `REDIS_USERNAME`
- `RESEND_API_KEY`
- `RESEND_FROM_EMAIL`
- `RUNWAY_API_KEY`
- `SANITIZE_LOGS`
- `SEMANTIC_SCHOLAR_API_KEY`
- `SENDGRID_API_KEY`
- `SENDGRID_RESET_PASSWORD_TEMPLATE_ID`
- `SENDGRID_VERIFICATION_TEMPLATE_ID`
- `SENDGRID_WEBHOOK_VERIFICATION_KEY`
- `SENDGRID_WELCOME_TEMPLATE_ID`
- `SESSION_SECRET`
- `SLACK_SIGNING_SECRET`
- `SMS_PROVIDER`
- `SMTP_HOST`
- `SMTP_PASS`
- `SMTP_PASSWORD`
- `SMTP_PORT`
- `SMTP_SECURE`
- `SMTP_USER`
- `STABILITY_API_KEY`
- `STRIPE_API_KEY`
- `STRIPE_AUTHORITY_ADDON_PRICE_ID`
- `STRIPE_ENTERPRISE_PRICE_ID`
- `STRIPE_ENTERPRISE_TIER_PRICE_ID`
- `STRIPE_GROWTH_PRICE_ID`
- `STRIPE_INTRODUCTORY_PRICE_ID`
- `STRIPE_LIVE_KEY`
- `STRIPE_PRO_PRICE_ID`
- `STRIPE_PUBLISHABLE_KEY`
- `STRIPE_SCALE_PRICE_ID`
- `STRIPE_SECRET_KEY`
- `STRIPE_STARTER_PRICE_ID`
- `STRIPE_WEBHOOK_SECRET`
- `SUPABASE_ANON_KEY`
- `SUPABASE_SERVICE_ROLE_KEY`
- `SYNTHESIA_API_KEY`
- `SYNTHEX_MCP_LEGACY_KEYS`
- `SYNTHEX_TELEGRAM_BOT_TOKEN`
- `SYNTHEX_TELEGRAM_CHAT_ID`
- `TELEGRAM_BOT_TOKEN`
- `TELEGRAM_CHAT_ID`
- `THREADS_APP_ID`
- `THREADS_APP_SECRET`
- `THREADS_CLIENT_ID`
- `THREADS_CLIENT_SECRET`
- `THROTTLE_DELAY`
- `TIKTOK_CLIENT_KEY`
- `TIKTOK_CLIENT_SECRET`
- `TIKTOK_WEBHOOK_SECRET`
- `TRACK_COSTS`
- `TRACK_USAGE`
- `TWILIO_ACCOUNT_SID`
- `TWILIO_AUTH_TOKEN`
- `TWILIO_FROM_NUMBER`
- `TWITTER_ACCESS_SECRET`
- `TWITTER_ACCESS_TOKEN`
- `TWITTER_API_KEY`
- `TWITTER_API_SECRET`
- `TWITTER_BEARER_TOKEN`
- `TWITTER_CLIENT_ID`
- `TWITTER_CLIENT_SECRET`
- `TWITTER_WEBHOOK_SECRET`
- `UNITE_GROUP_EVENTS_API_KEY`
- `UNITE_GROUP_EVENTS_URL`
- `UNITE_GROUP_WEBHOOK_SECRET`
- `UPSTASH_REDIS_REST_TOKEN`
- `UPSTASH_REDIS_REST_URL`
- `UPSTASH_REDIS_URL`
- `VAPID_PRIVATE_KEY`
- `VAPID_PUBLIC_KEY`
- `VEO3_OUTPUT_PATH`
- `VERCEL_GIT_COMMIT_SHA`
- `VERCEL_OIDC_TOKEN`
- `VERCEL_REGION`
- `VERCEL_URL`
- `VIDEO_MCP_DAILY_FRACTION`
- `VIDEO_STUDIO_ENABLED`
- `WEBHOOK_SIGNING_SECRET`
- `WEB_SEARCH_ENABLED`
- `WORKFLOW_CONCURRENCY`
- `WS_PORT`
- `YOUTUBE_API_KEY`
- `YOUTUBE_CHANNEL_ID`
- `YOUTUBE_CLIENT_ID`
- `YOUTUBE_CLIENT_SECRET`
- `YOUTUBE_REFRESH_TOKEN`
- `ZAPIER_WEBHOOK_SECRET`

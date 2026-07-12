---
type: session-digest
name: session-agent-a6
description: "Audit RestoreAssist (live: https://restoreassist.app — Australian water-damage restoration compliance SaaS) for SEO + AEO (answer-engine op…"
project: RestoreAssist
branch: HEAD
session_id: agent-a6ed071545867beb6
date: 2026-06-22
turns: 17u/25a
---

# Session digest — RestoreAssist (2026-06-22)

## Intent
Audit RestoreAssist (live: https://restoreassist.app — Australian water-damage restoration compliance SaaS) for SEO + AEO (answer-engine optimization) + GEO (generative-engine optimization) readiness, and produce a concrete, repo-actionabl…

## Tools used
Read×7, Bash×6, WebFetch×3, ToolSearch×1

## Conclusions (last assistant output)

Per-page metadata IS handled via per-route `layout.tsx` files. So the SEO foundation is solid. Let me check the solutions layout to confirm OG/canonical coverage and check whether FAQPage schema exists anywhere live (the /help page). Let me look at the solutions layout and the help page structure quickly.

I have everything I need. The repo's SEO foundation is strong (per-route metadata layouts, canonical, OG, Organization + SoftwareApplication JSON-LD, sitemap, robots, manifest, llms.txt, security.txt, GSC verification). The gaps are in AEO/GEO: FAQPageSchema is defined but never rendered, no FAQ Q&A content live, no BreadcrumbList usage, Organization.sameAs is empty, and Bing isn't verified. Here…

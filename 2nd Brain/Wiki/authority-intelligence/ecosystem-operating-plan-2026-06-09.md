---
type: operating-plan
updated: 2026-07-10
status: active
---

# Ecosystem Operating Plan — Unite-Group CRM → Synthex → Authority Engines

## Verdict
Build this as a **professional-organisation operating system**, not a marketing calendar. Unite-Group is the source-of-truth CRM and operating cockpit. Synthex is the business marketing agency. NRPG, RestoreAssist, CARSI and Disaster Recovery are the first four Authority Intelligence Engines.

The first week is not about blasting every social page. It is about wiring evidence, account inventory, claims, source registers, community maps and command packets so the output can reach evidence-grade editorial quality rather than generic AI content.

The [[authority-intelligence/nrpg/_index|NRPG Industry Knowledge Desk]] is the cross-engine editorial front door for technical education, good/bad/ugly findings, current news, practical small-business AI, industry/social events and seasonal readiness. The four authority engines retain their specialist evidence; the Desk curates and routes it without duplicating source-of-truth records.

## System architecture
```text
Unite-Group CRM / Nexus
  -> business records, contacts, clients, approvals, metrics, command packets
Synthex Marketing Agency
  -> account inventory, content operations, scheduling drafts, analytics, social listening, campaign QA
Authority Intelligence Engines
  -> NRPG, RestoreAssist, CARSI, Disaster Recovery
  -> evidence ledgers, claim registers, research councils, content/community plans, learning records
Public surfaces
  -> websites, social pages, newsletters, YouTube, community responses, reports
Feedback loop
  -> metrics + community signal + product/customer proof back into Unite-Group CRM
```

## What happens today
1. Create authority engine scaffolds for all four sectors. **Done in this session.**
2. Map social accounts from Synthex and credential handles from 1Password. No secrets in Obsidian.
3. Build one 20-source evidence ledger per sector before public posting.
4. Run one Research Council launch packet per sector.
5. Produce first internal-only thesis + did-you-know pack per sector.
6. Only then approve public publishing through Synthex.

## Deep research output formats
| Format | Standard | Example use |
|---|---|---|
| Thesis | one argument, strong evidence, contrarian section, ARR implication | “Why ANZ restoration needs a practitioner-led evidence standard” |
| White paper | question, method, source table, findings, recommendations, appendix | market gaps, standards gaps, report-quality gaps |
| Did-you-know | surprising sourced fact + practical action | micro-education for socials and courses |
| Field note | real workflow, photo/report/screenshot evidence, lesson learned | RestoreAssist reports, DR jobs, CARSI course outcomes |
| Recommendation | explicit criteria, source trail, conflict disclosure | equipment, methods, training, software workflows |
| Community intelligence | where the audience talks, what they object to, what proof they need | Reddit/forum/group listening |

## First four engines
| Engine | Job | First wedge |
|---|---|---|
| [[authority-intelligence/nrpg/_index|NRPG]] | practitioner/member authority | Certified Firm + contractor standards gap |
| [[authority-intelligence/restoreassist/_index|RestoreAssist]] | field reporting SaaS authority | evidence-grade report quality + inclusion-gap detection |
| [[authority-intelligence/carsi/_index|CARSI]] | education/compliance authority | standards-to-learning + CPD/CEC pathway |
| [[authority-intelligence/disaster-recovery/_index|Disaster Recovery]] | public emergency/service-area authority | disaster literacy + trusted intake + contractor routing |

## Credential and social rule
Social pages and credentials belong in Synthex or 1Password. The 2nd Brain stores: platform, handle, owner, credential handle, connection state, last verified date, risk notes. It never stores passwords, cookies, recovery codes or raw API keys.

### Local verification — 2026-06-09
- 1Password CLI is installed locally: `op` v2.33.1.
- Synthex has social/credential architecture traces: `hooks/use-social-connections.ts`, `lib/agents/social-media-orchestrator.ts`, `lib/webhooks/social-webhook-handlers.ts`, social post tests, `shared/types/brand-intelligence.ts`, and product requirements referencing AES-256-GCM org-scoped credential storage / zero staff access to client credentials.
- Next verification step is account inventory only: platform, handle, connection status, credential item handle. No password or token extraction into chat or the 2nd Brain.

## 7-day build sequence
| Day | Output |
|---|---|
| Day 1 | Engine scaffolds, social/account inventory, source requirements |
| Day 2 | 20-source evidence ledger per sector; platform docs refresh |
| Day 3 | Competitor/association/publisher map; community map |
| Day 4 | Research Council packets and contrarian reviews |
| Day 5 | First thesis + white-paper outlines + DYK series |
| Day 6 | Synthex campaign drafts, brand/citation QA, approval queue |
| Day 7 | Publish only approved assets; record metrics and learning notes |

## Gates
- No publish without claim register.
- No spend without explicit approval.
- No Reddit/community interaction without platform/community posture.
- No copyrighted standard republication.
- No partner/customer named claim without approval.
- No generic output: every asset needs source, method, implication and next action.

## Cross-refs
[[authority-intelligence-engine-template]] · [[synthex]] · [[unite-crm]] · [[dr-nrpg]] · [[restore-assist]] · [[carsi]] · [[iicrc-content-initiative]] · [[iaq-building-science-initiative]] · [[social-media-researcher-platform-stack-2026-05-19]]

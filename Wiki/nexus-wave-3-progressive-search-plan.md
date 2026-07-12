---
type: plan
updated: 2026-05-20
status: approved
owner: PM-Core
---

# Nexus Wave 3 — Progressive Search & Continuous Improvement Engine

**Implementation Plan**  
**Linear Ticket:** UNI-2034  
**Target:** Forward-thinking intelligence layer for Unite-Group Nexus  
**$2B Filter:** Direct contribution to proprietary data moat and acquirer diligence narrative by June 2028

## 1. Objective
Turn Nexus from monitoring dashboard into the autonomous agency brain that compounds knowledge weekly. Progressive semantic search + continuous improvement engine so Phill can surface patterns, evidence, and suggested actions in seconds with full citation and ARR impact.

## 2. Scope (Two Sprints)

### Sprint 1 (Week of 26 May 2026)
- pgvector semantic index on key Nexus tables (wiki_pages, agent_actions, linear_issues, ccw_support_tickets, health_snapshots)
- Semantic ingest pipeline (from integration sync + wiki + Linear)
- Natural language query endpoint (founder role only)
- Search results with citations and confidence scores
- Basic “suggested improvements” card

### Sprint 2 (Week of 2 June 2026)
- Continuous improvement engine loops
- $2B-pathway tagging on every suggestion
- Weekly review surface + cron output integration
- Full sandbox wizard gating + rollback
- Time-saved measurement dashboard

## 3. Technical Approach
- Stay in CleanExpo/Unite-Group repo
- Sandbox-first for all schema changes
- Runtime wrapper (t4) enforcement
- Embedding via existing integration mesh
- RLS + audit trail on every indexed row
- Human ratification gate on any auto-suggested improvement

## 4. Owners
- PM-Core: End-to-end Ship Chain & cadence
- Engineers (Builder tier): pgvector layer + ingest + query performance
- Designers: Voice tone + search UX + improvement card visuals
- Senior PMs: Measurement of autonomy gains
- Revenue Persona: Valuation narrative linkage

## 5. Success Metrics (Weekly Review)
- Quest relevance score ≥ 85%
- Founder lookup time reduction ≥ 50% within 60 days
- Every result fully cited and verifiable
- At least 3 high-confidence improvement suggestions per week
- Zero data exposure or consent breaches

## 6. Weekly Review Mechanism
Cron job “nexus-weekly-review” (Mondays 9am AEST) inside Unite-Group platform. Voice-first brief with progress, impact, risks, next actions.

## 7. Risks & Mitigations
1. Hallucination — Mitigation: Strict citation requirement + confidence threshold
2. Schema bloat — Mitigation: Sandbox wizard + weekly review gate
3. Founder time sink — Mitigation: 60% reduction target + silent-on-clean

## 8. Cross-References
[[unite-group-nexus-architecture]] · [[pathway-to-2b-2026-2028]] · [[operational-priorities-q2-2026]] · UNI-2034

## 9. Board Ratification
Approved by Executive Board Room — 20 May 2026
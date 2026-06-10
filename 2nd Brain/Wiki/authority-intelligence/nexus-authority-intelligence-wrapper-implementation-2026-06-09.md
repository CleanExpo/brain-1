---
type: implementation-architecture
updated: 2026-06-09
status: proposed-for-build
owner: Margot / Senior PM / Nexus Architect
applies_to:
  - Unite-Group Nexus Command Center
  - Daily Opportunity Radar
  - Authority Intelligence Engine
  - Synthex
  - Unite-Hub
  - 2nd Brain
  - Pi-CEO Board
primary_audience: small-to-medium trade business owners under 100 staff nationally or under AUD $10m/year revenue
approval_gate: no public publishing, client contact, community replies, spend, production deployment, merges or legal/compliance claims without approval
related:
  - [[exit-thesis]]
  - [[operational-priorities-q2-2026]]
  - [[unite-group-nexus-architecture]]
  - [[synthex]]
  - [[authority-intelligence/daily-opportunity-radar-pilot-implementation-2026-06-09]]
  - [[authority-intelligence/daily-opportunity-radar-architecture-2026-06-09]]
  - [[authority-intelligence/smb-trades-owner-target-profile-2026-06-09]]
---

# Nexus Authority Intelligence Wrapper — Implementation Architecture

## Executive judgement

The right implementation is **not** to make the Daily Opportunity Radar a standalone tool.

It should become a **Nexus capability wrapper**: a reusable operating layer that every future Synthex, Unite-Hub, client, content, research, community, product and sector-expansion task must pass through when the work involves knowledge, authority, research, content, recommendations, industry signals or sector positioning.

In plain English:

```text
Every strategic task enters Nexus
  -> Nexus loads the wrapper
  -> wrapper reads the 2nd Brain + source evidence
  -> wrapper classifies the opportunity/risk/content path
  -> wrapper routes the work to the right specialist skill/agent/output
  -> wrapper logs evidence, learning and approval gates
```

This turns the current pilot from a daily scan into a repeatable professional-organisation engine.

## Why this fits the $2B thesis

The $2B path needs a repeatable sector-replication machine, not a collection of unrelated products.

The wrapper supports four exit levers:

1. **ARR growth** — converts timely industry signals into paid offers, member value, client retention, lead magnets and Synthex campaign work.
2. **Platform narrative** — shows Nexus as the central operating system: source intelligence, knowledge base, skills, agents, CRM, content and execution in one loop.
3. **Autonomous operations proof** — demonstrates that Pi-CEO/Senior PM/Senior Researchers can run an association-grade research desk with evidence and approval gates.
4. **Defensibility** — creates a branded knowledge process, not generic AI content generation.

## The implementation model

### Layer 1 — Nexus wrapper skill

Create one umbrella skill:

```text
nexus-authority-intelligence-wrapper
```

Purpose:

- loaded whenever work touches research, content, industry authority, recommendations, white papers, blog posts, social media, Reddit/community, sector intelligence, skill creation or product enhancement;
- forces Wiki-first grounding;
- applies the trade-SMB ICP and/or relevant sector ICP;
- routes to the right specialist skill;
- enforces evidence, scoring and approval gates;
- logs the outcome back into 2nd Brain/Nexus.

This skill becomes the mandatory front door.

### Layer 2 — specialist delivery skills

Create these specialist skills under the wrapper:

```text
1. nexus-source-intelligence
2. nexus-authority-content-factory
3. nexus-community-growth-desk
4. nexus-recommendation-engine
5. nexus-learning-skill-loop
6. nexus-sector-replication-kit
```

Each one should be small, practical and reusable.

#### 1. nexus-source-intelligence

Purpose:

- identify source gaps;
- maintain source registries;
- classify evidence quality;
- detect missing citations and weak claims;
- create watchlists for each industry sector.

Outputs:

- source registry;
- evidence ledger;
- claim safety notes;
- missing-source backlog;
- source freshness score.

#### 2. nexus-authority-content-factory

Purpose:

- turn evidence into white papers, blog briefs, social posts, checklists, field guides, reports and Synthex campaign briefs;
- keep consistent brand structure, layouts, citation discipline, diagrams/images, reading level and owner-action framing.

Outputs:

- white paper brief;
- blog brief;
- social pack;
- infographic/image brief;
- owner checklist;
- Synthex campaign packet.

#### 3. nexus-community-growth-desk

Purpose:

- identify useful Reddit, LinkedIn, Facebook group, association, event and forum opportunities;
- generate observation notes and draft discussion prompts;
- keep external action gated.

Outputs:

- community map;
- safe observation summary;
- draft comment/question;
- engagement risk level;
- human approval gate.

#### 4. nexus-recommendation-engine

Purpose:

- convert industry evidence into high-trust recommendations for owners;
- separate what is known, likely, uncertain and unsafe to claim;
- produce practical owner actions without pretending to provide legal, financial or professional advice.

Outputs:

- recommendation card;
- caveat pack;
- evidence citation set;
- action checklist;
- escalation notes.

#### 5. nexus-learning-skill-loop

Purpose:

- apply the teach-skill pattern: stateful learner, mission, current level, zone of proximal development, resources, glossary, practice, feedback, community;
- turn every output into reusable lessons and future skills.

Outputs:

- micro-lesson;
- glossary;
- worksheet;
- skill update proposal;
- learning record.

#### 6. nexus-sector-replication-kit

Purpose:

- make the framework repeatable across industries;
- define Sector DNA: sources, audience, pains, compliance, language, images, report structures, authority assets, communities, CRM objects and ARR paths.

Outputs:

- sector blueprint;
- source registry;
- content structures;
- visual/brand conventions;
- launch checklist;
- Nexus/Synthex routing rules.

## Layer 3 — Nexus Command Center surface

Add a Command Center wrapper surface inside `/empire/`:

```text
/empire/authority-intelligence
```

Suggested sub-sections:

```text
/empire/authority-intelligence/radar
/empire/authority-intelligence/sources
/empire/authority-intelligence/evidence
/empire/authority-intelligence/content-queue
/empire/authority-intelligence/community
/empire/authority-intelligence/sectors
/empire/authority-intelligence/learning-loop
/empire/authority-intelligence/approvals
```

This should not start as a heavy UI build. Start as a thin dashboard over existing records and notes.

## Layer 4 — database / knowledge objects

Nexus should persist these objects rather than leaving outputs scattered in markdown only:

```text
authority_signals
authority_sources
authority_evidence
authority_claims
authority_assets
authority_communities
authority_sector_profiles
authority_learning_records
authority_approval_gates
authority_routing_actions
```

If the full database build is too heavy for the first pass, start with Supabase `wiki_pages` + Obsidian notes and backfill structured tables later.

## Layer 5 — workflow routing

Every future strategic/content/research/product-enhancement task should run this checklist:

```text
1. Is this relevant to ARR, retention, authority, platform narrative or autonomous operations?
2. Which business/sector does it apply to?
3. Which audience/learner is affected?
4. What source evidence exists?
5. What evidence is missing?
6. What owner action can this create?
7. What asset type should be produced?
8. What approval gate applies?
9. Where is the output stored?
10. What did the system learn for next time?
```

## First build sequence

### Phase 1 — Skills and templates

Build the umbrella skill and three immediate specialist skills:

1. `nexus-authority-intelligence-wrapper`
2. `nexus-source-intelligence`
3. `nexus-authority-content-factory`
4. `nexus-learning-skill-loop`

Defer community and sector replication until the first four are proven.

### Phase 2 — Nexus route wrapper

Add a Command Center route/card:

```text
/empire/authority-intelligence
```

Minimum display:

- last radar run;
- material signals count;
- new evidence notes;
- source errors;
- assets awaiting review;
- approval gates;
- next recommended action.

### Phase 3 — Process hook

Make the wrapper mandatory in future work by adding it to:

- Board mandate creation;
- Senior PM research packets;
- Synthex campaign creation;
- content brief creation;
- sector expansion planning;
- community engagement planning;
- white paper/report production;
- product enhancement proposals.

### Phase 4 — structured data

When the workflow is stable, mirror notes into structured Nexus tables:

- signals;
- sources;
- evidence;
- assets;
- approvals;
- routing actions;
- learning records.

## Non-negotiable approval gates

The wrapper may prepare but must not automatically perform:

- public publishing;
- Reddit/community replies;
- client contact;
- legal/compliance advice;
- spend;
- production deploys;
- PR merges;
- CRM overwrites;
- acquisition-sensitive statements.

## Recommendation

Build the umbrella wrapper first, not six separate skills first.

Reason: without the wrapper, specialist skills become disconnected and agents will forget when to apply them. With the wrapper, every future task gets the same evidence, scoring, routing and approval discipline.

The correct first implementation is:

```text
nexus-authority-intelligence-wrapper
  -> source-intelligence mode
  -> content-factory mode
  -> learning-loop mode
```

Then expand into community growth and sector replication once the first outputs are consistently useful.

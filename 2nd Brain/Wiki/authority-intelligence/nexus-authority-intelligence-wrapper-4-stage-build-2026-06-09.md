---
type: implementation-note
updated: 2026-06-09
status: implemented-sandbox-ready
owner: Margot / Senior PM / Senior Researchers
applies_to:
  - Unite-Group Nexus Command Center
  - Authority Intelligence Wrapper
  - board_mandates
  - Synthex
  - Unite-Hub
  - 2nd Brain
approval_gate: no public publishing, Reddit/community replies, client contact, spend, production deployment, PR merge or legal/compliance claim without human approval
related:
  - [[exit-thesis]]
  - [[operational-priorities-q2-2026]]
  - [[unite-group-nexus-architecture]]
  - [[authority-intelligence/nexus-authority-intelligence-wrapper-implementation-2026-06-09]]
---

# Nexus Authority Intelligence Wrapper — 4-Stage Implementation Build

## Executive result

The recommended 4-stage implementation has been built into the empire profile, the Nexus Command Center codebase and the 2nd Brain operating layer.

This is still **sandbox/PR-ready**, not production-deployed. The structured database migration has been authored but not applied because the sandbox wizard requires 1Password CLI sign-in.

## Stage 1 — Specialist skills created

Created four Empire-profile Hermes skills:

1. `nexus-authority-intelligence-wrapper` — mandatory front door for any research/content/source/recommendation/community/sector task.
2. `nexus-source-intelligence` — source registry, evidence scoring, citation and missing-source workflow.
3. `nexus-authority-content-factory` — governed white papers, blogs, social packs, Reddit/community drafts, reports, images and Synthex packets.
4. `nexus-learning-skill-loop` — teach-skill style continuous learning records, internal skills, worksheets and reusable templates.

These are profile-local under:

```text
/Users/phill-mac/.hermes/profiles/empire/skills/nexus/
```

## Stage 2 — Nexus Command Center surface implemented

Added a thin Authority Intelligence surface to the Command Center:

```text
src/components/command-center/AuthorityIntelligencePanel.tsx
src/lib/empire/read-authority-intelligence.ts
src/app/[locale]/command-center/page.tsx
src/components/command-center/CommandCenterShell.tsx
```

The panel reads `wiki_pages` and shows:

- wrapper status;
- material signal count;
- source error count;
- assets awaiting review;
- approval gates;
- latest Authority Intelligence knowledge objects.

This makes the wrapper visible in the operating cockpit rather than buried in markdown.

## Stage 3 — Process and mandate pathway hooked

Created the mandate/process operating doc:

```text
docs/authority-intelligence/nexus-wrapper-process.md
```

Updated repo operating instructions:

```text
CLAUDE.md
```

Immediate board mandate rule:

```text
Any Nexus task or board mandate touching research, sources, citations, content, social/community interaction, recommendations, industry authority, sector replication, Synthex campaign planning or knowledge-base enhancement must carry the Authority Intelligence wrapper.
```

Current implementation uses the existing `board_mandates.authority` column as the immediate flag.

Recommended values:

```text
authority_required
source_intelligence_required
content_factory_required
learning_loop_required
community_approval_required
human_approval_required
not_applicable
```

## Stage 4 — Structured schema and seed path authored

Authored sandbox-first migration:

```text
supabase/migrations/20260609150000_authority_intelligence_objects.sql
```

Creates:

- `authority_sources`;
- `authority_signals`;
- `authority_assets`;
- `authority_learning_records`;
- `authority_routing_actions`.

Includes seed records for:

- Nexus Authority Intelligence Wrapper;
- Daily Opportunity Radar Pilot.

Important: migration has **not** been applied to production. It must go through the sandbox wizard first.

## Verification run

Completed:

```text
npm ci
npm run type-check -- --pretty false
npx jest src/lib/empire/__tests__/readers.test.ts --runInBand
npx eslint src/app/[locale]/command-center/page.tsx src/components/command-center/AuthorityIntelligencePanel.tsx src/components/command-center/CommandCenterShell.tsx src/lib/empire/read-authority-intelligence.ts src/lib/empire/__tests__/readers.test.ts src/lib/empire/__tests__/_mock-supabase.ts --max-warnings=0
```

Results:

- TypeScript: passed.
- Targeted reader tests: passed — 19/19.
- Targeted ESLint on changed files: passed.
- Full repo lint: blocked by pre-existing warnings across unrelated files — 497 warnings, 0 errors.
- Sandbox migration apply: blocked because 1Password CLI is not signed in.

Sandbox status command:

```text
./scripts/sandbox-wizard.sh status
```

Returned:

```text
[✗] 1Password CLI not signed in.
Run this first: eval $(op signin)
```

## Next required action

Before production use:

1. sign in to 1Password CLI;
2. run sandbox wizard status/sync/apply for the new migration;
3. generate Supabase types after sandbox validation;
4. open a PR for review;
5. do not merge/deploy until Phill approves.

## Why this matters for the $2B thesis

This converts Authority Intelligence from a useful research idea into a reusable operating layer:

- Senior Researchers now have source and evidence rules.
- Senior PM has a mandate wrapper and approval gate.
- Synthex gets governed assets rather than generic AI content.
- Nexus gains a visible cockpit surface.
- The 2nd Brain remains the source of truth until structured records are promoted.

That supports platform narrative, autonomous operations proof and sector replication — three of the non-negotiable acquisition levers.

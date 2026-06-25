---
type: sketch
component: nexus-skills-os
status: draft
appetite: 2w
created: 2026-06-24
rabbit_holes:
  - "How much of the router should live in Pi-Dev-Ops versus Hermes skills versus Obsidian generated indexes?"
  - "Whether Claude-Code-format .claude/skills should be mirrored from Pi-Dev-Ops skills or generated from agentskills.yaml."
  - "Which specialised subagents deserve separate runtime identities versus simple skill/tool restrictions."
no_gos:
  - "No Nango or third-party connector platform."
  - "No new external vendor/account without Phill approval."
  - "No production DB writes, deploys, public publishing, client comms, billing, or secrets changes from this shaping work."
  - "No giant meta-skill that hides the real routing decisions."
links:
  - "[[claude-code-guide]]"
  - "[[skills-architecture-audit-2026-05-15]]"
  - "[[board-deliberation-skills-architecture-2026-05-15]]"
  - "[[synthex-karpathy-research-council-2026-05-19]]"
evidence_paths:
  - "/Users/phillmcgurk/Unite-Group/docs/brain/2nd Brain/Sources/Completed/This Anthropic Engineer Uses Claude Code Differently Than Everyone Else.md"
  - "/Users/phillmcgurk/Unite-Group/docs/brain/2nd Brain/Sources/Completed/Skills at Scale — Nick Nisi and Zack Proser, WorkOS.md"
  - "/Users/phillmcgurk/Pi-Dev-Ops/skills/meta-curator/SKILL.md"
  - "/Users/phillmcgurk/Pi-Dev-Ops/skills/agentskills-manifest/SKILL.md"
  - "/Users/phillmcgurk/Pi-Dev-Ops/src/tao/skills.py"
  - "https://code.claude.com/docs/en/skills.md"
  - "https://code.claude.com/docs/en/sub-agents.md"
  - "https://code.claude.com/docs/en/hooks.md"
  - "https://code.claude.com/docs/en/memory.md"
  - "https://code.claude.com/docs/en/mcp.md"
  - "https://code.claude.com/docs/en/agent-sdk/overview?format=md"
  - "https://code.claude.com/docs/en/best-practices.md"
---

# Sketch 05 — Nexus Skills OS

## The shape

Build a Skills Operating System inside Phill's existing Nexus/Pi-Dev-Ops/Hermes/Obsidian stack:

```text
Obsidian + Anthropic docs + repo outcomes
        -> Skill Intelligence Layer
        -> Skill Router + Registry
        -> Specialist Skill/Subagent Runtime
        -> Evidence-locked execution
        -> Skill Curator proposes improvements
        -> Human approval gates
        -> Updated skills / indexes / lessons
```

The goal is not “more skills”. The goal is that every future agent run loads the right narrow procedure, uses the right specialist lane, verifies with evidence, and proposes new/changed skills only when repeated work proves the pattern.

## Source cross-reference

| Anthropic developer doc / internal source | Local cross-reference | System implication |
|---|---|---|
| Skills docs: `SKILL.md`, `description`, `when_to_use`, `disable-model-invocation`, `allowed-tools`, supporting files, nested skills | `Skills at Scale`, Pi-Dev-Ops `agentskills.yaml`, `src/tao/skills.py` | Add richer routing metadata to Pi-Dev-Ops skills; generate a router index; split procedural bloat into references/scripts. |
| Subagents docs: own context, tools, model, permissions, preloaded skills, memory | Hermes `delegate_task`, Pi-Dev-Ops tier roles, Karpathy council | Convert repeated specialist work into named subagent profiles, not ad-hoc prompts. |
| Hooks docs: lifecycle automation around tool use / session events | Pi-Dev-Ops `audit-emit`, Hermes cron/delegation, evidence ledger | Add pre/post execution audit hooks and skill-use telemetry without new vendor. |
| Memory docs: CLAUDE.md is loaded every session; auto memory is contextual, not enforced | `claude-code-guide`, operating-brain rules | Keep CLAUDE.md small; move procedures into skills; store facts/decisions in Obsidian. |
| MCP docs: connect only when external system access is repeatedly copied/pasted | Native Hermes MCP skill; Phill policy forbids new vendors like Nango | Prefer existing CLIs/GitHub/Linear/Supabase/Railway/Vercel first; MCP only where already approved or first-party. |
| Agent SDK docs: programmatic agent loop with allowed tools, hooks, MCP, sessions | Pi-Dev-Ops Claude runtime, Hermes cron, GitHub Actions | Use SDK/headless only for bounded workers with explicit tool allowlists and evidence output. |
| Best practices: verify work, explore -> plan -> code, CLI tools, hooks, skills, subagents | Compound-development-loop, Karpathy research council | Make “explore/plan first” and “verify before done” mandatory in the skill runtime. |
| Cal Rueb/Anthropic internal workflow | `claude-code-guide` § Anthropic-Internal Patterns | Use shared markdown handoff files for parallel agents; CLI > MCP; permission allowlists = velocity. |

## Existing assets to reuse

1. Pi-Dev-Ops skill registry: `/Users/phillmcgurk/Pi-Dev-Ops/skills/*/SKILL.md`.
2. Manifest exporter: `/Users/phillmcgurk/Pi-Dev-Ops/swarm/agentskills_manifest.py`.
3. Intent router: `/Users/phillmcgurk/Pi-Dev-Ops/src/tao/skills.py`.
4. Meta-curator: `/Users/phillmcgurk/Pi-Dev-Ops/skills/meta-curator/SKILL.md`.
5. Compound loop: `/Users/phillmcgurk/Pi-Dev-Ops/skills/compound-development-loop/SKILL.md`.
6. Obsidian operating brain: `/Users/phillmcgurk/2nd-brain`.
7. Unite-Group embedded source vault: `/Users/phillmcgurk/Unite-Group/docs/brain/2nd Brain`.
8. Hermes runtime skills, cron, delegation, session search, and curator.

## Gap diagnosis

Current state is powerful but under-routed:

- Pi-Dev-Ops has ~119 skills, but many descriptions are too thin to be reliable routing rules.
- `src/tao/skills.py` has a static intent map; it does not yet use Anthropic-style `when_to_use`, `disable-model-invocation`, `allowed-tools`, context budget, or safety fields.
- `agentskills.yaml` captures path/hash/safety but not enough runtime routing metadata.
- `meta-curator` exists, but it is not yet cross-referencing the latest Anthropic docs, Obsidian source evidence, weekly outcome patterns, and skill performance telemetry together.
- There is no single generated operator view that answers: “which skill should fire for this task, which specialist should own it, what tools are allowed, what evidence proves it worked, and should this experience update the skill library?”

## Target architecture

### 1. Skill Intelligence Layer

Inputs:

- Anthropic docs snapshots.
- Obsidian source notes and wiki digests.
- Pi-Dev-Ops skill registry.
- Git/PR/test outcomes.
- Hermes session lessons and repeated corrections.

Output:

```text
.harness/skills-intelligence/
  source-index.json
  doc-crosswalk.md
  skill-gap-report.md
  proposed-skill-updates.jsonl
```

Purpose: turn research into actionable skill improvements, not one-off summaries.

### 2. Rich Skill Manifest

Extend `agentskills.yaml/json` with fields inspired by Anthropic Skills + Subagents docs:

```yaml
routing:
  when_to_use: "Precise natural-language trigger."
  negative_triggers: ["When not to use this skill"]
  invocation_mode: auto | manual | hybrid
  context_tier: hot | warm | cold
  budget: small | medium | large
runtime:
  allowed_tools: [read_file, search_files, terminal]
  disallowed_tools: [browser, memory]
  preferred_model: inherit | fast | senior | board
  specialist: senior-pm | engineer | reviewer | curator | researcher
safety:
  requires_hitl_gate: true
  forbidden_side_effects: [prod_db_write, deploy, public_publish, client_comm]
evidence:
  required_outputs: [diff, test_result, evidence_paths, review_ledger]
  verification_commands: []
curation:
  source_docs: []
  last_reviewed_at: null
  promote_after_repeated_hits: 3
```

### 3. Router Index

Generate a small human+agent-readable router:

```text
/Users/phillmcgurk/Pi-Dev-Ops/.harness/skills/index.md
/Users/phillmcgurk/2nd-brain/Wiki/nexus-skills-router.md
```

Each row:

```text
intent phrase -> skill -> specialist/subagent -> allowed tools -> evidence gate -> approval gate
```

This is the missing bridge between “many skills exist” and “the right skill fires”.

### 4. Specialist runtime lanes

Do not make every skill an agent. Use this split:

| Use skill when | Use specialist subagent when |
|---|---|
| Repeatable procedure fits in main context | Work would flood context with search/logs/files |
| Needs deterministic checklist | Needs independent judgment or parallel review |
| Same agent can execute safely | Tool permissions/model/authority should differ |
| Workflow is local to one task | Role recurs across many tasks |

First specialist profiles:

1. `nexus-skill-curator` — reviews lessons/docs/outcomes and proposes skill updates only.
2. `nexus-research-council` — Karpathy-style evidence/council lane for strategy/system choices.
3. `nexus-build-worker` — implementation lane with tests and scope caps.
4. `nexus-reviewer` — two-axis review: repo standards + spec compliance.
5. `nexus-evidence-clerk` — proof ledger, citations, screenshots, test outputs.

### 5. Self-development loop

A skill can be created/updated only through this loop:

```text
Evidence cluster >= threshold
  -> existing skill match check
  -> update existing skill preferred
  -> new skill only if no umbrella exists
  -> generated SKILL.md / diff
  -> router/evidence impact preview
  -> human approval
  -> write SKILL.md / manifest / router index
  -> run lint/manifest tests
  -> append lesson/outcome
```

This respects the Anthropic rule that skills should be repeatable procedures, not one-off notes, and Phill's requirement that the system develops new specialised skills as required.

## First 2-week slice

### Wave 1 — read-only intelligence and router generation

- Fetch/cache Anthropic docs markdown into Pi-Dev-Ops `.harness/anthropic-docs/claude-code/*.md`.
- Scan Pi-Dev-Ops skills and enrich a generated `skills-intelligence.json` without editing SKILL.md.
- Generate `skills/index.md` from manifest + enriched routing.
- Generate Obsidian wiki note `nexus-skills-router.md`.
- Produce a gap report: duplicate triggers, thin descriptions, missing safety gates, stale manual-only skills, oversized skills.

### Wave 2 — curator upgrade

- Patch `meta-curator` so proposals must cite:
  - repeated lesson/outcome evidence,
  - existing skill checked first,
  - Anthropic docs rule being applied,
  - exact diff to SKILL.md or manifest.
- Add no-new-skill rule unless 3+ evidence hits and no matching umbrella skill exists.

### Wave 3 — runtime embedding

- Extend `src/tao/skills.py` to read generated routing metadata instead of only the static `_INTENT_SKILLS` map.
- Add tests for:
  - manual skills do not auto-route,
  - unsafe skills require HITL,
  - compound-development-loop remains first for feature/spec/plan/spike,
  - router index regenerates deterministically.

## Acceptance criteria

- A new task can be classified into skill + specialist + evidence gate without human menu-picking.
- A repeated failure or repeated workflow creates a proposed skill update packet, not an unreviewed live mutation.
- Existing skills are preferred over new skills unless the evidence proves a new skill earns its slot.
- CLAUDE.md stays short; procedural bloat moves into SKILL.md or references/scripts.
- Router index and manifest are deterministic and reviewable in git.
- No new external vendor is introduced.

## Default branch decision

If Phill says “go”, build Wave 1 only first:

1. Add read-only Anthropic docs cache script.
2. Add skill intelligence scanner/generator.
3. Generate router index + gap report.
4. Add tests for deterministic output.
5. Do not mutate live skills yet.

Wave 2 skill mutation remains approval-gated.

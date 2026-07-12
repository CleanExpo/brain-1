# Estate-reality recon (local, verified 2026-07-06)

Facts checked against the live machine this session — feed into RECON.md alongside the
four web-recon agent reports. Each line is backed by a command run this turn.

## Brief's "existing skills" — verification

| Brief names | Reality |
|---|---|
| `grill-me` | EXISTS (`~/.claude/skills/grill-me/SKILL.md`) |
| `judge` | EXISTS |
| `storm` | EXISTS |
| `spm` | EXISTS |
| `spec-design` | **MISSING** — no skill of that name. Nearest real: `define-spec` (skill), `new-spec` (command at `~/.claude/commands/new-spec.md`, "grounded production-readiness spec.md"), `grill-with-docs`. PLAN must map the forge spec-gate to one of these — recommend `new-spec`. |
| `second-brain-adopt` | EXISTS but **mischaracterised** by the brief ("PARA/Obsidian memory, write-gated"). It is actually the knowledge-tree adoption skill (OKF index + brain.js gates + PR lane, built 2026-07-06). The *memory* role the brief wants is the estate memory system + brain-1 vault + `wiki-ingest`. PLAN must re-map. |

## Overlapping estate assets the brief doesn't know about (reuse, don't rebuild)

- **`ceo-board`** — nine-persona deliberation board (CEO synthesis, Contrarian seat,
  decision memo out). Closest existing thing to `pantheon`'s council; pantheon's genuine
  delta = sourced real-thinker emulations w/ graded citations + ACH matrix + attestation
  labels, not the deliberation shell.
- **`specialist-council`** — cross-specialist consult returning `{verdict, must_fix, suggestions}`.
- **`boardroom`** — multi-model triangulation.
- **`opus-adversary`** — model-diverse adversarial review (the estate's §G6).
- **Stop-hook quality gate ALREADY LIVE**: `~/.claude/hooks/Stop/03_quality_gate.py`
  + `hooks/discipline/reviewer.py` (personas incl. qa-lead, contrarian, brand-guardian;
  vetoed two emits today — demonstrated working). §C's "stop-groundtruth" gate must
  EXTEND this (add fresh-evidence artifact matching), not install a second competing gate.
- **`hooks/discipline/`** — decision_rights_matrix.py, founder_voice_critique.py,
  violation_log.py: the governance layer generated skills must not contradict.
- **Skill authoring law**: `skill-authoring-standard` (4 gates + frontmatter SSOT +
  review-checklist) and the 2-place catalogue rule (`skills/CLAUDE.md`) with the
  `brain.js skills` lint (built today) — `forge`'s Register phase must emit
  catalogue-compliant entries and pass this lint, and new skills default to
  `in-progress/` (quarantined) until the human promotes: that IS the §A human review gate,
  already enforced by convention.
- **Evidence substrate**: `~/2nd Brain/2nd Brain/_system/brain.js` (check/skills/bench)
  = deterministic, rerunnable gates; the vault Outcomes/ write-back discipline = the
  provenance trail §A wants.
- **Fallback ladder exists**: reference-llm-max-plans + nexus tier ladder; Opus 4.8
  available on the Max plan for §E refusal fallback. opus-adversary already routes to Opus.

## Constraints from standing memories that bind this build

- Anthropic Max is the mandated workhorse; never burn API credits on loop work — §B's
  Batch-API suggestion applies only to genuinely non-interactive council runs, and Max-plan
  OAuth cannot be used in third-party harnesses (locked memory).
- Direct default-branch pushes and self-merges are classifier-gated → forge's Register
  step's "prepared by agent, executed by human" matches how the estate already works.
- `~/.claude/CLAUDE.md` is NOT a ≤50-line router today (behavioural guidelines + Library
  section + router lives in `skills/index.md` ≤60 lines). The brief's "≤50-line CLAUDE.md"
  target conflicts with the live layout — PLAN must reconcile (recommend: keep
  `skills/index.md` as the router, don't rewrite CLAUDE.md wholesale).

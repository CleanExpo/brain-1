# PLAN.md — The Pantheon Engine & The Skill Forge

**Status: AWAITING FOUNDER APPROVAL. No SKILL.md will be written until approved.**
Phase 0 complete: 31/31 sources fetched — 29 verified, 2 verified-with-corrections,
0 not-found ([RECON.md](RECON.md)). Threat model and budgets drafted
([threat-model.md](threat-model.md), [BUDGETS.md](BUDGETS.md)).

## The one-paragraph read

Both skills are buildable now, and cheaper than the brief assumes, because the estate
already owns most of the machinery: deliberation shells (`ceo-board`, `specialist-council`),
cross-examination (`grill-me`), pure judging (`judge`), research spine (`storm`), a LIVE
Stop-hook quality gate, a skill-authoring law, a quarantine-based registration gate, and
deterministic evidence tooling (`brain.js`). **Pantheon's genuine delta is the sourced-
persona layer** (graded citations, attested-vs-extrapolated, ACH matrix). **Forge's genuine
delta is the scanner + eval-first pipeline + AI-BOM.** Everything else is composition.

## Corrections to the brief (from recon — the plan builds on reality)

1. `spec-design` doesn't exist → forge's spec gate uses **`new-spec`** (existing command).
2. `second-brain-adopt` is the knowledge-tree adoption skill, not a memory layer → the
   memory role maps to the estate memory system + brain-1 vault write discipline.
3. OWASP agentic list's real title: "OWASP Top 10 for Agentic Applications for 2026"
   (ASI items all match as briefed, ASI04 adds "Vulnerabilities").
4. `~/.claude/CLAUDE.md` stays as-is; the ≤60-line **`skills/index.md` router** is the
   estate's ≤50-line-router equivalent — pantheon/forge get router rows, nothing else.
5. §C hook **extends** the live `hooks/Stop/03_quality_gate.py` stack (a new sibling
   `04_evidence_gate.py`), never a rival gate.
6. API-only levers (context editing header, cache_control, structured outputs) are marked
   N/A-in-harness in BUDGETS.md — no fictional dials.

## Architecture (estate-mapped, not the brief's literal tree)

```
~/.claude/skills/
  pantheon/                      # NEW (plain-technique; router row "/pantheon", convene gate in body)
    SKILL.md                     # ≤150 lines: convene gate → sourcing → R1/R2/R3 → verdict
    references/persona-protocol.md   # seat-card schema, Admiralty grading, attestation rules, injection-neutralisation
    references/ach-matrix.md         # hypotheses × evidence method + template
    assets/verdict-template.md       # VERDICT leads with unknowns; dissent preserved; kill-switch
  forge/                         # NEW (plain-technique; router row "/forge")
    SKILL.md                     # ≤200 lines: 8 phases, each with completion criterion
    references/scan-checklist.md     # OWASP map, secret regexes (incl. estate gap-list), destructive-default rules
    references/eval-first.md         # eval-before-skill method + variance analysis
    scripts/scan.py                  # deterministic scanner → AI-BOM JSON (schema in file)
    scripts/evidence.py              # run-ID + UTC + sha256 stamping for evidence/
  in-progress/                   # forge's registration quarantine (existing convention)
~/.claude/hooks/Stop/04_evidence_gate.py   # groundtruth-pattern: completion claim w/o same-turn artifact ⇒ block
pantheon-forge-build/evidence/   # run-stamped artifacts (this build's own §C proof)
```

## Contracts (input → output · OWASP exposure · budget · evidence gate)

| Component | In → Out | Exposure | Budget | Evidence gate |
|---|---|---|---|---|
| pantheon convene gate | topic → convene? (stakes×novelty×contest) | ASI09 (over-convening theatre) | 1 cheap pass | trivial-topic test must NOT convene |
| persona sourcing | topic → 3–7 seat cards | ASI01/LLM09 | 1 subagent/seat, ≤2k return | card renderer refuses card w/o ≥1 graded citation |
| R1 blind | cards → positions | ASI01 | ≤400w/seat, isolated | positions carry source grades |
| R2 cross-exam | positions → challenged positions | — | grill-me, ≤300w/seat | grill-me invocation visible in transcript |
| R3 + Chairman | stances → VERDICT.md | LLM09 | ≤100w/seat + judge | judge invocation visible; verdict leads with unknowns; dissent tally preserved |
| forge pipeline | verdict/gap → registered-quarantined skill | ASI02/03/04/05 | scripts out-of-context | scan pass + eval pass + `brain.js skills` lint pass, all fresh |
| evidence layer | any claim → stamped artifact | ASI09 | disk only | 04_evidence_gate blocks unverified "done" |

## Eval plan (acceptance criteria → executable checks)

Fixtures built BEFORE the skills (eval-first, §D): a planted-secret skill draft, a
destructive-default draft, a source page with an embedded injected instruction, an
assertion-less test file, an invented-quote persona card, a trivial topic, and a
simulated `stop_reason:"refusal"` dispatch. Each acceptance box maps to one fixture +
one fresh command; results land in `evidence/` with run-ID/UTC/sha256 via
`scripts/evidence.py`. The two end-to-end smokes: (a) non-technical topic,
(b) restoration topic in Australian English citing AS-IICRC/NCC/WHS — with standard
editions verified at run time against live sources, not assumed.

## Build sequence after approval (each step gated, ~in order)

1. Evidence tooling + fixtures (scripts/evidence.py, eval fixtures) — §C first, so
   everything after is born gated.
2. `04_evidence_gate.py` Stop hook + demonstrated block-and-retraction.
3. `forge` (skill + scanner + AI-BOM) — forge exists before pantheon so pantheon's own
   references can be forge-scanned.
4. `pantheon` (persona protocol, ACH, verdict template) + wiring proofs (grill-me, judge).
5. Demo: one live VERDICT.md + one forge-generated, evaluated, scanned demo skill
   (stays quarantined for your promotion).
6. Router rows + catalogue entries + `brain.js skills` lint green + EVIDENCE.md +
   vault Outcome + rollout-map row. Registration/promotion/commits of NEW skills to
   active catalogue: yours.

## Open items for approval (my recommendation stated)

- **Names:** keep `pantheon` + `forge` (no catalogue collisions found). Recommend keep.
- **ceo-board relationship:** pantheon supersedes nothing; ceo-board stays for internal
  strategy personas, pantheon is for sourced external minds. Recommend both, cross-linked.
- **Stop-hook install:** new hook = behaviour change on every future turn. It ships in
  the build but I install it only with this plan's approval (it's listed here explicitly
  so approval covers it).

**Approve, and the build starts at step 1. Anything you strike, I re-plan around.**

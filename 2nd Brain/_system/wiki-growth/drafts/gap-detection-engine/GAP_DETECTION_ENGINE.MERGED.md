<!-- wiki-growth MERGE draft 2026-07-04 — survivor GAP_DETECTION_ENGINE; absorbs GAP_DETECTION_ENGINE_SPEC. SANDBOX DRAFT; pilot promotes manually. -->

---
type: operating-model
component: gap-detection-engine
status: active-draft
created: 2026-06-04
owner: senior-project-management-office
links:
  - "[[EVIDENCE_LEDGER_SCHEMA]]"
  - "[[AUTONOMOUS_RESEARCH_LOOP]]"
---

# Gap Detection Engine (merged)

> **CAVEAT — read before building anything:** No detector has ever run. No
> `Outcomes/*-gap-detection-report.md` exists anywhere in the vault (checked
> 2026-07-04). Before any build, reconcile this spec against
> ALREADY-LIVE narrower scanners that cover parts of this ground today:
> - **dep-vuln scanner** — Night-Shift pip-audit that already files CVE/dependency
>   Linear tickets (see wiki: `dep-vuln-scanner-stale-cve-tickets`).
> - **RestoreAssist evidence-audit pipeline** — the Linear evidence/audit layer
>   with labels + daily gate already shipped for RestoreAssist (Pi-Dev-Ops PR #465;
>   see wiki: `restoreassist-evidence-audit`).
>
> Do not rebuild shipped capability under a new name. Any build proposal for
> this engine should explicitly say what it adds on top of those two, not what
> it duplicates.

## Purpose

The Gap Detection Engine turns "something feels missing" into a scored, owned,
evidence-backed work item — across code, product, UI/UX, SEO/AEO/GEO, content,
brand, marketing, sales, finance, legal/compliance awareness, accounting
awareness, operations, documentation, automation, and customer experience
(scope line from the absorbed SPEC; the ENGINE doc's category table below is
the canonical breakdown of that same scope).

A gap is not a complaint. A valid gap has category, severity, evidence status,
business impact, owner, next action, and lifecycle state.

## Gap categories

<!-- RECONCILE: pick one category vocabulary -->
The two forks used incompatible category vocabularies. ENGINE used a coded,
PM-office-flavored taxonomy (`STRAT`, `PROD`, `ENG`, …); SPEC used a flatter,
snake_case, marketing/SEO-flavored taxonomy (`ui_ux`, `aeo`, `geo`, …). Neither
is dropped here — both are presented below. **A human/pilot decision is needed
before build:** keep ENGINE's coded list as canonical (recommended, since it
already carries the 0–100 scoring and lifecycle machinery this doc builds on),
fold SPEC's finer-grained categories in as sub-tags, or pick SPEC's flatter
style and recode the scoring doc to match.

**ENGINE taxonomy (survivor, canonical unless reconciled otherwise):**

| Code | Category | Examples |
|---|---|---|
| STRAT | Strategy | unclear offer, weak market thesis, no North Star mapping |
| PROD | Product | missing feature, poor workflow, weak onboarding, unclear ICP fit |
| ENG | Engineering | failing tests, duplicate systems, brittle API, stale dependencies |
| ARCH | Architecture | fragmented integrations, no shared protocol, inconsistent schemas |
| DATA | Data | missing source, stale record, untrusted claim, schema mismatch |
| EVID | Evidence | claim lacks citation, weak confidence, contradiction |
| SEO | SEO/AEO/GEO | missing schema, weak entity coverage, ranking/content gap |
| MKT | Marketing | no campaign, weak positioning, missing proof, poor funnel |
| BRAND | Brand | inconsistent voice, unsupported claim, unclear authority |
| OPS | Operations | missing SOP, owner unclear, recurring manual work |
| FIN | Finance | missing cost/revenue visibility, pricing risk, AI spend drift |
| LEGAL | Legal/compliance awareness | risky claim, privacy issue, licensing/compliance uncertainty |
| ACCT | Accounting awareness | invoice/tax/bookkeeping gap, Xero readiness issue |
| QA | Quality | no test, unverified output, broken gate, failing CI |
| RISK | Risk/security | secret exposure, prod danger, destructive operation |
| DOC | Documentation | stale/missing/runbook absent, decision not recorded |
| AUTO | Automation | repetitive work not automated, cron silent failure, no retry |
| DASH | Dashboard | missing metric, passive chart, no actionable owner |

**SPEC taxonomy (absorbed, flat snake_case — narrower and more granular in places):**

```
code | product | ui_ux | seo | aeo | geo | content | brand | marketing | sales |
finance | legal_awareness | accounting_awareness | operations | documentation |
automation | customer_experience
```

**Merged candidate list** (mapping SPEC terms onto ENGINE codes where they
overlap, and surfacing what SPEC has that ENGINE doesn't — pending the
RECONCILE decision above):

| Merged code | Absorbs (SPEC term) | Notes |
|---|---|---|
| STRAT | — | ENGINE-only |
| PROD | product | direct match |
| ENG | code | direct match |
| ARCH | — | ENGINE-only |
| DATA | — | ENGINE-only |
| EVID | — | ENGINE-only |
| SEO | seo, aeo, geo | SPEC splits these three; ENGINE folds them into one code — **reconcile: split or keep folded** |
| MKT | marketing, sales | SPEC separates sales from marketing; ENGINE has no separate sales code — **gap: consider adding a SALES code or sub-tag** |
| BRAND | brand | direct match |
| OPS | operations | direct match |
| FIN | finance | direct match |
| LEGAL | legal_awareness | direct match |
| ACCT | accounting_awareness | direct match |
| QA | — | ENGINE-only |
| RISK | — | ENGINE-only |
| DOC | documentation | direct match |
| AUTO | automation | direct match |
| DASH | — | ENGINE-only |
| — | ui_ux | **not in ENGINE at all — real coverage gap; likely candidate to fold under PROD or promote to its own UI_UX code** |
| — | content | **not in ENGINE at all — could fold under MKT/BRAND or stand alone; SEO/content overlap already exists inside ENGINE's SEO row** |
| — | customer_experience | **not in ENGINE at all — no obvious home; candidate for its own code or a cross-cutting tag rather than a category** |

Net: SPEC contributes three categories with no ENGINE home (`ui_ux`, `content`,
`customer_experience`) and one useful split (`sales` out of marketing). ENGINE
contributes nine categories SPEC never named (`STRAT`, `ARCH`, `DATA`, `EVID`,
`QA`, `RISK`, `DASH`, plus the SEO/AEO/GEO fold and the code-vs-word-style
choice itself). Both signals are preserved above; nothing is dropped silently.

## Severity levels

Both forks agree on P0–P4 as the severity scale; ENGINE adds time expectations
and named escalation owners, which are kept as canonical.

| Severity | Meaning | Time expectation | Escalation |
|---|---|---|---|
| P0 Critical | active harm, security/prod/client/revenue risk | immediate | Board + Risk Shepherd |
| P1 High | blocks revenue, launch, compliance, or strategic clarity (SPEC also names: blocks ShipIt, production readiness, or trust) | 24-48h | Senior PM + owner |
| P2 Medium | materially improves system/business but not blocking | 7 days | owner/team |
| P3 Low | cleanup or nice-to-have | backlog/review | weekly review |
| P4 Parked | valid but not worth action now | revisit date | no active work |

## Scoring logic

Score each gap from 0-100. (This formula exists only in ENGINE — SPEC used a
single unstructured `confidence: 0` field with no weighting breakdown; ENGINE's
version is canonical and SPEC's `confidence` field maps onto `confidence_score`
below.)

```
impact_score        0-25  business/revenue/client/strategic impact
urgency_score       0-20  time sensitivity or blocking severity
confidence_score    0-20  strength of evidence
leverage_score      0-15  reusable compounding value
risk_score          0-10  risk avoided by fixing
effort_fit_score    0-10  small slice / high ROI
```

Priority mapping:
- 85-100: P0/P1 candidate
- 70-84: P1
- 50-69: P2
- 25-49: P3
- 0-24: P4 or archive

## Evidence status

ENGINE's evidence_status enum is fuller (adds `rejected` as a distinct terminal
state, and `evidence_locked`/`assumption_only` full names vs SPEC's shorthand
`partial`/`assumption`). Canonical enum below; SPEC's shorthand values are
noted as aliases so no signal is lost.

| Status | Meaning | Allowed next step | SPEC alias |
|---|---|---|---|
| evidence_locked | supported by current source/code/data | plan/build/assign | evidence_locked |
| evidence_partial | some support, missing key source | research/validate | partial |
| assumption_only | plausible but unproven | research only | assumption |
| contradicted | evidence conflicts | contradiction review | contradicted |
| stale | source too old for domain | refresh research | stale |
| rejected | disproven or not worth action | archive with reason | *(SPEC has no equivalent — gap)* |

## Unified gap object schema

ENGINE's YAML frontmatter template is the spine (it already carries scoring
and lifecycle hooks the SPEC's JSON object doesn't). SPEC's leaner JSON object
named four fields ENGINE never named explicitly as top-level fields:
`linked_project` (ENGINE has `project`, a near-synonym — kept as ENGINE's name,
SPEC's noted as alias), `next_action` (ENGINE already has this — direct match),
`escalation_rule` (**new — ENGINE's escalation logic lives only in the prose
"Routing rules" table, never as a per-gap field; this is a genuine addition**),
and `evidence_status` (direct match, already reconciled above).

Canonical unified field list (ENGINE field names win where both forks name the
same concept; SPEC-only fields are marked NEW):

| Field | Type / enum | Source | Notes |
|---|---|---|---|
| `id` | `GAP-YYYYMMDD-NNN` | ENGINE (`gap_id` in SPEC — cosmetic rename, keep ENGINE's `id`) | |
| `type` | `gap` | ENGINE | |
| `status` | open\|researching\|planned\|in_progress\|blocked\|done\|rejected\|parked | ENGINE | SPEC has no lifecycle status field at all — ENGINE-only, kept |
| `category` | merged candidate list above | both, reconciled | pending RECONCILE decision |
| `severity` | P0–P4 | both | |
| `score` | 0-100 | ENGINE | SPEC's flat `confidence: 0` is folded into `confidence_score` inside this score |
| `owner` | agent-or-team | both | |
| `project` | unite-group\|unite-hub\|synthex\|restoreassist\|disaster-recovery\|ccw\|carsi\|portfolio | ENGINE (SPEC: `linked_project`, freeform string) | keep ENGINE's enum, SPEC's field is a looser freeform alias worth allowing as fallback |
| `component` | short-component-name | ENGINE | |
| `evidence_status` | evidence_locked\|evidence_partial\|assumption_only\|contradicted\|stale\|rejected | both, reconciled | |
| `created` | YYYY-MM-DD | ENGINE | |
| `last_reviewed` | YYYY-MM-DD | ENGINE | |
| `next_action` | short imperative action | both | |
| `escalation_rule` | when/why to escalate | **NEW from SPEC** | ENGINE only had this as prose in "Routing rules"; promoting to a per-gap field is a real improvement, not just renaming |
| `approval_required` | none\|board\|security\|finance\|legal\|client\|prod-db\|deploy\|publish | ENGINE | |
| `links` | [] | ENGINE | |
| `evidence_paths` | [] | ENGINE | |

## Gap record template (unified)

```yaml
---
type: gap
id: GAP-YYYYMMDD-001
status: open | researching | planned | in_progress | blocked | done | rejected | parked
category: STRAT | PROD | ENG | ARCH | DATA | EVID | SEO | MKT | BRAND | OPS | FIN | LEGAL | ACCT | QA | RISK | DOC | AUTO | DASH   # RECONCILE: see category section above
severity: P0 | P1 | P2 | P3 | P4
score: 0
owner: agent-or-team
project: unite-group | unite-hub | synthex | restoreassist | disaster-recovery | ccw | carsi | portfolio
component: short-component-name
evidence_status: evidence_locked | evidence_partial | assumption_only | contradicted | stale | rejected
created: YYYY-MM-DD
last_reviewed: YYYY-MM-DD
next_action: short imperative action
escalation_rule: when/why to escalate         # NEW — absorbed from SPEC
approval_required: none | board | security | finance | legal | client | prod-db | deploy | publish
links: []
evidence_paths: []
---
```

## Gap lifecycle

(ENGINE-only; SPEC had no lifecycle model, only a "Required output" checklist
folded into the routing section below.)

```
Detected
  -> Classified
  -> Evidence-scored
  -> Routed
  -> Researched / Planned / Built / Documented / Rejected
  -> QA/governance reviewed
  -> Outcome written
  -> Closed or scheduled for re-review
```

## Routing rules

ENGINE's routing table is condition-based (evidence status / severity /
domain); SPEC's is category-based (which team owns which category). Both are
kept — they answer different questions and are complementary, not conflicting.

**By evidence/severity condition (ENGINE):**

| Gap state | Route |
|---|---|
| `assumption_only` | Research Lead |
| `evidence_partial` | Evidence Librarian + Research Lead |
| `contradicted` | Contradiction Hunter + Risk Board Agent |
| `evidence_locked` + build needed | Senior PM -> Engineering/Content/Automation |
| `P0` or approval_required != none | Governance Office + Board queue |
| dashboard-related | Dashboard Operator |
| doc-related | Documentation Architect |

**By category (absorbed from SPEC — uses SPEC's category names verbatim,
pending the taxonomy RECONCILE above):**

| Category | Route |
|---|---|
| code/build | Principal Software Engineer + QA/Test Agent |
| ui_ux | UI/UX Review Agent — **no ENGINE equivalent route existed; net-new** |
| seo/aeo/geo/content/brand | SEO, Content, Brand agents |
| growth/sales/marketing | Marketing Strategy Agent |
| finance/legal/accounting | awareness agents and Board escalation |
| ops/docs/automation | Business Ops, Documentation, Dashboard agents |

## Required next actions by gap type

(ENGINE-only table; SPEC's equivalent was the one-line "Required output"
checklist, folded in below as it's the more concise phrasing.)

| Type | Valid next actions |
|---|---|
| Research gap | create research brief, gather sources, score evidence |
| Build gap | create implementation plan, tests, QA gate |
| Content gap | create content brief, evidence pack, publish approval |
| SEO/AEO/GEO gap | create page/query/entity/schema task with evidence |
| Ops gap | create SOP/runbook/task owner |
| Finance/legal/accounting gap | create awareness memo + Board/professional escalation |
| Dashboard gap | define metric, source, refresh cadence, owner |

**Required output (SPEC's concise restatement, kept as a checklist gate):**
Every gap must have owner, severity, confidence, evidence status, next action,
and approval requirement.

## Detection sources

Merged list — SPEC adds GitHub issues/PR/checks, failed builds/tests, dashboard
approvals/rejections, weekly review, and ShipIt readiness checks; ENGINE adds
Supabase schema/types/migrations and Hermes cron logs. Union kept, nothing
dropped.

- Obsidian `Sources/`, `Outcomes/`, `Decisions/`, `Pitches/`
- repo docs and configs
- Git status, PRs, CI, tests (SPEC: "GitHub issues/PR/checks where available", "failed builds/tests")
- dashboard route inventory (SPEC: "dashboard approvals/rejections")
- cron route inventory
- search/SEO/content files
- Supabase schema/types/migrations
- Hermes cron logs and session outputs
- manual Board instructions
- stale project reports (SPEC-only)
- weekly review (SPEC-only)
- ShipIt readiness checks (SPEC-only)

## First detector implementation

(ENGINE-only — SPEC had no implementation section at all.)

Local-only scanner:
- read newest 7 days of `Sources/` and `Outcomes/`
- detect missing frontmatter, no `evidence_paths`, stale status, repeated terms, P0/P1 keywords
- scan selected repos for known stubs and missing integrations from audit
- emit `Outcomes/YYYY-MM-DD-gap-detection-report.md`
- propose max 10 gaps and max 3 immediate actions
- no external side effects

> Reminder: this has never run (see top caveat). Before building it, check
> whether the dep-vuln scanner or RestoreAssist evidence-audit pipeline already
> produce equivalent signal for the repos/categories in scope, and scope this
> detector to genuinely uncovered ground only.

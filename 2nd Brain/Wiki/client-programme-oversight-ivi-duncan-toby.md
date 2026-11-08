---
type: wiki
status: standing-founder-mandate
created: 2026-08-12
updated: 2026-08-12
owner: Margot / Chief of Staff
programmes:
  - ivi-sims-bulcs-holdings
  - duncan-perkins-ventures
  - toby-bredhauer-ccw
cadence: every-6-hours
confidence: 0.94
source: founder-directive-2026-08-12
supabase_mirror: pending-verification
---

# Client Programme Oversight — Ivi, Duncan and Toby

## Founder mandate — 12/08/2026

Margot commits to oversee Ivi Sims’, Duncan Perkins’ and Toby Bredhauer’s projects as named client programmes. The continuous knowledge system must apply relevant new data to each programme, generate useful project outputs from those inputs and return material progress updates to Phill.

This mandate extends [[nexus-dynamic-knowledge-operations]]. It does not authorise external communication, regulated claims, production deployment, merges, spending, credential changes or irreversible action.

## Operating rule

Each six-hour cycle must process **all three programmes independently**. A cycle is not complete merely because one programme produced a result.

For each programme:

1. Read [[exit-thesis]], current operational priorities and this mandate.
2. Retrieve the programme’s canonical Wiki pages and only the latest relevant source/project evidence.
3. Inspect live canonical repositories and project-tracker evidence where accessible.
4. Detect new inputs, changed claims, stale assumptions, implementation gaps and reusable improvements.
5. Route compact evidence cards to the senior-agent family by lens.
6. Generate one bounded project output only when the evidence changes an action, decision, test or deliverable.
7. Patch the correct canonical project page; do not create generic duplicate reports.
8. Refresh indexes, sync to Supabase, read back the exact page and verify deterministic retrieval.
9. Reply to Phill only with material changes, blockers, evidence and the next owned move. Remain silent for programmes with no material delta, but state explicitly if an entire cycle found no material changes.

## Programme A — Ivi Sims / Bulcs Holdings

### Scope

- [[bulcs-holdings]]
- Bulcs Holdings and its five divisions
- IAQ Ventilation, AeroAir, Moisture Meter Experts and Air Purifier
- CARSI IAQ and avian-influenza readiness work
- Synthex SEO/AEO/GEO and marketing inputs relevant to Bulcs
- NIEPA / IEP vertical opportunity and Ivi’s IAQA/IICRC/ASTM network
- Unite-Group Bulcs client portal and audit generators

### Canonical live evidence

- Wiki: `Wiki/bulcs-holdings.md`
- Repositories: `/Users/phillmcgurk/Unite-Group`, `/Users/phillmcgurk/CARSI`, `/Users/phillmcgurk/Synthex`, `/Users/phillmcgurk/Disaster-Recovery`
- Linear project referenced by the Wiki: `Bulcs Holdings — AI Agency Engagement`
- Current project evidence includes `apps/empire/scripts/generate-bulcs-audit.mjs`, `generate-bulcs-pro-audit.mjs`, the Bulcs portal and CARSI campaign artifacts.

### Required generation lanes

- **CMO/Synthex:** campaign, SEO/AEO/GEO, source-monitoring and channel opportunities.
- **CTO:** portal/audit generator, repo drift, test and implementation gaps.
- **Customer Success:** proposal state, client-visible outcome and approval dependencies.
- **Guardian:** regulated IAQ/health wording, authorised image/contact handling and privacy.
- **CFO/CEO:** retainer/pipeline value and NIEPA strategic fit.

### Outputs

- Patch `bulcs-holdings.md` with dated verified deltas.
- Generate a campaign/action brief only when new evidence changes the plan.
- Generate technical tickets/spec proposals only as drafts; do not deploy or merge.
- Track missing approvals such as authorised imagery, campaign role wording and regulated claims.

## Programme B — Duncan Perkins Ventures

### Scope

- [[duncan-nexus-constitution-2026-08-07]]
- [[duncan-itr-button-constitution-2026-08-07]]
- [[duncan-super-home-loan-constitution-2026-08-07]]
- [[duncan-super-home-loan-aaa-readiness-contract-2026-08-07]]
- [[duncan-fitr-venture-brief-2026-05-21]]
- FITR, ITR Button, The Super Home Loan, Home Loan Essentials and ATO-related venture inputs
- Duncan source material, Plaud notes, Linear project state and relevant repositories

### Canonical live evidence

- The six Duncan Wiki constitutions/briefs listed above.
- Source transcription: `Wiki/sources/2026-08-09-duncan-source-diy-home-loan-20-rules-and-recycling-outline.md`.
- Linear programme: Duncan Perkins Ventures, including historical `UNI-2441` references.
- Repository/runtime paths must be resolved from the current project registry each cycle; archived worktrees are evidence, not canonical runtime.

### Required generation lanes

- **CTO/Product:** technical architecture, current implementation and smallest visible-win slice.
- **Guardian:** financial, tax, credit, privacy and regulated-advice boundaries.
- **Customer Success:** Duncan-facing progress, clarification dependencies and evidence of useful outputs.
- **CMO:** positioning and market evidence without turning unvalidated financial claims into marketing.
- **CFO/CEO/Board:** venture economics, strategic fit and conflicts across products.
- **Contrarian:** challenge assumptions, especially AAA claims and rule semantics.

### Outputs

- Patch the relevant Duncan constitution or readiness contract, not a generic Duncan dump.
- Maintain one clear dependency graph across FITR, ITR Button and The Super Home Loan.
- Generate clarification packets, testable rule dictionaries, evidence cards and smallest visible-win briefs.
- Fail closed on advice/eligibility logic until authorised reviewers approve it.

## Programme C — Toby Bredhauer / CCW

### Scope

- [[ccw]] and CCW-CRM
- First-paying-client health, retention, usage, support and referenceability
- Synthex marketing inputs for CCW
- CARSI/CCW course and association overlap
- Toby’s role in the carpet-cleaning association lane

### Canonical live evidence

- Wiki: `Wiki/ccw.md`, CCW board/audit/SOW pages and current churn-risk assessments.
- Repository: `/Users/phillmcgurk/CCW-CRM` plus canonical Synthex/CARSI cross-project evidence.
- First-client monitoring: Toby-watch and Customer Success records where live and authorised.
- Historical worktrees and duplicated reports are not current technical truth.

### Required generation lanes

- **Customer Success:** NPS/FCR/GRR, support state, response SLA, churn threats and next visible client win.
- **CTO:** CCW-CRM health, delivery gaps and production evidence.
- **CMO/Synthex:** owned campaign/content inputs and attributable outcomes.
- **CFO:** ARR, renewal risk and commercial expansion.
- **Guardian:** customer data, contact and external-send boundaries.
- **CEO/Board:** proof-case value to the acquisition narrative.

### Outputs

- Patch `ccw.md` with verified current deltas.
- Generate a bounded client-success action packet when an SLA, churn or expansion signal changes.
- Generate product/marketing briefs only from verified customer and repository evidence.
- Escalate any risk to the $33,000 ARR proof case immediately; never send to Toby without Phill’s approval.

## Compact per-programme cycle receipt

Each programme returns this structure:

```json
{
  "programme": "ivi|duncan|toby",
  "observed_at": "ISO-8601",
  "inputs_checked": ["artifact pointers"],
  "new_input_count": 0,
  "material_delta": "one sentence or null",
  "agents_used": ["CTO", "CMO"],
  "artifact_written": "wiki://page#section or null",
  "verification": {
    "index_clean": true,
    "supabase_readback": true,
    "retrieval_hit": true
  },
  "blockers": [],
  "next_move": "one owned action or null"
}
```

## Update delivery

Send one combined Telegram update after each cycle **only when at least one programme has a material delta or a blocker**:

- **Ivi:** change, artifact, next move.
- **Duncan:** change, artifact, next move.
- **Toby:** change, artifact, next move.
- **System:** failed collectors, failed bots, sync/retrieval issues.

Do not report “generation occurred” without an artifact path or verified result. Do not flood Phill with raw logs.

## Success measures

- All three programmes inspected each cycle.
- 100% of reported generation has a retrievable artifact and source pointers.
- 100% of canonical writes pass index, sync/read-back and retrieval checks.
- Zero unapproved customer contact, regulated claims, production changes or merges.
- At least one measurable client or project improvement per programme per month; otherwise reassess the loop rather than generating volume.

## Related

[[nexus-dynamic-knowledge-operations]] · [[nexus-operating-model]] · [[bulcs-holdings]] · [[duncan-nexus-constitution-2026-08-07]] · [[ccw]]

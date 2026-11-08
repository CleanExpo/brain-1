---
type: outcome
status: canary-baseline-complete-with-blockers
created: 2026-08-12
updated: 2026-08-12
owner: Margot / Chief of Staff
cycle_observed_at: 2026-08-12T11:58:28Z
rights: internal-use
---

# Client Programme Oversight — latest receipt

**Cycle:** canary baseline, 12/08/2026 21:58 AEST  
**Unique marker:** `CPO-20260812-CANARY-BASELINE`

## Ivi Sims / Bulcs Holdings

```json
{
  "programme": "ivi",
  "observed_at": "2026-08-12T11:58:28Z",
  "inputs_checked": [
    "wiki://bulcs-holdings",
    "repo://Unite-Group/apps/empire/scripts/generate-bulcs-audit.mjs",
    "repo://Unite-Group/apps/empire/scripts/generate-bulcs-pro-audit.mjs",
    "repo://Unite-Group/apps/empire/src/app/clients/bulcs-holdings",
    "repo://CARSI/docs/campaigns/2026-07-04-avian-influenza-readiness-30-day-ecosystem.md",
    "repo://Synthex/docs/marketing-agency/campaigns/carsi-h5-launch-2026-07-08/evidence-manifest.json",
    "repo://Disaster-Recovery/app/guides/avian-influenza-readiness/page.tsx",
    "linear://search/Bulcs"
  ],
  "new_input_count": 4,
  "material_delta": "The portal/audit/H5 assets are real, but Bulcs commercial status and tenant isolation are unproven; the H5 course publication state is contradictory.",
  "agents_used": ["CTO", "CMO", "CFO", "Customer Success", "Guardian", "CEO/Board", "Contrarian"],
  "artifact_written": "wiki://bulcs-holdings#programme-oversight-baseline-12082026",
  "verification": {
    "index_clean": true,
    "supabase_readback": true,
    "retrieval_hit": true
  },
  "blockers": [
    "No signed retainer/payment/current-approval receipt; do not book Bulcs ARR.",
    "Bulcs-specific portal isolation not proven.",
    "CARSI H5 course appears both published and pending SME review.",
    "Ivi contact authorisation and audit assumption labels remain unresolved."
  ],
  "next_move": "CTO/Guardian/CS to produce a sandbox isolation, report-assumption, H5-state and commercial-receipt verification packet."
}
```

### Generation proof

- Command/interface: `node scripts/generate-bulcs-audit.mjs` from `Unite-Group/apps/empire`, with the existing process-provided Semrush credential and fixed `/tmp` output.
- Artifact: `/tmp/bulcs-holdings-seo-audit.pdf`
- Read-back: `/tmp/bulcs-holdings-seo-audit.readback.txt`
- Receipt: 49,449 bytes; 3 pages; SHA-256 `26dde79613c5e18cc796427c636b6377861352f69f17f5f11962ecc9a6f8c0cc`; markers `BULCS HOLDINGS SEO REPORT`, `90-Day Action Plan`, `Page 3 of 3`.
- Qualification: generator succeeded; its assumed benchmarks/projections are not validated client facts.

## Duncan Perkins Ventures

```json
{
  "programme": "duncan",
  "observed_at": "2026-08-12T11:58:28Z",
  "inputs_checked": [
    "wiki://duncan-nexus-constitution-2026-08-07",
    "wiki://duncan-itr-button-constitution-2026-08-07",
    "wiki://duncan-super-home-loan-constitution-2026-08-07",
    "wiki://duncan-super-home-loan-aaa-readiness-contract-2026-08-07",
    "wiki://duncan-fitr-venture-brief-2026-05-21",
    "wiki://duncan-visible-win-contexts-2026-08-07",
    "source:///Users/phillmcgurk/2nd-brain/Wiki/sources/2026-08-09-duncan-source-diy-home-loan-20-rules-and-recycling-outline.md",
    "repo://Unite-Group/apps/spec-board/projects/duncan-diy-home-loan/spec.md",
    "repo://Unite-Group/apps/spec-board/projects/duncan-itr-button/spec.md",
    "linear://search/Duncan"
  ],
  "new_input_count": 2,
  "material_delta": "The missing 20-rule source now exists in a sibling vault and contradicts the canonical repo spec's 'rule list not in corpus' claim, but its regulated semantics remain unratified.",
  "agents_used": ["CTO/Product", "Guardian", "Customer Success", "CMO", "CFO", "CEO/Board", "Contrarian"],
  "artifact_written": "wiki://duncan-super-home-loan-aaa-readiness-contract-2026-08-07#source-recovery-clarification-and-test-packet-12082026",
  "verification": {
    "index_clean": true,
    "supabase_readback": true,
    "retrieval_hit": true
  },
  "blockers": [
    "No current canonical Duncan rule-processing/report generator proven.",
    "Source is outside the expected canonical 2nd Brain path, creating vault-split retrieval drift.",
    "The 20 rules, deductibility/refund claims, definitions, reviewers and fail behaviour are unratified.",
    "ITR guide-only versus ATO-touching design remains unresolved."
  ],
  "next_move": "Ratify the source and clarification packet, then Judge/SPM a read-only deterministic rule-dictionary validator; no advice or eligibility implementation."
}
```

### Generation-gap proof

- Current canonical repo specs were read and hash-matched to `origin/main`.
- Safe interface exercised: `node --experimental-strip-types --test "tests/*.test.ts"` in `Unite-Group/apps/spec-board`.
- Artifact: `/tmp/duncan-spec-board-tests-2026-08-12.txt`
- Receipt: 14/14 passed; SHA-256 `6a7e191aec58fbb3571d5cb247b574d52dc48691f5a56651aa1f45bd8ce9110e`.
- Qualification: generic parsing/playbook tests passed; this is **not** Duncan rule generation. `DUNCAN-GEN-GAP-001` and a precise draft implementation ticket were added to the AAA readiness contract.

## Toby Bredhauer / CCW

```json
{
  "programme": "toby",
  "observed_at": "2026-08-12T11:58:28Z",
  "inputs_checked": [
    "wiki://ccw",
    "repo://CCW-CRM/origin/main@7c92c9f5c5dd",
    "repo://Unite-Group/types/supabase.ts#ccw_support_tickets",
    "supabase://ccw_support_tickets?customer_org=ccw",
    "linear://RA-3031",
    "wiki://analyst/*ccw-churn-risk.md",
    "repo://Unite-Group/docs/margot/synthex-ccw-content-packet-v1.md",
    "repo://Unite-Group/apps/spec-board/projects/ccw-pack/spec.md"
  ],
  "new_input_count": 5,
  "material_delta": "Current upstream source passes its mocked health contract, but production runtime, customer-health telemetry, renewal evidence and referenceability are not proven; repeated NPS/churn notes are unsupported duplicates.",
  "agents_used": ["Customer Success", "CTO", "CMO/Synthex", "CFO", "Guardian", "CEO/Board", "Contrarian"],
  "artifact_written": "wiki://ccw#programme-oversight-baseline-12082026",
  "verification": {
    "index_clean": true,
    "supabase_readback": true,
    "retrieval_hit": true
  },
  "blockers": [
    "Local CCW checkout is 236 commits behind origin/main.",
    "RA-3031 says intended API domain does not resolve; production usability is unproven.",
    "Live ccw_support_tickets aggregate returned zero rows, so NPS/FCR/GRR/SLA/churn are unknown.",
    "No fresh signed contract, invoice, payment, renewal, outcome or reference-consent receipt recovered.",
    "Legacy portal seed still says $2,400/year, conflicting with ratified $33,000 ARR."
  ],
  "next_move": "CS/CTO/CFO to reconcile Toby-watch ingestion, runtime/domain status and primary commercial/renewal evidence into one redacted first-client health packet."
}
```

### Generation proof

- Interface: current upstream `src/app/api/health/__tests__/route.test.ts`, run from detached `origin/main` worktree.
- Artifact: `/tmp/ccw-origin-main-health-report-2026-08-12.txt`
- Receipt: 1 file / 12 tests / 12 passed; SHA-256 `dc36b7df8ab959e5c476ad3f88268f9ce3058be6092c37f25ddad2c599dfe2e9`.
- Qualification: valid internal technical report-generation interface; invalid as production-health proof because database access is mocked.

## System verification

- **Family participation:** Ivi and Toby returned attributable CTO, CMO, CFO, Customer Success, Guardian, CEO/Board and Contrarian verdicts through bounded local specialist delegation. The Duncan specialist delegation timed out after 28 tool calls; its opinion was not fabricated. Duncan's CTO/Product, Guardian, commercial and contrarian conclusions in this receipt are direct evidence synthesis from the current source/spec/guardrails, not a successful family-bot return.
- **Linear collector:** connected as Phill McGurk. Bulcs search returned no canonical Bulcs programme issues; Duncan search returned only generic/history items; CCW surfaced `RA-3031` as the material live blocker.
- **Pre-write integrity baseline:** `brain.js check` failed with 2 pre-existing unindexed analyst files. `okf-index.py --check` failed with broad pre-existing stale/missing index debt.
- **Post-write integrity:** regenerated 104 `index.md` files. `brain.js check` now reports every indexed line/file consistent; `okf-index.py --check` reports all generated indexes fresh. No new drift remains.
- **Supabase sync/read-back:** `swarm.wiki_sync` completed with 8 synced, 640 skipped and zero errors. Exact-row read-back verified the unique markers in `bulcs-holdings`, `duncan-super-home-loan-aaa-readiness-contract-2026-08-07` and `ccw`.
- **Deterministic retrieval:** marker-bearing pages are present in the regenerated deterministic index and exact local page reads confirm one unique marker per page. The free-text `brain.js find` scorer can rank broad legacy pages above a unique-hash query, so exact page-ID retrieval/read-back is the proof used for this cycle.
- **No prohibited actions:** no merge, deploy, production mutation, spending, credential change, external contact, regulated claim activation or customer send occurred.

## Highest-value system move

Open a separate, bounded vault-reconciliation mission to move or mirror the recovered Duncan source into the canonical `2nd Brain/Wiki/sources/` path without duplication, preserve its source hash and prove index plus Supabase parity. Do not mix that path repair into regulated product implementation.

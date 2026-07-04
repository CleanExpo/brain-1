<!-- wiki-growth MERGE draft 2026-07-04 — Lane A (Merge) manifest for gap-detection-engine -->

# Manifest — Gap Detection Engine merge

## Fork identity

- **Survivor:** `GAP_DETECTION_ENGINE.md` (vault root) — fuller doc: 0–100
  scoring formula, evidence-status enum, gap lifecycle, routing-by-condition,
  first-detector implementation sketch.
- **Absorbed:** `GAP_DETECTION_ENGINE_SPEC.md` (vault root) — thinner spec,
  incompatible field names (JSON gap object vs YAML frontmatter), routing-by-category
  table, broader detection-source list.
- Both dated 2026-06-04. Neither vault page has been edited or moved by this
  merge — this is a sandbox draft only.

## Output of this merge

- `GAP_DETECTION_ENGINE.MERGED.md` in this same folder — full reconciled doc.

## Open items requiring a human/pilot decision before promotion

1. **Category-taxonomy conflict (unresolved — flagged inline with
   `<!-- RECONCILE: pick one category vocabulary -->`):**
   ENGINE uses a coded taxonomy (`STRAT`, `PROD`, `ENG`, `ARCH`, `DATA`, `EVID`,
   `SEO`, `MKT`, `BRAND`, `OPS`, `FIN`, `LEGAL`, `ACCT`, `QA`, `RISK`, `DOC`,
   `AUTO`, `DASH` — 18 categories). SPEC uses flat snake_case
   (`code`, `product`, `ui_ux`, `seo`, `aeo`, `geo`, `content`, `brand`,
   `marketing`, `sales`, `finance`, `legal_awareness`, `accounting_awareness`,
   `operations`, `documentation`, `automation`, `customer_experience` — 17
   categories). The merged doc presents both plus a mapping table and does
   not pick a winner. Three categories from SPEC have no ENGINE home at all:
   `ui_ux`, `content`, `customer_experience`. SPEC also splits `sales` out of
   marketing where ENGINE folds it into `MKT`, and splits `aeo`/`geo` out of
   SEO where ENGINE folds all three into one `SEO` code.
2. **Unified schema field additions from SPEC** (kept, not yet wired into any
   running code): `escalation_rule` is genuinely new — ENGINE only expressed
   escalation as prose in its routing table, never as a per-gap field. SPEC's
   `linked_project` and `next_action` are near-duplicates of ENGINE's `project`
   and `next_action` and were merged under ENGINE's naming.
3. **Evidence-status enum gap:** ENGINE has a `rejected` terminal state that
   SPEC's shorthand enum has no equivalent for.

## Live-scanner check required before any build

No detector for this engine has ever run — no `Outcomes/*-gap-detection-report.md`
exists in the vault (verified 2026-07-04). Before building anything from this
spec, reconcile scope against two ALREADY-LIVE narrower scanners so shipped
capability isn't rebuilt under a new name:

- **dep-vuln scanner** — Night-Shift pip-audit; already files CVE/dependency
  Linear tickets (wiki: `dep-vuln-scanner-stale-cve-tickets`).
- **RestoreAssist evidence-audit pipeline** — Linear evidence/audit layer with
  labels + daily gate, already shipped (Pi-Dev-Ops PR #465; wiki:
  `restoreassist-evidence-audit`).

## Promotion instruction

This is a sandbox draft only. To promote: a human (or a pilot run under Lane A
policy) reviews `GAP_DETECTION_ENGINE.MERGED.md`, resolves the category-taxonomy
RECONCILE note above, then manually copies/moves the reconciled content into
the vault root as the new `GAP_DETECTION_ENGINE.md`, and separately decides
the fate of `GAP_DETECTION_ENGINE_SPEC.md` (retire/redirect/delete) at that time.
No automated process should perform this promotion — this manifest and the
merged draft are inputs to that human decision, not a trigger for it.

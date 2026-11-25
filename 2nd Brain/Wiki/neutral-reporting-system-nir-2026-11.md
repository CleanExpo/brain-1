---
type: wiki
updated: 2026-11-26
---

# The "neutral reporting system": RestoreAssist National Inspection Report (NIR), status 25/11/2026

**Summary.** Phill calls it the "Neutral Non-Bias Reporting System". The nearest real thing in our code is RestoreAssist's National Inspection Report (NIR): a technician records moisture, environment, photos, affected areas and scope. The system builds a PDF and data export that keeps the assessor's findings, lab results and third-party information apart from anything the software works out. On 25/11/2026 the mould, photo, lab-result and post-remediation hand-over parts were merged and running on restoreassist.app. Three things stop us advertising it as neutral or evidence-based yet. RestoreAssist deliberately removed "neutral arbiter" wording from its own site. Two open defects can put invented facts and dates into a real report (RA-8620, RA-7861). And whether NIR is the system used for the client reports (Ivi, and a second Melbourne mould claim) is UNVERIFIED: no trace of those reports was found on the MacBook. Market context: [[insurance-claims-handling-australia-data-2026-11]]. Campaign rules: [[insurance-claims-campaign-2026-11]].

## Identity: UNVERIFIED

- The exact name "Neutral Non-Bias Reporting System" appears nowhere in the wiki, the repositories (Unite-Group, Disaster-Recovery, DR-NRPG, Synthex, CARSI, Pi-Dev-Ops, RestoreAssist, Command Desk), Linear, or the desktop and CLI session transcripts on the MacBook (searched 25/11/2026). It appears only in Phill's request of 25/11/2026.
- The client report work (Ivi; a second Melbourne mould claim) was not found on the MacBook. It may sit on the Mac Mini or the PC. The lead session was asked on 25/11/2026. Client names and claim details stay out of this page and out of all marketing.
- Leads checked 25/11/2026 (none settles it):
  - Mac Mini repo `CARSI-victorian-mould-pathways` (`/Volumes/Mini Mini 2T Storage/code/`): the drive is mounted, but reads over SSH fail with "Interrupted system call", probably a macOS privacy block on remote access to the external drive. Not read.
  - RestoreAssist mould work (RA-7686, RA-8540, RA-8541) points to the RestoreAssist report PDF as the source of mould reports. This is a lead, not proof.
  - SerpentSpore (Sam's Zoho Forms mould assessment tool, [[competitor-serpentspore-mould-assessment-2026-07-08]]) is a separate competitor tool. Whether any client report data came from it is unknown.
  - Open question for Phill: which product produced the Ivi and Melbourne mould reports, and where are they kept?
- Concept origin: synced skill `restoreassist-national-inspection-report-nir-initiative` (cites IICRC S500, S520, S700 and state building code triggers).

## What has shipped (merged to main and live)

Live check 25/11/2026: `https://restoreassist.app/api/health` reports `deploymentSha b8dc687092714a3fdf93d8a84e4a48cbd3a4d355`, the same commit as RestoreAssist `origin/main`, so everything merged below is deployed.

| What it does | PR (merged) | Ticket |
|---|---|---|
| Inspection photos embedded in the NIR PDF | #2466 (27/10/2026) | |
| Mould sampling and laboratory results printed in the report PDF | #2592 (21/11/2026) | RA-7686 |
| Reports cite the claim type's standard and no longer claim IICRC compliance | #2618 (21/11/2026) | RA-7665, RA-8282 |
| Independent post-remediation verification hand-over, derived and read-only | #2629 (21/11/2026) | RA-8373 |
| Mould text from the AI and the workflow never assigns a condition or a clearance | #2678 (22/11/2026) | RA-8540 |
| Condition marked as the assessor's entry; spore type marked as a laboratory result | #2681 (22/11/2026) | RA-8541 |
| Third-party laboratory report reader | #2711 (24/11/2026) | RA-7687 |

Verified with `gh pr view` on 25/11/2026. Code paths on main include `app/api/reports/[id]/nir-data/route.ts`, `app/api/integrations/nir-sync/route.ts` and the per-claim-type routes under `app/api/inspections/[id]/` (mould remediation, fire and smoke, storm, biohazard, carpet, HVAC, Australian compliance, Guidewire export).

The design principle the shipped work follows: who said what is always shown. Assessor entries, laboratory results and third-party information are labelled separately, and the software never certifies a clearance. That principle, not "neutral", is the honest selling point.

## Open defects that block an "evidence-based report" claim (Linear, read 25/11/2026)

| Ticket | Status | Why it matters for marketing |
|---|---|---|
| RA-8620: Quick Fill pastes invented claim facts (hazards "None identified", made-up moisture readings, "No exclusions identified") into a real report with no gate or warning | In Progress | Directly contradicts any claim that reports contain only recorded evidence. Must be fixed first. |
| RA-7861: inspection dates invented when none was entered (Guidewire export, NIR sync, test fixtures) | In Progress | Same: invented data in an exported report |
| RA-8600: the Australian Compliance form says "saved" but no report, gate or PDF reads it | In Progress | Asbestos and licensed-assessor details do not reach the report |
| RA-8511: leftover "IICRC S500" wording beside moisture numbers | In Progress | Standards-claim wording risk |
| RA-8284: forensic PDF, detailed assessment and enhanced notes are water-only; fire and mould are refused | Backlog | A mould campaign cannot promise those report types for mould |
| RA-8553: "Third-party information relied on" section, per-sample records, hygienist and assessor report types | Backlog | The full chain of who said what is not finished |
| PR #2715 (RA-8642, lab result inputs) | Open | Not live |

## Live site check, 26/11/2026

restoreassist.app has no mention of NIR, "National Inspection Report", "moisture mapping", "neutral", "independent" or "unbiased" on any page; `/nir` and `/national-inspection-report` return 404. What the site does say: 22 report sections, 17 evidence classes, moisture logs, thermal imaging, photos, chain of custody, and "AI drafts watermarked until you confirm ownership". Campaign copy must use those words, not NIR or neutral.

## Positioning conflict to resolve

RestoreAssist `app/solutions/page.tsx` (origin/main, line 34 onward) sets one rule: insurers may appear as an audience for the report, never as users of the software. It records that a card casting the product as a "neutral arbiter between contractor and carrier" was removed because it contradicted that rule. So any campaign that calls RestoreAssist "neutral" or "non-biased" contradicts our own live product decision. The campaign drafts use "shows who said what" and "records the evidence" instead. Calling it neutral is Phill's decision, and needs the two defects above fixed first.

## Which business carries it

- RestoreAssist: the product (field app, $99 a month per [[business-plan-2026-2029]], UNVERIFIED as current).
- CARSI: trains the technicians who collect the evidence (water damage, mould, drying courses).
- NRPG: the contractor network whose members would use it.
- Disaster Recovery: the customer site where a homeowner asks for help; it must never present a contractor's report as independent of the contractor.

## Next steps (owners)

1. RestoreAssist lane: close RA-8620 and RA-7861 before any "evidence" campaign goes live.
2. Phill: confirm whether the "Neutral Non-Bias Reporting System" is NIR or a separate independent-assessor product, and where the client reports were built.
3. Whoever finds the client reports: record their capabilities here (no client details).

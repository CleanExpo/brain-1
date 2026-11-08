---
type: wiki
updated: 2026-10-22
tags: [restoreassist, competitor-intel, phase-1, simulation]
---
# RestoreAssist competitor intel library

The research library lives on the Mac Mini SSD, not in this vault, to keep the internal disk free:
`/Volumes/Mini Mini 2T Storage/research/competitor-intel/`

Started 22/10/2026 as the set of reference points for the full RestoreAssist CRM and field add-on walkthroughs.

| Folder | Covers |
|---|---|
| `restoration/` | Restoration and insurance-repair software (Encircle, DASH/Mitigate, Xactimate, Albi and others), Australia first |
| `field-service-au/` | Trades job-management CRMs used in Australia (ServiceM8, simPRO, AroFlo, Fergus, Tradify, Jobber, ServiceTitan and others) |
| `real-estate-property/` | Australian real estate and property management (REA Group ecosystem, Rex, PropertyMe, Console, inspection and maintenance apps) |
| `building-landscaping/` | Building and renovation (Buildertrend, Buildxact and others) and gardening/landscaping (Aspire, LMN and others) |
| `owner-finance-advisory/` | Competitor AI advisors and owner-finance depth, plus official Australian reference pages (ATO depreciation, instant asset write-off, GST, BAS) and Margot's guardrails |
| `restoreassist-baseline/` | RestoreAssist's own feature inventory: the baseline every page compares against |

Key files: `_CONSOLIDATED-GAPS-20261022.md` (the decision document), `_ADDENDUM-20261022-thin-areas.md` (fills the thin areas), `restoreassist-baseline/delta-65fafd0.md` (code changes since the inventory), and the Phase 1 gap map at `/Volumes/Mini Mini 2T Storage/RestoreAssist/evidence/simulation-20261022/PHASE1-GAP-MAP.md`.

Model capability reference (latest Claude and OpenAI models, native features, and what RestoreAssist should stop building by hand): `/Volumes/Mini Mini 2T Storage/research/model-capabilities-20261022/`. The weekly vendor-docs digest (skills-library `vendor-docs-weekly`, being moved to the Mini) is the ongoing source for model updates once it runs; this folder is the one-off baseline.

Retrieval: `wiki-query` answers from the vault with a confidence score and a go_external flag; `nexus-research` fans out new angles when coverage is thin. Planned change: teach `wiki-query` to read this SSD library and add a thin-coverage rule that starts `nexus-research`.

Rules and the page template: `_TEMPLATE-AND-RULES.md` in that folder. Public sources only; every claim is tagged O, A or L with a source URL and access date.

## Positioning

- RestoreAssist wins where nobody else plays: drying evidence built on Australian standards and good enough for insurers. That means moisture readings, psychrometrics, drying goals, AS-IICRC clause references on scope lines, sketch with LiDAR, and NIR reports.
- No Australian field-service CRM checked does restoration capture. No overseas restoration tool checked cites the AU-adopted AS-IICRC standards. No AU insurer platform checked shows drying science.
- Don't compete on bookkeeping (sit on Xero or MYOB), property-manager ledgers, routine condition inspections, plan takeoff (Buildxact), cheap mowing rounds, or becoming an insurer claims platform (Crunchwork, ENData, Claims Connect).
- The winning position is the restorer's evidence and operations system. It feeds the insurer platforms and sits beside the owner's accounting. Then it adds the owner money view (job margin, payments, equipment) that today only Loop Logics or PSA give.
- The addendum makes this stronger. Crunchwork sells to suppliers too and has a documented GraphQL/REST platform, so "feed it" beats "rival it".

## Top gaps

Ranked in the consolidated document (code checked at d76168821d; still true at 65fafd0 per the delta). Size S = days, M = weeks, L = a quarter or a partner deal.

1. Insurer-platform connector (Crunchwork first, ENData deprioritised): confirmed absent, L.
2. Online payments into the firm's own Stripe account: Pay Online is off, and there is no Stripe Connect code. M.
3. Per-job margin, cost-to-complete and overrun warnings: absent. M–L.
4. Quote record with send, accept and convert: absent (no quote model). M.
5. A packaged, priced AI scope with a stated human-review rule. RA has the AI scope with per-line justification; what is missing is the offer and a blind comparison with Encircle or XactAI. S/M.
6. Validated Bluetooth meter pairing: the UUIDs are still marked "TODO: validate". S–M.
7. Remote drying-sensor telemetry: absent. Partner rather than build (Legend Brands distributor, Protimeter, Tramex). L.
8. Equipment register: the model exists but nothing reads or writes it. M.
9. Dispatch board, calendar sync and reminders: read-only calendar only. M–L.
10. SMS or WhatsApp: absent. S–M.
11. Owner-facing Margot that answers questions and acts after approval: partial. M.
12. Recurring invoices that fire, and void on reopen: defect work. S.
13. QuickBooks and MYOB released: code exists but is off. S–M.
14. Offline capture end to end: partial. The addendum moves it into the top 10 because public reviews keep naming sync loss.
15. Public API, outbound webhooks, MCP server: absent. M.

Places 16–25 cover owner-finance teaching, security attestation, multi-branch, stock, timesheets, AI receptionist, property-manager intake, building variations, building project tools and landscaping.

Defects to fix whatever the ranking:
- The AI Co-pilot add-on is sold behind an off flag.
- Every owner sees the admin menu.
- `app/api/video/analytics` uses the wrong gate.
- The chatbot prompt is stale.
- The "ISO 27001" badge has no certificate behind it.

## Decisions for the founder

From the consolidated document §5 and the Phase 1 gap map. Each has one recommendation.

1. Margot tax-teaching boundary: get a lawyer's view (TPB(GS) 44/2023 is still unread) before it ships. Keep it out of Phase 1.
2. Insurer platform: start a partnership conversation with Codafication (Crunchwork, for IAG and Suncorp). Deprioritise ENData, whose domain does not resolve.
3. No ESX: keep it, and confirm with one AU insurer.
4. Payments: approve Stripe Connect Express. Stop selling the $11 PAYMENTS add-on, since FD-18 puts payments in the A$99 plan.
5. AI Co-pilot SKU: pause sales until the Live Teacher flag is confirmed on in production.
6. ISO 27001 badge: remove it now.
7. Owner depth tier, expansion order (building before landscaping) and sensors: defer past Phase 1.
8. Apply production migration 20261021120000 (#2450): yes, after rehearsal, then a read-only ledger check.
9. Exit-run test accounts: yes, free test modes only (Stripe test, Cloudinary, Mailtrap, Xero demo, Google test client). AI keys only with a cap Phill sets.
10. Competitor deferral list (P1-CRM-07): keep #2, #4, #9, #10, #12 and #14 inside Phase 1; record the rest as deferred.

## Walkthrough test plan

- 15 areas, from the baseline inventory, each tested as a basic owner (1–5 people, Simple mode, no add-ons) and as an advanced owner (multi-crew panel restorer, Advanced mode, seats and add-ons). That makes 30 rows.
- The areas: sign-up and trial; client and job; moisture and drying (Indooroopilly re-check); photo capture and AI classification; offline; sketch and LiDAR; NIR reports; quote calculator; invoices; scheduling; team and seats; the nine add-ons; Xero; client portal and insurer link; firm isolation and Margot exposure.
- Each area names a competitor reference point, for example ServiceM8 free tier, Encircle drying logs, magicplan, Ascora offline, AroFlo scheduler and Tapi job links.
- Results are recorded as observed PASS or FAIL. A step that was not run is UNKNOWN, never a pass.

## Thin areas

- Weak in the original pass:
  - simPRO and Verisk pages were blocked.
  - ENData has no public face.
  - Whether Crunchwork mandates supplier use is unknown.
  - Several real-estate sites were blocked.
  - The TPB site was unreachable.
  - No AUD prices exist for the overseas tools.
  - There is no customer voice.
  - RA's AI scope has never been compared side by side with a competitor's.
- The addendum (22/10/2026) filled these:
  - Crunchwork integrations and its public Unity API.
  - ENData's dead domain.
  - JLG is now private and silent on tooling.
  - RIA Australasia's RICOP and its magicplan discount.
  - QuoteCheck as a new AU tool.
  - The ATO 2025 effective lives: drying assets 5 years; moisture meters have no cleaning row.
  - AroFlo API limits.
  - Public review ratings: Ascora's app sits at 3.2–3.3.
- Still open:
  - TPB(GS) 44/2023.
  - Which platforms QBE and Allianz use now.
  - Any AU customer for Clean Claims.
  - Simpro's official pricing.
  - Interviews with insurers and restorers.
  - A blind AI scope test against Encircle.

## Simulation results 22/10/2026

- Setup: a throwaway local Postgres at 65fafd0, with no real keys and no production contact. The evidence is in `RestoreAssist/evidence/simulation-20261022/` (RESULTS.tsv, SUMMARY.md, logs/).
- Totals, 105 rows:
  - reference claim: 7 PASS, 17 FAIL, 7 UNKNOWN
  - walkthrough: 2 PASS, 5 FAIL, 23 UNKNOWN
  - lifecycle specs: 18 PASS, 4 FAIL, 9 UNKNOWN
  - infrastructure: 6 PASS, 5 FAIL, 2 UNKNOWN
- Other results: all 241 migrations applied; 12,982 unit tests passed; the RLS harness passed on a cut-down schema; security.spec passed, including the cross-tenant checks.
- Top failures:
  1. The §39 reference claim is green only because it seeds data and writes invoice, delivery and Xero state directly.
  2. Photo upload returns 500 without Cloudinary, which blocks submit, the PDF, the NIR and the insurer link.
  3. The setup wizard's Activate step returns 400.
  4. Four specs that CI never runs fail.
  5. A 3×3 m sketch gives zero area lines.
- Phase 1 gap map, all 77 BUILD-SPEC rows: 2 proven (Pay Online hidden, #2442; claims-board fix, #2447), 13 failing, 11 not run, 45 not built, 6 founder decision.
- Not runnable: anything needing Stripe, AI keys, Xero, Mailtrap, storage, Google OAuth or a phone. No OWNER test login exists.

## Next: Jev harness

- BUILD-SPEC P1-QA-01 says the founder's updated JEV skills are an advisory helper once supplied. JEV findings are logged as advice, never as a pass. JEV skill delivery has not been recorded yet.
- The exit-run harness (P1-QA-05) has to do what this simulation could not:
  - run every §39 element through the screens or the API, with no seed route and no direct database write;
  - log in as all five roles, OWNER included;
  - turn red when a direct write is planted;
  - run with free test accounts for Stripe, storage, mail and Xero;
  - bind its results to the same commit the Claude and Codex audits review.
- Fix the harness first:
  - `db:migrate:local` on an empty database;
  - the local hook that blocks CI-style migrate commands;
  - a build rewriting AGENTS.md;
  - the missing visual baselines;
  - the four specs CI never runs.

## JEV whole-system test run 22/10/2026 (afternoon)

Full report on the Mini: `RestoreAssist/evidence/jev-20261022/REPORT.md`. Measured at commit 48a1dce on branch `feat/jev-harness`, not yet pushed.

- **Scale.** 31,680 script-judged tests in five families:
  - every API route x method x six users across two synthetic firms;
  - the claim lifecycle, 45 claims x 88 steps;
  - the maths and rules;
  - attack inputs;
  - yesterday's known failures.
- **Throwaway setup.** A throwaway local database; all outside services blocked.
- **Proof the tests can fail.** All 30 planted faults were caught.
- **Works.**
  - No cross-firm data leak in any test.
  - CRM create, edit and search; readings; IICRC category and class; scope; estimate; report as PDF and Excel.
  - Floor-plan images pulled from a listing; sketch area.
  - GST; manual payments; Stripe signed payments, exactly once.
- **Broken, top five.**
  1. Xero sync always fails, because it asks for a non-existent `company` field.
  2. House-plan scraping reports a failed fetch as an empty success.
  3. Invoices crash on bad dates, NUL characters and text amounts.
  4. The water category is misread: dishwasher leaks come out as Category 1, and a mild source wins over a severe one.
  5. Re-saving a client double-encodes punctuation.
- **Not reached.**
  - Photo upload, submit, invoice from a submitted claim and emails, because photo storage and mail were blocked.
  - The screens and the phone app.
- **Corrections to the simulation section above.**
  - The "3×3 m room gives 0 area lines" result was a test misread; the room gives a 9 m² line.
  - Setup Activate does not fail on pricing through the API; it needs one screen check.
- **Corrections to "Next: Jev harness" above.**
  - The harness now exists: `tests/eval/jev/` plus the project skill `jev-harness` and agents `jev-generator`, `jev-runner` and `jev-triage`.
  - Model triage (TypeSafe Jev) is DISABLED until its spend is approved. Proposed ceiling: US$5/day.
- **Update, J6 photos family** (commit 73c0fc2; 33,252 tests across six families, 34/34 planted faults caught).
  - With a stand-in photo store, all 45 claims went through these steps:
    - photo and floor-plan upload;
    - submit;
    - automatic category and class, correct on every claim;
    - estimate approval;
    - the invoice from the claim, with correct GST;
    - the claim report PDF, with the photo in it.
  - New faults:
    - The NIR report PDF leaves the photos out.
    - The NIR report is refused once the claim is invoiced.

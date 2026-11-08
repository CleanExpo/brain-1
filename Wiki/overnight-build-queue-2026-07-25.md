---
type: wiki
updated: 2026-07-25
---

# Overnight Build Queue — 30 highest-value agent-buildable tasks (2026-07-25)

Ranked by severity: live exposure → market-blocking licence/trust → false-green fixes → hygiene.
Each runs through DPBVRS ([[dpbvrs-build-pipeline]]): build on laptop → independent Codex review on
the mini → DRAFT PR, human merge. Founder-gated items (creds, IICRC approval, legal, Stripe, DB
repoint) are EXCLUDED here and stay queued for Phill. Source = the 10-project finalisation plans.

## Tier 1 — LIVE exposure containment (do first)
1. ✅ **DR-NRPG** — add tenant predicate to `/api/contractor/available-requests` — **SHIPPED as DRAFT PR #253** (Codex PASS bound to `904b247b`, receipt issued, 4/4 tests incl. 2 header-forge attacks; Linear DR-939). Human merge pending.
2. **DR-NRPG** — reject client-supplied `x-tenant-id` unless membership-validated.
3. **DR-NRPG** — role-gate/remove the NULL-tenant raw-Prisma bypass (`prisma-tenant.ts:69-79`).
4. **DR-NRPG** — remove committed plaintext DB creds from the tree (`DATABASE_STATUS_REPORT.md`, `SUPABASE_BACKUP...md`); flag rotation for Phill.
5. **DR-NRPG** — schema-derived 55-model tenant registry (replace the 43-model manual set); audit sibling routes on the 12 missing models.
6. **Disaster Recovery** — secure `/api/leads/capture` (auth + schema + rate-limit + idempotency) + gate/remove `/demo/forms` (public unauth billing-abuse primitive).
7. **Disaster Recovery** — fix the `{8 }` phone regex + repair broken `validation.ts` syntax + remove the `tsconfig.json:74` exclusion so tsc catches it.
8. **Disaster Recovery** — startup fail-fast on missing `DATABASE_URL` (fix `instrumentation.ts` swallowing the exception).

## Tier 2 — market-blocking licence/trust: CARSI + RA
9. **CARSI** — static-CEC-copy guard fail-closed (IN REVIEW: finish the recertification-bypass fix the mini flagged).
10. **CARSI** — guard the reversed "approved by the IICRC" phrasing (`association-partnerships.md:201` + rule).
11. **CARSI** — fix the live-broken push-notification flow (prompt POSTs to a route that doesn't exist).
12. **RA** — signing fail-closed (IN REVIEW: resolve the metadata/batch exemption vs global-default decision).
13. **RA** — close the mixed-provenance citation leak (`retrieveForReasoning` chunks must not be "apply+cite").
14. **RA** — central fail-closed issuance gate (no ungrounded report leaves via PDF/portal/insurer-share/email).
15. **RA** — persist a grounding receipt (chunk IDs + edition/hash + citation membership on the report record).
16. **RA** — truthful `/api/health`: add the blind vars (`STRIPE_PRICE_MONTHLY`, `ABR_API_GUID`, `CREDENTIAL_ENCRYPTION_KEY`, `CRON_SECRET`, `SUPABASE_SERVICE_ROLE_KEY`) to `env-check`.
17. **RA** — enforce `TECHNICIAN_SEATS` (fail-closed seat cap) or stop selling it.
18. **RA** — strip "cryptographically/digitally signed" marketing copy until Ed25519 fully lands.
19. **RA** — rewrite acceptance fixtures to `§99.99` (genuinely invalid), not real citations.
20. **RA** — pricing-safety ENFORCE at issuance (block air-movers-on-active-mould priced scope + its download routes).

## Tier 3 — false-green / can't-prove-it fixes
21. **Unite-Group** — fix the command-centre "live (production)"/false-running page fiction (`jobs.ts:897`, `page.tsx:421/484`).
22. **Unite-Group** — cron-rot degraded-data alarms: the Life Coach `source:'error'` path must raise an alarm, not pass silently.
23. **Synthex** — fix the ContentCalendar drain receipt loss (persist the native platform post-id like the Post drain does).
24. **Synthex** — cap `generate_image` + `research_*` MCP spend + add a per-call cost/audit ledger (reconcile `riskClass:'draft'` vs real spend).
25. **Synthex** — reconcile the `bindLeadCapture` → `/api/leads` contract (stop silent lead loss) + wire one real caller.
26. **Disaster Recovery** — fix the event JSON-LD (`startDate`/`eventStatus`) + remove fabricated-PII defaults from `LeadCaptureForm.tsx`.
27. **CCW-CRM** — get CI type-check green (~39 implicit-any + `prisma generate` without `DATABASE_URL`).

## Tier 4 — hygiene / regression guards
28. **Disaster Recovery** — repo-wide `{n }` codemod-damage sweep (find other broken regex quantifiers) + a guard.
29. **RA** — negative/tamper test coverage across the evidence-signing modules (extend beyond `users`-only behavioural coverage).
30. **DR-NRPG** — a CI gate that fails the build on any new raw-Prisma tenant-model call outside the scoped path.

## Execution note
Cadence: 2-3 builds in flight (worktree-isolated), reviewed on the mini, opened as draft PRs. Priority
top-down; a task that turns out founder-gated on inspection is surfaced, not faked. ATO/HLE legal items
and all credential/DB/Stripe/IICRC-approval actions are NOT in this queue — they are Phill-only.

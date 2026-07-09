---
type: outcome
created: 2026-07-06
---

# Outcome — /nexus $2b-empire assessment (2026-07-06)

**What was done.** Phill asked whether an AI with free rein over the Mac Mini + Unite-Group Nexus could build the estate into the $2b company. Ran the nexus orchestrator: three read-only recon agents (product state, revenue evidence, automation health) + an independent Opus adversarial review of the synthesis. Assessment only — no state changed in any repo.

**Evidence (this session).**
- Product: `apps/web` is a single-tenant founder cockpit — no Stripe routes, no client portal (`apps/web/CLAUDE.md`; commit `6d22ea39` removed a false billing claim). 275 commits/14d, ~80% internal plumbing. Concierge OS at approved-spec Phase 0 (UNI-2170) behind gate RA-6815.
- Revenue: CCW is the only live paying subscriber (~$2,750/mo inc, `sub_1TXBVjGib5mMf28dQwKOlS4a`). Synthex retainer for CCW ($3,025/mo inc) already minted in Stripe 2026-05-16 — deposit Payment Link ($6,050) unsent; four draft invoices exist (`ccw-sow-2026-05-16.json`). RestoreAssist billing fully wired ($99/mo, live keys, restoreassist.app) — no paying subscribers found. CARSI checkout code-complete, no live keys locally.
- Automation: CI green (0 fails/40 runs) but output self-referential (150 skill dirs, 64 repeating board-minutes). RA-2989: 4 leaked credentials (LINEAR / PERPLEXITY / swarm-ANTHROPIC / PI_CEO_PASSWORD) live 10+ days. Hermes gateway erroring (exit 1). operator-jobs fail-closed.
- Plan: [[pathway-to-2b-2026-2028]] Q3-2026 milestone = $100K ARR; signed today ~$33K. [[master-plan-2b-by-2028-v3]] §7 forks still unratified.

**The call (adversary-corrected sequence).**
1. Rotate the 4 leaked credentials — strictly first, agent-executable, minutes of work, unbounded downside if skipped.
2. Activate the minted CCW retainer — Phill confirms deal state with Toby and sends the link. **CORRECTED 2026-07-06 (L6 gate):** the ARR effect is conditional — the SOW's `engagement.supersedes_note` says the retainer supersedes the existing $2,750/mo arrangement ("Phill must cancel the prior subscription… No double-billing"), while its `stripe_minted_2026_05_16.superseding_finding` says the live sub is a *different product* (CCW-CRM SaaS) that SOW v1.1 §14 keeps separate, and Phill must disambiguate. If they coexist: ARR ~$33K → ~$69K (~70% of Q3 milestone). If it supersedes: roughly ARR-neutral (+$3.3K/yr swap). Live-Stripe verification was attempted and denied by the permission classifier (production payment reads are gated) — figures rest on `ccw-sow-2026-05-16.json`, read first-hand this session.
3. Land-and-expand CCW into Concierge OS behind RA-6815 — this converts the platform work into the sellable product ([[unite-crm]] $5M line).
4. Redirect automation from self-referential to demand-generation (Synthex content engine at vetted-client intake + association wedge). Security/reliability work exempt from any freeze.
5. RestoreAssist = cheap demand probe only (billing-ready ≠ market-ready; run a demand test before pointing the fleet at it).

**Adversary flips accepted.** Bottleneck is demand/PMF, not "conversion"; RestoreAssist first-10-customers ≈ $12K ARR vs retainer ≈ $36K/yr from one action; "why the link is unsent" is unverified (deal state must be confirmed before sending); single-customer concentration (100% CCW) is the #1 base risk; "stop automation" restated as "stop self-referential automation, grow revenue/reliability automation."

**Still missing / next.** ATIA §7 ratification (blocks the hyper-growth flywheel); demand evidence for RestoreAssist; reason the retainer link is unsent. Approval required from Phill: send-or-hold on the retainer link after deal-state confirmation.

Full deliberation: session 2026-07-06 (nexus run). Related: [[nexus-agentic-operations-readiness-2026-06-28]], [[ccw]], [[exit-thesis]].

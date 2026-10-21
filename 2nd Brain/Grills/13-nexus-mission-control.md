---
type: grill
component: nexus-mission-control
sketch: ../Sketches/13-nexus-mission-control.md
status: resolved
created: 2026-07-27
---

# Grill transcript — nexus-mission-control

Provenance: the grill ran in plan mode across sessions; the durable state lived in
`~/.claude/plans/build-out-the-unite-group-clever-bunny.md`. Persisted 2026-07-27 with the
founder's closing decisions on Q6/Q7/Q9/Q12. Only Q4 and Q4a were recorded verbatim in the
session state; **every other answer is a paraphrase of the recorded decision and is labeled so.**

## Q1: What is the single decision Phill must be able to make in under 60 seconds from Mission Control that he cannot make reliably today?
**My recommendation:** "What is blocked on me right now, ranked by cost of waiting — and can I release it in one governed action?" — the cross-system synthesis is itself the 60-second problem.
**Phill's answer (paraphrase):** Release what is blocked on me. Row shape accepted.
**Resolution:** DECIDED — Mission Control is a **founder-decision queue with receipts**; CCW client-risk and $2B-trajectory are views derived from the queue, not separate surfaces.

## Q2: What admits an item to the queue — what makes something "blocked on Phill"?
**My recommendation:** a positive founder-authority allowlist — detect-the-bad-thing heuristics lose to adversarial review; positive proof wins.
**Phill's answer (paraphrase):** Founder-authority allowlist.
**Resolution:** DECIDED — admitted only if ALL of: (1) unblocker is founder-authority class (credential/secret · merge & prod deploy · DB migration · spend · external/client commitment · autonomy-flag flip · licence-critical approval); (2) ≥1 cited evidence row (source + age + link); (3) exactly one governed action Phill can take now; (4) currently stalled — no agent-actionable next step. Everything else is rejected silently with a "why not admitted" audit row.

## Q3: When Phill hits release, what actually happens?
**My recommendation:** narrow execute + escort the rest.
**Phill's answer (paraphrase):** Narrow in-app execution for ratified reversible actions; escorted handoff for dangerous actions.
**Resolution:** DECIDED — in-app execution only for the founder-ratified reversible allowlist (Linear state change · in-app approval-queue release · in-app feature flag). Everything dangerous is **escorted**: deep-link to the exact destination with context pre-filled. Receipt written either way (`decided_by=phill`, timestamp, evidence, dependent lanes notified). NEVER in-app: secrets · merge · migration · deploy · spend.

## Q4: "Operator-invoked" vs read latency — what is the cache policy?
**My recommendation:** invoke-time fan-out + last-known-good shown at its true age.
**Phill's answer (verbatim, as recorded in the session state):** *"operator surfaces must answer from the latest verified snapshot within 60 seconds; always show source and timestamp; label stale values; show unavailable rather than fabricate current data."*
**Resolution:** DECIDED — read-from-snapshot, never block on the network. `checkedAt` is unconditional; `verifiedAt` is nullable and a source with no successful verification says **never verified**. `stale` is a real value past its SLO. A verified fetch failure or hard expiry renders `unavailable`; expiry is a reason, not a fourth display state. No seed value may occupy the slot of a live one.

## Q4a: Per-item action affordance (founder, same turn)
**Phill's answer (verbatim, as recorded in the session state):** *"Per-item menu uses a compact three-dot control with read-only actions immediate and any change requiring a short confirmation with evidence, scope, and rollback."*
**Resolution:** DECIDED — one compact `⋯` menu per row; read-only actions fire immediately; every mutation opens a short confirm sheet showing EVIDENCE / SCOPE / ROLLBACK, and a mutating action without all three populated is a build-time failure. Composes with Q3: escorted actions show the same sheet, then hand off; the receipt is written on confirm either way.

## Q5: Cost-of-waiting — computed from evidence, or founder-declared per authority class?
**My recommendation:** computed — no second list to maintain, ordering cannot silently drift.
**Phill's answer (paraphrase):** Computed from cited evidence, visibly auditable.
**Resolution:** DECIDED — `cost_of_waiting = authority_class_weight × age_of_block × downstream_lane_count`; every input already exists in the cited evidence rows; **the arithmetic renders on the row** — auditable and arguable, never oracular.

## Q6: Second Brain + Pi-CEO adapters — both local-only, unreachable from Vercel. Bridge now, drop from slice 1, or honest unavailable?
**My recommendation:** honest `unavailable` chips now; any bridge goes through the existing `signals/ingest` seam later.
**Phill's answer (paraphrase):** Show honest unavailable until a governed bridge exists.
**Resolution:** DECIDED — both chips render `unavailable`; they show prior `verifiedAt` only if one exists, otherwise **never verified**, plus the latest `checkedAt`. No fabricated timestamp and no local-filesystem fallback. The governed bridge is a separate shaping job (RABBIT HOLE).

## Q7: Design register — daylight runtime default vs ratified Candy-Red glassmorphic canvas vs shipped Gun-Metal/green deck?
**My recommendation:** daylight — it is the runtime default and the May 2026 doctrine bans glassmorphism.
**Phill's answer (paraphrase):** Daylight stays.
**Resolution:** DECIDED — Mission Control ships on the daylight register; no new register, no glassmorphism on this surface.

## Q8: Disposition of the static `hermes/operator-gateway` surface (15 API handlers plus the 849-line page route — 16 route surfaces total — ~11k lib lines, no real data)?
**My recommendation:** quarantine — same class as Q4's never-fake-live rule.
**Phill's answer (paraphrase):** Quarantine behind a flag.
**Resolution:** DECIDED — flag it off and remove it from `FOUNDER_NAV_ITEMS` now; **deletion is a separate task** with its own salvage review, not bundled into this epic.

## Q9: Does the decision queue replace the deck home, or become its first section?
**My recommendation:** replace in place — UNI-2306's anti-duplicate-surface precedent.
**Phill's answer (paraphrase):** Replace the deck home.
**Resolution:** DECIDED — the queue becomes `/founder/command-centre` in place; existing redirects stay intact; no fourth dashboard.

## Q10: The $2B-by-30/06/2028 trajectory strip?
**My recommendation:** defer — no agreed model exists in the vault, and an invented trajectory is the worst possible uncited claim on a founder surface.
**Phill's answer (paraphrase):** Defer — omit the strip.
**Resolution:** DECIDED / RABBIT HOLE — slice 1 ships the queue and source bar with **no trajectory strip**; modelling the $2B path is its own shaping job, and the strip earns its place only once a cited model exists.

## Q11: Spoken read-out (founder constraint 3 — video-first accessibility)?
**My recommendation:** spoken top-three in slice 1 — deferred accessibility tends never to arrive.
**Phill's answer (paraphrase):** Yes — but in slice 1 only after the live voice path is verified.
**Resolution:** DECIDED, conditional — the ~60-second spoken top-three enters slice-1 scope **only once the Margot ElevenLabs path is proven against the live system** (its availability is currently asserted from a memory note, not verified — Rule 12). If the path is dead or mesh-only, Q11 is re-costed as its own slice. Verification is the gate, not a parallel task.

## Q12: Notification policy under constraint 5 (silent-on-clean; only 🔴/🚨 ping Telegram) — when may the queue reach out vs wait to be invoked?
**My recommendation:** operator-invoked stays the default; outbound only for deterministic critical thresholds under an explicit sensing charter.
**Phill's answer (paraphrase):** Critical threshold pings only, under the governed scout contract.
**Resolution:** DECIDED — the governed scout contract, in full:
- **Charter:** sensing is permitted only for a chartered founder decision, client/revenue outcome, or material risk. Every rule declares its approved fields, source owner, steward, cadence, retention, budget, expiry and removal condition.
- **Scopes (closed list):** CRM client/ticket/decision/health allowlist · Linear identity/state/priority/owner/blocker/timestamps · GitHub PR/check/release metadata · infrastructure deployment/health metadata · Stripe/Xero aggregates without PII · approved Brain/Pi-CEO page IDs and Board outputs.
- **Transport:** signed webhooks / existing integration tables preferred; local sources use a one-way signed allowlisted bridge or remain unavailable; never local exec or raw screens. Collectors never hold service-role. Only the trusted server-side ingest/snapshot writer may use it after signed machine authentication; never a browser, agent, collector or local bridge.
- **Cadence:** event-driven, plus 15m CCW/production · hourly delivery · daily 07:00 AEST finance/strategy.
- **Compute & cost:** deterministic collection with no model; only changed, deduped critical candidates may use low-cost reasoning. AUD-cent daily/monthly ledgers reset at 00:00 Australia/Brisbane and day 1; throttle at A$4/A$80, pause before the next call at A$5/A$100, whichever hits first; reserve estimated cost before calls and reconcile delayed billing.
- **Accountability:** Phill accountable · Margot steward · each adapter/rule names a source owner.
- **Pause:** independent global and per-source pause stops new collection/events/model calls, cancels queued analysis, preserves the snapshot, and reads back within 60 seconds; auto-pause on budget, credential anomaly, or three verification failures.
- **Freshness:** CCW/production 15m · delivery 1h · finance/wiki 24h. Within SLO = fresh; past SLO = stale; a verified fetch failure or hard expiry 2h/24h/7d = unavailable. `checkedAt` is always present; prior `verifiedAt` is retained only if it exists, otherwise render never verified. Expired is a reason, not a display state.
- **Red thresholds (deterministic only):** CCW P0/P1 · first response >30m · explicit churn risk · failed prod deploy · repeated prod-health failure · security/credential anomaly · budget exhaustion · critical source unavailable two windows.
- **Dedup:** fingerprint source+entity_type+entity_id+rule_id+rule_version+threshold_window; one incident until reset; 6h cooldown; re-alert only on severity or material evidence change; one resolution; enforce with a uniqueness test.
- **Routing:** red → Phill, Margot and the source owner with source/time/evidence/scope/next action/deep link; amber stays in Mission Control and the 07:00 brief; unresolved red after 30m escalates to Board. **No alert grants execution authority.**

---

## PROCESS CORRECTIONS

1. **Bundling (founder, mid-grill — verbatim in the session state):** *"one question at a time. Ask Q5 only and hold Q6-Q8 until it is decided. Preserve plan mode; no file changes."* Q7/Q8/Q10/Q11 had been bundled into one call and Q5/Q6/Q9/Q12 self-resolved from evidence. Grill hard rule 1 was reinstated for the remainder; self-resolution from evidence applies only to questions grep can genuinely answer — never to design or priority calls, which are Phill's.
2. **`cc_decisions` misread (corrected this pass):** `cc_decisions` records a **verdict, not execution state** — it cannot represent "decided-but-not-done". Execution state lives in receipts / `cc_tasks` + `cc_task_events`. Any earlier text implying `cc_decisions` could carry that view was wrong and is not carried into the pitch.
3. **Risk-register reclassification (corrected this pass):** *write-then-confirm* and a *dead-man's switch* are **risk-register ideas requiring separate approval, not spine commitments**. The pitch carries them only as risk-register entries.

---

## Final state

**Decided:** Q1 decision-queue-with-receipts · Q2 founder-authority allowlist · Q3 narrow execute + escorted handoff · Q4 verified snapshot ≤60s with source/timestamp, explicit stale, unavailable-not-fabricated · Q4a compact ⋯ menu with evidence/scope/rollback confirm · Q5 computed, visibly auditable cost-of-waiting · Q6 honest unavailable until a governed bridge · Q7 daylight stays · Q8 operator-gateway quarantined behind a flag · Q9 replaces the deck home · Q10 trajectory strip omitted · Q11 spoken top-three gated on verified voice path · Q12 governed scout contract · plus the mandatory sequencing rule (immutable snapshot binding + pre-mutation revalidation, see pitch).

**Rabbit holes (to be revisited):**
- $2B trajectory model — own shaping job (Q10)
- Governed bridge for Second Brain / Pi-CEO through the `signals/ingest` seam (Q6)
- Operator-gateway deletion + salvage review (Q8)
- Live voice path verification outcome (Q11)

**No-gos (explicitly excluded):** per the sketch NO-GOS — no telemetry/presence/productivity scoring outside the scout charter · no raw screens, private content or hours-worked evidence · no local-FS reads or `execFile` from Vercel · no uncited claim or fabricated value · no new agent execution authority · no fourth dashboard · no service-role credential in collectors · no `apps/empire` work · no PII in aggregates · no auto-created Linear epic.

**Appetite (Shape Up time budget):** 2w

**Next step:** promoted to `../Pitches/13-nexus-mission-control.md` — Linear epic **TBD, deliberately not created**.

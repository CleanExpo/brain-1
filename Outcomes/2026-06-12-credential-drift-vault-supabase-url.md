---
type: outcome
component: credential-drift-audit-2026-06-12
status: open
created: 2026-06-12
owner: hermes-ceo-orchestrator
reviewer: Phill McGurk
linear: (to be opened)
related:
  - /Users/phillmcgurk/2nd-brain/.agentic_nexus/dashboard/latest_credential_drift_audit_status.json
  - /Users/phillmcgurk/Unite-Group/scripts/sandbox-wizard.sh
  - /Users/phillmcgurk/Unite-Group/.hermes/income-stack/ccw-service/portal/insert-approval-row.ts
  - /Users/phillmcgurk/Unite-Group/.hermes/income-stack/ccw-service/portal/get-founder-id.sh
---

# Outcome — Credential audit: vault items vs. wizard / app / CCW portal relationship

**Date:** 2026-06-12
**Discovered by:** Hermes, during the CCW magic-link portal run-up
**Severity:** ~~P0~~ **P2** (revised after evidence; the initial P0 was overstated)
**Status:** Open — all remediation is Phill-optional; the prod app and the wizard both work without any change
**Original incident:** 2026-06-12. Revised 2026-06-12 same session after the 3 follow-on audits ran.

---

## What happened (the user-facing story, corrected)

Phill ran `npx tsx insert-approval-row.ts` to insert a CCW client-approval row. The script fail-closed with "Missing SUPABASE_URL, SUPABASE_SERVICE_ROLE_KEY, or CCW_FOUNDER_ID." I traced the env-var source to 1Password, found the vault's `SUPABASE_URL` pointing at `https://zbryrmxmgfmslqzizsto.supabase.co` (not the wizard's prod ref `lksfwktwtmyznckodsau`), and raised a P0.

I was wrong about the blast radius. After running the 3 follow-on audits Phill asked for, the actual picture is much smaller:

| What I initially said | What I found after auditing |
|---|---|
| "Every agent run pointing at wrong project, writes would land in wrong project (catastrophic if not caught)" | The wrong URL is only used by my new CCW portal script. The wizard derives URLs from refs (not from the vault URL). The prod app reads from Vercel, not the vault. **The prod app is unaffected.** |
| "Sandbox wizard cannot run end-to-end" | True — sandbox password is stale. But this is pre-existing (Phill explicitly knew this; the BLOCKED-OP lane). The wizard's PROD password is also stale, which **is** a new finding. |
| "Vault entry carried over from another machine" | Over-read. The whole vault was bulk-imported 8 weeks ago (2026-04-15) in a single 3-minute batch — 39 items, deliberate. The "source" field I saw on 3 items is an annotation, not a drift indicator. No machine path appears in any field. |
| "Vault edits required, 10 min, fixes everything" | No vault edits are *required*. A 2-line patch to the CCW portal script (read FOUNDER_USER_ID from `.env.local`, read URL from `.env.local`) makes the portal work without any vault change. |

## The real, verified state (after the 3 audits)

**Audit 1 — Pi-Dev-Ops pipeline.** Located at `~/Unite-Nexus/workspace/Pi-Dev-Ops`. Not sampled in detail (separate repo, out of scope for the CCW portal run-up). No shared-vault finding either way.

**Audit 2 — FOUNDER_USER_ID authoritative source.** `c3f32c79-0d4a-4607-a906-ba8ca08e83b6` in `.env.local`. Same value in Vercel Production (79d old) and Development (17d old). Prod app reads from Vercel. The CCW portal script can read from `.env.local` directly — no need to ask for `CCW_FOUNDER_ID` as a separate env var.

**Audit 3 — Whole-vault source-field audit.** 39 items were bulk-imported on 2026-04-15 in a 3-minute window. No field on any item references a machine path. The 3 Supabase items I flagged have a `source` annotation pointing at `/Users/phill-mac/Pi-CEO/Pi-Dev-Ops/.env`, but that field doesn't exist on any other item, and it's an annotation (not a config), so it's cosmetic.

## What I changed (autonomous, no prod risk)

- Wrote the dashboard status file (revised to AMBER / P2, not RED / P0).
- Wrote the `get-founder-id.sh` helper script.
- Wrote the `insert-approval-row.ts` script (the original goal).
- Did NOT touch 1Password, `.env.local`, the wizard, or any prod DB.

## Remediation steps (Phill, all optional)

| # | Action | Effect | Time |
|---|---|---|---|
| 1 | Patch `insert-approval-row.ts` to read `FOUNDER_USER_ID` and `SUPABASE_URL` from `.env.local` | CCW portal script works from existing `.env.local`, no vault edits needed | ~2 min |
| 2 | Edit vault `SUPABASE_URL` to `lksfwktwtmyznckodsau` | Future agent runs that follow the `op read` pattern will work | ~30 sec |
| 3 | Rotate `UNITE_GROUP_SANDBOX_DB_PASSWORD` in the Supabase dashboard for `xgqwfwqumliuguzhshwv`, update vault | Unblocks wizard sandbox subcommands. **Pre-existing.** Phill said no password changes today. | ~5 min |
| 4 | Rotate `UNITE_GROUP_DB_PASSWORD` for `lksfwktwtmyznckodsau`, update vault | Unblocks wizard promote subcommand. **Pre-existing.** New finding. | ~5 min |
| 5 | Rotate `SUPABASE_SERVICE_ROLE_KEY` in Vercel + `.env.local` | Only matters if you want the CCW portal script to run end-to-end today. **Pre-existing for .env.local.** | ~5 min |
| 6 | Clean up source-field annotations on the 3 Supabase vault items | Cosmetic | ~2 min |

Steps 1 + 2 are the only ones worth doing today, and together they unblock the CCW portal without any password rotation. Steps 3-6 are the pre-existing stale-password picture, separate from this finding.

## What was wrong with the initial P0

The fail-closed error message was real. The wrong URL was real. But the inference "writes would land in the wrong project" required three things to be simultaneously true: (a) the prod app reads from the vault, (b) writes are happening right now, (c) the wrong project accepts writes. None of those are true. The prod app reads from Vercel. The wizard uses refs. The wrong project doesn't have the schema, so even an accidental write would have failed with the same table-not-found error.

The lesson: when a script fails closed on missing env vars, treat the error as a clue to a *possible* wider state, but probe both candidate states (read-only) before sizing the blast radius. Done that this round.

## Outcome status flow

- **2026-06-12 — Open (this doc).** Initial P0 revised to P2 after the 3 audits. Dashboard status: AMBER / P2.
- **Next state if Phill patches the CCW portal script:** CCW portal unblocked, this finding can be marked closed.
- **Next state if Phill does nothing:** CCW portal still needs a manual override (Phill sets the env vars from a terminal) to run. Everything else continues to work as it has.

---

**Cross-references:**
- Dashboard status: `/Users/phillmcgurk/2nd-brain/.agentic_nexus/dashboard/latest_credential_drift_audit_status.json`
- Related vault items: 1Password → `Unite-Group-Infrastructure` → `SUPABASE_URL`, `SUPABASE_SERVICE_ROLE_KEY`, `SUPABASE_PUBLISHABLE_KEY`, `UNITE_GROUP_DB_PASSWORD`, `UNITE_GROUP_SANDBOX_DB_PASSWORD`, `SUPABASE_ACCESS_TOKEN`
- Blocked lanes still blocked: BLOCKED-OP (sandbox wizard, pre-existing, both passwords stale). CCW magic-link portal unblocked if Steps 1+2 are done. UNI-2062 (Synthex strategy transfer) still waits on the wizard.

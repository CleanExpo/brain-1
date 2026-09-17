---
type: outcome
component: founder-decision-docs-and-harness-layers
status: shipped
created: 2026-09-17
---

# Founder decision docs, Reticle Done gate, and the daily skill-watch job (17/09/2026)

## What was done

- **Six founder decisions** were queued as AQ-011 to AQ-016 in `Decisions/approvals_queue.md`, each with its own doc:
  - [[2026-09-17-carsi-pathways-copy]]
  - [[2026-09-17-impeccable-upgrade]]
  - [[2026-09-17-memory-index-compaction]]
  - [[2026-09-17-reticle-auto-trigger]]
  - [[2026-09-17-android-keystore-password]]
  - [[2026-09-17-carsi-prs-ready-to-merge]]
- **Two system guides** were added and listed under "Quality" in `Wiki/index.md`: [[reticle-verify]] and [[skill-watch]].
- **Reticle on CARSI:** PR #821 is open as a draft.
  - Release gate PASS at `db6016ae`.
  - Cursor review: round 1 FAIL, round 2 PASS.
  - Follow-ups are tracked in issue #820.
- **skill-watch:** LaunchAgent `com.unite.skill-watch` runs daily at 06:17. It was proved through `launchctl kickstart`: 3 runs, last exit 0, and the model review completed.
- **CARSI compliance-check branch** `fix/iicrc-guard-gaps-20260917`:
  - `497ae906` fixed the round-4 findings.
  - `88a47405` renumbered the founder-queue row to 24.
  - Round-5 Cursor review FAILED (2 P1s, both over-blocking true copy); back with the builder.

## Evidence paths

- **Daily report:** `Outcomes/skill-watch/2026-09-17-skill-watch.md` (a copy of `~/.local/state/skill-watch/2026-09-17.md`)
- **Reviewer reports** (disposable review worktrees):
  - `~/CARSI-review-db6016ae/reviewer-report.json` (PASS)
  - `~/CARSI-review-a1f9569c/reviewer-report.json` (FAIL, round 4)

## Still missing

- **Founder answers:** AQ-011 to AQ-016.
- **Compliance branch:** a builder fix for the round-5 P1s, a round-6 review, then the receipt, push and draft PR.
- **CI:** `github-advanced-security` fails because the account has no Copilot licence. It is not a code finding.

## Cleanup (17/09/2026)

- **AQ-016 is done:** Phill merged #817, #819 and #821.
- **Removed 13 worktrees:**
  - the 10 disposable CARSI review worktrees;
  - the 3 merged ones. Their HEADs matched the merged PR heads exactly.
- **Failed-review reports** are archived to `~/.local/state/carsi-review-archive/`.
- **Stopped:** the dev server (port 3917) and the Reticle service (port 4400).

## CARSI local-branch triage (17/09/2026, read-only, nothing deleted)

82 local branches hold commits that are on no remote branch. The scripts and full output are in the session
scratchpad (`branch_triage.py`, `branch_triage2.py`).

- **61 are safe to delete.** Each branch's tip is exactly the head of a merged PR. One more branch is behind its merged head.
- **4 have commits after the merge.** None of them matters now:
  - the `llms.txt` licence fix is already on main;
  - the CCW "bring a laptop" email line is stale, because the roadshows ran 22–31 July;
  - the other two are old CI/a11y tweaks.
- **16 never had a PR:**
  - **Licence fixes are covered.** GP-498 and the CEC fail-closed fix are on main. #638 was solved on main another way: CEC hours now come only from the approvals registry.
  - **Stripe checkout hardening, 24/07: stopped on purpose, not lost.** It lives on `fix/checkout-stripe-timeout-20260724`, `codex/carsi-checkout-release-20260724` and `pilot/carsi-checkout504-20260723`.
    - **What it was meant to add:** a client timeout, no in-process retries, an end-to-end deadline and a durable dedup record.
    - **Why it stopped:** three cross-vendor review rounds kept finding deeper defects in the dedup layer. See memory `nexus-portfolio-build-pilot-20260723`. The ruling on record: the 504 fix is separable, and dedup needs its own scope.
    - **Waiting on founder calls:**
      - dedup behaviour when its store is down (fail-open or fail-closed);
      - the repurchase policy;
      - the real DigitalOcean and Cloudflare gateway timeouts.
    - **Since then:** #812 (merged 13/09) fixed guest lockout and duplicate course charges.
    - **Checked 17/09:** main's `stripe.ts` still has no timeout, and no open issue reports checkout 504s.
    - **Next:** do not revive these branches. Reopen the 504 part only if 504s are seen again.
  - **Unshipped work, needs a decision:**
    - the Turnstile skip announcement (RA-4190);
    - front-desk voice server phase 3 (flag-off);
    - GYB courses N3–N6;
    - media manifests for 37 courses;
    - course-finalisation guards;
    - the course-completion audit docs;
    - the migration-runner DIRECT_URL work (its PR #328 was closed).
  - **Active today:** `feat/owners-corner-0917a` (another session) and `fix/iicrc-guard-gaps-20260917`.

## Direct-to-main commits (17/09/2026)

- **What:** Rana pushed 10 commits straight to CARSI `main` (`508bdcdb..79b4d21b`, the admin "command board"). It is 1,313 lines added and 753 removed, across 11 files.
- **No PR:** GitHub's commit→pulls API returns no PR for them.
- **CI:** green on `79b4d21b`.
- **Why it matters:** `main` deploys to production on push, so this is evidence for DECISIONS #10 (the merge lane).

## Stripe prep (17/09/2026)

- **The script:** `scratchpad/carsi_stripe.py`.
  - It reads the key from 1Password Carsi → Stripe → `secret-key` and never prints it.
  - By default it only reads.
  - It creates the yearly Price only with `--create-yearly`, and never duplicates one.
- **Controls:**
  - With the placeholder in 1Password, it refused with exit 1.
  - With the Synthex key, it refused with "REFUSING: account name 'Synthex' is not CARSI", exit 1.

## Next action

Round 6 review of the compliance branch, once the builder fixes the round-5 findings and brings in the latest `main`.

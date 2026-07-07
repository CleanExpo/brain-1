---
type: spec
component: nightly-autonomous-run
status: armed
created: 2026-07-06
---

# Arming Runbook — the exact steps to unlock the safe recurring nightly

## STATUS 2026-07-07 (PM) — WRITE RUNNER ARMED (founder-authorized "100% without-human-in-the-loop")
Step 3 complete. `ai.nightshift.work` LaunchAgent (02:30) runs
`~/.claude/night-shift/run-work.sh` → deterministic payload executor
(`lib/apply_payload.py`): drift-guard → branch → PUT → draft PR. No model in the
write path (classifier vetoed unattended agentic claude -p — deterministic-only is
the accepted design). Proven live: UG draft PRs #671 (CI green on patched workflow)
+ #672. Token re-verified: write 201 both repos, admin 403, Workflows perm OK.
Full record: `../../Outcomes/2026-07-07-nightshift-write-runner-armed.md`.

## STATUS 2026-07-07 — permanent infra VERIFIED end-to-end (all 6 tested)
1. Headless 1Password: `~/.zshenv` → op runs as SERVICE_ACCOUNT, no biometric. ✓ fresh-shell tested.
2. All operational GitHub tokens consolidated into Unite-Group-Infrastructure (0 left in
   Employee/Personal). ✓ SA reads them headless.
3. Nightshift token = `op://Unite-Group-Infrastructure/yggts5gc.../token`. ✓ write both
   repos, admin DENIED (read+delete). Runner commits via GitHub REST API, not git-push.
4. Branch protection live (review=1, force-push/delete blocked, admin-bypass so founder
   merges solo). ✓
5. Scheduled runner `ai.nightshift.checks` (02:00 nightly) → deterministic capture +
   Claude summary → honest report. ✓ produces real facts, not "still running".
6. Two draft PRs shipped through the safe pipeline: RestoreAssist #1842 (CI cache, CI
   green) + #1844 (prisma pretype-check). ✓
Recipe + gotchas: memory [[nightshift_autonomous_run]]. Owed cleanup: revoke ~9 duplicate
CleanExpo tokens (canonical = yggts5gc) — founder decision, don't auto-revoke.


Two safety systems (the Opus adversary review AND the estate permission classifier)
blocked me from arming this autonomously — correctly, because it's high-severity and
irreversible-in-effect. These are the exact actions; each needs your explicit go or your
own hands. Nothing here should be inferred from a one-word instruction.

## Step 1 — ✅ DONE 2026-07-06 (founder-authorized "run step 1")
Applied to RestoreAssist + Unite-Group `main`: PR-review=1, admins-bypass=true (Phill
still merges solo), force-push blocked, deletion blocked. Verified via read-back.

## Step 1 (record) — Branch protection on `main` (server-side guard that makes the deny-rules real)

Run these (you have admin; they're reversible via the GitHub UI → Settings → Branches):

```bash
for r in CleanExpo/RestoreAssist CleanExpo/Unite-Group; do
  gh api -X PUT repos/$r/branches/main/protection \
    -H "Accept: application/vnd.github+json" \
    -f "required_status_checks=null" \
    -F "enforce_admins=false" \
    -f "required_pull_request_reviews[required_approving_review_count]=1" \
    -F "required_pull_request_reviews[dismiss_stale_reviews]=true" \
    -f "restrictions=null" \
    -F "allow_force_pushes=false" -F "allow_deletions=false"
done
```

- `enforce_admins=false` means **you still merge your own PRs solo** — admins bypass the
  review requirement. It only blocks a **non-admin** identity from merging.
- Blocks force-push + deletion of `main` (the two catastrophic bot actions).
- **Watch:** if a non-admin auto-merger currently merges your PRs, this will block it.
  That's the intended effect (unattended merges are what we're preventing), but confirm
  it doesn't break a flow you rely on.
- Partner/shared repos (CCW, CARSI, Synthex) are **deliberately excluded** — changing
  their merge rules needs Toby/Duncan/Rana looped in first.

## Step 2 — ✅ TOKEN WRITES (2026-07-06 late) but ⚠️ HAS ADMIN — fix before unattended arming
Regenerated token now writes both repos + has Workflows perm (verified via PUT /contents +
a live workflow-file probe). Stored in 1Password item **yi4fmgxh** (NOT the old 37a5qf4a);
`.env` `NIGHTSHIFT_GH_TOKEN_OP` rewired to it. **First real PR shipped: draft #1842**
(RestoreAssist CI pnpm-cache), diff verified, converted to draft.
**BUT the token has Administration granted** → with branch-protection `enforce_admins=false`,
an admin-capable token could bypass the review gate and merge. **Before arming the UNATTENDED
runner: edit token → Administration → No access.** (Attended shipping is safe — the operator
gates merges.) Old blocker record below.

## Step 2 (old) — TOKEN WAS READ-ONLY, needed a permission fix
Fine-grained PAT created + stored in 1Password (Employee vault, item `37a5qf4a…`),
readable headlessly via `op read "$NIGHTSHIFT_GH_TOKEN_OP"`. But a write probe
(create-blob) returns **403 "Resource not accessible"** — Contents was left at
**Read-only**. It authenticates + reads + is correctly admin-denied, but **cannot push**.

**Fix (github.com → Settings → Developer settings → Fine-grained tokens → the
`nightshift-bot` token → Edit):** set **Contents → Read and write** and **Pull requests
→ Read and write**, confirm **RestoreAssist + Unite-Group** are in the repo selection,
Save. (Token value unchanged — no re-store needed.) Verify: a create-blob probe returns
a sha instead of 403. THEN the runner can push feature branches + open PRs.

## Step 2 (record) — A non-admin identity for the bot (the piece only you can create)

The nightly must run as an identity that can push branches + open PRs but **cannot
merge**. On github.com this can't be a CLI action — pick one:
- **Fine-grained PAT** (github.com → Settings → Developer settings → Fine-grained tokens):
  scope to the 5 repos, permissions **Contents: Read/Write** + **Pull requests: Read/Write**,
  **nothing else** (no Administration). Store it in `~/.hermes/.env` as `NIGHTSHIFT_GH_TOKEN`.
- **or a machine-user** collaborator with **Write** (not Admin) on the repos.

With Step 1's review requirement + this non-admin identity, the bot is *structurally*
unable to merge — the real unlock the adversary demanded.

## Step 3 — I wire and arm the runner (after 1 + 2 exist)

Once the token is in `~/.hermes/.env`, I build the runner to use it (not your admin
creds), scope code-push to the branch-protected repos only, keep the read-only
intelligence run on the rest, and arm the schedule. The tool-boundary shims
(`safety-shims/`) ride along as defence-in-depth.

## Until then
The **read-only intelligence run is already safe and delivering** (see
`../../Outcomes/2026-07-06-intelligence-backlog.md`). Only the code-push half is gated on
Steps 1–2.

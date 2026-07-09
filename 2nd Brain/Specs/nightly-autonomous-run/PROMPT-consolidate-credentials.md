---
type: spec
component: credential-consolidation
status: ready
created: 2026-07-07
---

# Prompt — consolidate all credentials into Unite-Group-Infrastructure

Paste this to Claude to run the consolidation (now, and any time new tokens appear).

---

**Task:** Every GitHub Personal Access Token in my 1Password **Employee** and **Personal**
vaults must live in the **Unite-Group-Infrastructure** vault instead — that is the single
credential home for my whole estate ("everything runs through Unite-Group"). The
`nexus-audit` service account can read Unite-Group-Infrastructure headlessly (no biometric),
so consolidating there is what makes automation prompt-free.

**Do this:**
1. Run `~/.claude/night-shift/move-gh-tokens.sh`. It discovers every GitHub item still in
   Employee/Personal and moves each into Unite-Group-Infrastructure via `op item move`
   (the secret value is never read or passed as an argument — no leak). I approve the
   1Password desktop prompt(s) as they appear.
2. After the moves, re-point any `op://Employee/...` reference to the new vault. For the
   nightshift bot token specifically: find it via
   `op item get <id> --vault Unite-Group-Infrastructure` and update
   `NIGHTSHIFT_GH_TOKEN_OP` in `~/.hermes/.env` to `op://Unite-Group-Infrastructure/<id>/<field>`.
3. Verify fully headless: `op read "$NIGHTSHIFT_GH_TOKEN_OP"` succeeds with the service
   account set and **no biometric prompt**. Report each token moved + the verified read.

**Rules:** never print or store a token value; use `op item move` (reference-only) not
copy-create; leave the two existing Unite-Group-Infrastructure GitHub secrets
(GITHUB_TOKEN, GITHUB_REPO) alone. The Carsi-vault "GitHub" item stays (project-scoped,
already service-account-accessible) unless I say otherwise.

---

## Inventory (verified 2026-07-07)
- **10 to move** from Employee: ids 37a5qf4a, 45ncbmqr, 6nsc4bwq, fk3uekqo, bxwh4m4v,
  quz7ndkj, kna6wjnb, kr5hes6v, **yi4fmgxh (the live nightshift-bot token)**, ldpft7dm.
- Already correct in Unite-Group-Infrastructure: GITHUB_TOKEN, GITHUB_REPO.
- Project-scoped, leave: Carsi/GitHub (kz6wzvyr).

## Why this is the estate's setup
The `nexus-audit` service account is scoped to project + infra vaults (Carsi,
RestoreAssist, Unite-Group-Infrastructure, …) but NOT the personal Employee vault. Any
secret an agent must read headlessly has to sit in a service-account-accessible vault —
Unite-Group-Infrastructure is the canonical one. Headless op is already wired via
`~/.zshenv` (maps `OP_SERVICE_ACCOUNT_TOKEN_NEXUS_AUDIT` → the standard `OP_SERVICE_ACCOUNT_TOKEN`).

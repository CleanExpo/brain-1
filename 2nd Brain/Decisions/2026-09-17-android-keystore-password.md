---
type: decision
component: android-keystore-password
status: pending-founder
created: 2026-09-17
queue: AQ-015
---

# RestoreAssist Android signing password is stored in plain text

**Recommendation: rotate it and move it to 1Password this week.**

## What was found

- **Where:** `~/.claude/skills/restoreassist-app-store-phase/SKILL.md`, in its "Android Signing"
  table, stores the Android signing keystore password in plain text. A review agent spotted it on
  17/09/2026. Nobody has copied the value anywhere else.
- **Why it matters:** anyone who can read that file and get the keystore can sign an app update
  as RestoreAssist.
- **How far it spreads:** skills in `~/.claude` travel between machines, so the password may be
  on more than one machine.

## Steps (only you can do 1–3)

1. Create a new upload key or keystore password, following Google Play's upload key reset
   process if the app is already published.
2. Save it in 1Password (vault of your choice), for example as item `RestoreAssist Android keystore`.
3. Update wherever the build reads it (EAS or CI secrets).
4. Then an agent removes the value from the SKILL.md and puts the 1Password item name there
   instead ([[credential-custody]]).

**To answer:** reply `AQ-015: rotated` once steps 1–3 are done, and step 4 follows the same day.

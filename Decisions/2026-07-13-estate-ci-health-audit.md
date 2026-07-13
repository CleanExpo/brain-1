# Estate CI-Health Audit — 2026-07-13

Read-only audit of active CleanExpo product repos, triggered by the RestoreAssist CI failure (ungated main + corrupted lockfile + Dependabot major-flood let red PRs merge). **The RA problem is estate-wide.**

## Findings — merge gates on `main`
| Repo | Merge gate | Open PRs | Dependabot | Verdict |
|---|---|---|---|---|
| **NEXUS** | ❌ none at all | **8** | **8** | 🔴 worst — flood + zero protection (RA's exact situation) |
| **CARSI** | ⚠️ protection exists, **0 required checks** | 0 | 0 | 🟠 ungated |
| **Synthex** | ⚠️ 0 required checks | 0 | 0 | 🟠 ungated |
| **ATO** | ⚠️ 0 required checks | 0 | 0 | 🟠 ungated |
| **Disaster-Recovery** | ⚠️ 0 required checks | 0 | 0 | 🟠 ungated |
| **DR-NRPG** | ⚠️ 0 required checks | 1 | 0 | 🟠 ungated |
| **CCW-CRM** | ⚠️ 0 required checks | 2 | 0 | 🟠 ungated |
| ITR-Button | ❌ none | 0 | 0 | ungated, low-activity |
| **Unite-Group** | ✅ 12 checks, **reviews=1**, enforce_admins | 0 | 0 | 🟢 gated — but reviews=1 = solo-account dead-end risk |
| **Pi-Dev-Ops** | ✅ 3 checks, reviews=0 | 0 | 0 | 🟢 correctly gated |
| **RestoreAssist** | ✅ 3 checks, reviews=0, enforce_admins | 0 | 0 | 🟢 FIXED 2026-07-13 (#1931/#1932 + gate enabled) |

## The pattern
6 active product repos + NEXUS have **no enforced test gate** → red/untested PRs can merge to all of them, exactly like RA before today. "Protection exists but 0 required checks" is a false-safety state — it looks protected in the UI but blocks nothing. Only Pi-Dev-Ops (and now RA) are gated the right way (`reviews=0`). Unite-Group is gated but `reviews=1` risks the same solo-`CleanExpo`-account dead-end RA hit (can't self-approve; CodeRabbit rate-limits).

## Fix template (the proven RA playbook, per repo — founder-gated)
1. **Verify main is GREEN first** (a red main + a new required check = all merges blocked). Fix main if red.
2. **Find the repo's real CI check names** (`gh pr checks` on a recent PR, or the workflow job names) — they differ per repo.
3. **Enable protection:** `gh api -X PUT repos/CleanExpo/<repo>/branches/main/protection` requiring those checks, `required_pull_request_reviews:null` (**reviews=0 — NEVER 1**, per [[restoreassist-ci-merge-gates]]), `enforce_admins:true`, `required_conversation_resolution:true`.
4. **Flood repos:** add the Dependabot `ignore semver-major` rule (RA #1931 pattern) + close stale major PRs.
5. Verify read-back. NB `allow_force_pushes:false` may not apply via the API (GitHub quirk on RA) → UI toggle.

## ✅ GATES ENABLED 2026-07-13 (founder-authorized)
All 6 public revenue repos now gated (verified read-back; `reviews=0`, `enforce_admins=true`, `conversation_resolution=true`):
| Repo | Required checks |
|---|---|
| CARSI | `Build Check`, `Frontend Tests` |
| Synthex | `Build`, `Lint` |
| Disaster-Recovery | `ci / build`, `ci / test` |
| DR-NRPG | `Build Check`, `E2E Tests (chromium)` |
| CCW-CRM | `CI Summary`, `Frontend Tests` |
| ATO | `Typecheck & Lint` (minimal — its E2E/tests are RED, need repair before a stronger gate) |

**NEXUS: NOT gated** — it's PRIVATE on a free plan (branch protection = Pro-only); founder declined make-public 2026-07-13. Its 8 breaking-major Dependabot PRs were CLOSED (founder-authorized) to protect an ungateable repo. Gate NEXUS later only if it goes Pro or public.
**Follow-ups:** ATO E2E/tests are broken (repair before strengthening its gate); several repos' `gitleaks` check FAILS on PRs (config/license — fix so it can become a required check); Unite-Group `reviews=1→0` still recommended.

## Priority
🔴 **NEXUS** (flood + zero protection) → revenue repos (CARSI, Synthex, DR, CCW-CRM, ATO, DR-NRPG) → fix Unite-Group `reviews=1→0`. See [[restoreassist-ci-merge-gates]] for the full RA reference.

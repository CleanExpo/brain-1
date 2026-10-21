---
type: wiki
name: dev-docs-currency
description: Are the in-flight tasks built on current vendor docs? One verdict per task, each tied to a dated snapshot under Research/dev-docs/.
updated: 2026-10-21
---

# Developer-docs currency check

Snapshot set: `Research/dev-docs/2026-10-21/` (`manifest.json` lists every vendor fetch).
Verdicts: **MATCH** (our work agrees with today's docs) · **DRIFT** (it does not; action routed to the owning branch) · **UNPROVEN** (not checked live).
Spec: `~/.local/state/gs/projects/2nd-brain/spm/2026-10-21-dev-docs-currency/spec.md`.
Companion: [[vendor-docs/index]] holds the per-vendor "what changed" digests; this page holds per-task verdicts.

## Vendor docs indexes (llms.txt), fetched 21/10/2026

Fetched 10/11: anthropic, claude-code, openai-platform, openai-codex, cursor, xai, minimax, hermes, openrouter, gemini.
DeepSeek serves HTML only (recorded `not_llms_txt`, nothing stored as good). Tool: PDO `scripts/llm_docs_sync.py`
from unmerged branch `feat/mission-control-llm-docs` (cbd738a4), run unchanged.

## Ollama removal stage 1 (PDO #934, merged) — Margot free OpenRouter ladder

- **MATCH.** Both ladder IDs are live and $0 on OpenRouter `/api/v1/models` (468 models, fetched 21/10):
  `nvidia/nemotron-3-super-120b-a12b:free` (context 262,144) and `minimax/minimax-m3.1-flash:free` (context 1,000,000);
  neither carries an expiration field. Code: `app/server/provider_margot_casual.py:50-51` on PDO main, same order.
- **Limit to know:** every `:free` model is 20 requests/min. Daily cap is 50/day if the account's all-time credit
  purchases are under 10, and 1,000/day at 10 or more. A negative balance can error even on free models.
  Limits are per account, not per key. Source: `openrouter/free-limits.md`.
- **UNPROVEN:** this account's tier was not probed live. Lead (memory, 16/09): ~$2,619 bought all-time, which would
  mean the 1,000/day tier. Check with `GET /api/v1/key` (`free_model_daily_requests`) before relying on it.
- Snapshots: `openrouter/models-ladder.json`, `openrouter/free-limits.md`.

## Money fix / CFO bot (PDO branch fix/cfo-all-spend-waits-20261021) — Telegram Bot API 10.3

- **Privacy mode: MATCH.** Doc snapshot `telegram/bot-api.md` (Bot API 10.3, 24/08/2026).
- **DRIFT — /resume has no sender check.** `swarm/review_authority.py:113` (`webhook_kill_switch`) checks only the
  chat id and the text prefix; `swarm/bots/chief_of_staff.py:78-89` (poller) the same. The founder id
  (`TAO_FOUNDER_TELEGRAM_USER_ID`) is enforced only for reactions. Any chat member, an anonymous admin
  (`sender_chat` set) or a channel post could `/resume` spending. Read on head 93ee19ff, 21/10.
- **Action:** routed to the money-fix agent 21/10 for its next round: `/resume` requires `from.id` = founder id,
  refuses `sender_chat`, missing `from` or `is_bot`, fails closed when the id is unset; `/panic` stays open
  (fail-safe). Refusal tests + mutant control required.

## Library safety branch (feat/skills-board-safety) — Railway API + GraphQL

- **Endpoint + Bearer header: MATCH** (`https://backboard.railway.com/graphql/v2`). Snapshot `railway/public-api.md`.
- **DRIFT — project tokens** need the `Project-Access-Token` header, not Bearer.
- **DRIFT — error shape:** failures can come back as HTTP 200 with an `errors` array (auth failures) or as 400.
  Validation must reject both.
- **Never allowlist** (return secrets or logs): `variables`, `unrendered`, `variablesForServiceDeployment`,
  `buildLogs`, `deploymentLogs`, `httpLogs`. Safe read-only candidates: `me`, project/service/environment
  listings, `deployments`/`deployment`/`latestDeployment` metadata. Deny all mutations.
- **DRIFT — graphql-core 3.2.6 is vulnerable.** Verified on the repo's own advisory list 21/10 (the global
  `/advisories/<id>` API returned 404 for both — not evidence of absence):
  GHSA-r77w-qph3-7vf8 (high, comment tokens bypass `max_tokens`, < 3.2.12) and GHSA-vj8h-fx38-h3vc (high,
  quadratic OverlappingFieldsCanBeMerged, 3.0.0 – < 3.2.12). Fixed in 3.2.12. PyPI latest is 3.3.0.
- GraphQL spec: September 2025 edition; block-string rules unchanged (`graphql/versions.md`).
- **Action:** all four routed to the safety-branch agent 21/10 for its next round (bump to ≥ 3.2.12 with sha256).

## PDO installer test race (fix/installer-test-race-20261021) — Python subprocess/select

- **MATCH after the round-4 fix.** Codex round 3 found a continuously readable pipe skipped the deadline
  (select with timeout 0 still reports ready). Fixed in 91f86a77: deadline checked before every select/read.
  Control 7 (`yes` flooding the pipe): old head still draining at the 10 s alarm, new head TimeoutError at 0.31 s.
  Evidence: `~/session-handoffs/reviews/pdo-race-91f86a77/`.
- **MERGED (21/10, state):** Codex round 5 PASS on cf386f12 (round 4's refused-group-kill wait fixed). PR #936
  was squash-merged as 6bbb8a5e by the `CleanExpo` account at 08:44Z (automation, not this session). On main, every
  workflow is green except CI's `Smoke test (prod)`, which fails only because prod still serves 82096e66 during the
  Railway build-pause incident. **11:30Z update:** Railway's status page no longer shows the pause, but a rerun smoke
  test still sees 82096e66 in prod. The builds dropped during the pause were never retried, so a Railway redeploy of
  main is needed (founder: production action).

## Review lanes — Claude Code + Codex CLIs, model deprecations

- **Claude Code 2.1.306 / codex-cli 0.163.0: MATCH** (both latest stable, read 21/10). Snapshots
  `claude-code/changelog-recent.md`, `openai-codex/changelog-recent.md`. The changelog has no dates, so which
  versions fall in the last 6 weeks is UNPROVEN.
- Hook-relevant changes: `onFailure:"block"` (2.1.295); managed PreToolUse deny with `continue:false` no longer
  ends the turn (2.1.296); UserPromptSubmit runs before skill expansion and `updatedInput` is validated
  (2.1.300); ≤ 12 concurrent prompt/agent hooks per event and fork subagents on by default (2.1.302).
  Grep of `~/.claude/hooks`: no `"continue": false` or `updatedInput` use.
- Codex 0.163.0: no change to the `exec --sandbox workspace-write -m` used by `independent_review.py:378`
  (keyword scan of release notes only).
- **DRIFT — retired-models list stale.** `fetch-retired-models.py` rerun 21/10 adds 8 IDs, including
  `claude-sonnet-4-5-20250929` (retires 30/11/2026), `gpt-5.1`, `gpt-5.3-codex`, `gpt-5.4-nano` (01/04/2027) and
  four TTS models (06/01/2027). Tracked library files naming them: one comment only
  (`skills/waterline/scripts/challenge.sh:94`, noting gpt-5.3-codex already fails); positive control found
  `claude-opus-5-5` in 3 files. Refreshed list saved but NOT committed (library push = merge; it needs its own
  gated release). Snapshot `anthropic/deprecations.md`.
- `claude-haiku-4-5-20251001`'s "not sooner than" date (15/10/2026) has passed with no notice yet — watch.

## Issues found while working (21/10, events)

- **PDO prod deploy of cf294617 stalled** behind a Railway incident ("Builds are temporarily paused", posted
  07:24 UTC). Vercel serves cf294617; the Railway backend still serves 82096e66, which is healthy. Founder
  action only if it is still stuck after Railway resolves the incident.
- **Opus 5.5 API 400 rules** are latent in PDO (temperature, thinking disabled/budget_tokens, forced
  tool_choice) → RA-8044.
- **TaskOutput removed (Claude Code 2.1.277)**, but `gs-plan-ceo-review` / `gs-plan-eng-review` still wait on
  it → library fix branch in progress.
- **brain.js matches substrings**: "core" hits "scorecard", "models" hits "trains-models". `bench` is
  1/5 on 21/10. `_system/brain.js` already has another session's uncommitted edits, so it was left untouched.
  Owner: whoever holds those edits. **Tested 21/10 on a scratch copy: whole-token matching does NOT move
  `bench` (1/5 before and after) and fixes neither miss query.** Substring matching is a real quirk but not
  the cause. The ranking problem is broader: name-weighting (×3) plus one-line index descriptions lose to
  pages whose names share a generic word. Do not ship the token-only fix as the remedy.
- **skills-library main does not require the release receipt** (read 21/10 via the branch-protection API).
  The only required status is `checks` (admins enforced; no rulesets). The `nexus/release-receipt` status is
  not required, so the automation merges on green `checks` alone: #106 merged 16 s before its receipt, and #108
  (TaskOutput fix) merged at 09:22:43Z on 118c9509 with a Codex PASS but no receipt. Fix = add
  `nexus/release-receipt` to the required contexts, a founder-only permission change.
- **cloud_secrets_gate false positives** (hook change = founder-gated, not edited): blocked a heredoc whose
  *text* said "railway public"; blocked a command for "emitting" `.venv/bin/ruff`; blocked reads that never
  named `/tmp/ccdoc-hooks.md`.

## Next

- **Library safety branch** (`feat/skills-board-safety`, head 88d56b63d82897fa4472177c90462b673f605b8d, unpushed): every
  Codex finding through round 41 is fixed; drift cleared (pin → PDO 6e5bd85c). The 88d56b6 review is blocked because
  Codex quota is exhausted until 27/10/2026 16:33. On 27/10, run the ready brief in
  `~/session-handoffs/reviews/skills-board-88d56b63…/brief.md`; on PASS run issue, the CI mirror and verify, then push.
  Cursor was not used (cap/billing unclear; Codex is the founder's chosen lane).
- **PDO money fix**: #939 MERGED as 11477bea (CleanExpo automation, 21/10 17:10Z). It is not live until the
  backend deploys. `TAO_FOUNDER_TELEGRAM_USER_ID` (numeric Telegram user id; NOT `TAO_FOUNDER_USER_ID`, which is
  the Unite-Hub id) and `TAO_TELEGRAM_BOT_USERNAME` are still unset, so `/resume` fails closed until they are set.
- **PDO prod stuck on 82096e66** (read 21/10 17:20Z): Railway created NO deployment of backend service
  dbb16ce2 for 6bbb8a5e, 6e5bd85c or 11477bea. The GitHub→Railway trigger for this service is not firing (the
  sibling service 514ae749 still logs SKIPPED). This session cannot deploy: the Railway agent errors
  (`permission denied for schema mastra_memory`), the CLI is gated, and an upload deploy would drop
  `RAILWAY_GIT_COMMIT_SHA` (revision reporting). Founder action: Railway → Pi-Dev-Ops → Deploy latest commit,
  and check the GitHub connection. Rollback target: 0e22d8db (82096e66, canRollback true).
- **Done 21/10 17:15Z (founder yes):** `nexus/release-receipt` is now a required status on skills-library main
  (contexts = checks, nexus/release-receipt).

- Recurrence: a weekly docs-currency + retired-models rerun belongs in skill-freshness Step 6 (not built here).
- OpenRouter account tier (`GET /api/v1/key`) still UNPROVEN.

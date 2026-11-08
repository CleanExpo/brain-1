---
type: outcome
id: OUT-2026-10-21-dev-tool-currency-release-gate
component: release-gate-tooling
status: draft
created: 2026-10-21
updated: 2026-10-21
retrieved: 2026-10-21
evidence_status: raw/working — not accepted knowledge
sources: ["[[2026-10-21-dev-tool-docs-currency]]"]
---

# Dev tool docs currency vs the three release tasks — 21 October 2026

Raw docs, versions and URLs: [[2026-10-21-dev-tool-docs-currency]]. Method: /spm evidence hierarchy (repo source > official docs/changelogs; memory is not evidence; unsupported = UNSUPPORTED). No `harness.json` matched; no spec, `/goal` or build was produced. Read-only everywhere except this vault.

## Installed vs current

- Claude Code 2.1.305 vs 2.1.306 (one patch behind). Codex 0.163.0 = latest. gh 2.102.0 vs 2.102.1 (toolchain only). Cursor CLI 2026.10.19 (latest UNVERIFIED).
- Actions pins 2–3 majors behind: checkout v4/v5 → v7.0.1; setup-python v5 → v7.0.0; setup-node v4/v5 → v7.1.0; upload-artifact v4/v5 → v7.0.2.
- pytest 8.3.4 → 9.1.1; pytest-asyncio 1.0.0 → 1.4.0 (needs pytest ≥ 8.4.0); ruff 0.15.10 → 0.17.1; FastAPI 0.136.1 → 0.156.4; jest 29 → 30.5.2.

## Gaps that touch the three tasks (ranked)

1. **Task 2 — plan lane runs in Manual mode.** `mesh/plan_lane.py:43` (branch `mesh-plan-lane-agent-env`, commit d2a146015) calls `claude -p … --disallowedTools=…` with no `--allowedTools` or `--permission-mode`. Since 2.1.302 such runs deny anything needing approval (reported, headless docs). Check whether the plan lane needs more than reads and the read-only command set; if yes it is silently denied today. `mesh/agent_sandbox.py:52` passes `--allowedTools`, so is covered.
2. **Task 2 — env allowlist direction is right; keep `ANTHROPIC_API_KEY` out.** Docs: in `-p` the key "is always used when present", overriding subscription. Allowlist (`agent_sandbox.py:32-36`) holds HOME/USER/CLAUDE_CONFIG_DIR and no API key (observed). Future risk (reported): `--bare` will become the `-p` default and bare never reads the keychain, which breaks the HOME/USER keychain path in `agent_sandbox.py:9-10`. Also `-p` without `--bare` runs the workspace's project hooks and `.mcp.json` untrusted.
3. **Gate review lanes — hardcoded wrong home.** `~/.claude/skills/pr-release-gate/scripts/cursor-review.sh:8` and `rereview.sh:5` hardcode `/Users/phillmcgurk/`; this Mac's home is `/Users/phill-mac` (observed). The `independent_review.py` `lane_cursor` driver resolves the binary correctly; the two shell helpers fail before Cursor runs.
4. **Task 1 — Actions majors.** All PDO jobs use Node-20-era actions; since 23/09/2026 runners force Node 24, so they run but are behind (gap, not a blocker; hosted ubuntu/windows runners). Same for Synthex v4/v5 pins.
5. **Task 1 — pytest-asyncio chain.** Upgrading pytest-asyncio past 1.3 needs pytest ≥ 8.4; `asyncio_default_fixture_loop_scope` is unset in `pyproject.toml` (observed), so the unset-scope warning is expected (reported; pytest not run).
6. **Codex flags current.** Gate uses `codex exec --sandbox workspace-write -c sandbox_workspace_write.network_access=true -` (`independent_review.py:460`). `--full-auto` (deprecated) not used — scope: pr-release-gate scripts and PDO `mesh/`, `scripts/`, excluding `.bak`. The network config key is not on the current page: UNVERIFIED.
7. **OpenRouter free lane.** `openrouter_budget.py` checks only the `:free` suffix; no 20 rpm / 50-or-1000 per day accounting. Key tier UNVERIFIED (key not queried).
8. Task 3 (Synthex jest 29, Node 22): no doc-driven blocker found; jest 30 is a separate upgrade.

## Cursor Pro lane — routing proposal (not applied)

1. Account first: `cursor-agent status` shows a carsi.com.au account, not the gmail.com Pro account (observed). Phill confirms which account holds Pro; switch with `agent logout` / `agent login`, then check `agent about --format json`.
2. Credits: lane is `enabled: False` "out of credits 16/10/2026" (`lane_registry.py:58`). Re-enable only after Phill confirms the restored plan; flipping the flag is not the fix.
3. Command (docs): `cursor-agent -p --trust --force --output-format text "<brief>"` from the review worktree. Add `--trust` (headless-only; fresh worktrees are untrusted; `lane_cursor` at `independent_review.py:363` omits it). Optionally `--model` from `--list-models`.
4. Fix `cursor-review.sh`/`rereview.sh` paths to `$HOME`.
5. Positive control: one dry review on a known-bad commit must produce `reviewer-report.json` FAIL. Only then mark it live in `lane_registry.py`.

## Not verified

Cursor CLI latest version and CLI plan/usage limits; Claude Code CHANGELOG 2.1.290–2.1.294; Codex network config key; OpenRouter key tier; no tests or CI run; Cursor quota.

## Next action / approval

Founder: confirm Cursor Pro account and credit state. Builder (separate authority): check plan_lane permission need before release.

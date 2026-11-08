---
type: source
id: SRC-2026-10-21-dev-tool-docs-currency
component: release-gate-tooling
status: draft
created: 2026-10-21
retrieved: 2026-10-21
evidence_status: raw/working — not accepted knowledge
---

# Developer tool docs currency snapshot — 21 October 2026

Raw snapshot of current vendor docs and releases for the tools used by the three release-gate tasks (Pi-Dev-Ops spaced-path test fix, Pi-Dev-Ops mesh plan-lane env allowlist, Synthex subscription-only review lanes). Conclusions live in [[2026-10-21-dev-tool-currency-release-gate]].

Tags: **observed** = seen directly in a tool output on the Mac Mini on 21/10/2026. **reported** = stated by a vendor page fetched on 21/10/2026 (proves the page says it, not behaviour).

## Version table

| Tool | Installed (observed) | Latest (observed via `gh api .../releases/latest`) | Source |
|---|---|---|---|
| Claude Code CLI | 2.1.305 | v2.1.306, 2026-10-21 | https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md |
| OpenAI Codex CLI | 0.163.0 | rust-v0.163.0, 2026-10-15 | https://github.com/openai/codex/releases |
| Cursor CLI (`cursor-agent` / `agent`) | 2026.10.19-6bbf2c4 | UNVERIFIED — changelog has no CLI entries | https://cursor.com/changelog |
| GitHub CLI `gh` | 2.102.0 (2026-09-30) | v2.102.1, 2026-10-20 (Go toolchain bump only) | https://github.com/cli/cli/releases |
| actions/checkout | v4 (PDO), v5 (Synthex) | v7.0.1, 2026-07-20 | https://github.com/actions/checkout/releases |
| actions/setup-python | v5 | v7.0.0, 2026-07-20 | https://github.com/actions/setup-python/releases |
| actions/setup-node | v4 (PDO), v5 (Synthex) | v7.1.0, 2026-10-08 | https://github.com/actions/setup-node/releases |
| actions/upload-artifact | v4 (PDO), v5 (Synthex) | v7.0.2, 2026-10-07 | https://github.com/actions/upload-artifact/releases |
| pytest | 8.3.4 (PDO app/requirements.lock) | 9.1.1, 2026-06-19 | https://github.com/pytest-dev/pytest/releases |
| pytest-asyncio | 1.0.0 (lock) | v1.4.0, 2026-05-26 | https://pytest-asyncio.readthedocs.io/en/stable/reference/changelog.html |
| ruff | 0.15.10 (ci.yml pin) | 0.17.1, 2026-10-15 | https://github.com/astral-sh/ruff/releases |
| FastAPI | 0.136.1 (lock) | 0.156.4, 2026-10-20 | https://github.com/fastapi/fastapi/releases |
| jest | ^29.7.0 (Synthex package.json), ts-jest ^29.4.6 | v30.5.2, 2026-09-18 (30.0.0 was 2025-06-10) | https://github.com/jestjs/jest/releases |
| OpenRouter free models | n/a | docs page | https://openrouter.ai/docs/api/reference/limits |

## Claude Code (reported, CHANGELOG + docs)

- 2.1.302: "`claude -p` and Agent SDK sessions with no permission mode start in `default` mode"; headless docs: "With Claude Code v2.1.302 or later, `claude -p` runs start in Manual mode when nothing sets a permission mode"; "a call that needs approval is denied unless something approves it". https://code.claude.com/docs/en/headless
- Headless docs: without `--bare`, a `-p` session runs the project's `.claude/settings.json` hooks and connects `.mcp.json` servers "even in a folder you've never trusted"; no trust dialog in `-p`.
- Headless docs: `--bare` "will become the default for `-p` in a future release"; bare mode "never reads OAuth credentials or the system keychain" (subscription login unavailable in bare mode).
- env-vars docs: `ANTHROPIC_API_KEY` — "In non-interactive mode (`-p`), the key is always used when present", overriding a Pro/Max login. `CLAUDE_CODE_OAUTH_TOKEN` takes precedence over keychain credentials. `CLAUDE_CONFIG_DIR` must be an absolute path and cannot be set by project/local settings. https://code.claude.com/docs/en/env-vars
- 2.1.304: PreToolUse deny reason no longer replaced by a timeout error; skill hooks capped at 1,024 per source; plugin no longer keeps a headless run past `--max-turns`/Stop.
- 2.1.300: plugin-hook-blockable actions are refused (not let through); `UserPromptSubmit` hooks run before skill expansion; agent `tools:` lists take only the named MCP server's tools.
- 2.1.295: `onFailure: "block"` added for command and HTTP hooks.
- `--permission-prompts none` exists from 2.1.259.
- Not read: CHANGELOG entries 2.1.290–2.1.294 (fetch truncated).

## OpenAI Codex CLI (reported, https://learn.chatgpt.com/docs/non-interactive-mode — redirected from developers.openai.com/codex/noninteractive)

- `codex exec` defaults to `read-only`; values `read-only`, `workspace-write`, `danger-full-access`.
- `--full-auto` "is deprecated and no longer supported"; use `--sandbox workspace-write` or `--approve-for-me`.
- `codex exec -` forces stdin prompt; `-o/--output-last-message`, `--json`, `--output-schema`, `--ephemeral`, `--skip-git-repo-check`, `--ignore-user-config`, `--ignore-rules`.
- Auth: exec reuses saved CLI login; `CODEX_API_KEY` for API-key runs (metered). ChatGPT-managed auth in CI is "advanced", not for public repos; treat `~/.codex/auth.json` like a password.
- `sandbox_workspace_write.network_access` is NOT mentioned on this page — UNVERIFIED (not shown deprecated).
- Observed: `codex login status` → "Logged in using ChatGPT".

## Cursor CLI (reported, https://cursor.com/docs/cli/headless, /reference/parameters, /reference/authentication)

- Headless: `agent -p` ("print mode"); `--force`/`--yolo` lets it apply changes; `--output-format text|json|stream-json`.
- `--trust`: "Trust the workspace without prompting (headless mode only)." `--sandbox enabled|disabled`. `--mode plan|ask`. `--model`, `--list-models`, `--workspace`.
- Auth: `agent login` (browser), `CURSOR_API_KEY` env or `--api-key` for automation. `agent status`/`whoami` and `agent about` accept `--format json`.
- Plan/billing for CLI usage: not covered by the docs.
- Observed: `cursor-agent status` → logged in; account domain is `carsi.com.au`, NOT the gmail.com Pro account named in the task (grep for the gmail address returned 0).
- Observed: local `--help` lists `--auto-review`, `-w/--worktree`, `persist`, `worker` — not on the docs parameters page.

## GitHub Actions runtime (reported, GitHub changelog)

- Node 24 default from 16/06/2026; Node 20 removed 23/09/2026; `ACTIONS_ALLOW_USE_UNSECURE_NODE_VERSION` opt-out gone. https://github.blog/changelog/2026-09-23-node-20-is-no-longer-available-in-github-actions/ and https://github.blog/changelog/2025-09-19-deprecation-of-node-20-on-github-actions-runners/
- checkout v5, setup-python v6, upload-artifact v6 moved to node24 and need runner ≥ 2.327.1 (release notes, observed via `gh api`). setup-node v7 adds cache outputs and cache-poisoning guidance.

## pytest-asyncio (reported, changelog)

- 1.0.0 removed the `event_loop` fixture. 1.2.0 raises UsageError for invalid `asyncio_default_fixture_loop_scope`/`asyncio_default_test_loop_scope`. 1.3.0 drops Python 3.9, supports pytest 9. 1.4.0 requires pytest ≥ 8.4.0, deprecates overriding `event_loop_policy`, rewords the unset-`asyncio_default_fixture_loop_scope` warning.
- Observed: PDO `pyproject.toml` sets `asyncio_mode = "auto"` and no `asyncio_default_fixture_loop_scope`.

## OpenRouter free models (reported, limits page)

- `:free` models: 20 requests/minute; 50/day if < 10 credits ever purchased, 1000/day if ≥ 10.
- `GET /api/v1/key` → `free_model_daily_requests.{used,limit,remaining}` (per-minute not reported), `is_free_tier`.

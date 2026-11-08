---
type: wiki
updated: 2026-10-21
source: Unite-Group nexus-docs-watch, branch automation/nexus-docs-intelligence @ c6e4fe36f2 (fetched 2026-10-17)
baseline: 2026-07-12 (changes are cumulative since then)
---

# Hermes — developer docs digest

## CLI commands
Source: https://hermes-agent.nousresearch.com/docs/reference/cli-commands
- New `hermes codex-runtime migrate [--dry-run] [--json]`: regenerates the Hermes-managed block in `~/.codex/config.toml` for the selected profile.
- New `hermes usage` (rate-limit windows without a session, `--json`), `hermes pause` / `hermes resume` (global emergency stop of cron, kanban dispatch and gateway turns; in-flight work not killed), `hermes connectors` (hosted connector accounts).
- `hermes update` has `--check` (preview) and `--backup` (pre-pull HERMES_HOME snapshot).
- `hermes chat --format stream-json`: JSONL events (`system`, `text`, `tool_use`, `tool_result`, ...) for `-q`/`--query`; implies quiet, rejects `--tui`; diagnostics stay on stderr.
- `hermes chat --safe-mode`: disables user config, rules/memory, plugins, shell hooks and MCP servers; requires an explicit `--model`.
- `--base-url` / `--api-key` for `--provider custom` (key held in gateway memory only); `--source` session tag (one-shot defaults to `oneshot`).
- `--provider` list now includes `openai-codex` (aliases `chatgpt`, `chatgpt-codex`), `anthropic`, `gemini`, `minimax`, `novita`, `zai`, `kimi-coding`, `huggingface`, and more.
- `hermes-agent` single-query runner documented as legacy.

## Fallback providers
Source: https://hermes-agent.nousresearch.com/docs/user-guide/features/fallback-providers
- Rate-limit aware: when a limit response names a reset time, the primary is benched until then; otherwise exponential backoff 60 s to 4 h.
- New `fallback.min_switch_reset_seconds` (default 0 = always switch): skip the switch if the primary reopens sooner.
- Subscription windows (Claude Pro/Max 5-hour blocks, Codex weekly limits) are reset-aware: Hermes stays on the fallback until the reset to avoid two switches and prompt-cache invalidations per turn.
- Fallback entries now accept `llamacpp` (managed local server) and `moa` (a Mixture-of-Agents preset); Gemini aliases `gemini`, `google`, `google-gemini`, `google-ai-studio`.
- Auxiliary tasks with `provider: auto` no longer silently use another logged-in provider once a main provider is selected; declare `fallback_chain` / `fallback_providers` explicitly.
- Fallback re-resolves reasoning effort for the fallback model; explicit `hermes chat --reasoning` is kept.

## Mixture of Agents
Source: https://hermes-agent.nousresearch.com/docs/user-guide/features/mixture-of-agents
- The aggregator is billed for the whole tool loop; references advise once per user turn. If the aggregator's provider differs from `model.provider`, `hermes moa configure` / `list` warn that billing lands there.
- Preset and per-slot output-token caps are no longer supported (provider defaults apply).
- A MoA preset can be a fallback entry: `fallback_providers: [{provider: moa, model: <preset>}]`.

## GitHub releases
Source: https://github.com/NousResearch/hermes-agent/releases
- Releases seen: v0.21.1 (v2026.9.7) through v0.21.7, then v0.22.0 "The Threshold Release", v0.22.1, v0.22.2 (October 15, 2026).
- v0.22.1 was built from the wrong commit and shipped unreleased gateway work; v0.22.2 is the intended release. Known issue: sessions run under the 0.22.1 gateway cannot be deleted in 0.22.2.
- v0.22.2 fixes gateway start after reboot (stale PID mistaken for a running gateway under systemd/launchd/Docker) and long local-model turns on laptops.
- Work on main ships with v0.23.0.

## Watch next
- No dated retirements found. Estate check: confirm the installed Hermes version is not 0.22.1.

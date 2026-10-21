# Codex CLI releases, recent
fetched_at: 2026-10-21T07:25:00Z
source: https://github.com/openai/codex/releases (read via gh api repos/openai/codex/releases)
installed: codex-cli 0.163.0. Latest stable: rust-v0.163.0 (2026-10-15T21:30:38Z) = MATCH. Pre-release rust-v0.164.0-alpha.8 (2026-10-20) exists.
Stable releases seen: 0.160.1 (10-05), 0.161.0 (10-07), 0.162.0 (10-08), 0.162.1 (10-09), 0.163.0 (10-15).

## 0.163.0 notes (quoted)
- "Daybreak is enabled by default for eligible accounts. `codex exec` can also select it with an OpenAI API key when the server offers access."
- "Resuming a saved thread restores its permissions and network approvals, while respecting explicit overrides and current managed policy."
- "Codex now uses its standard shell executor and no longer bundles a patched `zsh`. Configurations using the retired shell flags receive a migration notice."
- "`codex exec` no longer prints the same file diff again after an unrelated command."
- Linux sandbox docs aligned to bubblewrap + seccomp; sandbox integrity checks run before commands (#51843); opt-in credential masking for proxied sandboxed sessions (#52302).

Keyword scan only (bodies not read in full). Not found: change to `exec --sandbox` flag names, approval policy names, or quota/auth semantics. Default-model change: UNPROVEN.

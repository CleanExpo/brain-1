# Claude Code changelog, recent (2.1.295 - 2.1.306)
fetched_at: 2026-10-21T07:25:00Z
source: https://raw.githubusercontent.com/anthropics/claude-code/main/CHANGELOG.md (page shows no dates; only first 100k of ~1.06M chars read, covering 2.1.295 onward)
installed: 2.1.306 (claude --version) = latest in changelog. UNPROVEN: release dates, anything older than 2.1.295.

## Hooks
- 2.1.295: Added onFailure: "block" for command and HTTP hooks (a hook that fails or times out blocks the action).
- 2.1.296: Managed PreToolUse hooks that deny with "continue": false now refuse the call without ending the turn.
- 2.1.300: updatedInput from PreToolUse and PermissionRequest hooks is now validated like Claude's own input.
- 2.1.300: UserPromptSubmit hooks now run before a skill or custom slash command expands.
- 2.1.302: prompt and agent hooks: at most 12 of one event run at a time.
- 2.1.304: PreToolUse deny reason no longer replaced by a timeout error (Agent SDK callback); one source may register at most 1,024 skill hooks per session.

## Skills
- 2.1.300: skill/command names with hidden, direction-changing or blank-like characters no longer offered; a skill's own front-matter UserPromptSubmit hook first runs on the prompt after the invoking one.
- 2.1.304: compaction re-sends the skill list; /reload-skills sends only new or changed skills.

## Subagents
- 2.1.296: autoCompactWindow added to subagent frontmatter and --agents.
- 2.1.302: fork subagents default ON in claude -p, SDK, desktop, VS Code (CLAUDE_CODE_FORK_SUBAGENT=0 disables); desktop/VS Code subagents run in background by default.

## Settings / permissions
- 2.1.299: idleCompaction:false; a settings file is ignored if enabledMcpjsonServers/disabledMcpjsonServers is a plain string.
- 2.1.305: sandbox.allowNestedUserNamespaces added; allowedMcpServers no longer filters certain managed servers; /artifacts delete no longer accepts y/n.
- 2.1.302: headless/SDK sessions with no permission mode start in default mode on third-party providers.

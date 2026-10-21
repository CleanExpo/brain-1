---
type: wiki
updated: 2026-09-24
---

# gstack — architecture, engineering and how the estate uses it

Garry Tan's gstack (github.com/garrytan/gstack) is a role-based skill suite for coding agents
plus a persistent browser. Read at **v1.88.1.0, commit b9706f36 (2026-09-22)** — the version the
estate pins. Installed via [[adopt-gstack]] (`~/.claude/skills/adopt-gstack/`). Related:
[[agent-memory-patterns]], [[pi-ceo-architecture]].

## The one-line idea

Treat an agent session like a small company: each stage is a separate role with a narrow job,
a written hand-off artifact, and a clear stop. **Think → Plan → Build → Review → Test → Ship → Reflect.**

| Stage | Skill | Role | Hands forward |
|---|---|---|---|
| Think | office-hours | YC partner | design doc every later skill reads |
| Plan | plan-ceo-review / plan-eng-review / plan-design-review / autoplan | CEO, eng manager, designer | scoped plan, ASCII architecture, **test plan /qa uses** |
| Build | (none) | Claude | code |
| Review | review (+ "review army" of parallel specialists), investigate, cso | staff engineer, security | fixes + questions |
| Test | qa / qa-only | QA lead in a real browser | atomic fix commits + a regression test per bug |
| Ship | ship, land-and-deploy, canary, document-release | release engineer / SRE | PR, merge, post-deploy watch, updated docs |
| Reflect | retro, learn | eng manager | weekly retro, learnings.jsonl |

Safety modes: `careful` (warns on destructive commands via a PreToolUse hook), `freeze`
(edits only inside one dir), `guard` (both). Long sessions: `context-save` / `context-restore`
and opt-in WIP checkpoint commits.

## Code and structure (2,891 files; TypeScript on Bun)

- **One skill = one `SKILL.md.tmpl`**, rendered by `scripts/gen-skill-docs.ts` into a committed
  `SKILL.md` **per host** (claude, codex, cursor, hermes, openclaw, gbrain, kiro, factory,
  opencode, slate — `hosts/*.ts`). Placeholders are filled from source code
  (`{{COMMAND_REFERENCE}}` from `browse/src/commands.ts`), so docs cannot drift from code.
  Conflicts are resolved in the template, then regenerated — never in the output.
- **Preamble tiers 1–4** (`preamble-tier:` frontmatter) inject shared behaviour: ask-user
  format, context recovery, completeness, evidence directive, checkpointing. Since v1.71 the
  preamble is a thin call to `bin/gstack-skill-start` instead of ~15 KB of inline bash per skill.
- **`model-overlays/`** patch behaviour per model (Fable 5, Opus, Sonnet 5, GPT, Gemini) — one
  skill, tuned for each model.
- **`bin/` (91 CLIs)**: config, learnings, decisions log, review log, update check, egress receipts.
- **State**: `~/.gstack/config.yaml`; `~/.gstack/projects/<slug>/` (learnings, decisions, reviews);
  sessions pruned after 2 h.

## The browser (the hard part — "everything else is Markdown")

- Compiled Bun CLI → HTTP (`POST /command`, bearer token) → `Bun.serve` daemon → Chromium via CDP.
- First call ~3 s, then **~100–200 ms per command**; tabs, cookies and logins persist; 30-min idle exit.
- `snapshot -i` gives `@e1…` refs mapped to Playwright role locators (never mutates the DOM).
- Page text is wrapped as UNTRUSTED and scanned by a prompt-injection classifier.
- Deliberately **not MCP** (token cost, debuggability). Now prefers the user's "Aside" browser, with
  the daemon as fallback.

## Engineering quality — the part worth copying

1. **Tiered tests**: free static checks (every PR) → real `claude -p` sessions (~$4/run) → LLM judge (~$0.15).
2. **Freshness CI**: regenerate every host's SKILL.md and fail on any diff.
3. **Catalogue token budget** (all names+descriptions ≤1,150 tokens) and **per-skill context
   ceilings that can only go down** (a ratchet).
4. **Diff-based test selection** with a safe fallback to the full gate on unknown deps.
5. **Blame protocol**: a failure is not "pre-existing" unless shown failing on main.
6. **Errors written for agents** — every error says what to do next.
7. **Hash-chained egress receipts** before any data leaves the machine; telemetry off by default.
8. **Update check that can say CHECK_FAILED** — an earlier silent crash read as "up to date" for 45 releases.

## How the estate adopted it (24/09/2026)

- Pinned at b9706f36; source `~/Developer/gstack-pinned`; installer runs from `bootstrap.sh`.
- Claude Code: 23 curated `gstack-*` skills (the gaps: qa, benchmark, careful/freeze/guard,
  context-save/restore, document-release, retro, office-hours, CEO/design plan review, cso, health…).
  Codex: fuller set minus land-and-deploy, setup-deploy, setup-browser-cookies, pair-agent, upgrade.
- `settings.json` never touched (default setup adds a Stop hook — proven in a throwaway HOME).
- Telemetry off, no auto-upgrade, not proactive. Estate skills keep ownership where they already
  cover the role: engineering-requirements, opus-adversary + cross-vendor review, pr-release-gate,
  systematic-debugging. gstack's "never use claude-in-chrome" rule was **not** adopted.

## What it should change in our own system (next)

- **Pi-Dev-Ops `/spm`** keeps orchestrating; its phases call gstack lenses (office-hours at intake,
  qa-only in Test for any UI, document-release in Document, weekly retro → wiki).
- **Long-running work**: WIP checkpoints + context-save/restore feeding `session-handoff`; explicit
  per-stage stop conditions; spawned sessions auto-pick the recommended non-destructive option.
- **Our skill library** should copy the template → per-host generator, freshness CI, catalogue
  budget and context ratchet — that is the real answer to "available for every model".

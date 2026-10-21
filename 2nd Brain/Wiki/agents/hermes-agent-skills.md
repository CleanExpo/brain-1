---
type: wiki
updated: 2026-08-17
freshness: DATED — assessed against Hermes v0.19.0 (2026.7.20); v0.20.0 (2026.8.3) shipped 03/08/2026 and is NOT covered. Re-check on the next Hermes release.
---

# Hermes Agent Skills — the ten ranked, and what we take from them

**Single source.** [Tech Jacks Solutions, "10 Best Hermes Agent Skills"](https://techjacksolutions.com/ai-tools/hermes/best-hermes-skills/) — last verified by its authors 27/07/2026, assessed against Hermes Agent v0.19.0 (also tagged 2026.7.20). Fetched and read in full 17/08/2026.

**There is no companion vault note.** The order that commissioned this page referenced a raw note titled "The Top 10 Hermes Agent Skills You Can't Afford to Miss". It is not in this vault — searched by exact title, by distinctive content (`ClawHub`, `7/30/90`, `skill_manage`, `techjacksolutions`, `Curator`), and by filename across `Sources/`, `Sources/Completed/`, `Wiki/` and both checkouts. Rather than cite a note that does not exist, this page carries one source and says so. `Sources/Completed/100 hours of Hermes Agent lessons in 19 minutes.md` is a *different* Hermes note (Alex Finn, YouTube) and is not the basis for anything below.

**The article marks itself DATED.** Its own words: v0.20.0 shipped 3 August 2026 and "this ranking has not yet been re-verified against them". Every figure here is a v0.19.0 observation.

## The ten, ranked

| # | Name | Type | Category | Key feature |
|---|---|---|---|---|
| 1 | Anthropic-Cybersecurity-Skills | Community | Security | MITRE ATT&CK-mapped pack |
| 2 | mission-control | Self-gen | DevOps | Multi-instance dashboard monitoring |
| 3 | kanban-orchestrator | Self-gen | Productivity | Persistent boards, auto-categorisation |
| 4 | memory-hygiene | Self-gen | Productivity | Scheduled memory-file cleanup |
| 5 | hermes-skill-factory | Community | Development | Meta-skill: templates + quality scoring |
| 6 | git-workflow | Self-gen | DevOps | Context-aware commits, auto PR |
| 7 | research-synthesizer | Self-gen | Research | Multi-source research with citation chains |
| 8 | docker-orchestrator | Self-gen | DevOps | Container lifecycle + resource limits |
| 9 | scheduled-reports | Self-gen | Productivity | Daily/weekly/monthly activity summaries |
| 10 | platform-bridge | Community | Communication | Cross-platform message routing |

One-line verdicts, in the article's own assessment: **#1** turns a general agent into a security analyst that already knows the playbook, but it is a lot of context to carry and assumes SOC familiarity. **#2** is `htop` for a Hermes fleet, with no standardised output format because every instance generates its own. **#3** fixes the agent forgetting your project between sessions, but the board lives in memory files on one machine with no export. **#4** stops memory bloat degrading the agent, and is *aggressive by default* — it removes entries you wanted. **#5** saves boilerplate, with opinionated scoring that flags working skills as low quality. **#6** smooths rough edges rather than adding capability. **#7** is only as good as its scraping tier. **#8** does nothing unless you run the Docker backend. **#9** is verbose; skim it. **#10** made the list because people keep asking, not because it is polished.

## The Curator model

Introduced in v0.12.0 (30/04/2026), still the core of skill lifecycle management in v0.19.0. Observed defaults on a clean install:

- **7-day** evaluation cycle, enabled out of the box
- **stale at 30 days** unused, **archived at 90** — moved to `.archive/`, stops executing, remains recoverable
- **Pin** protects a skill from the sweep entirely: `hermes curator pin`. Lives under the *curator* command group, not a skills-prefixed form some write-ups describe
- **Consolidation is OFF by default.** The stock cycle is prune-only; LLM-based merging of overlapping skills is opt-in

## Where skills come from

Three places, and the second is what distinguishes Hermes from Claude Code skills or Cursor rules.

1. **Bundled — 69 skills** counted on a fresh v0.19.0 install, all in the `builtin` trust tier. Spans autonomous-ai-agents, creative tooling, a GitHub workflow suite, an MLOps suite, plus a v0.19.0 security/unbroker skill.
2. **Self-generated** via the `skill_manage` tool when the agent detects a recurring pattern. Each file carries name, description, trigger conditions, implementation steps, usage examples — and refines itself through a **reflective phase after each execution**, with a `patch` action for self-improvement from execution feedback.
3. **Community — 8 install sources**: Official packs, skills.sh, well-known URL, GitHub, ClawHub, LobeHub, browse.sh, direct URL. Hub installs pass an automated scanner (data exfiltration, prompt injection, destructive commands, supply-chain signals) and are **sandboxed from the Curator** so external code cannot modify core behaviour. Trust tiers: builtin, official, trusted, community — community warnings can be `--force`d, dangerous verdicts are hard-blocked.

## The marketplace risk figure, stated precisely

A **Koi Security** audit of **2,857** skills on OpenClaw's **ClawHub** found **341 malicious** entries (May 2026 reporting), with **800+ additional suspicious** entries flagged by broader scans (per MarkTechPost).

**The nuance that matters and is easy to lose:** those figures describe **OpenClaw's marketplace, not Hermes's own hub**. ClawHub is *one of* Hermes's eight install sources, which is why hub installs go through the scanner. Roughly one in eight audited skills malicious is the measured basis for our own credential-triage-before-trust law — it is not a statement about Hermes's bundled or official tiers.

## Estate mapping — what we already have, and what we take

Six of the ten are **SUPERSEDED** by estate systems that are further along, mostly because they solve the same problem with durable storage instead of a single machine's memory files:

| Hermes skill | Superseded by | Why ours wins |
|---|---|---|
| mission-control | Nexus Mission Control | Standardised output; theirs has none by design |
| kanban-orchestrator | Linear | Theirs has no cloud sync, no export, dies with the memory file |
| hermes-skill-factory | `forge` + `skill-trainer` | Ours has calibration gates, not just quality scoring |
| git-workflow | `gauntlet-loop` | Ours carries the release gate; theirs stops at the commit message |
| research-synthesizer | `web-fanout` | Ours mandates URL + access date per claim |
| scheduled-reports | `nexus-heartbeat` | Ours publishes gate state, not an activity log |

**ADOPTED:**
- **memory-hygiene's PIN concept** → vault doctrine. Its documented failure mode is precisely ours: *"aggressive by default… it sometimes removes entries you actually wanted to keep because it scored them as stale."* A protected-entries list, exempt from any librarian sweep, is now in the vault `CLAUDE.md`.
- **Curator law** → `gauntlet-loop` v2 skill-lifecycle section: 7/30/90 with a PIN list, consolidation only through forge with a judge verdict.
- **Self-generated-skill quarantine law** → any runtime-generated skill (Hermes or otherwise) is a QUARANTINED draft until it passes skill-trainer calibration. The reflective `patch` mechanic is exactly why: a skill that rewrites itself between runs is not the skill that was reviewed.

**QUEUED:** the #1 cybersecurity pack, for *gated* evaluation only — pinned subset, credential-triage plus calibration first. The article's own caution applies: pin the subset you use rather than loading the whole pack.

**PARKED:** platform-bridge. We have no cross-platform relay need, and the article concedes it is unpolished with one-directional rules.

**NOT IN THE COMMISSIONING ORDER, given a verdict here so the set is complete:** docker-orchestrator (#8) — **NOT APPLICABLE**. It manages containers for Hermes's Docker terminal backend; we do not run that backend, and the article is explicit that it "does nothing for you" otherwise.

## One-runtime law

One Hermes runtime per estate, version pinned. Duplicated runtimes are a split-brain defect, not a convenience — recorded against UNI-2557/2559.

## Freshness and what would change this page

Re-verify on the next Hermes release. The article's rankings are v0.19.0; v0.20.0 landed 03/08/2026 unassessed. Specifically worth re-checking: whether consolidation is still opt-in, whether the bundled count has moved from 69, and whether the Curator defaults (7/30/90) still hold — every one of those is an observed default on one install, not a documented guarantee.

Related: [[hermes-agent]], [[hermes-agent-current-state-2026-05-20]], [[second-brain-standard]], [[skills-architecture-audit-2026-07-03]].

---
type: wiki
updated: 2026-12-17
tags: [frontier-brief, creator-intel, anthropic-updates, training-simulators, reverse-engineering]
description: "Latest Anthropic releases, top X posts (10-17 Dec 2026) and three YouTube methods (reverse-engineering apps, voice companions, computer-use) mapped to Unite-Group training simulators"
---

# Frontier brief, 17/12/2026

Read this before designing, training or researching agent, voice or simulator work. Labels: VERIFIED = official page opened by the coordinator this day; REPORTED = subagent or aggregator, not re-opened; UNVERIFIED = claim with no checked source.

## 1. Official Anthropic releases worth using

| Date | Item | Status | Use for us |
|---|---|---|---|
| 15/12/2026 | Voice conversations in Claude Code (beta, web and desktop, Pro/Max/Ultra/Team). https://claude.com/changelog/voice-conversations-in-claude-code | VERIFIED | Talk through simulator and course design hands-free. |
| 10/12/2026 | Claude Duet out of research preview (proactive agent over email and calendar). https://claude.com/changelog/claude-duet-out-of-research-preview | VERIFIED | Candidate for founder admin; not a training tool. |
| 15/12/2026 | Claude Code `/eval-builder` (beta): test `/code-review` on past PRs. Local changelog 2.1.347 | VERIFIED | Grade review rules on our own history. |
| 17/12/2026 | Claude Code 2.1.349: subagent cap 20 -> 64, MCP event subscriptions (beta). See [[claude-code-2-1-348-fleet-features]] memory | VERIFIED | Fleet setting pinned at 12. |
| 06/11/2026 | "The components of agent memory" https://www.anthropic.com/research/components-of-agent-memory | REPORTED | Trainee-progress memory design: capture fast, consolidate offline, keep compact. |
| 09/11/2026 | Claude Fable 5.2 / Mythos 5.2 launch https://www.anthropic.com/claude-fable-and-mythos-5-2 | REPORTED | Computer-use score reported 89.3% OSWorld 2.1 (partial). |
| 9/12/2026 | Managed Agents: async tools, permission policies, pause (platform release notes) | REPORTED | Long simulator sessions that pause and resume. |

Source to watch every week: https://claude.com/changelog (RSS: https://claude.com/changelog/rss.xml). A research subagent that skipped it missed both voice and Duet. The feed held 41 entries from 10 to 15 Dec; this brief lists the ones that matter to us, and all 41 are marked seen so the Tuesday refresh starts from new entries. Also worth a look from that list: computer use in Claude Code (beta, Team and Enterprise, 10/12), Plugins API GA (14/12), model router beta (14/12), MCP events beta in Claude Code (15/12).

## 2. Highest-engagement X posts, 10-17 Dec 2026 (approximate)

Figures come from aggregators (LunarCrush, Launch Archive, bestlaunchvideos), not X itself. REPORTED.
1. @claudeai, 10/12: Claude Duet GA, about 6.0M views.
2. @ClaudeDevs, 15/12: voice conversations in Claude Code, about 1.4M engagements.
3. @ClaudeDevs, 15/12: `/eval-builder`, about 1.1M views.
4. @addyosmani, 15/12: "How I use Claude Code to build apps": be ambitious, then give Claude a way to check its own work by running the app. https://x.com/i/article/2132665966761062400
5. @nicbstme, 15/12: OpenAI Skydive clicked through Apple Notes, then Claude Code wrote the spec and a replica in 50 minutes. https://x.com/nicbstme/status/2132679570008760400
6. @Bland, 10/12: Oatmeal-1, a speech model that plays a realistic caller to test voice agents across thousands of simulated calls (vendor claim).
7. @Ojin_ai, 10/12: Human+, sales reps rehearse with an AI buyer that pushes back, scored per skill (vendor claim).

## 3. Methods from this week's videos

**Reverse-engineer an app (Nick Vasilescu, "Meta's Muse Went Down, So I Built My Own", 16/12/2026, includes paid ElevenLabs segment).** List the parts; screenshot every screen; have a design tool with MCP (Paper) rebuild them one-for-one; send one "giga prompt" naming harness, voice, model and "the exact design"; test every feature live; write the fix list. His repo nickvasilescu/openmuse says its integrations "do not work that well yet". Same pattern in @nicbstme and @betomoedano posts (screen recording -> spec -> replica).

**Voice companion with files for identity.** SOUL.md (personality), MEMORY.md, HEARTBEAT.md (scheduled check-in), ElevenLabs voice, Composio connectors, two-host podcast from a feed.

**Computer control for free (Brevin & KD, "Skydive Is Dead?", 16/12/2026).** Google Antigravity plus the open-source Cua Driver (github.com/trycua/cua) over MCP: 63 tools to open apps, click and type; Antigravity handed a full brief to the Claude desktop app and opened the result. We already have cua-driver installed (skill `cua-driver`).

**Freefall (Walid Boulanouar, 16/12/2026 video).** Voice and screen agent for macOS. Rejected for us: Claude only through an API key, and it streams the whole screen. See [[team-machine-mini-trial]] memory.

## 4. How this maps to training simulators

1. Scenario = one character file (who they are, what they want, what they push back on) + the course facts it may use. Voice through the existing ElevenLabs agents ("CARSI Student Support", "RestoreAssist Support" already exist).
2. Grade every practice call with a checklist taken from the course quiz; ElevenLabs agent tests can score a simulated conversation.
3. Simulated callers test the simulator itself before trainees see it (the Bland pattern).
4. Trainee memory: keep a compact record of what each trainee got wrong; harder next scenario there.
5. Software simulators for RestoreAssist: record the real app's screens, rebuild a practice copy, and let an agent with cua-driver or Playwright check each step. Private training copies only; never publish another company's screens or brand.
6. Every fact a character says follows trd-truth-research-deliver; Australian standards for CARSI.

## 5. Gaps found in our own research loop (17/12/2026)

- The weekly creator refresh lost videos: its cursor dropped every unread video older than the newest one read (114 on 15/12). Fixed 17/12 in `_system/creator-intel/watch.py` with a fixed `tracking_since` floor and a guard test (red on the old code, 5/5 green after). The watcher now lists 271 unread; at 40 a run the backlog needs about 7 runs or a higher cap.
- Official Anthropic changelog and top X posts added to the Tuesday refresh on 17/12 (Phill approved). First run with them: Tuesday 22/12/2026.
- Nothing pointed agents at the creator pages; this page is linked from [[creator-intel-themes-2026-12-03]].

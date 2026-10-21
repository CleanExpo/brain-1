---
title: "Claude Design and /design-sync"
slug: anthropic-claude-design
domain: agent-engineering
subtopic: design-tooling
source_type: documentation
institution: "Anthropic"
authors: ["Anthropic"]
url: "https://claude.com/blog/claude-design-stays-on-brand-for-daily-work"
published: 2026-06-17
retrieved: 2026-08-15
evidence_grade: A1
grounds: [carsi, ccw, restoreassist, synthex, nexus, fleet-eng]
tags: [claude-design, design-sync, design-system, anthropic, claude-code]
status: verified
---

# Claude Design and `/design-sync`

> **Source:** Anthropic · launch + overhaul + help centre · [launch](https://www.anthropic.com/news/claude-design-anthropic-labs) · [overhaul](https://claude.com/blog/claude-design-stays-on-brand-for-daily-work) · [how-to](https://support.claude.com/en/articles/14604416-get-started-with-claude-design) · retrieved 2026-08-15
> **Evidence grade:** A1 — first-party announcements and product documentation.

## Key claims
- **Real named product**, launched by Anthropic Labs **17 April 2026** for "polished visual work like designs, prototypes, slides, one-pagers" including "code-powered prototypes with voice, video, shaders, 3D and built-in AI." Available on Pro, Max, Team, Enterprise (off by default for Enterprise).
- **17 June 2026 overhaul — the substantive release:**
  - **Design system import** — "one or several design systems from a GitHub repo, design files, or raw uploads." Claude "checks its output against your design system, and makes corrections before you see it."
  - **`/design-sync`** — pulls design systems into Claude Code projects so "everything you build in Claude Design starts from your existing components."
  - **`/design`** in the terminal; **Claude Code handoff** that "continues from your existing work" rather than "starting over from a screenshot"; canvas editing; shared usage limits with chat/Cowork/Claude Code; an admin role that can "approve one standard system and lock down edits."
- Export: `.zip`, PDF, PPTX, standalone HTML, plus integrations (Adobe, Canva, Figma-adjacent tools, Vercel, Wix) and handoff to Claude Code.

## Correction worth carrying
The docs do **not** list React/Tailwind as direct export formats. "Claude Design → beautiful production site" runs through the **Claude Code handoff**, not a Tailwind export. Content implying a one-click design→Tailwind pipeline overstates the documented capability.

Two-way sync ("push what you've built back into Claude Design") is claimed by Anthropic's own dev account (https://x.com/ClaudeDevs/status/2067391951725629941) but only the *pull* direction appears in the blog and help centre — treat push as corroborated by one source only.

## Related
[[meta-astryx-design-system]] · [[agent-skills-open-standard]]

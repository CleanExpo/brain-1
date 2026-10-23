---
type: sketch
component: synthex-design-harness-and-client-chat
status: draft
rabbit_holes: [slack-app-distribution, telegram-identity, place-card-screenshot-rights, which-approve-path]
no_gos: [billing-or-pricing, public-launch, chat-bypassing-publish-blockers, copying-non-redistributable-components, client-logins]
created: 2026-10-23
---

# Sketch: Synthex design harness + client decisions in chat

Detail: [[sdl-06-system-and-client-loop]]. Research: [[sdl-00-hub]].

```
 Library repo (DESIGN.md x9, tokens, place cards, MCP-safe components)
        |  context_get_design_direction
        v
 Synthex agents --(lint + anti-slop + ref compare)--> draft
        |
        v  decision card (preview + Approve / Changes / A-B-C)
 Client's Telegram or Slack --tap--> verified -> approver role -> version-bound approval
        |
        v
 publish (existing blockers) + signed event to Unite-Group CRM
```

- Agents design FROM chosen direction + real reference cards, not model defaults.
- Client decides in their own chat; no Synthex login.
- Telegram first (one bot, deep-link linking), Slack second.
- First live org: one of Phill's own businesses.

NO-GOS:
- No billing, pricing or launch framing. Synthex is internal.
- Chat can approve; it can never skip publish blockers or approve a changed version.
- No copying of components whose licence forbids redistribution.
- No client logins.

RABBIT HOLE: Slack app review for external workspaces vs Slack Connect.
RABBIT HOLE: proving a Telegram account is the named approver.
RABBIT HOLE: screenshot rights for client-facing place cards.
RABBIT HOLE: generic approval queue vs Studio drafts path.

Next: /grill-me with Phill, then pitch.

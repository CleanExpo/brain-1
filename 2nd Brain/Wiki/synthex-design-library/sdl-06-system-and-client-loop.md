---
type: wiki
updated: 2026-10-23
status: draft
---

# SDL-06: The system. How agents use the library, and how clients decide from Slack or Telegram

**Founder brief (23/10/2026):** the library needs "a system that our system can use, whether it's a harness or directions or image place cards", and "the client gets either a Slack or a Telegram connection directly to their account, and then they can make decisions from that."

The facts below come from Synthex `origin/main` @ `ad03a97da`, read on 23/10/2026. Shape and grill this design before any code: see [[synthex-design-harness-and-client-chat-2026-10-23]].

## 1. What Synthex already has

| Area | Exists | Gap |
|---|---|---|
| Approvals | Generic `ApprovalRequest` queue (`prisma/schema.prisma:1903`): post, campaign, media and template; multi-step; comments; SLA cron. Studio drafts have their own approve path (`app/api/marketing-agency/studio/[client]/route.ts:146`) | Default approver is `'*'`, so anyone in the org can approve (`app/api/approvals/route.ts:108`). There is no role check and no external client approver. The decision is not bound to the version until **#1068** merges |
| Slack | Outbound only (`lib/alerts/notification-channels.ts:520`) to a hard-coded approvals channel. A Slack signature verifier exists but nothing uses it (`lib/webhooks/verifier.ts:241`) | No app install, no buttons, no inbound route |
| Telegram | Outbound `sendMessage` for urgent approvals only (`notification-channels.ts:790`) | No webhook, no buttons (`inline_keyboard`/`callback_query`), no chat-to-account link |
| Brand/design | `BrandDNA`, `BrandPreset`, house-brand `*.design.md` in `packages/brand-config`, `context_get_brand` agent tool (`lib/services/ai/studio-tools/context-tools.ts:81`) | No design direction per client org. `lib/ai-websites/generate-for-org.ts:87` reads no design tokens at all |
| Agent harness | One typed tool contract shared by REST, MCP and copilot (`lib/services/ai/studio-tools/index.ts`); runtime SKILL.md loader (`lib/ai/skills/skill-loader.ts`) | Nothing exposes the design library |
| Unite-Group link | Outbound events to `/api/webhooks/synthex` (`lib/unite-group-connector.ts`) | No approval events. Payloads are unsigned (`UNITE_GROUP_WEBHOOK_SECRET` unused). Live probe 23/10: `configured:false` |

## 2. Agent side: the Design Harness

Four parts, each plugged into something that already exists.

1. **The library as installable files.** A private GitHub repo used as a shadcn registry ([[sdl-04-agent-ready-components]] §5):
   - `directions/<slug>/DESIGN.md`: Google's DESIGN.md format, one per style direction in [[sdl-05-style-directions]]; tokens and `theme.css` are generated from it.
   - `components/`: MIT-licensed components only. Aceternity, React Bits and Tailwind Plus can't be redistributed, so they are listed as upstream references, not copied.
   - `recipes/`: the motion recipes in [[sdl-03-motion-3d-sound-tech]].
2. **Reference place cards.** One card per real reference site or screen: a screenshot, the URL, direction tags, named patterns, "take this / not this", and the licence and usage note.
   - Agents get the image (they can see it), so they design from real examples instead of model defaults.
   - Clients get the same cards as visual choices (§3).
   - Seed set: the 25+ sites in [[sdl-02-trends-2026]] plus [[mobbin-ui-library]] picks. Screenshots are internal reference only and are never published.
3. **A design profile per client.** Each client org stores its chosen direction, token overrides and the cards it approved, next to `BrandDNA`/`BrandPreset`.
   - New agent tool `context_get_design_direction`, beside `context_get_brand`.
   - It feeds `generate-for-org` (closing the gap above), the image-prompt path and the video brand cards.
   - It also ships as a SKILL.md reference pack listed in `outputFileTracingIncludes`.
4. **Quality gates before anything reaches a client:**
   - `npx @google/design.md lint`: tokens and contrast.
   - `npx impeccable detect`: 62 anti-slop checks, no AI needed.
   - The anti-slop list ([[sdl-04-agent-ready-components]] §4).
   - Lighthouse and Core Web Vitals budget.
   - A matched-viewport screenshot compared against the chosen reference card.

## 3. Client side: decisions from Slack or Telegram

The goal is that the client never needs a Synthex login (logins stay Phill/Rana only, per [[synthex]] vision v2). Their chat is the decision surface.

**Linking a chat to an account**
- **Telegram (first):** Synthex issues a one-time, expiring deep link `t.me/<synthex_bot>?start=<token>` for a named approver at a client org. Opening it binds that Telegram user ID to the approver record.
- **Slack (second):** a Synthex Slack app installed into the client's workspace by OAuth, or a Slack Connect channel. The installing user is linked as the approver.
- **New record `ClientChannelLink`:** org, channel (`telegram` | `slack`), external user/chat ID, approver, role, linked/verified/revoked timestamps. Unlinking is one command or button.

**Decision cards.** A message with the rendered preview image (post, page section or design) and buttons:
- Approve
- Request changes (free text goes to `ApprovalComment`)
- Pick A / B / C, which shows 2–3 place cards when choosing a direction

**What happens on a tap**
1. The inbound route verifies the sender: Slack signing secret (the verifier already exists) or Telegram's webhook `secret_token`.
2. It maps the chat user to their linked approver and checks that approver's role. This replaces `'*'`.
3. It calls the existing approval action with the content fingerprint from #1068, so the decision binds to the exact version shown. If the content changed after the card was sent, the tap is refused with "this changed, here's the new version".
4. It records the decision once (deduplicated by callback ID) and updates the audit trail and `TeamNotification`.
5. It sends a signed `approval.decided` event to Unite-Group CRM, which uses the unused `UNITE_GROUP_WEBHOOK_SECRET`.

**Safety rules**
- Link tokens are single-use and expire.
- No secrets or credentials in chat.
- Previews are watermarked "draft".
- Publishing still runs through the existing blocker checks. The chat can approve but never bypass them.
- Callbacks are rate-limited.
- Every decision is traceable to a person and a version.

## 4. Proposed slices (to confirm at the grill)

| # | Slice | Depends on |
|---|---|---|
| S1 | Library repo: 9 DESIGN.md directions, generated tokens, 20 seed place cards, CI lint | none |
| S2 | `context_get_design_direction` + client design profile + `generate-for-org` reads it | S1 |
| S3 | Telegram decision loop for ONE internal org (one of Phill's own businesses): link, card, approve/changes, version-bound | #1068 merged |
| S4 | Approver roles replace `'*'`; signed `approval.decided` to Unite-Group | S3 |
| S5 | Slack app with the same cards | S3 |
| S6 | Direction picker: client chooses a style from place cards in chat | S1, S3 |

## 5. Still open

- **RABBIT HOLE:** Slack app distribution. Installing into outside workspaces may need Slack's app review, while Slack Connect avoids it. Decide at the grill.
- **RABBIT HOLE:** identity. A Telegram account isn't a verified person; the one-time link is sent to the approver's known email.
- **RABBIT HOLE:** screenshot rights for place cards. Internal reference use only; client-facing cards should use our own renders where possible.
- **RABBIT HOLE:** which existing approve path the chat calls. There are two, the generic queue and Studio drafts. Recommendation: the generic queue, with Studio drafts raising an `ApprovalRequest`.
- **Not verified yet:** whether `@google/design.md` and `impeccable detect` run cleanly in Synthex CI (Node 22).

---
type: wiki
source: "Founder Obsidian Source note ‘This 1 Claude Skill fully replaces your Higgsfield Subscription’ — NOT PRESENT on this machine (see Provenance). Reconstructed from: geeky-gadgets.com/claude-generate-skill-higgsfield-alternative/ ; heatherbcooper.substack.com/p/how-i-built-a-claude-ai-workflow ; github.com/robonuggets/higgsfield-skill (counter-example)"
integrated: 2026-08-01
tags: [higgsfield, claude-skills, image-generation, video-generation, kie-ai, fal-ai, cost-control, media-gen]
updated: 2026-08-01
---

# One Claude Skill Instead of a Higgsfield Subscription

**Tier 3** — creator/aggregator content, no first-party pricing page verified at ingest.
The *pattern* is durable; the *numbers* below are as-claimed and need a price-page check before
anyone acts on them.

## Provenance — read this first

The founder asked to pull the Obsidian Source note titled *"This 1 Claude Skill fully replaces
your Higgsfield Subscription"*. **That note does not exist on this machine.** Verified 2026-08-01:
`~/2nd Brain` is a symlink to `~/2nd-brain`; no file matching `*Higgsfield*` exists anywhere in the
vault, `git ls-tree origin/main` has no such path, and the mini (`mini-ts`) was unreachable
(SSH timeout) to check there. The vault propagates by git, not Obsidian Sync, so a note captured on
another device has not landed here.

This page is therefore **reconstructed from the public sources the title points at**, not distilled
from the founder's clipping. If the original note carries a specific creator's skill repo, re-ingest
and reconcile — do not assume this page covers it.

## Thesis

Higgsfield's value is *aggregation* — one login in front of Seedance, Sora, Veo, Kling, Nano Banana,
GPT Image, Flux. That aggregation is rentable, not owned. A Claude skill that calls the underlying
model APIs directly (kie.ai, fal.ai, WaveSpeed) reproduces the aggregation inside Claude Code at
per-generation cost, with no monthly floor and no platform content licence.

The skill is the aggregator. That is the whole idea.

## The economics (as claimed — unverified)

| | Higgsfield | Direct-API skill |
|---|---|---|
| Floor | ~$49/mo minimum | $0 |
| 2K image | ~$0.31–0.34 | ~$0.05 (kie.ai) |
| Content terms | platform may use your generated content | you retain output + data |
| Model access | curated suite behind one OAuth | 60+ models, per-provider keys |

At the claimed rates the crossover is roughly **~160 images/month** — below that the subscription is
pure loss; above it the direct route is still ~6× cheaper per image. Treat as an order-of-magnitude
argument, not a quote.

## The build (two-skill shape)

The method that circulates is two skills, not one — worth keeping separate because they fail
differently:

1. **`/prompt-gen`** — turns a raw creative idea into a *tool-optimised* prompt. Encodes how each
   model "thinks" (Kling vs Veo vs Midjourney vs Runway phrase differently). ~364 lines in the
   reference implementation. This is the part that actually carries quality.
2. **`/ai-generate`** — provider binding, model selection, credential storage, submit + poll,
   download to a local project folder (separate `Image/` and `Video/` dirs). This is the part that
   carries cost.

Setup: get provider API keys → configure the skill with keys + cost ceilings → extend the model
table as new models ship. Outputs land in the repo, not a browser download; kie.ai also holds them
cloud-side ~14 days.

## Gotchas

- **Seedance 2.0 rejects human face references consistently.** For human-subject work, Kling 3.0
  remains the fallback. Any pipeline that assumes one model handles both product and people will
  fail on people.
- **kie.ai has intermittent reliability** at its price point — fine for batch/exploratory, risky for
  a deadline render. Keep a second provider configured.
- **The inverse skill exists and is easy to confuse.**
  [`robonuggets/higgsfield-skill`](https://github.com/robonuggets/higgsfield-skill) wraps the
  *Higgsfield MCP* (`https://mcp.higgsfield.ai/mcp`) and **requires** an active Higgsfield
  subscription. Same keywords, opposite direction. If someone in the estate says "the Higgsfield
  skill", establish which one before wiring it.

## Why it matters to the estate

- Several existing pages are **built on the Higgsfield MCP as a paid dependency** —
  [[fable-5-cinematic-3d-websites-higgsfield-2026-07-08-ingest]] (video-as-frames scroll sites),
  [[content-automation-blotato-higgsfield-zubair-2026-07-08b-ingest]] (social autopilot),
  [[video-to-video-editing-pipeline-saraev-2026-07-08b-ingest]]. This page is the substitution path
  for the render layer in all three: swap the MCP call for a direct-API skill, keep the method.
- The estate already runs a media-gen route — **Artlist MCP** (`artlist-mcp` skill, live model
  discovery, credit-spend gate). The correct read is *not* "add a third media stack" but: the
  direct-API skill is the **cost-controlled fallback for models Artlist doesn't carry**, and the
  cost-approval checkpoint pattern is already solved by `artlist-mcp` and should be reused rather
  than reinvented.
- Standing rule per [[media-gen-credential-hygiene]] applies unchanged: **never credential-hunt.**
  Provider keys go through the existing secret path; a skill that stores API keys in plaintext under
  `~/.claude/` is not shippable in this estate.
- The 2026-05-14 verdict in [[_archive-may-2026/research-agentic-platforms-2026-05-14]] was
  **"skip Higgsfield"**. This ingest is consistent with that call and now supplies the *how*.

## Not decided

No build authorised by this ingest. If the founder wants it, the shape is a `media-gen-direct`
skill: provider table + per-generation cost display + spend ceiling + approval gate reusing the
`artlist-mcp` pattern, keys via the existing secret route. Cross-check kie.ai/fal.ai live price
pages first — every number on this page is second-hand.

## Sources

- Geeky Gadgets — "Claude Skill Workflow Replaces Higgsfield Monthly Subscriptions"
  <https://www.geeky-gadgets.com/claude-generate-skill-higgsfield-alternative/>
- Heather B Cooper — "How I built a Claude AI workflow that generates images and video on demand"
  <https://heatherbcooper.substack.com/p/how-i-built-a-claude-ai-workflow>
- `robonuggets/higgsfield-skill` (counter-example — subscription-dependent)
  <https://github.com/robonuggets/higgsfield-skill>

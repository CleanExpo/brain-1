---
type: wiki
source: "Claude Fable 5 Writes, Designs & Schedules All My Content Automatically — Zubair Trabzada / AI Workshop (YouTube LmfIIpWgaFQ, 2026-07-06)"
integrated: 2026-07-08
tags: [content-automation, mcp, social-media, higgsfield, blotato, brand-voice, fable-5]
updated: 2026-07-08
---

# Social-Media Autopilot — Fable 5 + Higgsfield + Blotato

No-code social pipeline: **Claude Fable 5 as the brain, two MCP connectors as the hands.**
Set up once, approve from your chair, and it researches the niche, writes in your brand voice,
designs the visuals, and posts to up to nine platforms — daily or on schedule. Positioned as a
$500–2,500/mo done-for-you service for creators, coaches, local businesses, or agencies.

## The stack (three parts)

1. **Brand voice file** (`brand-voice.md`) — the load-bearing asset. Attach a template, prompt
   Claude to *interview you one question at a time and push back on vague/generic answers*. Output
   captures identity, audience, offers/CTAs, voice rules, signature phrases, stories, and provable
   proof. Do it once; retrieve it thereafter. It also encodes **per-platform tailoring rules**
   (the MD file tells Claude to format differently per channel) — this is what makes one prompt
   yield IG "meme energy" + 5 hashtags vs a 1400-char LinkedIn builder story.
2. **Higgsfield MCP** — image/video generation studio (Nano Banana Pro, Seedance/Veo, Kling, etc.).
   Handles carousels (highest-engagement format) and short-form video. Custom connector: Settings →
   Connectors → Manage → add custom connector → paste Higgsfield MCP URL → connect/authorize.
   Acknowledged as expensive — "the price of automation."
3. **Blotato MCP** — auto-posting to all 9 platforms (IG, X, LinkedIn, TikTok, FB, YouTube, +more).
   Connect each social account in Blotato Settings, then add Blotato's MCP URL as a custom connector
   in Claude. It only posts to platforms you've connected.

## Operating pattern

- Prompt shape: *"create a carousel for IG/LinkedIn/X, each tailored to its platform, in my brand
  voice; use Higgsfield to generate images and Blotato to post to all three."* Optionally attach a
  screenshot as a design reference.
- Claude checks both MCP connections, generates assets against the brand voice + reference, and
  publishes. Fable 5's effort set to **extra/high** for this work.
- **Scheduling**: use Blotato "routines" (calendar) OR a Claude Code weekly prompt (*"read my
  brand-voice.md, ask me 3 questions but for the week"*) to run daily posting on autopilot.
- Video costs more tokens/money than images; carousels are the cheap, high-performing default.
- Troubleshooting = screenshot the error to Fable 5; problem-solving is its strong suit.

## Why it matters to the estate

Direct, low-code analogue of our own `brand-video` / `faceless-video` pipelines but built entirely
on **hosted MCP connectors** instead of ffmpeg/ElevenLabs scripting — worth noting as the
competitor/consumer baseline. The brand-voice-file-as-SSOT + per-platform tailoring rules mirror
our Personas + brand-guardian discipline. Blotato is a candidate posting layer where our YouTube-API
upload path is narrow. Higgsfield MCP already appears in the estate for cinematic 3D sites
([[fable-5-cinematic-3d-websites-higgsfield-2026-07-08-ingest]]); this is a second, content-ops use.

## Related

- [[fable-5-cinematic-3d-websites-higgsfield-2026-07-08-ingest]]
- [[claude-marketing-full-course-mesarich-2026-07-08b-ingest]]
- [[brand-guardian]]
- [[faceless-video-substrate]]
- [[claude-fable-5-launch-2026-06-10]]

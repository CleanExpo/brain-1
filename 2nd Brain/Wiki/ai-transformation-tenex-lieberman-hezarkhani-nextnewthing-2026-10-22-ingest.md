---
type: wiki
source: "Why is Morning Brew’s founder selling “AI Transformation”? — The Next New Thing (YouTube 2CmZ_6ji5Jk, published 2025-11-05, 1:01:42)"
integrated: 2026-10-22
creator: The Next New Thing
guest: "Alex Lieberman and Arman Hezarkhani (co-host Jesse Pujji)"
tags: [catalogue, ai-services, next-new-thing, ai-transformation, free-diagnostic, output-based-pricing, ai-dev-shop, claude-code, custom-gpts]
service_ideas:
  - {name: "Free AI diagnostic that leads into paid work", category: "ai-implementation", how_they_sell: "Claimed: two-week, mostly automated diagnostic with about 3 hours of stakeholder interviews; half of clients came through it", unite_group_fit: "Direct analogue of our initial review: a free automated site scan + short call that converts into the redesign engagement"}
  - {name: "Paid AI audit (survey, 10–20 interviews, data requests, report with lift vs reward)", category: "ai-implementation", how_they_sell: "Company-wide survey maps where to look; interviews and product walkthroughs find drop-off points; recommendations priced by cost versus business goal", unite_group_fit: "Pattern for a paid deeper website/funnel audit tier: find drop-off points and rank fixes by effort versus enquiries"}
  - {name: "AI-powered dev shop paid on output, on 12-month contracts", category: "website", how_they_sell: "Claimed: no hourly billing; clients pay and engineers are paid on output; prototype each feature first, then build to the client's brand book", unite_group_fit: "Supports fixed, output-based pricing for redesigns and an ongoing retainer after build"}
  - {name: "Book-based custom GPT facilitator (e.g. EOS implementer)", category: "agents-ops", how_they_sell: "Alex built custom GPTs loaded with a business framework and company context that question him step by step", unite_group_fit: "Our suggestion: an intake facilitator agent that asks the client questions one at a time instead of a long form"}
  - {name: "Reusable 'Lego block' agents resold across clients (usage-based)", category: "agents-ops", how_they_sell: "Build e.g. a sales co-pilot at cost, charge on usage, reuse about 90% for the next client", unite_group_fit: "Synthex: reusable per-industry redesign components and agents; margin rises with each reuse"}
tools: ["Claude Code", "Codex CLI", "Cursor", "ChatGPT custom GPTs", "GPT-5 Pro", "Playwright MCP", "EOS / Traction", "LinkedIn"]
updated: 2026-10-22
---
# Selling "AI transformation" (Alex Lieberman and Arman Hezarkhani, Tenex)

| Field | Value |
|---|---|
| URL | https://www.youtube.com/watch?v=2CmZ_6ji5Jk |
| Channel | The Next New Thing (host Andrew Warner, co-host Jesse Pujji) |
| Guests | Alex Lieberman (Morning Brew co-founder) and Arman Hezarkhani, co-founders of Tenex (written "10X" in captions), an AI-powered engineering and AI transformation firm (as stated). Jesse Pujji (Ampush founder, as stated) co-hosts and is described as Alex's friend. |
| Published | 05/11/2025 |
| Length | 1:01:42 |
| Evidence tier | Tier 3 creator content. No sponsor stated in description or transcript. Guests are promoting their own firm; the description's "About Tenex" is promotional copy. Revenue was not disclosed. |

## What the video actually is
- A conversation and partial debate on whether "AI transformation" is a durable business or a door-opener for engineering work.
- Two concrete sales mechanics: a free diagnostic and a paid audit.
- Demos (33:00): a book-trained custom GPT used as a facilitator, Claude Code spinning up research sub-agents, and Claude Code driving a browser to send a LinkedIn DM.

## Playbook / method as taught
1. 00:50 Lead with "AI transformation" positioning; most revenue is actually engineering, but the positioning wins engineering clients (19:49).
2. 03:16 Sell 12-month engineering contracts as the recurring base, then use them as the way in for transformation work.
3. 05:15 Price on output, not hours; pay engineers on output too to attract top talent.
4. 09:36 Delivery: for each feature request, prototype first, confirm behaviour with the client, then build production code using the client's brand book for UI.
5. 11:10 Engineers break work into micro-tasks and manage several coding agents in parallel terminals.
6. 19:49 Free diagnostic: two weeks, mostly automated, about 3 hours of stakeholder interviews; produces a short report.
7. 20:38 Paid audit: company-wide survey to map the organisation, 10–20 interviews, data requests and deep research; report aligned to business goals.
8. 22:14 Example audit: a billboard ad platform; walking the self-serve flow revealed drop-off at the creative step and at two human moderation steps; recommendations included AI creative feedback, AI moderation and a billboard generator, each scored by cost versus reward.
9. 26:52 Jesse's framing: drop the word "AI"; the pitch is building technology faster and cheaper, starting from a real business problem.
10. 34:01 Custom GPT as facilitator: upload a framework and company context, have a strong model write the instructions, then let it question you step by step.
11. 38:51 Claude Code sub-agents for parallel research into a markdown business plan; Playwright MCP for browser actions.
12. 55:33 Jesse's warning: services fail when pipeline and delivery collide and margins creep through scope; track margin per client or pod. Narrow focus makes output-based pricing predictable.

## Offers, pricing and numbers claimed
- Output of production software rose about 5x after Arman's re-scaffolded process with two people — claimed by Alex Lieberman (02:27).
- Best engineer will make US$1M cash next year — claimed by Alex Lieberman (05:40).
- Half of clients came through free diagnostics — claimed by Alex Lieberman (19:49).
- Built a mobile app that reached 20th in the App Store — claimed by Arman Hezarkhani.
- EOS implementers can charge about US$15,000 a day — claimed by Alex Lieberman.
- Reusable agent: about 90% of a sales co-pilot transfers between clients — claimed by Arman Hezarkhani.
- MIT study finding about 95% of gen-AI projects fail — cited by Alex Lieberman; not checked here.
- Third-party engineering market US$1–3 trillion a year — from a ChatGPT answer read out by Jesse Pujji; not authoritative.
- Ampush growth business ARR claims — made by Jesse Pujji about his own company.

## Tools, repos and links named
- The Next New Thing community: https://thenextnewthing.ai/ (only URL in the description)
- Named without links: Claude Code, Codex CLI, Cursor, ChatGPT custom GPTs, GPT-5 Pro, Playwright MCP, EOS and the book "Traction", LinkedIn.

## What to reuse for Unite-Group
- **Website-redesign intake:** our suggestion — replace a long form with a facilitator agent that asks one question at a time, like Alex's EOS GPT, and records answers into the client profile.
- **Site scan / brand persona:** our suggestion — add a journey walk-through to the scan (enquiry form, quote request, booking) to find where visitors drop off, mirroring the billboard audit.
- **Initial review:** strongest idea — a free, mostly automated diagnostic with a short human call, delivered as a report tied to the client's goals, is what Tenex says brings in half its clients. Our initial review can be exactly this, with each recommendation scored by effort versus expected enquiries.
- **Flashcards:** our suggestion — "prototype first, then confirm" maps to showing clickable style options before committing to the build.
- **Build:** build to the client's extracted brand book so UI decisions are settled upfront (Tenex practice).
- **Pricing / retention:** output-based fixed pricing plus a post-launch retainer; track margin per client to catch scope creep (Jesse's advice).
- **Sales:** position around business problems (more calls, bookings), not "AI".

## Cautions
- No revenue disclosed; most claims are self-reported and promotional.
- The 95% and trillion-dollar statistics are second-hand or from a chatbot.
- The demo of Claude Code auto-sending a LinkedIn DM likely conflicts with LinkedIn's terms on automation; do not use for client outreach. "Yolo mode" (skipping permissions) is not appropriate for Synthex.
- Uploading a purchased book PDF into a GPT may breach copyright licence terms.
- Output-based pricing carries rework risk, as the co-host points out.

Single quote: "the word AI is stupid" — Jesse Pujji (co-host), 26:52

Related: [[website-revamp-with-claude-tjin-2026-10-19-ingest]], [[ai-service-ideas-catalogue]], [[ai-engineering-firm-tarun-thummala-pressw-nextnewthing-2026-10-22-ingest]]

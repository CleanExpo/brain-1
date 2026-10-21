---
type: wiki
source: "YC’s no-fluff playbook for scaling past $10M ARR (with Garry Tan) — The Next New Thing (YouTube r70l1TBkI_k, published 2025-10-21, 49:33)"
integrated: 2026-10-22
creator: The Next New Thing
guest: "Garry Tan (President and CEO, Y Combinator)"
tags: [catalogue, ai-services, next-new-thing, vertical-ai, trades, voice-receptionist, prompt-iteration, script-writing, context-engineering]
service_ideas:
  - {name: "Vertical AI phone/customer-support for trades (Avoca for HVAC)", category: "voice-receptionist", how_they_sell: "Trades spend ~1% of revenue on software but 5–6% on people answering phones and scheduling; AI takes that larger wallet", unite_group_fit: "Strong: AI receptionist/scheduling add-on for Unite-Group's trade and restoration clients; ties to RestoreAssist audience (our suggestion)"}
  - {name: "Niche CRMs and workflow apps per vertical", category: "ai-implementation", how_they_sell: "Garry expects many vertical CRMs (for podcasters, HVAC) rather than a few giants", unite_group_fit: "Medium: small custom client portals/booking tools built with code-gen as a Unite-Group project service (our suggestion)"}
  - {name: "Self-improving script prompt from your best-performing content", category: "content", how_they_sell: "Feed top scripts to a long-context model, extract what they share, write new scripts from notes, then have the session rewrite the prompt; repeated 20–30 times", unite_group_fit: "Strong: Synthex per-client copy and video-script prompts that improve with each approved piece (our suggestion)"}
  - {name: "Task decomposition with evals for reliable AI output (CaseText method)", category: "agents-ops", how_they_sell: "Cut a big question into small human-sized steps, test many input/output pairs, demo a jaw-dropping capability to close buyers fast", unite_group_fit: "Medium: method for building Synthex's site scan and review steps reliably (our suggestion)"}
tools: ["CaseText", "GPT-3", "GPT-4", "ChatGPT (canvas)", "Gemini 2.5", "Claude", "Claude Code", "Avoca", "ServiceTitan", "Read AI", "Jasper", "Rosebud AI", "ElevenLabs agents", "Wispr Flow", "Replit", "Lovable", "Cursor", "Salesforce", "HubSpot", "Close", "Heroku", "Posterous"]
updated: 2026-10-22
---
# YC's no-fluff playbook for scaling past US$10M ARR — Garry Tan

| Field | Value |
|---|---|
| URL | https://www.youtube.com/watch?v=r70l1TBkI_k |
| Channel | The Next New Thing (host Andrew Warner) |
| Guest | Garry Tan, President and CEO of Y Combinator (per description) |
| Published | 21/10/2025 |
| Length | 49:33 |
| Evidence tier | Tier 3 creator content. Guest leads an investor that funds the startups he cites, so examples promote YC companies. No sponsor in description; description links Garry's video-script prompt via a host short-link. |

## What the video actually is
- A wide-ranging interview with YC's CEO on why vertical AI startups are growing fast, plus YC's internal changes.
- Two parts are directly useful: the vertical-AI-for-trades economics (Avoca vs ServiceTitan) and Garry's self-improving script prompt.
- Large sections are YC governance, founder demographics, San Francisco and AGI speculation, with little service value.
- No demos; all examples are described verbally.

## Playbook / method as taught
1. **Decompose for reliability (04:00–07:05).** CaseText made LLMs usable in law by cutting questions into small steps a human would do (e.g. score each paragraph for a timeline), with input/output tests and evals; Garry calls this early context engineering.
2. **Sell with a feat of strength (08:05).** A demo so striking (finding a subtle joke in a large email corpus) that buyers want it immediately; sales cycles shortened, per Garry.
3. **Go vertical (09:07–11:09).** Adapt frontier models to unglamorous, fragmented industries; HVAC firms spend far more on phone and scheduling staff than on software, so AI support targets that bigger spend.
4. **Expect niche software everywhere (19:17–22:21).** Code-gen makes custom software affordable for small trades; vertical CRMs and apps multiply.
5. **Self-improving script prompt (30:27–35:30).** (a) Feed your top-performing video scripts to a long-context model and ask for the shared features; (b) turn those into a prompt; (c) give it rough notes to draft a new script; (d) edit it like directing a junior writer in a canvas; (e) at the end, ask it to output an improved prompt from the session; (f) repeat. After 20–30 rounds it holds a set of personal *tricks* (cold opens, authority quotes, sentence rhythm).
6. **Inject your own voice (36:30).** Without your direction the output is *slop*, per Garry.
7. **Wrappers to businesses (45:38–47:39).** Prompt-built MVPs prove demand; real engineering skill multiplied by AI tools makes them durable.

## Offers, pricing and numbers claimed
- YC companies with 10–20 people reaching US$10–20M annual revenue in 10–20 months — claimed by Garry Tan (11:09).
- Average revenue growth during the 12-week batch now ~10% per week (some batches 15–20%), up from roughly 2–4% — claimed by Garry Tan (12:10).
- HVAC firms spend ~1% of revenue on software and ~5–6% on people handling phones and scheduling — claimed by Garry Tan (10:09–11:09).
- Claude Code team writes ~95% of its code with Claude — claimed by Garry Tan, citing a podcast (18:15).
- YC applicants aged 18–22 up more than 100% year on year; 25–30 down 10–20% — claimed by Garry Tan (24:23).
- Script writing cut from 2–3 hours to a commute — claimed by Garry Tan (33:29).
- No service prices given.

## Tools, repos and links named
- CaseText; GPT-3, GPT-4, ChatGPT canvas; Gemini 2.5 (long context); Claude, Claude Code.
- Avoca (captioned *AOA*; named in chapter title), ServiceTitan, Read AI, Jasper, Rosebud AI, ElevenLabs agents, Wispr Flow, Replit, Lovable, Cursor, Salesforce, HubSpot, Close, Heroku, Posterous.
- Description links: https://thenextnewthing.ai/ and Garry Tan's video creation prompt at https://l.thenextnewthing.ai/r/OD14YA (host short-link; not opened).

## What to reuse for Unite-Group
- **Website-redesign intake:** ask how the client currently handles phone enquiries and bookings; for trades this flags an AI receptionist/scheduling upsell, where Garry says most of their non-staff spend sits (our suggestion, from 10:09).
- **Site scan / brand persona:** apply the CaseText method to the scan: break *analyse this site* into small checked steps (extract colours, fonts, tone, page inventory) each with test cases, instead of one big prompt (our suggestion, from 06:03).
- **Initial review:** lead with one striking finding the owner did not expect, Garry's *feat of strength* idea applied to SMEs (our suggestion, from 08:05).
- **Flashcards:** no direct link.
- **Build / content:** seed each client's copy prompt from their best existing pages or posts, and after every approved round have the session rewrite the prompt; the prompt improves with use (30:27–35:30).
- **AEO/SEO:** no direct content.
- **Sales:** vertical positioning (e.g. *websites and AI phone handling for restoration and trade businesses*) echoes Garry's case for going narrow (our suggestion).
- Quote: "if you don't do it then then it's slop" — Garry Tan on adding your own voice (36:30).

## Cautions
- Guest runs YC; the companies and growth rates he cites are YC portfolio claims, unaudited.
- HVAC spend ratios are US industry figures as stated by Garry; Australian trades may differ.
- AU-specific (our suggestion): AI phone receptionists must handle call recording consent under state surveillance laws and disclose that callers are speaking to AI; Spam Act and Do Not Call Register rules apply to any outbound calling.
- AGI/abundance and *200x engineer* remarks are opinion.
- Garry's prompt link is via a host short-link and was not reviewed for this note.

Related: [[website-revamp-with-claude-tjin-2026-10-19-ingest]], [[ai-service-ideas-catalogue]], [[every-ai-first-apps-dan-shipper-nextnewthing-2026-10-22-ingest]]

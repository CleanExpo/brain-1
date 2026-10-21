---
type: wiki
source: "Top repo explained: builds product + lands customers — The Next New Thing (YouTube BcNAQynKUk4, published 2026-10-05, 19:44)"
integrated: 2026-10-22
creator: The Next New Thing
guest: "Affaan Mustafa"
tags: [catalogue, ai-services, next-new-thing, agents-ops, open-source, claude-code, tdd, outreach, orchestration]
service_ideas:
  - {name: "Idea-to-prototype build with chained agent skills (ECC)", category: "ai-implementation", how_they_sell: "Free open-source repo; spread through GitHub trending; community-contributed skills", unite_group_fit: "Medium: internal Synthex engineering method (plan, then TDD, then build in small chunks), not a client offer (our suggestion)"}
  - {name: "Auto-generated promo video plus personalised outreach to your own network", category: "sales-outreach", how_they_sell: "Shown live: the agent found ICP contacts on X and drafted DMs from private history", unite_group_fit: "Low as-is (privacy and Spam Act risk); the promo-video step is medium for Synthex content (our suggestion)"}
  - {name: "'Roast your pitch' scorer (demo product)", category: "other", how_they_sell: "One-shot demo built live; not public", unite_group_fit: "Low; the idea of a scored critique matches our 'initial review' (our suggestion)"}
tools: ["ECC (formerly Everything Claude Code)", "ecc.tools", "Claude Code", "tmux", "1Password CLI", "X (Twitter) DMs", "Zapier"]
updated: 2026-10-22
---
# ECC: an open-source skill stack that plans, builds, markets and pitches a product (Affaan Mustafa)

| Field | Value |
|---|---|
| URL | https://www.youtube.com/watch?v=BcNAQynKUk4 |
| Channel | The Next New Thing (host Andrew Warner) |
| Guest | Affaan Mustafa, creator of ECC; introduced as an Anthropic hackathon winner who has since sold a company (he deflected on details) |
| Published | 05/10/2026 |
| Length | 19:44 |
| Evidence tier | Tier 3 creator content. Presented by Zapier. The guest is demoing his own repo and site. The star count is inconsistent: the intro says about a quarter million, later 271,000. |

## What the video actually is
- A live run of ECC in an orchestrator pane driving several tmux panes. In about 20 minutes it builds a toy app, makes a promo video and drafts personal DMs.
- The product was an old, deliberately silly idea from his notes, a pitch "roaster", not something market-tested.
- The most important part, the long planning phase, was described but not shown (16:42).
- One real DM was sent to a contact during the recording.

## Playbook / method as taught
1. **00:39** Give the orchestrator the task. It uses ECC skills: plan, spec, test-driven development.
2. **02:47** Pull secrets from a password-manager CLI at run time so no environment files are left lying around.
3. **03:21** Fan work out to parallel panes and watch only the orchestrator's summary. Glance at diffs only when direction looks off.
4. **04:11** TDD loop: agents write failing tests first, then code until they pass.
5. **07:22** Why ECC exists: to add repeatable engineering discipline to free-form prompting. Now that models do the basics, it has moved into niche skills (Kotlin, C++, quant finance and others).
6. **07:22** Chain skills so one session goes from product to video to distribution without leaving the orchestrator.
7. **09:28** Get outside opinions fast. Iterate with real people so the agents do not end up steering you. Know your ICP. Present to investors in the frame they care about.
8. **12:34** The outreach skill searched his X network for ICP-matching founders and drafted DMs that referenced private DM history and earlier promises, written in his style.
9. **14:37** A one-shot promo video, then send it with the message asking for honest feedback.
10. **15:40** The real start: a plan skill that challenges your idea, plus deep research on the market. Keep revising the spec/PRD. He has used sub-agents to write a 72-page vision document before building in small chunks (16:42).
11. **16:42** Ask Claude to recommend which ECC skills to chain for your project.

## Offers, pricing and numbers claimed
- About 250,000 to 271,000 GitHub stars and almost 400 contributors. Claimed by Andrew Warner and Affaan Mustafa.
- A build plus video plus outreach "within an hour" or "under 20 minutes". Claimed by Affaan Mustafa. It was a one-shot localhost demo.
- He won an Anthropic hackathon with a customer-discovery platform and sold a company. Andrew Warner's introduction. Details not given.
- No pricing. ECC is free and open source.

## Tools, repos and links named
- ECC: https://github.com/affaan-m/ECC (from the description)
- ECC Tools: https://ecc.tools/ (from the description)
- Zapier: https://zapier.com/ (sponsor)
- Named in the transcript: Claude Code, tmux, 1Password CLI, X DMs.

## What to reuse for Unite-Group
- **Website-redesign intake:** borrow the "challenge the idea" planning dialogue for the client brief. The agent asks what they have not considered and runs quick market research before the brief is frozen (our suggestion).
- **Site scan / brand persona:** not covered.
- **Initial review:** a scored critique with "one change" is a clear format for the initial review (our suggestion, inspired by the roaster demo).
- **Flashcards:** not covered.
- **Build:** a spec first, failing tests first, small chunks and an orchestrator summary. This already matches Synthex's gates. Secrets come from a vault at run time, never from files (our suggestion).
- **AEO/SEO:** not covered.
- **Content:** auto-generated promo video for each delivered site, as a launch asset for the client (our suggestion). In Synthex it must go through the grounded video pipeline.
- **Sales:** ask a short list of warm contacts for honest feedback, not a sale. Draft by agent, send by a human.

## Cautions
- The outreach step mined private DM history to personalise messages. Under Australia's Privacy Act and the Spam Act 2003 (which covers commercial electronic messages, including DMs), automated commercial messages from scraped or private context are high-risk. Do not replicate this for clients.
- Sending messages on someone's behalf from their account needs explicit consent each time.
- The star count is inconsistent within the video. Treat popularity numbers as unverified.
- A demo-grade app and video are not production quality. The demo left the link out because the app was on localhost only.
- Quote (Affaan Mustafa, 10:30): get "a lot of outside counsel and opinion, not just your own self".

Related: [[website-revamp-with-claude-tjin-2026-10-19-ingest]], [[ai-service-ideas-catalogue]], [[agent-retainer-nick-vasilescu-nextnewthing-2026-10-22-ingest]], [[zero-employee-agents-shashank-agarwal-nextnewthing-2026-10-22-ingest]]

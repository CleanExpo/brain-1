---
type: wiki
source: "Send shockingly effective AI-powered sales emails — The Next New Thing (YouTube CNUIbaa2l8Y, published 2026-01-29, 42:31)"
integrated: 2026-10-22
creator: The Next New Thing
guest: "Kristen Jeffrey"
tags: [catalogue, ai-services, next-new-thing, cold-email, abm, zapier, multi-agent, human-in-the-loop, sponsored]
service_ideas:
  - {name: "AI-personalised cold email from a spreadsheet (one-time setup service)", category: "sales-outreach", how_they_sell: "Host says some people sell this as a simple set-up-once service to open the door to more AI integrations", unite_group_fit: "Unite-Group's own sales: research each SME's site before outreach and draft a personal note offering a redesign review; human approves each send"}
  - {name: "Multi-agent account research before outreach (orchestrator + research agents)", category: "agents-ops", how_they_sell: "Zapier's internal ABM: orchestrator calls agents for relationship history, product usage and account value, writes results to a table", unite_group_fit: "Synthex intake: orchestrator calling separate agents for site scan, brand persona, analytics and competitors, each reusable"}
  - {name: "Campaign router agent with persona-specific child agents drafting into Gmail", category: "sales-outreach", how_they_sell: "Parent agent routes by persona to child agents; drafts land in the sender's Gmail for human review", unite_group_fit: "Per-industry draft agents (restoration, training, trades) for Unite-Group outreach; drafts only, never auto-send"}
tools: ["Zapier", "Zapier Copilot", "Zapier Tables", "Zapier Agents", "AI by Zapier", "Email by Zapier", "ChatGPT", "Claude", "Google Sheets", "Gmail", "HubSpot", "Glean", "Slack", "Zendesk", "Gong", "Databricks", "Looker", "Notion", "Help Scout", "Lovable"]
updated: 2026-10-22
---
# AI-powered sales emails with Zapier (Kristen Jeffrey, Zapier)

| Field | Value |
|---|---|
| URL | https://www.youtube.com/watch?v=CNUIbaa2l8Y |
| Channel | The Next New Thing (host Andrew Warner) |
| Guest | Kristen Jeffrey, Senior Demand Generation Specialist at Zapier (as stated) |
| Published | 29/01/2026 |
| Length | 42:31 |
| Evidence tier | Tier 3 creator content, and effectively sponsor content: presented by Zapier, guest is a Zapier employee demonstrating Zapier features, host describes a partnership with Zapier. Treat as a product demo. |

## What the video actually is
- A live screen-share in two parts: a public Zapier template for personalised cold email from Google Sheets, then Zapier's internal account-expansion (ABM) workflow.
- Shows real configuration steps, including bugs fixed live (missing subject, no-reply sender).
- The internal workflow uses dummy data; guest says it is about V2, moving to V3.

## Playbook / method as taught
1. 02:24 Start from Zapier's public template: Google Sheets row → AI step writes email → send.
2. 05:06 Swap the ChatGPT step for "AI by Zapier" or Claude; map first name and company from the sheet.
3. 06:09 Prompt the AI to look for public mentions of a topic at the company, then draft a short email asking about their plans.
4. 07:12 Improve tone: use the built-in prompt improver, add example emails you have sent, and set constraints (casual, short paragraphs, no em dashes).
5. 08:33 Prefer sending via Gmail (host's view) so emails come from you and can sit as drafts for review.
6. 10:39 Trigger on each new sheet row; test with your own address first.
7. 14:15 For complex flows, use Zapier Tables instead of Google Sheets because structural edits break zaps less often (guest's claim).
8. 21:00 Build an orchestrator agent that calls three research agents: relationship history (via Glean over Slack, Zendesk, Gong, docs plus public mentions), product AI-usage stats, and account stats (plan, tenure, revenue via Databricks).
9. 25:21 Keep agents single-purpose so they can be reused in other workflows and are easier to debug.
10. 27:00 Use workflows (zaps) for deterministic "if this then that" plumbing and agents for judgement tasks.
11. 30:00 Write status back to the table ("processing", "done") so humans see state.
12. 33:00 Human-in-the-loop: a person picks the campaign and clicks "generate" before drafting, because recipients are high value.
13. 38:06 A campaign-conductor parent agent routes by persona to child agents; new campaigns need only a new child agent.
14. 41:15 A final small zap per sender creates a Gmail draft; nothing auto-sends.

## Offers, pricing and numbers claimed
- The ABM workflow is worth hundreds of thousands of US dollars in revenue, mainly through campaign speed — claimed by Kristen Jeffrey (18:00); no breakdown.
- First manual campaign took two people two weeks of research — claimed by Kristen Jeffrey.
- No pricing for Zapier plans or services was given.

## Tools, repos and links named
- Zapier (sponsor): https://zapier.com/
- The Next New Thing community: https://thenextnewthing.ai/
- The host says the template link is in the show notes, but it is not in the captured description.
- Named without links: Zapier Copilot, Zapier Tables, Zapier Agents, AI by Zapier, Email by Zapier, ChatGPT, Claude, Google Sheets, Gmail, HubSpot, Glean, Slack, Zendesk, Gong, Databricks, Looker, Notion, Help Scout, Lovable.

## What to reuse for Unite-Group
- **Website-redesign intake:** our suggestion — model Synthex intake on the orchestrator pattern: one parent run per new client row that calls single-purpose agents (site scan, brand persona, analytics read, competitor check) and writes status back to the client record.
- **Site scan / brand persona:** keep the scan and persona agents separate and reusable, as she advises, so the same persona agent also serves content and social work.
- **Initial review:** our suggestion — a "generate review" button per client (human-triggered, like her generate step) before anything reaches the client.
- **Flashcards / build:** our suggestion — persona-routed child agents (per industry) could produce industry-specific flashcard sets without changing the main flow.
- **Sales:** for Unite-Group's own outbound, research each prospect's current website first, then draft a short personal note offering a free initial review; drafts land in a Gmail outbox for a human to send.
- **Content:** example-email "knowledge sources" plus explicit style constraints are a cheap way to keep AI copy in a client's voice.

## Cautions
- Sponsor/vendor demo; the revenue claim is unquantified and comes from the vendor.
- Australian Spam Act 2003: commercial emails need consent (express or inferred), sender identification and a working unsubscribe. Cold outreach to scraped lists is risky; inferred consent from conspicuously published business addresses is narrow.
- Pulling internal Slack, support and call data into outreach prompts needs privacy care; she used dummy data on screen for this reason.
- Zapier Tables stability claims are the vendor's; not tested here.

Single quote: "the agent is more just think and do the job" — Andrew Warner (host), 31:03

Related: [[website-revamp-with-claude-tjin-2026-10-19-ingest]], [[ai-service-ideas-catalogue]]

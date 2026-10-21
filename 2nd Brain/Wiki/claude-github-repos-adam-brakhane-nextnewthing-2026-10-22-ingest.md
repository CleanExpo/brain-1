---
type: wiki
source: "Make Claude a better designer & builder — The Next New Thing (YouTube C6WM0XlqxrU, published 2026-05-01, 30:30)"
integrated: 2026-10-22
creator: The Next New Thing
guest: "Adam Brakhane"
tags: [catalogue, ai-services, next-new-thing, claude-code, skills, design-md, templates, github-repos]
service_ideas:
  - {name: "DESIGN.md brand design language extracted from a website", category: "design", how_they_sell: "Free repo (awesome-design-md) of distilled brand styles; Brakhane suggests pointing it at your own site", unite_group_fit: "High: brand-persona extraction output should be a DESIGN.md file that drives every later build"}
  - {name: "Personal project templates / boilerplates with brand and skills baked in", category: "agents-ops", how_they_sell: "Not sold; Brakhane builds his own per output type (memos, internal apps, external apps)", unite_group_fit: "Synthex build: a redesign starter template per client with logo, palette, fonts and AEO pack preloaded"}
  - {name: "Plan-before-build skill packs (superpowers, Karpathy-style skills, gstack)", category: "agents-ops", how_they_sell: "Free GitHub skill packs", unite_group_fit: "Synthex ops: enforce plan and success criteria before building client sites"}
  - {name: "Skills as a distribution and promotion channel", category: "other", how_they_sell: "Publish free skills to get in front of customers, per Brakhane", unite_group_fit: "low to medium: Unite-Group could publish a free 'SME site audit' skill as a lead magnet (our suggestion)"}
tools: ["VoltAgent/awesome-design-md", "garrytan/gstack", "obra/superpowers", "Zapier MCP", "BehiSecc/awesome-claude-skills", "TheDecipherist/claude-code-mastery-project-starter-kit", "anthropics/skills", "JuliusBrussee/caveman", "forrestchang/andrej-karpathy-skills", "Claude Code", "Claude Design", "VS Code", "T3 Code"]
updated: 2026-10-22
---
# Make Claude a better designer and builder: GitHub repos, with Adam Brakhane

| Field | Value |
|---|---|
| URL | https://www.youtube.com/watch?v=C6WM0XlqxrU |
| Channel | The Next New Thing (host Andrew Warner) |
| Guest | Adam Brakhane, software engineer of one to two decades' experience based in St. Louis (as stated) |
| Published | 01/05/2026 |
| Length | 30:30 |
| Evidence tier | Tier 3 creator content. Sponsored by Zapier (segment at 08:15). Resources link is a channel lead-magnet report. Guest is not selling a product in this episode. |

## What the video actually is
- A walk-through of eight GitHub repos plus a Zapier ad, each shown briefly with the guest's opinion.
- Recurring theme: constrain and slow the AI down (planning, success criteria, design language) rather than add power.
- Few live results; the design before/after on slides is the main visual demo.

## Playbook / method as taught
1. Give the model a design language file: copy a brand's site text and style into design.md, then build from it (00:27 to 02:01).
2. Better use: point it at your own business site so logo, colours and fonts flow into everything you make (02:01).
3. Big skill packs (gstack) fill gaps for non-engineers but impose shared biases; prefer smaller, customisable packs (03:09 to 05:05).
4. Plan first: Brakhane spends roughly 1.5 to 2 hours of a 5-hour session researching and planning before code (06:18 to 08:07).
5. Use curated "awesome" lists to shortlist skills instead of testing many (09:27).
6. Start every project from your own template: folders, skills, hooks, brand assets and context already in place; generate the template by pointing Claude at past projects (11:42 to 16:11).
7. Prefer Anthropic's official skills (e.g. PDF, XLSX) because they are tested and updated for new models (16:48).
8. Reduce verbosity to save tokens and keep long sessions accurate (caveman) (19:03).
9. Karpathy-style rules: think before building, simplicity first, surgical changes, define success criteria and tests (24:00 to 28:22).

## Offers, pricing and numbers claimed
- gstack bundles 23 specialists and eight power tools: read from the repo page by Brakhane.
- claude-code-mastery-project-starter-kit had about 296 stars: stated by Warner.
- caveman example cuts a message from 69 to 19 tokens and fewer tokens improve accuracy: claimed by Brakhane from the repo; he could not find the supporting chart on screen.
- LLMs build a custom package instead of using an existing one in almost 70% of cases: claimed by Brakhane citing an unnamed report.
- Current Claude models have a one-million-token context window: claimed by Brakhane.

## Tools, repos and links named
- Resources report: https://thenextnewthing.ai/l/github-claude-code (description)
- Sponsor: https://zapier.com/
- Repos (names from chapters; full URLs not in description): VoltAgent/awesome-design-md, garrytan/gstack, obra/superpowers, BehiSecc/awesome-claude-skills, TheDecipherist/claude-code-mastery-project-starter-kit, anthropics/skills, JuliusBrussee/caveman, forrestchang/andrej-karpathy-skills.
- Also: Zapier MCP, Claude Design, VS Code, T3 Code.

## What to reuse for Unite-Group
- **Website-redesign intake:** none directly.
- **Site scan / brand persona:** the clearest match in this batch. Our suggestion: the scan's output should be a DESIGN.md (palette, type scale, spacing, component style, tone) in the awesome-design-md format, stored per client.
- **Initial review:** our suggestion: present the extracted DESIGN.md to the client in plain English as part of the review ("this is how your brand looks today").
- **Flashcards:** our suggestion: each flashcard is a variant DESIGN.md; the ticked card becomes the locked design file for the build.
- **Build:** start each client build from a Unite-Group template with the AEO pack, analytics wiring and the client's DESIGN.md preloaded (Brakhane's template idea). Add a success-criteria step before build.
- **AEO/SEO:** none directly.
- **Content:** none directly.
- **Sales:** our suggestion: a free downloadable skill or audit as a lead magnet, following the episode's argument that free skills are now a distribution channel.

## Cautions
- Using another brand's distilled design language for a client site risks trade dress and passing-off issues; use it only to learn structure, and use the client's own brand.
- Token and accuracy claims were not demonstrated on screen.
- Repo star counts and contents change quickly; check each repo before adopting.
- Sponsor segment presented as personal endorsement.

Related: [[website-revamp-with-claude-tjin-2026-10-19-ingest]], [[ai-service-ideas-catalogue]], [[claude-marketing-skills-mert-duzgun-nextnewthing-2026-10-22-ingest]], [[agent-loops-matthew-berman-nextnewthing-2026-10-22-ingest]]

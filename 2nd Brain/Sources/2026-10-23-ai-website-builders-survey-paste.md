---
type: source
status: draft
created: 2026-10-23
---

# AI website builders, open-source projects and Hugging Face spaces (pasted by Phill, 23/10/2026)

Provenance: pasted into the Claude Code session by Phill on 23/10/2026 while running /spm for the
Unite-Group Nexus landing page and website factory. The text is an AI-written survey answering
"What are the top AI website creating sites available including Hugging Face and GitHub open-source
products?". It carries no URLs or dates for its claims, so every product fact, licence note and
ranking below is UNVERIFIED until a researcher confirms it on the vendor's or project's own page.
See [[website-build-frontier-2026-10-23]] for the verified version.

## Pasted text (verbatim, lightly reflowed; emoji and image captions removed)

The AI website-building market has moved well beyond Wix-style templates. As of October 2026,
there are options that generate websites, full applications, dashboards, databases and the
underlying source code from a prompt. For your development ecosystem, concentrate on AI builders
that generate reusable code, support GitHub, and can be integrated into existing projects, rather
than platforms that trap you in their hosting environment. Three categories: commercial AI
builders, open-source GitHub projects, and experimental builders on Hugging Face.

### 1. Top commercial AI website builders (ranked by assessed usefulness, not market share)

1. Lovable (lovable.dev). Best overall for rapid app creation. Generates responsive websites and
   applications with database and authentication; supports GitHub integration and further
   development outside the builder.
2. Bolt.new (bolt.new). Prompt-driven development with real code, live previews and multiple
   framework choices. Useful for rapid prototypes and application experiments.
3. v0 by Vercel (v0.app). Excellent for modern React, Next.js and Tailwind interfaces. Strong for
   dashboards, sophisticated UI components and production-oriented frontend development.
4. Replit Agent (replit.com). Combines an AI coding agent, development environment, backend tools
   and deployment. Useful when you want an agent to construct more than just a page.
5. Framer (framer.com). Strong for visually polished marketing websites, animations, landing pages
   and designer-friendly editing. Less suitable when full application-code portability matters.
6. Webflow (webflow.com). Strong visual design tools, CMS, responsive layout control and marketing
   website workflows. Useful for agency-operated client websites.

Other commercial platforms worth comparing: Base44, Hostinger Horizons, Wix AI, Durable and Relume
(business-site creation, application generation, wireframing and managed hosting).

### 2. Best open-source AI builders on GitHub

- Dyad: local AI application builder. Own the code, run locally, choose AI providers. Note: Dyad
  has a separate licensing arrangement for its src/pro directory.
- bolt.diy: open-source Bolt alternative. Browser-based full-stack development, multiple LLMs.
- Screenshot-to-Code: image to React/HTML/Vue. Recreate and improve interfaces from references.
- bolt.diy plus Hugging Face models: experiment with different models and providers.
- OpenPage: visual editor plus AI generation. Structured JSON-based, editable page designs.
- OpenHands: AI software engineering agent. More autonomous development, testing and repository
  work.
- Appsmith: open-source internal tool builder. Admin interfaces, database-connected tools.
- Webstudio: open-source visual website builder. Strong control over designs and hosting.

First three to investigate: Dyad (local-first), bolt.diy (broad model-provider support),
Screenshot-to-Code (interfaces from visual references). Caution: open source is not zero cost;
hosting, model inference, commercial licensing exceptions and maintenance still matter.

### 3. Hugging Face: AI website generation projects

1. DeepSite: prompt-to-website experiment; generate and preview a site from natural language.
   Best for quick visual experiments.
2. Qwen3 Coder WebDev (Qwen/Qwen3-Coder-WebDev): HTML or React code from descriptions. Best for
   AI-generated frontend code.
3. InstantCoder: app code from simple natural-language instructions. Best for studying simplified
   prompt-to-code workflows.
4. AnyCoder (Kimi K2-powered, per a VentureBeat mention): code across web and app frameworks. Best
   for code generation and comparisons.

These appear in Hugging Face's code-generation directory alongside experimental environments such
as Open Source Web Studio. Spaces may be paused, upgraded or modified by their creators.

### 4. Which would be used for which job (as pasted)

| Use case | First choice | Alternative |
|---|---|---|
| High-end marketing websites | Framer | Webflow |
| Fast AI-generated websites | Lovable | Bolt.new |
| React/Next.js interfaces | v0 | Screenshot-to-Code |
| Fully owned, locally built applications | Dyad | bolt.diy |
| Autonomous development agents | OpenHands | Codex |
| AI website generation experiments | DeepSite | Qwen3 Coder WebDev |
| Internal business dashboards | Appsmith | v0 |
| Visual builder to integrate into own product | OpenPage | Webstudio |

### 5. The opportunity for Synthex and Unite-Group Nexus (as pasted)

Do not build another standalone website generator from scratch; the market has plenty, and most
produce a homepage with six identical cards and an inspirational gradient. The hard part is a
genuinely good result that can be maintained. Combine the strongest capabilities into the existing
development environment:

- Mission Control / SPM: project intake, requirements, governance and task orchestration.
- Design intelligence: Framer, OpenPage, Screenshot-to-Code.
- AI generation: Dyad, bolt.diy, Qwen, DeepSite.
- GitHub plus Codex plus Claude plus SPM quality gates: code review, accessibility, security,
  SEO, performance and regression testing.
- Deployment and verification: preview, approval, production deployment and evidence receipts.

For Synthex this could mean: enter a client brief, generate several design directions, select the
strongest, build the website, pass it through quality and SEO checks before publication. The
open-source builder is a replaceable component, never the authority over the project, repository
or production deployment.

Subscription-only cost policy: many open-source builders expect API keys. Running Dyad or
bolt.diy locally does not let them use ChatGPT or Claude subscriptions without extra API charges;
their model access must be checked separately.

Top five to investigate first, in order: bolt.diy, Dyad, OpenPage, v0, DeepSite. Compare them with
the same detailed website brief and measure the outputs for design quality, working functionality,
source-code ownership, cost and integration potential.

## Why it matters

The proposed architecture matches the estate's existing shape ([[ai-website]] skill, Synthex
site-generator, /spm gates, release receipts). The bake-off idea is a candidate experiment for the
website factory, under the founder's zero-incremental-spend rule: only tools covered by owned
subscriptions or free tiers, never API-key billing for a third-party harness.

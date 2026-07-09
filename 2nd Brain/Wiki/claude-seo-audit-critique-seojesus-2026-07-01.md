# Can Claude Do an SEO Audit? — A 10-Year Agency SEO's Critique

Study note distilled from "SEO Jesus", *"Can Claude Rank My Site #1 With SEO For FREE?"*
([YouTube](https://www.youtube.com/watch?v=sJkC5F-YgRg), pub 2026-07-01). **Tier 3** — practitioner
opinion, not a citable source; treat SEO claims as leads to verify, not facts. Clipping archived at
`Sources/Completed/Can Claude Rank My Site 1 With SEO For FREE?.md`.
Related: [[seo]], [[eeat]], [[geo-optimization]].

> Setup: agency owner audits his own `seojesus.com` using **web Claude (Opus 4.8) + MCP connectors
> (Ahrefs)** — mostly crawling/scraping. Verdict up front: **~6/10**. Saves you reading blogs, but
> the info quality isn't much above the blogs, and it took heavy prompting to get anything advanced.

## Where Claude was weak (the myths + fluff)

- **Repurposes Ahrefs as if it were insight.** Domain rating, backlink profile, traffic trend,
  overall site-audit score — all pulled straight from Ahrefs. Static data he could read himself.
- **The disavow myth.** Claude flagged "spammy backlinks" (Ahrefs' own spam flag, correlation with
  Google unknown) and put **"create a disavow file" as a priority action**. His counter: *disavow is
  rarely a priority.* Every site — including every top-10 competitor — gets mass SEO-spam links
  (auto-scraped ads pushing "SEO cartel" Telegram profiles). Google usually just **ignores** them;
  they carry neither benefit nor penalty. Check a top competitor's profile before panicking.
- **Generic best-practice "waffle."** 90–95% of a big AI audit is thin best practices (use image
  alt text, add schema, accurate H1s, FAQ schema, infographics). All scraped from public-facing
  blogs, so it regurgitates clean beginner advice. **None of it moves the needle** in competitive
  niches (e.g. "personal injury lawyers Miami") where you've likely already done all of it.
- **Over-leaned on the Ahrefs MCP for entity/NLP work** when that task really needs **scraping the
  live SERPs**. Possibly a limitation of browser-Claude vs Claude Code.

## Where Claude was genuinely useful

- **Technical findings post-migration.** After a **WordPress → static site** migration it correctly
  found a **missing H1** and a bad meta title ("just SEO Jesus") — verified via the Ahrefs Chrome
  extension. Legit catch.
- **Internal architecture / linking advice — valid.** Migration lost many service/niche pages.
  Key principle he endorses: **Google ranks pages, not websites**; most backlinks hit the homepage,
  so **funnel authority from the homepage to deep money pages** that would otherwise be buried.
- Reasonable niche suggestions (adult link building, iGaming SEO, supplement SEO) — though it missed
  that he already ranks for an iGaming page.

## The SEO mental models worth studying (his lens)

- **Go after low-hanging fruit / niche low-competition queries**, not broad competitive terms.
  Example: he ranks for "SEO for adult e-commerce" because it's hyper-specific. Plain "link building"
  or "guest posts" as targets are far too competitive.
- **Google is a maths/entity problem at scale.** Ranking #1 comes down to Google's **knowledge
  graph**: have the **right entities** on the page, used the **right number of times**. Entities get
  counted → numbers → vector database. His working Claude Code method: scrape the **top-10 SERP**,
  find commonalities, match that entity "recipe," then validate in Surfer / Page Optimizer Pro.
- **Content depth is oversold for the algorithm.** Depth helps human readers and quality raters and
  there's a real "information gain" signal amid AI slop — but you **can't measure depth at scale**,
  so don't over-index on it. *"There's only so many ways to write 'I am a plumber in Fort
  Lauderdale.'"* Biggest quick boost often comes from **recency** (refreshing/rewriting content).
- **Thin "UX" pages ≠ damaging.** Services/pricing pages aren't meant to rank; their existence
  doesn't waste crawl budget. No-indexing matters for **e-commerce/Shopify** sites with hundreds of
  empty category/tag pages — keep the site **small and dense**, index only real long-form pages.
- **Meta descriptions:** Google rewrites its own anyway, so a missing one is a weak flag.

## The real differentiator he pitches

One-shotting prompts into standard Claude ≠ his approach: dump **SOPs + lived experience into Claude
Code**, build systems, then **constantly train and evaluate** them (skill files for entity/NLP
coverage that pull requirements from Surfer/NeuronWriter or via Chrome MCP, enriched with Perplexity
API). Portable to Hermes/Codex too. *"It all comes down to the prompting."*

## Takeaway for our stack

Confirms the [[seo]] posture: AI audits democratise baseline knowledge (6/10, good for a second
opinion / keeping an agency accountable) but lose to **SOP-driven, SERP-scraping, entity-coverage
workflows + real lived experience**. The load-bearing techniques to encode: SERP-scrape → entity
recipe → optimizer scoring; homepage→money-page authority funnelling; recency refreshes; niche
low-competition targeting. Treat the disavow/alt-text/schema advice as **low-priority best practice,
not needle-movers.**

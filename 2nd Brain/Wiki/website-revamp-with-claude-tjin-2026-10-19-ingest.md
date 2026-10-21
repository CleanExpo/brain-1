---
type: wiki
source: "I Gave AI One Prompt and It Built My Personal Brand Website — Aurelius Tjin (YouTube jyBetRS9aDQ, published 2026-10-19, 17:00)"
integrated: 2026-10-20
tags: [website-revamp, client-websites, prompting, claude, chatgpt, hostinger, ai-site-builder, seo-metadata, reference]
updated: 2026-10-20
---

# Website Revamp with Claude — "I Gave AI One Prompt and It Built My Personal Brand Website"

Reference note for Unite Group client website revamps, distilled from the video's auto-generated English transcript (retrieved with yt-dlp, 2026-10-20) plus its title, description and chapters.

| | |
|---|---|
| URL | https://www.youtube.com/watch?v=jyBetRS9aDQ |
| Channel | Aurelius Tjin (Sydney-born creator, now based in Spain) |
| Published | 2026-10-19 |
| Length | 17:00 |
| Evidence tier | **Tier 3.** A creator tutorial **sponsored by Hostinger**, with affiliate links and a coupon code. Quality claims ("mind-blown", "astounded") come from the presenter. Not a citable source. |

Related: [[ai-websites-gold-rush-ponte-2026-07-08-ingest]], [[fable-5-25-websites-get-out-of-the-way-saraev-2026-07-08b-ingest]], [[fable-5-one-prompt-builds-puru-2026-07-08-ingest]], [[reference-image-to-design-md-impeccable-2026-07-14]], [[mobbin-ui-library]], [[brandprint-claude-skill-prince-2026-08-04-ingest]], [[claude-seo-audit-critique-seojesus-2026-07-01]], [[design-system-approach]], [[nexus-design-system]], [[ai-builders-getting-clients-rogoff-2026-07-02]].

## Read this first: what the video actually is

- **The site is built by Hostinger's AI Builder ("Agentic" mode), not by Claude.** Claude and ChatGPT appear in one step only: writing the long build prompt. The presenter used **ChatGPT** and said Claude works the same way ("you can use Claude if you want to", 03:55).
- It does not use Claude Code, artifacts, design skills, Playwright/screenshot loops or MCPs. Anything on this page about those tools is labelled **our suggestion**.
- The reusable part is the **method**: a memory-backed LLM writes one detailed brief, the builder generates the site from that brief, and you then refine it with chat prompts, using free manual edits for small changes. The method works on any builder, including our own Claude Code stack.

## The method, step by step (as taught)

1. **Start from the old site** (00:00–00:58). His site had "not been updated for like 4 years". He shows the old site first, then the revamped one, which has brand colours and fonts, credibility features, a "what I'm currently building" section, a feature box and an about section.
2. **Choose a plan** (00:58–02:23). This part is sponsor content. Hostinger's "unlimited" plan includes 15 AI credits, e-commerce, email and a domain. Skip it for our purposes.
3. **Open AI Builder → Agentic mode** (02:23–03:10). He rejects manual mode. Every AI prompt uses credits.
4. **Write one very specific prompt, not many small ones** (03:10–03:55). Put everything in up front: look, vibe, features and every page (about, contact form and so on). This saves credits and avoids back-and-forth.
5. **Have an LLM with memory of you write that prompt** (03:55–05:49). His meta-prompt, quoted from the transcript at about 04:13: *"Help me write a very good prompt to help me build a personal brand website. I want my website to be a hub where interested audience can find out more about me and what I have to offer. You know a lot about me, so help me as best as you can. I will be using [Hostinger AI Builder] to build my website."* (The auto-captions mishear the product name as "HostingAI Build".) He then added his own facts: subscriber count, hobbies, location, business since 2006, values, and "I don't believe in the hustle culture". He closed with "use your memory". He says the LLM's existing memory of your values and content saves hours of explaining, but you still need to add facts it doesn't track, such as current subscriber numbers. The prompt that came back covered visual direction, pages, copywriting style and **"words to avoid"**, which is why the copy "sounds like me". Trim anything you don't want before you use it.
6. **Paste the prompt into the builder, optionally with a reference image** (05:49–07:45). The image can be an inspiring site or a competitor's site "as a guide, as a model. Of course, do not copy them". Generation took about 15 minutes. He replaced the AI-generated placeholder photos, which showed people who "may look like you", with real photos. He says the rest came from the first prompt with minimal change. The output is responsive, and he checked it in the mobile/desktop toggle.
7. **Refine with chat prompts** (07:45–08:19). For example, "change the color scheme".
8. **Pick colours with Coolors** (08:19–10:16). Generate a palette at coolors.co, screenshot it **with the hex codes visible**, attach the screenshot to the builder and prompt "change the color scheme based on the reference image". His default colours (terracotta accents on muted neutrals) came from the brief, because the LLM linked him with coffee and a calm, nature-like feel.
9. **Make small changes manually to save credits** (10:16–11:38). Use "Select and Edit" for text, colour, font, size and image swaps. Structural changes such as rearranging rows or columns still need prompts.
10. **Add newsletter and shop pages** (11:38–12:34). The newsletter page connects to Hostinger email marketing. The prompt "integrate e-commerce into my website" adds a shop.
11. **Remove or add sections by prompt** (12:34–13:19). Example prompt: "remove the experiments row from the my work page".
12. **SEO metadata in one prompt** (13:19–15:19). The prompt was *"Help me come up with the metadata of my website. Meta title, description, and keywords for each page."* The builder proposed metadata for each page and applied it after he said "yes". He checked the result in the builder's code view (apps → web → src → pages) and confirmed the title and description were in the page source.
13. **Publish on a custom domain** (15:19–16:27). Don't give clients the temporary builder domain. Connect a custom domain instead. Hostinger includes first-year registration and connects it without manual DNS work.

## What to reuse for client revamps

- **A brief before any build.** Get a memory-backed or context-loaded LLM to write the full site brief (audience, pages, sections, visual direction, voice, words to avoid) before generating anything. *Our suggestion:* load the client's existing site copy, reviews, brand guide and intake answers into the context so the brief doesn't rely on "memory". Then run [[brandprint-claude-skill-prince-2026-08-04-ingest]] or the `nexus-copywriter` skill over the voice section.
- **A "words to avoid" list in the brief.** This is the video's own mechanism for making copy sound like the owner.
- **Reference image as a guide, not a copy.** *Our suggestion:* source references through `mobbin-ui-patterns` ([[mobbin-ui-library]]) and turn the chosen reference into a DESIGN.md using [[reference-image-to-design-md-impeccable-2026-07-14]].
- **Palette as a screenshot with hex codes visible.** This is a cheap, unambiguous way to hand colour direction to any model.
- **Cheap edits by hand, structural edits by prompt.** This is how the video controls credit and token spend.
- **Replace every AI-generated person image** with real photos of the client and their team before publishing.
- **Check metadata in the source, not in the chat reply.** He opened the code to confirm it.

## Caveats and limits

- Sponsored and affiliate content. Prices, discounts and "unlimited" claims are Hostinger marketing and haven't been checked.
- This is one personal-brand site generated in one run. There's no comparison, no measurement and no client site.
- The SEO step only covers metadata (title, description, keywords). He admits keywords "aren't as important". There's no schema, no internal linking, no Core Web Vitals check and no audit. See [[claude-seo-audit-critique-seojesus-2026-07-01]] on what a Claude-only SEO pass misses.
- The site sits on Hostinger's builder, which means platform lock-in and AI-credit costs for each change. Exporting the code isn't covered.
- Accessibility, performance and conversion tracking aren't mentioned.
- "Use your memory" only works where the LLM already holds rich context about the person. A new client gives you none, so the intake must replace it.

## Apply to a client revamp — checklist (our suggestion, built on the video's method)

1. Capture the current site: pages, copy, screenshots, analytics baseline and existing metadata. Keep the URL map so redirects can be planned.
2. Run intake with the client: audience, offers, proof (reviews, credentials), values, words they would never use, and three reference sites they like.
3. Pick references with `mobbin-ui-patterns`. Optionally turn one into a DESIGN.md with `impeccable` ([[reference-image-to-design-md-impeccable-2026-07-14]]).
4. Get Claude to write **one complete build brief**: pages and sections, visual direction, palette (hex), typography, voice, words to avoid, CTAs, and newsletter/shop needs. The client approves the brief before any build starts.
5. Build: use a client-owned builder if the client wants self-service editing, or Claude Code with `frontend-design` / `impeccable` and `web-design-guidelines` for a site we own and host.
6. Refine: use prompts for structure and manual edits for copy and image tweaks. Swap out every AI-generated person image.
7. Run the copy through `nexus-copywriter` (sourced claims, active CTAs, Australian English where the client is Australian).
8. SEO: write metadata for each page, check it in the rendered source, then run `seo-audit` / `seo-page` for schema, internal links and technical checks. Add redirects from the old URL map.
9. Check the rendered site at phone and desktop widths, and check accessibility and performance, before calling it ready.
10. Publish on the client's custom domain, never the temporary builder URL. Confirm DNS, SSL and analytics are live after launch.

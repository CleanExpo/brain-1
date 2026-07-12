---
title: Academy MOC
type: moc
tags: [academy, moc]
updated: 2026-07-12
---

# 🎓 Academy — Map of Content

The human-facing cockpit for the Academy (evergreen knowledge) layer. Open this note in
Obsidian to navigate all **101 evidence-graded sources across 9 domains** by graph, backlinks,
tags, and transcluded domain overviews. See [[README]] for doctrine and [[index]] for the raw page map.

> **Two layers of one brain:** the **Signals** layer (`Wiki/sources/`, perishable daily news) and
> this evergreen **Academy** (`Wiki/knowledge/`). This MOC covers the Academy only.

## Using this in Obsidian
- **Graph view:** filter with `path:"Wiki/knowledge"` to see only the Academy; nodes cluster by domain folder.
- **Tags:** every page carries topic tags in frontmatter; this MOC and domain overviews carry `#academy`.
- **Backlinks:** open any source page → Backlinks pane shows which domain overview and MOC reference it.
- **Local Graph** on any source page (depth 2) reveals cross-domain neighbours (e.g. RAG ↔ RestoreAssist grounding).
- **Optional upgrade:** install the **Dataview** community plugin to turn [[Academy Dashboard]] into auto-updating tables (see that note).

## Domains at a glance
| Domain | Sources | Grounds | Overview |
|---|---|---|---|
| Remediation & Restoration | 35 | RestoreAssist · CARSI | [[remediation-restoration/_domain\|open]] |
| AI / LLM | 10 | fleet-eng · Synthex · RestoreAssist | [[ai-llm/_domain\|open]] |
| Indoor Environmental | 8 | RestoreAssist · CARSI | [[indoor-environmental/_domain\|open]] |
| Cleaning Chemistry | 8 | RestoreAssist · CARSI | [[cleaning-chemistry/_domain\|open]] |
| Property Durability | 8 | RestoreAssist · CARSI | [[property-durability/_domain\|open]] |
| Business | 8 | Synthex · Nexus | [[business/_domain\|open]] |
| Selling | 8 | Synthex · Nexus | [[selling/_domain\|open]] |
| Marketing | 8 | Synthex · Nexus · CARSI | [[marketing/_domain\|open]] |
| Branding | 8 | Synthex · Nexus · CARSI | [[branding/_domain\|open]] |

---

## Remediation & Restoration
![[remediation-restoration/_domain]]

## AI / LLM
![[ai-llm/_domain]]

## Indoor Environmental
![[indoor-environmental/_domain]]

## Cleaning Chemistry
![[cleaning-chemistry/_domain]]

## Property Durability
![[property-durability/_domain]]

## Business
![[business/_domain]]

## Selling
![[selling/_domain]]

## Marketing
![[marketing/_domain]]

## Branding
![[branding/_domain]]

---

## Phase 2 — expansion backlog (drive from here)
- [ ] Named **university lectures** per domain: Stanford, Harvard, Oxford, Adelaide, Monash (with real course/lecture URLs)
- [ ] **YouTube-lecture distillations** (transcript → principles, not verbatim) per domain
- [ ] Deepen thinner domains **8 → ~15** sources (business, selling, marketing, branding, IES, cleaning-chem, property-durability)
- [ ] **Corpus push** on the Margot host → live RAG grounding (`scripts/push_academy_to_corpus.py --upload`)
- [ ] Cross-domain `[[ ]]` links where sources overlap (e.g. Ehrenberg-Bass in [[marketing/_domain]] ↔ [[branding/_domain]])

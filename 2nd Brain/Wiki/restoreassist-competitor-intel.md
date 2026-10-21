# RestoreAssist competitor intel library

The research library lives on the Mac Mini SSD, not in this vault, to keep the internal disk free:
`/Volumes/Mini Mini 2T Storage/research/competitor-intel/`

Started 22/10/2026 as the set of reference points for the full RestoreAssist CRM and field add-on walkthroughs.

| Folder | Covers |
|---|---|
| `restoration/` | Restoration and insurance-repair software (Encircle, DASH/Mitigate, Xactimate, Albi and others), Australia first |
| `field-service-au/` | Trades job-management CRMs used in Australia (ServiceM8, simPRO, AroFlo, Fergus, Tradify, Jobber, ServiceTitan and others) |
| `real-estate-property/` | Australian real estate and property management (REA Group ecosystem, Rex, PropertyMe, Console, inspection and maintenance apps) |
| `building-landscaping/` | Building and renovation (Buildertrend, Buildxact and others) and gardening/landscaping (Aspire, LMN and others) |
| `owner-finance-advisory/` | Competitor AI advisors and owner-finance depth, plus official Australian reference pages (ATO depreciation, instant asset write-off, GST, BAS) and Margot's guardrails |
| `restoreassist-baseline/` | RestoreAssist's own feature inventory: the baseline every page compares against |

Model capability reference (latest Claude and OpenAI models, native features, and what RestoreAssist should stop building by hand): `/Volumes/Mini Mini 2T Storage/research/model-capabilities-20261022/`. The weekly vendor-docs digest (skills-library `vendor-docs-weekly`, being moved to the Mini) is the ongoing source for model updates once it runs; this folder is the one-off baseline.

Retrieval: `wiki-query` answers from the vault with a confidence score and a go_external flag; `nexus-research` fans out new angles when coverage is thin. Planned change: teach `wiki-query` to read this SSD library and add a thin-coverage rule that starts `nexus-research`.

Rules and the page template: `_TEMPLATE-AND-RULES.md` in that folder. Public sources only; every claim is tagged O, A or L with a source URL and access date.

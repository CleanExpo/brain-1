---
title: "Privacy Act 1988: personal information, small business threshold and APP 11 (security and destruction)"
slug: privacy-act-1988-personal-information-app-11
domain: digital-collectibles
subtopic: law-and-platform-rules
source_type: legislation
institution: "Parliament of Australia, Federal Register of Legislation"
authors: ["Commonwealth of Australia"]
url: "https://www.legislation.gov.au/C2004A03712/latest/text"
published: "compilation date 2026-06-04"
retrieved: 2026-10-23
evidence_grade: A1
jurisdiction: [AU]
game: [regulation, business-rule, decision]
apprentice_year: 1
grounds: [restoration-world, restoreassist, carsi, nrpg]
tags: [privacy-act, app-11, personal-information, wallet, ledger, destruction]
status: draft
---
# Privacy Act 1988: personal information and APP 11

> **Source:** Parliament of Australia · legislation · [Privacy Act 1988 (C2004A03712)](https://www.legislation.gov.au/C2004A03712/latest/text) · retrieved 2026-10-23
> **Evidence grade:** A1 — Compilation No. 104, compilation date 4 June 2026, authorised version registered 17/06/2026, downloaded through the Federal Register API; section 6 definition, s 6D and Schedule 1 clause 11 read. Other APPs (collection, cross-border disclosure, notification) were not read here. The OAIC pages on the Act were fetched but give only a summary.

## Why this matters
If a wallet address, public ledger entry or serial-number record can be linked to a named player, it may be personal information under the s 6(1) definition. If the holder is an APP entity, APP 11 (security, and destruction or de-identification) may then apply to it. Whether each Nexus entity is an APP entity is unresolved (see Not confirmed). A public blockchain generally cannot delete entries (a technical point, not from the Act). Research, not legal advice.

## Key claims
- **Definition.** "personal information means information or an opinion about an identified individual, or an individual who is reasonably identifiable: (a) whether the information or opinion is true or not; and (b) whether the information or opinion is recorded in a material form or not." — *s 6(1)*
- **Small business line.** "A business is a small business at a time ... if its annual turnover for the previous financial year is $3,000,000 or less." — *s 6D(1)*. The OAIC says the Act covers "organisations with an annual turnover of more than $3 million, and some other organisations".
- **Security.** "If an APP entity holds personal information, the entity must take such steps as are reasonable in the circumstances to protect the information: (a) from misuse, interference and loss; and (b) from unauthorised access, modification or disclosure." — *APP 11.1*
- **Destroy or de-identify.** When the entity "no longer needs the information for any purpose for which the information may be used or disclosed", the information is not contained in a Commonwealth record, and the entity is not required by or under an Australian law or a court or tribunal order to retain it, it "must take such steps as are reasonable in the circumstances to destroy the information or to ensure that the information is de-identified." — *APP 11.2*
- **Technical measures count.** "such steps include technical and organisational measures." — *APP 11.3*
- The Act names a "Children's Online Privacy Code" (s 26GC). The game is for adults 18+, so the Code was not read.

## Durable principles
1. The definition turns on information about an identified or reasonably identifiable individual (Key claims). A wallet address linked to a login may make the chain entry personal information (our reading).
2. APP 11.2 binds an APP entity that holds personal information it no longer needs, where the information is not in a Commonwealth record and no Australian law or court or tribunal order requires the entity to retain it: it must take reasonable steps to destroy or de-identify it (Key claims). A permanent public ledger may struggle to meet that for data written on it (a technical inference, not stated in the Act).
3. We would write nothing about a person to a public chain, and keep the link between person and token in a database that can be deleted (our design).

## In the game
- **(a) Internal serial-numbered items, no blockchain.** The ledger is ours, so we could delete or de-identify on request (our reading); whether APP 11.2 binds the relevant entity is unresolved. The player-to-serial link may be personal information under the s 6(1) definition (our reading) and needs a retention rule. (our design: delete or de-identify the link when the account closes, keep the serial for the item history)
- **(b) On-chain NFTs.** A wallet address on a public chain is hard to remove. Do not store names, emails or player IDs in token data. Treat the mapping from wallet to account as personal information. (our design)
- **(c) Earned rare finds.** Same as (a). A public "who found it" board may be a disclosure of personal information (our reading). (our design: a consent step; show first name or a chosen handle only)
- **Not confirmed:** the $3 million threshold may not apply to a business that trades in personal information or is related to a covered body. Whether each Nexus entity is covered was not checked.

## Links
- Source: [Privacy Act 1988](https://www.legislation.gov.au/C2004A03712/latest/text); OAIC summary: [The Privacy Act](https://www.oaic.gov.au/privacy/privacy-legislation/the-privacy-act)
- Related: [[digital-assets-framework-act-2026-digital-token]], [[austrac-virtual-asset-designated-services]]

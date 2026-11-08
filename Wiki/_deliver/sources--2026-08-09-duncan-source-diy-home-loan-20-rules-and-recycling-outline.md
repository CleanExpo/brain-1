---
title: 2026-08-09 Duncan source — DIY Home Loan 20 Rules and recycling outline
created: 2026-08-09
source: import
tags: 
---

# 2026-08-09 Duncan source — DIY Home Loan 20 Rules and recycling outline

**Source:** Two photographed Duncan Perkins / Home Loan Essentials handouts supplied by Phill McGurk on 09/08/2026.  
**Transcription status:** Source-faithful manual transcription from the images. No financial, tax, legal or product claim below has been independently validated.

> [!warning] Source material, not approved advice
> Statements including “all interest is deductible”, the approximate $4,000 annual tax refund and the lending limits are Duncan's supplied product outline. They must not become customer-facing guarantees or executable eligibility/advice rules without the required tax, credit, legal and compliance validation.

## Image 1 — The 20 Rules of the DIY Home Loan

_Subtitle: “The Playbook”_

| # | Rule as printed |
|---:|---|
| 01 | Max loan 110% of median, LVR ≤ 70%. |
| 02 | Credit cards capped at 5% of household salary. |
| 03 | Budget reviewed every quarter. |
| 04 | Tax return lodged before December (within 6 mths). |
| 05 | Wills in place for every borrower. |
| 06 | Annual review fee paid — discounts unlocked. |
| 07 | 1 referral per year to the lender / broker. |
| 08 | DCA payments match GISI savings — never more. |
| 09 | Concessional contributions matched to NOA income. |
| 10 | General insurance current — review letter signed. |
| 11 | No other loans (Cond. Exemptions may apply for SMSF, HECS, Family other). |
| 12 | Yearly CC to super = annual GISI savings (or max). |
| 13 | Life, TPD, Trauma & Income Protection in place. |
| 14 | Pay GISI every month — more than minimum P&I. |
| 15 | Overall debts going down every single year. |
| 16 | Tax plan written by your accountant. |
| 17 | Finance broker review completed. |
| 18 | Lawyer review (or signed waiver) on file. |
| 19 | 20-question survey completed and signed. |
| 20 | Opportunity Cost Calculator run each year. |

### Printed footer

- Duncan Perkins — Home Loan Essentials / duncanperkins.com
- Jack Perkins — Home Loan Essentials
- “DIY HOME LOAN”
- “Getting FITTER Financially”

Contact details printed on the source have not been reproduced here because they are not needed for the product specification.

## Image 2 — How the DIY Home Loan recycles your money

### Printed worked example

- **Your home:** $1M market value
- **LVR:** 60%
- **Master limit:** $600k

The master limit is divided into two facilities:

1. **GISI Loan — $500k**
   - “Goes In Stays In”
   - Pay down $12k p.a.
   - Goal: clear before 67
   - Concessional contributions matched to GISI savings

2. **LOC — $100k**
   - Draw $12k p.a.
   - Deductible purpose only
   - Printed claim: “ALL INTEREST IS DEDUCTIBLE”
   - Applied to income-producing assets: shares, property or business

Both paths point to:

- **Tax refund:** approximately $4k p.a.
- **Use shown:** recycle the refund to pay GISI faster.

### Flow representation

```mermaid
flowchart TD
  Home["Your home<br/>$1M market value<br/>60% LVR<br/>$600k master limit"]
  GISI["GISI loan — $500k<br/>Pay down $12k p.a.<br/>Goal: clear before 67"]
  LOC["LOC — $100k<br/>Draw $12k p.a.<br/>Deductible-purpose use only"]
  Super["Superannuation<br/>Concessional contributions matched to GISI savings"]
  Assets["Income-producing assets<br/>Shares / property / business"]
  Refund["Illustrative tax refund ≈ $4k p.a.<br/>Recycle to pay GISI faster"]

  Home --> GISI
  Home --> LOC
  GISI --> Super
  LOC --> Assets
  Super --> Refund
  Assets --> Refund
```

## Product implications for Rana

These handouts supply the missing source for the “20 Rules” discussed in [[plaud/2026-08-07-duncan-conversation-fitter-twenty-itr-button-and-partner-strategy]]. They should first become a **versioned rule dictionary and evidence checklist**, not hard-coded financial advice.

A safe first technical task is to define, for each rule:

- plain-English purpose;
- precise inputs and units;
- evidence/source document;
- pass, fail, not-applicable and pending states;
- responsible professional;
- review cadence;
- customer visibility;
- SS field mapping;
- SRT output mapping;
- consent requirement;
- whether the system records evidence, calculates a result, or only prompts a qualified professional.

## Clarifications required from Duncan before implementation

1. What “median” means in Rule 1 and which dataset, geography and date apply.
2. Whether Rule 2 uses gross or net household income and how credit-card limits are counted.
3. The exact definitions of GISI, DCA, CC and NOA for product and data-model purposes.
4. The intended wording and categories behind Rule 11's “Family other” exception.
5. Whether Rule 7 is a customer obligation, partner KPI or optional referral request.
6. Who validates Rules 5, 9, 10, 13, 16, 17 and 18, and what evidence is retained.
7. Whether the $12k and approximately $4k figures are examples only or configurable scenario inputs.
8. The qualified tax/legal basis and required disclaimers for deductibility, contribution and refund claims.
9. How the 20-question survey in Rule 19 relates to the SS and existing Dimitri/Noah questions.
10. Whether failed rules block progression, trigger an SRT recommendation, or simply create a follow-up task.

## Recommended ownership

- **Phill + Duncan:** answer the ten clarification points and approve the source transcription.
- **Rana:** produce the rule dictionary, SS field map and SRT/task mappings; do not activate advice or eligibility logic.
- **Tax, credit, legal and privacy reviewers:** approve regulated rule semantics and customer-facing wording.

<!-- second-brain-mcp:related -->
## Related
- [[plaud/2026-06-19-06-20-consultation-gavin-watts-diy-home-loan-strategy-superannuation-growth-and-etf-investment-plan]] (unite_group)
- [[sources/hermes-use-cases-alex-finn-2026-07-24]] (unite_group)
- [[plaud/2026-06-20-06-20-the-itr-button-a-referral-based-financial-ecosystem]] (unite_group)

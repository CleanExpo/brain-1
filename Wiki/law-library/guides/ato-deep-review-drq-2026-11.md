# Deep tax review: Disaster Recovery Qld Pty Ltd (03/11/2026)

**What this is.** A legal-only ("white hat") review of Disaster Recovery Qld's books against the tax law, done like a senior tax adviser's file review. Every rule below was checked against the official Act or ruling text held in this law library (compilations dated 1 October 2026). Nothing here is tax advice: a registered tax agent must confirm each item before anything is lodged, amended or disclosed.

**What it's based on.**
- **Books:** 11,566 Xero transactions held by the ATO app, FY2022-23 to January 2026. That copy was last synced 13/02/2026, so anything after that date is missing. All reads were read-only. No business data was sent to any outside AI service.
- **Outside model:** abliteration.ai was asked general questions with no names or figures. Its answers got many citations wrong: the Fuel Tax Act year, the Queensland Payroll Tax Act year, the R&D registration section, the voluntary-disclosure discount (it said 75%; the law says 80%), and sections that don't exist. Only points confirmed in the official text are used here. The raw answers are kept, marked unverified, in `guides/sources/abliteration-answer-2026-11-03-deep-review-UNVERIFIED.md`.

**The line we stay on.** Claim everything the law allows, fix what is wrong before the ATO finds it, and use the formal routes (amendments, voluntary disclosure, elections, registrations). Nothing that hides income, back-dates documents or misdescribes transactions.

---

## A. Money you may be able to get back

| # | Item | What the books show | Law (checked) | Action | Deadline |
|---|---|---|---|---|---|
| A1 | **GST credits on insurance premiums coded GST-free** | Progressive Insurance and Pinnacle "Premium" lines coded GST Free (about $22k of premiums over FY23 to FY25). General insurance premiums carry GST. Stamp duty doesn't, and premium-funding interest and fees are financial supplies with no GST. | GST Act s78-5 (GST on premiums excludes stamp duty); s93-5 (4-year limit) | Pull each tax invoice and claim the GST shown on the premium part only. Likely about $1.5k to $2k. | 4 years from the due date of the BAS the credit belonged to. **FY2022-23 credits start expiring now**: the Oct to Dec 2022 quarter expires about 28/02/2027. |
| A2 | **Recruitment fee coded BAS Excluded** | Frontline Recruitment $7,150 (FY23) coded BAS Excluded, with a second $6,500 invoice. An Australian agency's fee includes GST. | GST Act s11-5, s93-5 | Claim from the tax invoice: about $650. | Same 4-year limit; FY23, so soon. |
| A3 | **Fuel tax credits never claimed** | About $40k to $60k a year of fuel (GST-inclusive), and no fuel tax credit in the books. | Fuel Tax Act 2006 s41-5 (entitlement); s47-5 (4 years) | Claim for fuel used in generators, drying plant and off-road equipment, and in vehicles over 4.5 t. Fuel for light vehicles on public roads (for example the Ford Ranger) doesn't qualify. You need a reasonable basis for the litres (fuel logs, job records). Rough range, if 10% to 20% of fuel ran generators or plant: about $1.5k to $3k a year, or $6k to $12k over 4 years. **Estimate only.** | 4 years from the BAS due date for each period. |
| A4 | **Bad debts on the builder receiverships** | $207,530.88 unpaid (February 2026 copy) | ITAA 1997 s25-35; GST Act s21-5 | Already in the earlier guide: write off in the books by 30/06/2027; claim back about $18.9k of GST if you report GST on an accruals basis. | 30/06/2027 for the income tax year. |
| A5 | **Overseas software and AI subscriptions** | About $81k over FY24 to FY26 (Anthropic, Upwork, Semrush, Vercel, MongoDB, WordPress and others) coded GST Free. | GST Act s84-5 (the reverse charge applies only if you're not fully entitled to credits) | Coding them GST-free is right **if** the supplier charged no GST. Check the invoices: several of these suppliers add 10% Australian GST unless the account holds your ABN. If they did, that GST can't be claimed. Add the ABN to each account and ask each supplier to refund GST they shouldn't have charged. | Do it now; it stops the leak going forward. |
| A6 | **Payroll tax grouping** | Payroll tax of $30,746 paid to the Queensland Revenue Office (FY22 to FY23). DRQ's own wages look well under $1.3m a year. | Payroll Tax Act 1971 (Qld): threshold 1,300,000 in the deduction formula; s74 lets related businesses apply to be taken out of a group | Find out why tax was payable (grouping with Disaster Recovery Pty Ltd and CARSI?). If the businesses are genuinely separate, apply under s74 to be taken out of the group. Any refund depends on the Queensland refund time limit, which is in a different Act (not yet in this library). | **Unverified time limit**: check with an agent soon. |
| A7 | **R&D tax incentive (software)** | Software spending is booked to marketing and website accounts (63110, 61400). | ITAA 1997 s355-25, s355-100, s355-210; Industry Research and Development Act 1986 s27D | See section C. | FY2025-26 registration closes **30/04/2027**. |
| A8 | **Interest charged by the ATO (FY2024-25 and earlier)** | ATO interest of $7,347 (FY25) and smaller amounts | ITAA 1997 s26-5(1A) (from Act No 29, 2025) | General interest charge from the ATO **can no longer be deducted** from income years starting 1 July 2025 (the start date is in the amending Act's application item). Charges for FY2024-25 and earlier can still be claimed: make sure FY25's was. You can still ask the ATO to waive it (earlier guide, section 3). | FY25: claim in that return. |

---

## B. Things to fix before the ATO finds them

Telling the ATO **before** it notifies you of an examination cuts the penalty by **80%**, and to nil if the shortfall is under $1,000 (TAA 1953 Sch 1 s284-225(2)-(3)). After notice, the cut is only 20%. So timing is everything here.

| # | Exposure | What the books show | Law (checked) | Fix |
|---|---|---|---|---|
| B1 | **WHS fine** | $81,739.50 paid to the State Penalties Enforcement Registry (FY2024-25) to account 61115, which looks like an expense account. Smaller "fine" items in account 65050. | ITAA 1997 s26-5(1): penalties can't be deducted | If FY25's return deducted it, about $20,400 of tax at 25% was under-paid. Amend the return, or make a voluntary disclosure. Move the fine to a non-deductible account. |
| B2 | **The company paying the director's personal tax** | Phill's ATO overdue tax $31,242 (FY23); Phill's notice of assessment $23,596 (FY24); Phill's activity statement $14,794 (FY25); plus private items (electrical work at a family home, vouchers, cash withdrawals, transfers to family). | ITAA 1936 s109C(1), (3) (a payment on behalf of a shareholder or associate is a payment to them); s109D(4A) (convert to a loan before lodgment day); s109N (complying loan terms); s109RB (Commissioner's discretion) | Phill has also lent money **to** the company: about $137k in across accounts 850.1, 12122.06 and 92408. Division 7A bites only on a net amount owed **by** him. **Reconcile all four director accounts (850.1, 850.2, 12122.06, 92408) into one loan account.** If it's in debit at a year end, put a written complying loan agreement in place before that year's lodgment day, or repay. If a year has already passed its lodgment day, ask for the Commissioner's discretion under s109RB. |
| B3 | **DRQ paying CARSI's costs** | About $145,600 of spending described as CARSI (insurance, cards, transfers) paid from DRQ. | ITAA 1997 s8-1 (a deduction belongs to the entity whose business the cost serves); ITAA 1936 Div 7A (payments to associates, including through trusts) | Deductions DRQ claimed for CARSI's costs belong to CARSI. Record them as an inter-entity loan, with CARSI repaying or a written agreement. CARSI is a trust, so get the agent to check Division 7A and unpaid entitlement exposure. |
| B4 | **GST credits claimed on payments to the ATO** | $9,540 to "Australian Taxation Office" coded GST on Expenses (FY23, account 51312) | GST Act s9-5, s11-5 (payments to the ATO aren't taxable supplies) | About $867 of GST over-claimed. Correct it on a later BAS or by revision. |
| B5 | **Inconsistent GST on Disaster Recovery Pty Ltd management fees** | The same fee coded sometimes GST on Expenses and sometimes BAS Excluded, about $150k over FY23 to FY25 | GST Act s48-5 (GST groups) | Either form a **GST group** (no GST between group members, and one BAS) or code every inter-company fee consistently, with tax invoices. Grouping is the permanent fix. |
| B6 | **Late super (SG charge)** | SG charge of $37,809 (July 2022) and $8,968 (October 2022) paid to the ATO | ITAA 1997 s26-95 (SG charge not deductible; repealed by the Payday Super Act No 57, 2025, from 1 July 2026) | Make sure the FY23 SG charge wasn't deducted. If it was, amend. From 1 July 2026 Payday Super changes the rules: the agent should set up the new same-day super process. |
| B7 | **Sales GST code on expenses** | About $95k of costs, mostly Crawford & Co's "MRP fee 5.78%", recorded as negative sales | GST Act s9-5, s11-5 | Net GST is the same, but BAS sales (G1) are under-stated. Recode future fees as an expense with GST on Expenses, from Crawford's tax invoice. Low risk; a tidy-up. |
| B8 | **Director penalty exposure** | ATO payment plans and late PAYG history | TAA Sch 1 Div 269 (earlier guide, section 4) | Lodge every BAS on time even when you can't pay. That keeps the director penalty options open. |

---

## C. R&D tax incentive: what could qualify

**The rules (checked):**
- **Offset:** a refundable 43.5 cents in the dollar for a company with turnover under $20m (25% company tax rate plus 18.5 points, ITAA 1997 s355-100). The R&D spend must be at least $20,000 in the year.
- **Registration:** with AusIndustry within 10 months after year end (IR&D Act s27D). FY2025-26 closes **30/04/2027**. FY2024-25 closed 30/04/2026 unless an extension is granted.
- **Internal software is excluded:** software built mainly for the internal administration of the developer, or of a connected or affiliated entity, is excluded (s355-25(2)(h)). **The ATO app, used for your own tax, is very likely excluded.**
- **Overseas work is excluded:** work done outside Australia doesn't count without an advance overseas finding (s355-210). **Upwork freelancers overseas are likely excluded.**

**What could qualify:** RestoreAssist, a product sold to restorers, but only the parts where the outcome couldn't be known in advance and was worked out by systematic experiment. The 03/11/2026 work is an example: tamper-evident hash chains, and concurrency-safe evidence locking proven by race tests. So are the claim delay-file engine's timezone and business-day maths, and the privacy scanning. Routine screens, CRUD and websites don't qualify.

**What qualifies as cost:** Australian-incurred spending on those experiments, such as wages for the people doing it and the AI and cloud tools used in them, kept to the R&D share.

**What you need:** written hypotheses and experiment records at the time of the work. Git history, review reports and test logs already show this; keep them. Time records, and which entity owns and pays for the R&D. Today DRQ pays most software bills while RestoreAssist is a separate product, so settle ownership first.

**Next step:** a specialist R&D adviser should scope FY2025-26 before 30/04/2027.

---

## D. Time limits that decide what's still claimable

| Limit | Law (checked) | What it means for you now |
|---|---|---|
| Income tax amendments: **2 years** after the notice of assessment, for small and medium business companies | ITAA 1936 s170(1) item 2 | Check the notice dates for FY2022-23 and FY2023-24. FY23 may close within months. |
| GST credits: **4 years** after the BAS due date | GST Act s93-5 | FY2022-23 credits are expiring quarter by quarter from now. |
| Fuel tax credits: **4 years** | Fuel Tax Act 2006 s47-5 | Same window as GST. |
| R&D registration: **10 months** after year end | IR&D Act s27D | 30/04/2027 for FY2025-26. |
| Voluntary disclosure: **before** the ATO notifies an examination | TAA Sch 1 s284-225 | Do the B items first. |

---

## E. Order of work for the tax agent

1. **This month (time-critical):** check the FY23 and FY24 notice of assessment dates. Claim A1 and A2 for FY23 before each quarter's 4-year limit passes. Decide B1 (the WHS fine) and B2 (director accounts), then lodge a voluntary disclosure if needed.
2. **By 31/12/2026:** reconcile the director and inter-entity accounts (B2, B3); decide on GST grouping (B5); work out fuel tax credits with fuel logs (A3); check payroll tax grouping (A6).
3. **By 30/04/2027:** register FY2025-26 R&D (A7, section C).
4. **By 30/06/2027:** write off the builder bad debts and claim the GST back (A4).

**First, refresh the data.** The figures above come from a copy last synced in February 2026. Reconnect Xero (UNI-3198) and re-sync before anyone relies on these amounts.

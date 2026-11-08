# CARSI and the IICRC: CEC provider rules (research file)

Researched 17/09/2026. Every claim carries a tag:

- `[primary: URL, date]` is an IICRC document or page, or Australian law or regulator text. The date is the fetch date plus the document's own version or Last-Modified date where one exists.
- `[secondary: URL]` is a third party. Treat it as a lead, not as the rule.
- `[NOT FOUND: where searched]` means I looked and did not find it. It does not mean the rule doesn't exist.

Local copies of the primary files are in `scratchpad/iicrc/`.

## Read this first: what IICRC does not publish

IICRC publishes **no public CEC provider policy, provider agreement, fee schedule, course-hour rules or trademark policy for CEC providers**. Here is where I looked:

- the full iicrc.org sitemap (243 URLs, pulled 17/09/2026 from `https://iicrc.org/sitemap.xml`)
- every page on it whose name mentions CECs, providers, policies, brand, schools or Australia
- the linked PDFs
- the CEC search site `iicrccecevents.org`
- web search through Exa and WebSearch

The only public instruction for a would-be provider is "Contact ceccourse@iicrcnet.org" [primary: https://iicrc.org/iicrcfaqs/, fetched 17/09/2026]. Everything IICRC actually requires of CARSI is almost certainly in **CARSI's own approval email or provider agreement from IICRC**. That document outranks this file. Get it out of the inbox before acting on anything below. `/private/tmp/...` is not where it lives.

Several old URLs are dead, fetched 17/09/2026: `iicrc.org/ceccourses/`, `/cec-providers/`, `/continuing-education/`, `/policies/` and `/standards-and-policies/` all return 404. `iicrc.org/cec/` is an empty "Answer" page. The only CEC file it links to, `wp-content/uploads/2025/11/cec.pdf` (Last-Modified 19/11/2025), just points to the MRS handbook.

---

## Q1. Becoming and staying an IICRC CEC provider

| Claim | Source |
|---|---|
| **How to apply:** "I want to be a CEC provider, what do I need to do? Contact ceccourse@iicrcnet.org". The same answer appears on the Australian FAQ page. | [primary: https://iicrc.org/iicrcfaqs/, fetched 17/09/2026] [primary: https://iicrc.org/ausfaqs/, fetched 17/09/2026] |
| **What a submission contains** (IICRC runs this process for RIA-approved CEC providers): provider name and website, course title, course dates and duration, course summary and learning objectives, course instructor, point of contact, and supporting documents such as an agenda or brochure. IICRC notifies you after review. | [secondary: https://restorationindustry.org/ria-continuing-education-credits-cec] (RIA's page, describing a process IICRC runs) |
| **An older IICRC event form** required the organisation name, a "Responsible Person", the event length and description, a signature, and promotional material attached. It had to be submitted at least 30 days before the event. This is historical: the form was dated around 2015-16 and may be superseded. | [secondary: https://www.pdffiller.com/213318351-CEC_Event_App_11315pdf-Application-for-IICRC-Approved-Event-for-CEC-Credits-] |
| **CARSI is currently listed.** The IICRC CEC Provider Directory lists "CLEANING AND RESTORATION SCIENCE INSTITUTE (CARSI)" with website carsi.com.au/courses, contact Phill McGurk and support@carsi.com.au. The **Online CEC Training** list shows CARSI in five divisions: **Hard Surface, Textile, Restoration, Inspection, Business Skills**. | [primary: https://iicrccecevents.org/index.php, POST queries search2 and search3, fetched 17/09/2026] |
| **Defect found:** the online listing points to `carsi.com.au/restoration-courses`, which **returns HTTP 404** (checked 17/09/2026). `carsi.com.au/courses` returns 200. Ask IICRC to fix the listing, or add a redirect. | [primary: curl result, 17/09/2026] |
| The directory carries IICRC's own disclaimer: "the IICRC does not promote any particular educational provider, product or offering, and the Institute expressly disclaims responsibility or warranty for third-party publications or instruction … such providers may not follow Institute standards or guidelines." | [primary: https://iicrccecevents.org/, fetched 17/09/2026] |
| **Fees** (initial, per course or annual) for CEC providers | [NOT FOUND: iicrc.org sitemap, FAQs (US and AUS), iicrccecevents.org, web search]. For comparison, the published fees are Certified Firm US$25 application plus US$199 a year, and school fees "as set forth on the IICRC Fee Schedule … available from the IICRC GRC" (I&S Policy 8A.3.2). Neither applies to CEC providers. |
| **Renewal cycle, audits and ongoing obligations** for CEC providers | [NOT FOUND: same places]. Secondary blogs say approval lapses if not renewed, but they cite nothing [secondary: https://restoretech360.com/blog/restoration-technician-training-classroom-certificate]. Treat that as unverified. |

## Q2. How an individual course gets CEC approval

| Claim | Source |
|---|---|
| **Approval is course-level in the submission.** The IICRC-run submission asks for course title, duration, learning objectives and instructor per course (see Q1). That supports approval per course. | [secondary: restorationindustry.org, above] |
| **But the public listing is provider-level.** The IICRC directory lists CARSI by provider and division only. It shows no course titles or hours for online providers. | [primary: iicrccecevents.org, 17/09/2026] |
| **Hours:** "CECs are continuing education credit hours." Technicians need "14 CECs (hours) every four years". Master and Inspector certifications need "14 CECs (hours) every two years". | [primary: https://iicrc.org/iicrcfaqs/ and /ausfaqs/, 17/09/2026] |
| **Ratio:** "Each hour of training equals one hour of continuing education hours. The maximum number of hours one can receive is 14. CEC hours do not carry over once the maximum number of CECs are reached." IICRC states this for convention and trade-show education tracks. | [primary: https://iicrc.org/iicrcfaqs/, 17/09/2026] |
| **Per-course cap of 14:** one IICRC school says "1 CEC for each hour of instruction for a maximum of 14 CECs for any course regardless of the length of the course." | [secondary: https://cleancareacademy.com/faq/] |
| **History:** before 2012, 1 CEC equalled 7 hours, and a technician needed 2 CECs every 4 years. Ignore any old material that uses this scale. | [secondary: https://www.randrmagonline.com/articles/85420-iicrc-continuing-education (2012)] [secondary: https://www.scrt.org/news/36-changes-to-the-iicrc-continuing-education-requirements] |
| **Discipline categories:** IICRC's directory uses divisions (Hard Surface, Textile, Restoration, Inspection, Business Skills). IICRC's FAQ does **not** say a CEC must match the holder's certification. One provider states "you can take any class you'd like". | [primary: iicrccecevents.org] [secondary: https://restoretech360.com/landing] |
| **The MRS exception:** MRS (Mold Remediation Services, a US state-licence programme) has its own restricted list: "CECs not listed will not be accepted." Online courses count only if "specifically applying to mold remediation, water damage, or health and safety", at 1 CEC per educational hour. This does **not** govern WRT, ASD and the other technician renewals. | [primary: https://iicrc.org/accepted-cecs/, 17/09/2026] |
| **Online and self-paced courses are accepted in practice.** IICRC runs a separate "Online CEC Training" directory, and CARSI is on it. Peer providers sell self-paced CEC courses with a final quiz. | [primary: iicrccecevents.org] [secondary: https://learntorestore.com/iicrc-continuing-education/] [secondary: https://www.zackacademy.com/class/cleaning-restoration-water-damage/wood-characteristics-online/269599] |
| **Assessment or proof requirement for online courses** | [NOT FOUND in IICRC primary sources]. One secondary site says the course "must include a verifiable completion mechanism" and that the provider must report completions. It cites nothing, and it contradicts IICRC's own FAQ on who reports (see Q3) [secondary: restoretech360.com/blog/...]. Unverified. |
| **Live-stream certification courses count for CECs only "at the discretion of the instructor/school"**, with a cap of 20 attendees. | [primary: https://iicrc.org/iicrcfaqs/, 17/09/2026] |
| **How long approval lasts, and whether course changes need resubmission** | [NOT FOUND: all places above]. Ask IICRC (see the questions list at the end). |

## Q3. What happens after a course is delivered

| Claim | Source |
|---|---|
| **The technician reports, not the provider:** "You can email your Continuing Education Certificate of Completion to renewals@iicrcnet.org. Please note: It is the technician's responsibility to submit documentation to the IICRC for proper CEC credit hours." | [primary: https://iicrc.org/iicrcfaqs/ and /ausfaqs/, 17/09/2026] |
| Technicians can also log in and use "Report CECs". Credits reportedly appear in 2-4 business days. | [secondary: https://cleancareacademy.com/faq/] [secondary: https://www.agprotraining.com/home/iicrc-cec-requirements-renewal-guide] |
| **Some providers submit on the learner's behalf** as a service. That is optional, not a stated IICRC duty. | [secondary: https://restoretech360.com/landing] |
| IICRC has historically also accepted event rosters that an organiser forwards. | [secondary: randrmagonline.com 2012, above] |
| **Renewal depends on CECs:** "Note: CECs must be up to date to renew." Renewal is annual. | [primary: https://iicrc.org/iicrcfaqs/, 17/09/2026] |
| **What the certificate must contain, how long records must be kept, and any provider reporting deadline** | [NOT FOUND in IICRC primary sources]. In practice, certificates from peers show the learner, course, date, hours and provider name. One provider notes its certificate "will not say IICRC" [secondary: https://iicrc-cec.com/web/index.php?pageid=955&siteid=248]. |

**Practical minimum for CARSI:** each certificate should show:

- learner name, and IICRC registrant number if known
- course title, completion date and approved CEC hours
- CARSI's name and contact details
- a line saying the learner must send it to renewals@iicrcnet.org

Keep completion and assessment records. There is no IICRC retention period to point to, so choose one and write it down. Seven years matches Australian business record-keeping practice (my suggestion, not an IICRC rule).

## Q4. Trademark and wording rules

**No IICRC trademark or wording policy for CEC providers was found** [NOT FOUND: iicrc.org sitemap, iicrc.org PDFs, web search for "IICRC trademark/logo policy"]. The closest primary texts are below.

**(a) IICRC Instructor and School Policy, Section 8, updated April 2022, 8A.2.6 "Advertising and Promotion".** This binds Approved Schools, not CEC providers, but it shows how IICRC reads its brand:
> "Once approved, Schools may advertise and promote themselves only as "IICRC - Approved." Schools may not represent themselves as "IICRC - Certified", "IICRC - Sponsored", "IICRC School", "IICRC Instructor", or any other terminology that would imply an employment relationship with the IICRC or improperly characterize the Instructor or School. Once approved, Schools may advertise and promote their classes only as "Approved for IICRC Certification" in the course category. All such advertising and promotion shall be truthful and shall accurately portray and include the status of the Instructor, School and subject course. In this regard, all such advertising and promotion shall separate text and references to the subject certification course from other functions or activities mentioned in the advertisement, in order to prevent confusion or improper implication that the IICRC approves, endorses, sponsors or certifies functions or activities that it does not. Use of the official IICRC logo is not authorized for marketing materials or promotion. IICRC digital badges should be used for this purpose. (04.2022)"

[primary: https://www.dropbox.com/s/zsl4yo3idvjrhcg/IICRC%20I%26S%20Policy%20Section%208_April%202022.pdf, linked from https://iicrc.org/newinstructor/, fetched 17/09/2026, PDF title "IICRC Policy Manual", modified 12/09/2022]

The same policy (Section 8.3) lists as prohibited: "Advertising, promoting, or marketing in a fraudulent, false, deceptive, or misleading manner, or inaccurately representing the IICRC brand". Its Code of Ethics requires members "To be honest and forthright in advertising and promotion, and to accurately represent my IICRC approval status" [same source].

**(b) The IICRC Certified Firm Code of Ethics, item 10**, requires a firm to "Use the IICRC name, logo, certification marks, and trademarks only in the manner authorized and approved by the IICRC (always follow logo use memo…)" [primary: http://t00.e43.myftpupload.com/wp-content/uploads/2021/04/code_of_ethics.pdf, linked from iicrc.org, form 20180625CFAP].

**(c) The IICRC logo memo, revised 04/05/2020, is a graphics specification only.** It covers colours, a 0.5x clear space, no rearranging, and "The sphere should never stand alone". It grants no permission to use the logo [secondary host: https://ecobear.co/wp-content/uploads/2020/10/iicrc-brand-guidelines.pdf, a copy of IICRC's "050420_2020_Logo Use Memo"].

**(d) The disclaimer providers use.** Three unrelated providers use near-identical text, which strongly suggests IICRC supplies it:
> "The IICRC does not endorse any educational provider, product, offering, or service. The Institute expressly disclaims responsibility, endorsement or warranty for third-party publications, products, certifications, or instruction. The approved status does not award IICRC Certification, only qualified continuing education hours."

[secondary: https://www.zackacademy.com/class/cleaning-restoration-water-damage/wood-characteristics-online/269599] [secondary: https://restoretech360.com/course/tcst-iicrc-cec] [secondary: https://courses.learntorestore.com/bundles/14-iicrc-cec-bundle-v2]

It closely mirrors IICRC's own directory disclaimer (Q1). Whether it is *mandatory* is [NOT FOUND in primary]. Adopt it anyway.

**(e) How peers describe themselves:**

- "approved IICRC Continuing Education Provider" [secondary: learntorestore.com]
- "IICRC Continuing Education Provider" [secondary: restoretech360.com]
- "IICRC-Approved CEC Credits" [secondary: greentrainingusa.com]
- "approved for IICRC continuing education credits … not approved for the initial IICRC training requirement" [secondary: iicrc-cec.com]
- Some US peers put discipline acronyms in CEC course titles ("TCST IICRC CEC", "FSRT IICRC CEC"), with a line saying "This course is not a TCST certification" [secondary: restoretech360.com]. This shows what the market does. It is not evidence that IICRC permits it.

**(f) Wording table.** This is my synthesis of (a) to (e) plus the Australian Consumer Law (Q7). It is not IICRC text.

| Wording | Status |
|---|---|
| "IICRC-approved CEC provider" / "approved IICRC Continuing Education Provider" | Safe. Matches IICRC's "approved provider" wording in its directory. |
| "Approved for X IICRC CEC hours" on a named course | Safe **only** where that course's approval and hours are on record. |
| "IICRC certified", "IICRC accredited", "IICRC school", "IICRC-endorsed", "IICRC-sponsored", "IICRC partner", "official IICRC training" | Don't. 8A.2.6 bans the school equivalents, and ACL s29(1)(g)/(h) applies. |
| "Accredited" in any form next to IICRC, including "IICRC CEC Accredited provider" | Don't. IICRC says "approved", not "accredited". See the contradiction below. |
| The IICRC logo or sphere | Don't, without written permission. Even Approved Schools may not use it for marketing (8A.2.6). |
| WRT/ASD/AMRT/FSRT/CCT as CARSI course names or badges | Don't. That wording implies the certification course. |
| "[discipline]-aligned" | Don't. It implies IICRC approved that alignment. |
| Third-person facts ("WRT is an IICRC certification…"); citing "ANSI/IICRC S500" by name | OK as nominative (descriptive) use. Do not reproduce the text of the standard, which is copyright IICRC and sold separately. IICRC text allowing this: [NOT FOUND]. |

## Q5. Subscriptions, bundles, and showing CEC hours

| Claim | Source |
|---|---|
| Any IICRC rule on subscriptions, bundles, pricing, search filters, schema.org or social posts | [NOT FOUND: all places above] |
| **Peers sell bundles openly**, for example "14 IICRC CEC Bundle" and "7 IICRC CEC Bundle". Each course issues its own certificate, and the learner submits each one. | [secondary: https://courses.learntorestore.com/bundles/14-iicrc-cec-bundle-v2] [secondary: https://courses.learntorestore.com/bundles/7-iicrc-cec-bundle] |
| Peers display CEC hours per course on sales pages. | [secondary: cleancareacademy.com/faq, zackacademy.com] |

**Reading:** nothing found stops a yearly all-access plan. CEC hours attach to **completing an approved course**, not to buying one.

- Market the plan as "includes N courses approved for IICRC CEC hours".
- Never say "earn 14 CECs a year just by subscribing".
- The 14-hour cap per renewal period, and per course (secondary source), means advertising "unlimited CECs" would mislead: learners can only use 14 per period.
- In search filters and schema.org, show CEC hours only from the approvals register (never inferred). Put the hours on the course, not on the plan.
- Social posts follow the same rule: name the approved course and its approved hours, or name neither.

## Q6. What gets a provider suspended or removed

| Claim | Source |
|---|---|
| Suspension grounds specific to CEC providers | [NOT FOUND in primary] |
| **Public naming for logo misuse:** IICRC keeps an "Invalid Firms" page. "The following firms have violated the IICRC logo usage policy. They are not registered as IICRC Certified Firms and are not permitted to use the IICRC Logo…" It includes **Australian and NZ businesses**: NRG Restore (Australia), Tims Tile Cleaning Brisbane, BJ Carpet Cleaning (Whangarei NZ), plus entries located in NSW, Vic and Melbourne. | [primary: https://iicrc.org/invalid-firms/, fetched 17/09/2026] |
| Schools and instructors can be suspended for, among other things, misleading advertising, "inaccurately representing the IICRC brand", and "Submitting false information or reports to the IICRC". Instructors who miss the annual meeting face "disciplinary action, up to suspension". | [primary: I&S Policy Section 8, April 2022, s8.3] [primary: https://iicrc.org/wp-content/uploads/2024/10/Instructor-Renewal-Form-1024_fillable.pdf] |
| Certificants: "Failure to comply with Program Requirements may result in revocation or suspension of Certification and the right to use any IICRC Designation and Logo". | [secondary copy of the IICRC Candidate Agreement: https://www.yumpu.com/en/document/view/31792783/candidate-agreement-for-the-iicrc-certification-] |
| A named case of IICRC removing a CEC provider | [NOT FOUND: web search for IICRC enforcement and trademark actions. The results were franchisor Lanham Act cases (Restoration 1, RestoPros, ServPro, Zerorez), not IICRC.] |

**Reading:** the realistic risks are:

1. being removed from `iicrccecevents.org`
2. being named on the Invalid Firms page
3. learners' certificates being rejected at renewal, which leads to refunds and complaints
4. ACCC exposure in Australia

## Q7. Australia and New Zealand

| Claim | Source |
|---|---|
| **IICRC Australia & New Zealand** exists: phone +61 (2) 9053 1075, asiapacific@iicrcnet.org. | [primary: https://iicrc.org/aus/, fetched 17/09/2026] |
| **Australian CEC rules match the US rules:** 14 CECs every four years (two for Master and Inspector), the technician submits to renewals@iicrcnet.org, and new providers contact ceccourse@iicrcnet.org. The Australian exam fee is AU$70, and renewal invoices come from asiapacific@iicrcnet.org. | [primary: https://iicrc.org/ausfaqs/, fetched 17/09/2026] |
| Other Australian names on IICRC's CEC lists: RIA Australasia Inc, Carpet Cleaning Association of Western Australia, Steamatic Australia (online), Litmas Pty Ltd. | [primary: iicrccecevents.org provider list, 17/09/2026] |
| **ACL s29(1)(g):** a person must not "make a false or misleading representation that goods or services have sponsorship, approval, performance characteristics, accessories, uses or benefits". **s29(1)(h)** covers "…that the person making the representation has a sponsorship, approval or affiliation". **s18** (misleading or deceptive conduct) also applies. | [primary text, secondary host: https://www.australiancontractlaw.info/legislation/acl/s29] (Competition and Consumer Act 2010 (Cth) Sch 2) |
| **Penalties since 9/11/2022:** for companies, the greater of **$50 million**, **3x the benefit** obtained, or **30% of adjusted turnover** during the breach period. For individuals, **$2.5 million**. | [primary: https://www.accc.gov.au/business/compliance-and-enforcement/fines-and-penalties (search result, 17/09/2026)] |
| ACCC position: "A business must be able to prove any claim they advertise", and "It makes no difference whether a business intends to mislead or not." | [primary: https://www.accc.gov.au/consumers/advertising-and-promotions/false-or-misleading-claims, fetched 17/09/2026] |
| Whether "IICRC" is a registered trade mark in Australia | [NOT FOUND: the IP Australia search is JavaScript-only and my scripted search did not render. It is registered in the US (serial 75718475) [secondary: https://trademark.justia.com/owners/institute-of-inspection-cleaning-and-restoration-certification-iicrc-2415965/].] ACL exposure applies whether or not it is registered. |

**What the ACL means for CARSI:**

- A CEC number shown on a course IICRC has not approved is a false "approval" claim under s29(1)(g).
- Calling CARSI "IICRC accredited" or "certified" is a false affiliation claim under s29(1)(h).
- Both need proof on file. For CARSI that proof is the IICRC approval email or register for each claim.

---

## Referring students to Clean & Restore Institute

### R1. Is Clean & Restore Institute an IICRC Approved School?

**IICRC's course locator does not show it as the Approved School.** The data behind the locator lists Clean & Restore Institute in the **Sponsor** column. The **Approved School** column says **EMTA**.

- **Where I looked:** the locator page `https://iicrccert.org/index.php` (linked from https://iicrc.org/iicrcapprovedschools/). It loads its table from `https://iicrccert.org/server_processing.php`. I queried that endpoint on 17/09/2026 for country AUS, NZL and all countries, date range to 17/09/2027: 761 records in total, 687 matched the date filter. (One form POST to `index.php` was blocked by a GoDaddy firewall. The data endpoint answered.)
- **Every row naming Kissin or Clean & Restore** [primary: iicrccert.org/server_processing.php, 17/09/2026]:

| Course | Date | Location | Instructor | Approved School | Sponsor | Contact |
|---|---|---|---|---|---|---|
| CCT - Carpet Cleaning Technician | 23/09/2026 | Sydney, NSW | CHRIS KISSIN | **EMTA** | CLEAN AND RESTORE INSTITUTE | 61406 000 009, cleanandrestore@hotmail.com |
| CCT - Carpet Cleaning Technician | 30/09/2026 | Melbourne, VIC | CHRIS KISSIN | **EMTA** | CLEAN AND RESTORE INSTITUTE | same |
| CCT - Carpet Cleaning Technician | 22/10/2026 | Launceston, TAS | CHRIS KISSIN | **EMTA** | CLEAN AND RESTORE INSTITUTE | same |

- **No row, in any country, names brii.au, The Restoration Group NZ or Cleaning & Restoration Services Australia** as school or sponsor. The NZ rows name Cleaning Systems (sponsor) with schools NZICS, COACH8 and Playing With Fire.
- **What EMTA is:** "Emergency Mitigation Technician Academy", founded by Mark Cornelius (Georgia, USA), "an IICRC approved school in 2014". The same locator lists Cornelius teaching AMRT in Vermont VIC under EMTA [secondary: https://brii.au/trainers/] [secondary: https://www.restorationgroup.co.nz/iicrc-trainers/].
- **Which courses:** every scheduled Kissin class in the next 12 months is **CCT only**. Trade press called him "a newly IICRC-approved Carpet Cleaning Technician (CCT) instructor" on 30/09/2024 [secondary: https://www.candrmagazine.com/chris-kissin-becomes-australias-new-iicrc-approved-carpet-cleaning-instructor/]. His own sites advertise CCT only. brii.au also lists an RRT class dated 25-26/03/2026, which is not shown as Kissin's [secondary: https://brii.au/courses-schedule/]. His **certifications** as a technician (Master Water Restorer, Master Fire & Smoke Restorer, Master Textile Cleaner; also ASD and CDS) are not **instructor approvals** [secondary: restorationgroup.co.nz, workspace.iicrc.org profile].
- **What I could not check:** IICRC's full list of Kissin's instructor approval categories. It is [NOT FOUND]: the locator shows only *scheduled* classes, `iicrc.org/iicrcapprovedschools/` has no school list in its page content, and the IICRC member workspace profile shows no approvals. The locator proves CCT only. It cannot prove he is *not* approved for WRT/ASD. Ask IICRC (questions 13-14).

**Conclusion:**

- Describe Chris Kissin as an "IICRC-Approved Instructor" for CCT.
- Do **not** describe Clean & Restore Institute as an "IICRC Approved School". IICRC's own data lists it as the **sponsor** of CCT courses run under the Approved School **EMTA**.

### R2. The correct wording

**Terms IICRC itself uses:** "IICRC Approved Instructors", "Approved Schools" [primary: https://iicrc.org/newinstructor/, https://iicrc.org/iicrcinstructorsandschools/]. There is **no "Certified School"**. "Certified" is reserved for technicians and firms.

**Policy text, I&S Policy Section 8, April 2022, 8B.2.7 (instructors) and 8A.2.6 (schools):**
> "Once approved, Instructors or Schools may advertise and promote themselves only as "IICRC-Approved". The Instructor and/or Schools may not represent themselves as: "IICRC-Certified", "IICRC- Sponsored", "IICRC Instructor", "IICRC School", or any other terminology that would imply an employment relationship with the IICRC … Once approved, Instructors or Schools may advertise and promote their classes only as "Approved for the IICRC Certification" in the course category."

**8A.11.10 Course Sponsorship:**
> "If an Approved School or other entity hires an Instructor from another Approved School to teach an approved course in a subject in which the hiring School is not approved, then that hiring School must advertise it is sponsoring a course taught by an IICRC Approved Instructor. The IICRC Approved School and Instructor's name must be included in all promotional material."

**8A.2.5:**
> "The IICRC owns no Schools, employs no Instructors, and sponsors no certification courses. The IICRC Approved Instructors and Schools are independent contractors."

[primary: I&S Policy Section 8 PDF, April 2022, Dropbox link from iicrc.org/newinstructor/, fetched 17/09/2026]

IICRC itself won't recommend schools: "Our office and staff cannot recommend specific Instructors or Schools" [primary: https://iicrc.org/iicrcfaqs/].

**Wording CARSI can use.** This is my synthesis: the policy binds the school and instructor, and CARSI inherits the same limits through ACL s29(1)(g)/(h).

- OK: "Want an IICRC certification? **Carpet Cleaning Technician (CCT)** courses approved for IICRC certification are run in Australia by Clean & Restore Institute with **IICRC-Approved Instructor Chris Kissin** (Approved School: EMTA). Book directly with them. CARSI does not deliver IICRC certification courses."
- OK on social: "Looking for IICRC CCT certification in Australia? Clean & Restore Institute runs courses approved for IICRC certification with IICRC-Approved Instructor Chris Kissin."
- Don't: "IICRC Certified School", "IICRC School", "official IICRC training partner", "CARSI's IICRC partner", or "CARSI + Clean & Restore IICRC pathway". Don't imply IICRC endorses the referral.
- Don't imply Clean & Restore teaches WRT/ASD/AMRT unless IICRC confirms Kissin's approval in those categories.
- Keep the referral visibly separate from CARSI's CEC claims and CARSI Practitioner designations (the separation rule in 8A.2.6).

### R3. Rules on referrals, co-marketing and referral fees

- **No IICRC rule on a CEC provider referring students to a school, co-marketing with one, or taking referral fees was found** [NOT FOUND: I&S Policy Section 8 searched for "referr", "commission", "compensat", "conflict of interest", "co-market", "sponsor", "host"; iicrc.org sitemap; FAQs].
- **Rules that bind the school and instructor side** [primary: I&S Policy Section 8, April 2022]:
  - 8A.11.10: the sponsor must name the Approved School and instructor in all promotion.
  - Approved Schools are responsible for making sure course hosts and sponsors comply.
  - 8A.11.14.5: "The IICRC, Approved Instructors or Schools do not sell, promote, or endorse Product." Product is defined as non-generic products, equipment, systems or methods.
  - 8A.11.14.6: sponsor sales material must be separated from course content, and sales presentations are banned during class time.
  - 8A.3.3: no non-IICRC certification may be issued within an IICRC-approved course.
- **What this means in practice:**
  - A CARSI Practitioner designation must never be bundled into, or awarded during, a Clean & Restore CCT class.
  - CARSI products or courses may not be pitched during that class time.
  - Any CARSI ad for a jointly promoted CCT course must name EMTA and Chris Kissin.
- **Referral fees:** IICRC is silent. Under Australian law, if CARSI is paid for referrals and presents the recommendation as independent, that can be misleading (ACL s18). **Disclose any commercial relationship** in the referral copy ("CARSI may receive a referral fee"). Ask IICRC (question 15).

---

## Checking CARSI's internal rules against the sources

| CARSI rule | Verdict |
|---|---|
| Every course shows 0 CEC hours until IICRC approval is confirmed for that course | **Supported, with one caveat.** The submission is course-level (RIA/IICRC page) and ACL s29(1)(g) requires proof. **Caveat:** IICRC's public listing approves CARSI by division, not by course. The rule is the correct safe default, but IICRC may already have approved specific courses. Read CARSI's IICRC approval correspondence before concluding that zero courses are approved. |
| Never use IICRC discipline acronyms in course names or slugs | **Not required by any IICRC text found, and stricter than US practice** (RestoreTech360 uses "FSRT IICRC CEC"). Still sound: it matches the spirit of 8A.2.6 and ACL s29(1)(g). Keep it. |
| Never "[discipline]-aligned" | **No source addresses it.** It is defensible by analogy to 8A.2.6's "separate … to prevent confusion" rule. Keep it. |
| CARSI "… Practitioner" designations complement, not compete with, IICRC | **No source contradicts it.** I&S 8A.3.3 (no non-IICRC certification inside an IICRC certification course) binds Approved Schools only, and CARSI is not one. It would matter if CARSI ever sought school status. Keep every designation page visibly separate from CEC claims, as 8A.2.6 requires for schools. |
| Referring to an IICRC certification in the third person, and citing ANSI/IICRC S500 by name, is allowed | **Consistent with general nominative-use principles. No IICRC text grants or forbids it** [NOT FOUND]. Never reproduce the standard's text. |
| **"CARSI is an IICRC CEC Accredited provider"** (the phrase kept in CARSI's 07/08/2026 purge note) | **CONTRADICTED on wording.** IICRC calls listed providers "approved", not "accredited" (iicrccecevents.org). Schools may call themselves only "IICRC - Approved" (8A.2.6). Change it to **"IICRC-approved Continuing Education (CEC) Provider"**. |
| (Listing data) IICRC's online-CEC listing links to carsi.com.au/restoration-courses | **Broken: HTTP 404** on 17/09/2026. Fix it with IICRC or add a redirect. |

## Compliance checklist for CARSI

**Do:**

1. Describe CARSI only as an "IICRC-approved Continuing Education (CEC) Provider".
2. Show CEC hours on a course only when that course's IICRC approval (title and hours) is filed in `cec-approvals.json`, with the approval email as evidence. Otherwise show 0 hours or nothing.
3. Use 1 CEC = 1 hour. Never show more than 14 CECs for a single course unless IICRC's approval says otherwise.
4. Put this disclaimer on every page that carries a CEC claim and on every certificate: *"The IICRC does not endorse any educational provider, product, offering, or service. The Institute expressly disclaims responsibility, endorsement or warranty for third-party publications, products, certifications, or instruction. The approved status does not award IICRC Certification, only qualified continuing education hours."*
5. Add this line: *"CARSI courses are not IICRC certification courses and do not lead to an IICRC certification (such as WRT or AMRT)."*
6. Tell learners how to claim: email the certificate to renewals@iicrcnet.org, or use "Report CECs" in their IICRC account. Say it is the technician's responsibility.
7. Put the learner, course, date, approved hours, provider and a unique ID on each certificate. Keep completion and assessment records (suggested: 7 years).
8. Keep CARSI Practitioner designation copy visibly separate from CEC claims.
9. Sell subscriptions as "includes courses approved for IICRC CEC hours". Hours attach to completion of a specific approved course.
10. Fix the 404 at carsi.com.au/restoration-courses, or ask IICRC to update the listing.
11. Keep the approval email for every claim, as the ACCC "prove any claim" test requires.
12. When referring students to Clean & Restore Institute, call Chris Kissin an "IICRC-Approved Instructor" and the class "approved for IICRC certification (CCT)". Name EMTA as the Approved School, and disclose any referral fee.

**Don't:**

1. Say "IICRC certified", "accredited", "endorsed", "sponsored", "partner", "official", or "IICRC school/course".
2. Use the IICRC logo, sphere, Certified Firm mark or any badge without IICRC's written permission.
3. Use WRT/ASD/AMRT/FSRT/CCT/TCST (or any IICRC designation) as a course name, slug or badge, or write "[discipline]-aligned".
4. Infer CEC hours from course length, prose, legacy data or "similar" courses.
5. Advertise "unlimited CECs" or CECs for merely subscribing.
6. Reproduce text from IICRC S-standards.
7. Show CEC hours in schema.org, search filters, social posts or video frames for any course not in the approvals register.
8. Call Clean & Restore Institute an "IICRC Approved School" or "Certified School", or suggest it teaches WRT/ASD/AMRT, without IICRC confirmation.
9. Award or pitch CARSI designations or courses inside an IICRC certification class.

## Questions only IICRC can answer

Send to **ceccourse@iicrcnet.org**, copy **asiapacific@iicrcnet.org** (+61 2 9053 1075). HQ: 4043 S. Eastern Ave, Las Vegas NV 89119, +1 844-464-4272. [primary: iicrcfaqs, aus pages]

1. Is CARSI's approval provider-wide by division, or per course? Please list the CARSI course titles and CEC hours currently approved.
2. Is there a CEC Provider Agreement or policy, and what are the fees (initial, per course, annual)? What is the renewal date and cycle?
3. How long does a course approval last? Do content, length or title changes need resubmission?
4. What must an online or self-paced course include to qualify (assessment, minimum seat time, identity check)?
5. Must CARSI report completions or rosters to IICRC? In what format, and by when? Or is it solely the technician's job?
6. What must a CEC certificate state? Is there a required record-keeping period?
7. Is the disclaimer above mandatory, and what exact wording should a provider use to describe its status ("IICRC-approved CEC Provider")?
8. May CARSI use any IICRC logo or digital badge (Credly)? If so, under what rules?
9. May approved courses be sold inside a yearly all-access subscription, and may CEC hours appear in search filters and schema.org markup?
10. Is there a cap on CEC hours per course (14)? Is any topic restriction applied to renewals outside MRS?
11. Please change CARSI's online listing URL from carsi.com.au/restoration-courses (404) to carsi.com.au/courses.
12. Confirm that "CARSI … Practitioner" designations offered alongside CEC-approved courses raise no conflict with IICRC policy.
13. Is Clean & Restore Institute an Approved School, or only a course sponsor under EMTA (as the course locator shows)?
14. Which categories is Chris Kissin approved to instruct: CCT only, or others?
15. May a CEC provider recommend, co-market with, or take a referral fee from an Approved School or Approved Instructor? What wording does IICRC require?

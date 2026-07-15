# Hydroxyl generators & in-situ H2O2 — evidence base

Researched 2026-07-15. Fills a genuine vault gap: no prior estate position on hydroxyl/ozone/PCO devices.
Bears directly on RestoreAssist claim safety (see restoration-industry-context.md — "no over-claiming").

## How they actually generate •OH and H2O2

Commercial "hydroxyl generators" are **TiO2 photocatalytic oxidation (PCO)** under **UVA 365–385 nm**.
Photons above the TiO2 band gap create electron/hole pairs: valence-band holes oxidise adsorbed H2O to
•OH; conduction-band electrons reduce O2 to superoxide, then H2O2. Confirmed by O-18 isotope labelling
that oxygen in the products comes from BOTH H2O and O2 (Pang et al., Molecules 2014).

- EPA describes PCO in exactly these terms: "hydroxyl radicals form **on the media surface**." (EPA,
  Residential Air Cleaners: A Technical Summary, 3rd ed., 2018.)
- UVC 254 nm does NOT photolyse water directly (needs vacuum-UV 185 nm). The 254 nm route to •OH runs
  **through ozone**: O3 + hv -> O(1D); O(1D) + H2O -> 2•OH. So "hydroxyls without ozone" via UV alone is
  not what the photochemistry gives you. TiO2/UVA is the ozone-free route — and it is surface-limited.
- Cold plasma/corona: makes •OH, H2O2, O3 AND NOx/HONO/peroxynitrite. In plasma systems •OH is generated
  **in situ at the target**, not delivered from the discharge (PMC4457797).

## The physics that breaks the marketing story

**•OH cannot cross a room.** Indoor •OH is ~1e6 molecules/cm3, peaking 1.8e6 under sunlit HONO photolysis,
with **lifetime < 1 second** — and the source paper says it is "generated in situ" rather than transported
(Gomez Alvarez et al., PNAS 2013, 110:13294). At τ<1s, diffusive spread is centimetres; even on the device
fan it travels at most ~1–2 m before reacting. Whatever reaches the far side of a room is NOT •OH — it is
the long-lived species: O3, H2O2, NOx/HONO and oxidation products.

Correction worth holding: •OH is nanosecond-lived in **condensed phase**, not in room air (sub-second there).
Manufacturers exploit the confusion in both directions. "A million times more reactive than ozone" is true as
a rate constant and is exactly WHY it cannot travel — the claim is self-defeating.

## The one real-room measurement of an actual hydroxyl generator

Joo, Rivera-Rios, Alvarado-Velez, Westgate, Ng — "Formation of Oxidized Gases and Secondary Organic Aerosol
from a Commercial Oxidant-Generating Electronic Air Cleaner", Environ. Sci. Technol. Lett. 2021, 8:691–698.
doi:10.1021/acs.estlett.1c00416

Commercial hydroxyl generator (Titan 4000), TiO2/UVA, run in a real office with research-grade MS:
- **Gas-phase H2O2 DECREASED while it ran, and rebounded after shut-off.** The opposite of the sales story.
- Oxygenated VOCs (formic/acetic/oxamide/glyceraldehyde/acetoacetic acid), **HONO**, and **secondary organic
  aerosol** all INCREASED (particle number ~4000/cm3, organics 2.1 ug/m3, O:C ~1.3).

## Dosed peroxide (VHP / aHP / "dry fog") is a DIFFERENT technology — do not conflate

No in-situ generation; a 3–35% w/w H2O2 solution is vaporised. Validated sporicidal cycles run **~140–1400 ppm
in a sealed, UNOCCUPIED space**. Occupied-space legal limits are ~1 ppm. So a legally-occupiable H2O2 dose is
**2–3 orders of magnitude below** any validated sporicidal dose. Devices marketing "hydrogen peroxide
disinfection, safe in occupied rooms" are trading on a chemistry they cannot legally deliver at efficacy.

## Standards and regulators (the claim-safety spine)

> **CORRECTION 2026-07-15.** An earlier version of this note claimed "S520 contains ZERO occurrences of
> 'ozone' or 'hydroxyl'." That was **FALSE** — it came from an unreliable web scrape and was nearly published
> as a CARSI post hook. **The current standard addresses these devices directly.** Verify all standards claims
> against the estate's LICENSED source of truth (owner's Google Drive / RA-7000 RAG corpus; structured index
> at RestoreAssist `lib/standards/s520-sections.ts`, "transcribed from the owner's LICENSED S520:2024"), NEVER
> a web scrape. Never reproduce standard prose here — section numbers/titles + paraphrase only (IICRC IP).

- **The current standard is ANSI/IICRC S520:2024 (4th edition).** Its §9 is "Structural Remediation"
  (licensed section index, verified 2026-07-11). Within it, **§9.1.7 "Ozone Gas and Other Antimicrobial
  Devices"** addresses ozone AND hydroxyl generators by name. Its position (paraphrase, not quoted): such
  devices are **supplementary, applied judiciously only after comprehensive source removal and cleaning — not
  primary remediation tools.** So the standard does NOT ignore these devices; it explicitly subordinates them
  to physical source removal. (Section title + gist confirmed by the owner and by C&R Magazine's S520-2024
  guide; verbatim prose lives only in the owner's private store.)
- **S520 makes physical source removal the primary means of mould remediation** and treats killing,
  encapsulating or inhibiting mould in place as no substitute for removing it; it also cautions against fogging
  disinfectants in place of source removal (nominative reference — do not quote section text in published copy).
- **EPA (2018):** "Intentional ozone generators should not be used in occupied spaces. **No federal agency has
  approved** the use in occupied spaces of air cleaners that intentionally emit ozone." PCO devices "are known
  to generate harmful byproducts such as formaldehyde, acetaldehyde, nitrogen dioxide, and carbon monoxide";
  residential effectiveness "remains largely undocumented."
- **ASHRAE Position Document on Filtration and Air Cleaning (2024):** devices that "produce compounds to remove
  or inactivate target pollutant(s) … should only be used if **proven safe**"; lab performance "should not be
  assumed equivalent" in situ; and **"performance data … alone should not be used to make claims of direct
  health impacts."** That last line kills most restoration marketing copy.
- **FTC/DOJ v. Alpine Industries (2001):** ozone air purifiers — 865 unsubstantiated claims, **$1.49M penalty**.
  Efficacy claims for additive air cleaners are an advertising-law exposure, not merely a science argument.
- **CARB (AB 2276):** CA air cleaners must be certified <0.050 ppm ozone — scope explicitly includes PCO and
  plasma devices.

## Australian exposure limits (the numbers that bind us)

| Substance | Safe Work Australia |
|---|---|
| Ozone | **0.1 ppm / 0.2 mg/m3 — PEAK LIMITATION** (never to be exceeded at any moment, not a TWA) |
| Hydrogen peroxide | 1 ppm / 1.4 mg/m3 TWA — **dropping to 0.5 ppm / 0.7 mg/m3 from 1 Dec 2026** |

Ozone's AU limit is a **peak limitation** — the strictest category. A single excursion is a breach. Any
"run the machine, re-enter later" workflow is a WHS exposure question. Also: **AS-IICRC S500:2025** — S500 is
now an Australian Standard (Standards Australia, Apr 2025).

## Defensible position for RestoreAssist

Remediation is **physical removal** (S520 §4.4). Gas-phase "killing" is not a substitute (§5.8.1.1, §12.1.7).
Ozone generators must not be used in occupied spaces (EPA). Hydroxyl/PCO devices are the same TiO2+UV chemistry
EPA says yields formaldehyde/acetaldehyde and whose effectiveness is "largely undocumented". The only real-room
study of an actual hydroxyl generator found it MAKING secondary organic aerosol. Never convert chamber
log-reduction data into a health claim (ASHRAE 2024).

## NOT verified — do not paper over

- ANSI/IICRC **S500-2021 primary text** (paywalled). No verbatim S500 quote on ozone/hydroxyl. Do not cite.
- **S520-2024 §9.1.7** exact wording (paywalled; trade-press paraphrase only).
- **No ACCC** enforcement/warning found on ozone/hydroxyl/air purifiers. Absence of finding, not proof of absence.
- Vendor-cited "independent" evidence (Lovelace, Wonder Makers, "FDA Class II clearance") — found only on
  vendor/trade pages, never in an independently-funded journal. FDA Class II *clearance* is a device pathway,
  NOT an efficacy endorsement; an EPA establishment number does not imply EPA endorsement.
- No measurement anywhere of far-field gas-phase •OH from a named commercial hydroxyl generator.

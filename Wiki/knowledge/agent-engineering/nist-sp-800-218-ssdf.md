---
title: "NIST SP 800-218: Secure Software Development Framework (SSDF) v1.1"
slug: nist-sp-800-218-ssdf
domain: agent-engineering
subtopic: supply-chain
source_type: standard
institution: "National Institute of Standards and Technology (NIST)"
authors: ["NIST"]
url: "https://csrc.nist.gov/pubs/sp/800/218/final"
published: 2022
retrieved: 2026-07-12
evidence_grade: A1
grounds: [fleet-eng, synthex]
tags: [supply-chain, sbom, ssdf, secure-development, standard, executive-order-14028]
status: verified
---

# NIST SP 800-218: Secure Software Development Framework (SSDF) v1.1

> **Source:** NIST (U.S. Dept. of Commerce) · standard · [link](https://csrc.nist.gov/pubs/sp/800/218/final) · retrieved 2026-07-12
> **Evidence grade:** A1 — official U.S. federal standard, published by NIST (final, Feb 2022) pursuant to Executive Order 14028; primary normative source, cross-referenced by CISA.

## Why this matters
The fleet's dependency-management and dead-code cleanup work sits inside a broader supply-chain-security obligation; SSDF is the authoritative U.S. government framework defining what "secure software development" practices — including third-party component provenance — should look like, giving the cleanup effort a standards-grade target beyond ad hoc hygiene.

## Key claims
- **Four practice groups.** SSDF organizes secure development practices into Prepare the Organization (PO), Protect the Software (PS), Produce Well-Secured Software (PW), and Respond to Vulnerabilities (RV).
- **Origin and mandate.** Published February 2022 alongside/pursuant to Executive Order 14028 on improving the nation's cybersecurity, making it a reference point for federal software supply-chain requirements.
- **Third-party component provenance.** SSDF practices call for understanding the provenance of externally-sourced software components — the practice area where SBOMs (Software Bills of Materials) serve as the practical mechanism.
- **SBOM ties to specific controls.** SBOM/SCA (software composition analysis) evidence supports PW.4 (inventory of third-party components) and RV.1 (continuous vulnerability monitoring), commonly expressed in CycloneDX or SPDX format.
- **CISA co-endorsement.** CISA republishes and references SP 800-218 as guidance for mitigating software vulnerability risk, reinforcing its status as cross-agency authoritative guidance, not a single-vendor framework.

## Durable principles (the teaching)
1. Secure software development is a lifecycle discipline (prepare → protect → produce → respond), not a single dependency-scanning tool bolted onto CI.
2. Knowing what third-party code you ship (SBOM-level provenance) is a prerequisite for both dependency hygiene and vulnerability response — you cannot patch or prune what you haven't inventoried.
3. Supply-chain security practices should be traceable to named controls (e.g., PW.4, RV.1) so cleanup/automation work can be mapped to a recognized compliance framework rather than treated as informal best-effort.

## Applicability
- **Fleet engineering (multi-repo cleanup)** — Frame the Renovate/Knip cleanup pipeline as concrete implementation of SSDF's PW.4 (component inventory) and RV.1 (continuous monitoring) controls, giving the hygiene effort a standards-mapped justification founders/auditors can recognize.
- **Synthex** — As Synthex's dependency surface grows (media worker, edge bundle, social integrations), SSDF's provenance/inventory practices argue for generating and retaining an SBOM per deploy, not just running ad hoc `npm audit`.

## Links & further reading
- [CISA — NIST SP 800-218 SSDF v1.1 resource page](https://www.cisa.gov/resources-tools/resources/nist-sp-800-218-secure-software-development-framework-v11-recommendations-mitigating-risk-software)
- [NIST — SP 800-218 PDF](https://nvlpubs.nist.gov/nistpubs/specialpublications/nist.sp.800-218.pdf)
- [SLSA — Supply-chain Levels for Software Artifacts](https://slsa.dev/)

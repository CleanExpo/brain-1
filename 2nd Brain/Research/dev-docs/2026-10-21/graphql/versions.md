# graphql-core and GraphQL spec versions
Sources: https://pypi.org/pypi/graphql-core/json ; https://api.github.com/repos/graphql-python/graphql-core/security-advisories ; https://spec.graphql.org/
fetched_at: 2026-10-21T07:16:33Z

- PyPI latest: 3.3.0. Vendored: 3.2.6 (uploaded 2025-01-26). PyPI vulnerabilities field is empty, but GitHub advisories apply.
- GHSA-r77w-qph3-7vf8 / CVE-2026-75508 (high, 2026-08-27): comment tokens bypass parser max_tokens. Vulnerable >=3.2.3,<3.2.12; patched 3.2.12.
- GHSA-vj8h-fx38-h3vc / CVE-2026-75507 (high, 2026-08-27): quadratic OverlappingFieldsCanBeMerged validation DoS. Vulnerable >=3.0.0,<3.2.12; patched 3.2.12.
- Spec editions: June 2018, October 2021, September 2025 (latest release), Draft.
- BlockStringCharacter grammar identical in Oct 2021 and Sep 2025 (only `\"""` escape).

# Terraria PwnBox | Web & API Security Case Studies

**Mohammad Amin Asadi** · Web & API Security Researcher

**Challenge completion: 31/31 (author-reported).** This technical portfolio covers the full challenge through **17 case studies from existing notes** and **14 expanded, source-attributed analyses** of the [Terraria PwnBox](https://terraria.pwnbox-lab.com/) educational web CTF. The focus is on how trust boundaries fail across HTTP, application parsers, identity controls and backend services.

[**Technical case studies**](terraria-pwnbox.md) · [**Complete challenge reference**](challenge-reference.md) · [**Python utility**](extract_nested_archives.py)

## Highlights

| Case study | Core engineering lesson |
| --- | --- |
| [Level 25 — SSRF / TOCTOU](terraria-pwnbox.md#level-25--ssrf-allowlist-bypass-through-dns-rebinding) | Destination validation must match the connection actually made. |
| [Level 30 — Token issuance](terraria-pwnbox.md#level-30--jwt-claim-manipulation-via-unsafe-json-construction) | A valid signature cannot repair unsafe claim construction. |
| [Level 31 — API trust boundaries](terraria-pwnbox.md#level-31--duplicate-json-keys-and-downstream-parameter-pollution) | Consistent parsing and service-side authorization are essential. |
| [Level 11 — Offline automation](terraria-pwnbox.md#level-11--automating-a-chain-of-nested-zip-archives) | Automate repetitive local processing with explicit input constraints. |

## Coverage

- **Access control and identity:** client-side state, mass assignment, routing, token issuance.
- **Input handling:** SQL/NoSQL injection, XXE, type confusion and deserialization.
- **API and service security:** GraphQL, SSRF, parsing differentials and parameter pollution.
- **Information exposure:** SQLite artifacts, Git history and verbose exceptions.

## How to read the report

Start with the [full coverage map](challenge-reference.md#full-coverage-map) for navigation and source discrepancies. The [case index](terraria-pwnbox.md#case-index) summarizes each selected level and its evidence limitations. Individual sections explain the observation, recorded outcome, likely mechanism, impact boundaries and remediation. The companion reference now gives each supplementary level its own observation, analysis and secure-behavior criteria. Proposed regression criteria connect the lab lessons to secure engineering practices.

## Local utility

The repository includes a small Python 3 helper for traversing a chain of single-member ZIP archives. The revised helper preserves the original input, rejects unsafe filenames and special-file entries, refuses to overwrite existing outputs, and enforces configurable per-member, cumulative-byte and layer limits. It is intended for trusted CTF artifacts, not as a general-purpose sandbox for hostile archives.

```bash
python3 extract_nested_archives.py ./flag.zip --output-dir ./work
```

### Regression tests

```bash
python3 -m unittest -v
```

Eight local tests passed during the editorial revision, covering nested extraction, exact layer limits, traversal, multiple members, size limits, symlink entries, existing outputs and input preservation. See [test suite](test_extract_nested_archives.py). The hardening and tests were added during the assisted portfolio revision, not during the original challenge solve.

## Scope and provenance

This is a retrospective CTF portfolio, not a production penetration test, a leaderboard claim, or a disclosure of real-world vulnerabilities. The author confirms completing all 31 levels. The documented details combine existing notes with attributed public research; the editorial review did not replay the challenge or independently verify completion. Missing raw captures and unresolved reproduction details are identified in the report. Public write-ups are credited as independent comparison resources, not as the author's evidence.

**Tooling:** Burp Suite, browser DevTools, curl, Python, SQLite, Git.

**Reference framework:** [OWASP Web Security Testing Guide](https://wstg.owasp.org/).

> Contains challenge spoilers. Test only systems you own or have explicit authorization to assess.

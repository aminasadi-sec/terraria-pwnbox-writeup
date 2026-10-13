# Terraria PwnBox — Web Security CTF Notes

A selected, evidence-driven write-up of the **31-level Terraria web-security CTF** hosted by [Voorivex Academy's PwnBox](https://terraria.pwnbox-lab.com/).

The goal of this repository is not to list payloads without context. It documents how I formed hypotheses from browser behavior and HTTP responses, tested them within the challenge scope, and connected each observation to an underlying web-security weakness.

> **Scope and ethics:** All testing described here belongs to an intentionally vulnerable CTF environment. Do not reuse these requests against systems you do not own or have explicit permission to test. The material contains spoilers. Check the platform's current rules before sharing or replaying a solution.

## What this write-up demonstrates

- HTTP request/response analysis: status codes, `Location` headers, cookies, content types, and custom routing headers.
- Injection classes: SQL injection, NoSQL operator injection, XXE, and PHP object deserialization.
- Server-side request forgery (SSRF), including DNS-rebinding / validation-to-use discrepancies.
- Authorization and data-binding issues: mass assignment, type confusion, and a hidden-record lookup.
- API analysis: GraphQL field suggestions, duplicate JSON keys, and parameter pollution across a service boundary.
- Practical workflow: hypothesis → minimal test → observable evidence → explanation → mitigation.

## Start here

- **[Selected technical write-up](writeups/terraria-pwnbox.md)** — detailed analysis of the most instructive levels.
- **[Nested-archive extraction helper](scripts/extract_nested_archives.py)** — a small local utility used for the archive-chain puzzle.
- **[Persian upload and quality checklist](GITHUB_UPLOAD_GUIDE_FA.md)** — how to publish this repository and what to verify before making it public.

## Tooling

Burp Suite, browser DevTools, `curl`, Python 3, OpenSSL, `sqlite3`, Git, and `git-dumper`.

## Important limitation

This is a **CTF write-up**, not a production penetration-test report or a real-world bug-bounty disclosure. Challenge behavior is not enough to assign a real-world severity score or claim a vulnerability in a third-party product.

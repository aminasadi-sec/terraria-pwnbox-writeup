# Terraria PwnBox — Complete Challenge Reference

[← Portfolio](README.md) · [Detailed case studies](terraria-pwnbox.md)

## Reading guide

This companion document fills the coverage gaps in the original portfolio. All 31 levels are indexed across two documents: **17 case studies based on existing notes**, and **14 supplementary entries based on public write-ups**. The supplement is an editorial literature review, not a record of independent solves by the portfolio owner. The live challenge has not been replayed.

The descriptions below summarize public accounts; the engineering lessons are original editorial analysis. No third-party screenshots, flags, credentials, or complete exploit recipes are reproduced.

### Source key

- **J** — [JalalZadeh, Terraria Talent Challenge solutions log](https://gist.github.com/jalallinux/10a7ee2864a441633f888b96b32acb20), covers L01–24; L25 is marked in progress.
- **Z** — [Zyhomlay, Terraria CTF Challenge Write-up](https://medium.com/@Zyhomlay/terraria-ctf-challenge-write-up-ed00d029e18c), 22 July 2026.
- **D** — [DehatiSec, Terraria CTF Challenge Write-up](https://medium.com/@elyas786dehaty/terraria-ctf-challenge-write-up-dd9c112fc6d9).

Z and D contain closely overlapping material; their agreement should not be counted as independent experimental verification.

## Full coverage map

| Levels | Subject | Documentation |
| --- | --- | --- |
| 01–10 | Discovery, metadata, encoding and cryptographic concepts | Supplement below |
| 11 | Nested archives | [Case study](terraria-pwnbox.md#level-11--automating-a-chain-of-nested-zip-archives) |
| 12 | HTTP method-dependent behavior | Supplement below |
| 13–16 | Exposed data, cookie integrity, source history, SQL injection | [Case studies](terraria-pwnbox.md#level-13--exposed-sqlite-database) |
| 17 | Redirect / transient response | Supplement below |
| 18 | NoSQL injection | [Case study](terraria-pwnbox.md#level-18--nosql-operator-injection-through-form-parsing) |
| 19 | Object-level access control | Supplement below |
| 20–28 | Type confusion, SSRF, XXE, object binding, deserialization, routing, GraphQL | [Case studies](terraria-pwnbox.md#level-20--type-confusion-and-verbose-error-disclosure) |
| 29 | Nil UUID edge case | Supplement below |
| 30–31 | Token issuance and service trust boundaries | [Case studies](terraria-pwnbox.md#level-30--jwt-claim-manipulation-via-unsafe-json-construction) |

## Supplementary levels

| Level | Publicly reported behavior | Engineering interpretation and defensive check |
| --- | --- | --- |
| 01 | Route discovery; J and Z describe different entry techniques. | Sequential navigation is not proof of IDOR: establish an actual authorization boundary before classifying it. |
| 02 | HTML comments contain progression information (J/Z). | Inspect the delivered source for inadvertent disclosure; never treat client-side comments as private. |
| 03 | Directory index exposes a text resource (J/Z). | Disable unnecessary directory indexing and exclude internal files from static deployment manifests. |
| 04 | Encoded state appears in a cookie (J/Z). | Encoding provides neither secrecy nor authenticity. Test security decisions independently of representation. |
| 05 | Progression information appears in response metadata (Z). | Headers can disclose data just as response bodies can. Define and review an explicit outbound metadata contract. |
| 06 | J reports browser-dependent behavior; Z reports client-state manipulation. | These accounts do not establish the same mechanism. Capture browser/server behavior before attributing the outcome to a cookie or an edge control. |
| 07 | JavaScript rearranges a client-visible value (J/Z). | Client-side transformations cannot protect information delivered to the browser. |
| 08 | A digest represents a recoverable low-entropy value (J/Z). | A fast unkeyed digest is not an adequate password-storage mechanism; use a vetted password KDF where passwords are involved. |
| 09 | AES-CBC ciphertext is supplied alongside decryption material (J/Z). | AES is symmetric encryption, not asymmetric encryption. Confidentiality depends on protecting keys; an authenticated-encryption design is generally preferable. |
| 10 | A stylesheet comment carries a clue (J/Z). | Review build artifacts, source maps, comments and static assets for unnecessary disclosures. |
| 12 | HTTP method changes the server response (J/Z). | Apply authorization to every supported method and route; return consistent method-policy errors. A method-dependent response alone is not proof of an authorization bypass. |
| 17 | Progression is visible in a response or redirect (J/Z). | Preserve redirect history and timestamps; the reports differ, and a race condition is not established. |
| 19 | J describes access to notes using encoded object identifiers. | Object encoding does not enforce ownership. Verify authorization at the data lookup, using authenticated identity rather than identifier obscurity. |
| 29 | A nil UUID receives special treatment (Z/D). | Validate identifier semantics, not merely UUID syntax. A sentinel value must not bypass the same object policy as ordinary identifiers. |

## Discrepancies and evidence review

- **L06:** the reported browser behavior and client-state explanation are unresolved. Avoid asserting a specific edge-security implementation from those accounts.
- **L09:** the cipher is symmetric; describing AES as asymmetric is a terminology error. Different published example inputs need not imply inconsistent underlying behavior.
- **L11:** publications differ in their reported archive depth. No exact count is claimed without the original artifact.
- **L17:** the available narratives do not establish timing-dependent exploitation.
- **L22:** J corroborates the XML external-entity mechanism, but that does not recover the author's missing raw request.
- **L26:** Z reports the rewrite-header variant also mentioned in the original notes. That makes it a plausible candidate, not a verified personal reproduction.
- **L30:** Z describes malformed claim input, whereas D reports a simpler role parameter. Neither is sufficient to establish the precise token issuer implementation. The original report's claim-construction interpretation remains an inference.
- **L31:** the accounts support a broad cross-service interpretation failure. They do not prove the precise parser order or backend source code.

## Defensive review checklist

| Layer | Review question |
| --- | --- |
| Browser and deployment | Are internal values, source artifacts or debug information unintentionally exposed? |
| HTTP | Do all supported methods and canonical routes enforce identical relevant access policies? |
| Data model | Are identifier format, allowed values, ownership, type and cardinality validated independently? |
| Cryptography | Are secrets protected, integrity mechanisms keyed where needed, and cryptographic claims precisely stated? |
| Authorization | Is every object and sensitive field checked against trusted identity at the resource owner? |
| Evidence | Can the observation be distinguished from the inferred implementation and the proposed real-world impact? |

This checklist is a proposed review aid, not a claim that the tests were executed.

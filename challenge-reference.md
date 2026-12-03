# Terraria PwnBox — Complete Challenge Reference

[← Portfolio](README.md) · [Detailed case studies](terraria-pwnbox.md)

## Reading guide

This companion document fills the coverage gaps in the original portfolio. All 31 levels are indexed across two documents: **17 case studies based on existing notes**, and **14 supplementary entries based on public write-ups**. The portfolio owner confirms having completed all 31 levels. This supplement reconstructs the missing documentation from attributed public accounts; it does not supply original personal request/response captures or independent replay evidence.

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

## Expanded analysis of the 14 supplementary levels

The observation lines summarize attributed public accounts; the analytical notes and defensive criteria are editorial synthesis. The portfolio owner confirms completing all 31 levels, but the personal captures for these 14 entries are unavailable.

### Level 01 — Route discovery
**Observation:** J and Z describe reaching another challenge route through discovery.

**Analysis:** Knowledge of a resource identifier is not authorization. Distinguish predictable routing, forced browsing, and an actual failure to enforce object ownership. The latter requires evidence of a policy that the caller should not satisfy.

**Secure behavior:** Protected resources remain unavailable regardless of how their URLs are discovered.

### Level 02 — HTML source disclosure
**Observation:** The progression clue appears in delivered markup (J/Z).

**Analysis:** Browser visibility and network visibility are distinct. Comments excluded from visual rendering remain part of the response. Minification is not a confidentiality control.

**Secure behavior:** Production templates contain no sensitive internal data or debug-only instructions.

### Level 03 — Static directory exposure
**Observation:** A directory listing reveals a challenge resource (J/Z).

**Analysis:** The exposure concerns asset publishing and server configuration, not an input-injection flaw. A directory index can make unintended assets easier to discover, but disabling the index alone does not protect a file with a known URL.

**Secure behavior:** Deployment contains only approved assets; private resources require access checks.

### Level 04 — Encoded client state
**Observation:** A cookie contains an encoded value (J/Z).

**Analysis:** Reversible representation does not establish confidentiality or integrity. Determine which component makes security decisions and whether the client can influence state that should be authoritative on the server.

**Secure behavior:** Modified state is rejected or ignored; authorization is independently enforced.

### Level 05 — Response metadata
**Observation:** The progression clue is in HTTP metadata (Z).

**Analysis:** The response body is not the complete application output. Header review belongs in an assessment of information exposure and caching behavior.

**Secure behavior:** Only intended public metadata crosses the response boundary.

### Level 06 — Conflicting client-behavior accounts
**Observation:** Published descriptions disagree about browser-dependent behavior and client state (J/Z).

**Analysis:** A client-specific outcome alone cannot distinguish session handling, script execution, intermediate infrastructure, or another variable. A reliable root-cause statement requires controlled comparisons of the same application state.

**Secure behavior:** Identity and authorization policies do not rely on untrusted browser assertions. Exact mechanism remains unresolved without original captures.

### Level 07 — Client-side transformation
**Observation:** JavaScript transforms a value delivered to the browser (J/Z).

**Analysis:** Any information required by ordinary client-side code is available within the client trust domain. Obfuscation can deter casual reading, but cannot enforce a server-side secrecy boundary.

**Secure behavior:** Sensitive computations and secret-dependent decisions stay within a trusted execution boundary.

### Level 08 — Low-entropy digest
**Observation:** A digest corresponds to a recoverable value (J/Z).

**Analysis:** Distinguish guessing the original value from collision attacks and cryptographic reversal. Password verification requires a deliberately expensive, salted password derivation function rather than a fast general-purpose digest.

**Secure behavior:** Use a vetted password-storage design and appropriate entropy for security tokens.

### Level 09 — Symmetric encryption
**Observation:** The public reports describe AES-CBC data and associated decryption material (J/Z).

**Analysis:** AES is symmetric. Encryption provides confidentiality only under its security assumptions; disclosing key material defeats that boundary. CBC also does not inherently authenticate ciphertext.

**Secure behavior:** Protect keys separately from ciphertext, and prefer a vetted authenticated-encryption construction.

### Level 10 — Stylesheet artifact
**Observation:** A stylesheet includes progression information (J/Z).

**Analysis:** Static assets are a separate publication path from server-rendered templates. Build pipelines must account for comments, source maps, development bundles and other unintended disclosures.

**Secure behavior:** Review the deployed artifact set, not only application source code.

### Level 12 — HTTP method semantics
**Observation:** Public accounts report a method-dependent response (J/Z).

**Analysis:** Method handling is a distinct policy surface. A different response may reflect expected routing rather than an authorization defect. Establish the intended policy before assigning impact.

**Secure behavior:** Unsupported methods are handled consistently; supported methods enforce the relevant access policy.

### Level 17 — Transient response evidence
**Observation:** Accounts describe different ways in which progression information becomes visible (J/Z).

**Analysis:** A time-themed clue does not prove a race condition. A race requires evidence that outcome depends on ordering or timing of concurrent operations. Record response histories and timestamps before making that classification.

**Secure behavior:** Security-sensitive state transitions remain consistent under permitted request ordering.

### Level 19 — Object ownership
**Observation:** J reports an object reference represented using an encoding.

**Analysis:** Identifier format and object authorization are orthogonal. The protected service must establish whether the authenticated principal is permitted to access the resolved resource.

**Secure behavior:** Resource access is determined by policy and ownership, irrespective of identifier representation.

### Level 29 — Sentinel identifier
**Observation:** Z/D describe special treatment of a nil UUID.

**Analysis:** Syntactic validity does not imply semantic validity. Sentinel identifiers may interact with defaults, missing-value handling or lookup behavior. The exact internal branch is not established by the published outcome.

**Secure behavior:** Reject disallowed sentinel values and enforce the same object policy for every supported identifier.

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

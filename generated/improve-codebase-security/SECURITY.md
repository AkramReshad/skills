# Security

**Adversarial invariant test** — What must remain true about this system, even when someone deliberately tries to make it false?

## Invariant walkthrough

1. Name the asset, required property and relevant conditions in [domain terms](LANGUAGE.md). Cite the basis for the guarantee. A dedicated policy document is optional.
2. Identify the responsible control and what it relies on across boundaries. Include inherited defaults, shared controls and operational dependencies.
3. Compare the guarantee with repository evidence. State the concrete discrepancy, affected scope and consequence. Keep sensitive values out of all evidence.
4. Define the adverse condition and expected observable result. Use isolated synthetic fixtures, deterministic stand-ins or local artifact checks. Exclude live probing, real credentials, exploit construction and disruptive loads.

## Supporting tests

Consider all ten categories in the [OWASP Top 10:2025](https://owasp.org/Top10/2025/) for applicability to the domain. Use relevant questions during the walkthrough. Record applicable IDs with the areas examined and explain exclusions briefly, grouping related ones. A category label alone establishes neither a defect nor its severity.

| OWASP category | Supporting test |
| --- | --- |
| A01 Broken Access Control | **Authority test** — Can an actor read data, change state or initiate work beyond their authority? Consider scope, audience, delegation and grant lifetime. |
| A02 Security Misconfiguration | **Configuration test** — Do effective settings and defaults preserve the guarantee in supported deployment modes? |
| A03 Software Supply Chain Failures | **Provenance test** — Can the build establish the approved origin and integrity of its dependencies and tools? |
| A04 Cryptographic Failures | **Protection test** — Do data and keys receive the protection required throughout their lifecycle? |
| A05 Injection | **Interpretation test** — Does untrusted data remain data when another component interprets it? |
| A06 Insecure Design | **Design test** — Do permitted operations preserve business rules when repeated, combined or concurrent? |
| A07 Authentication Failures | **Identity test** — Is the asserted identity trustworthy for the full session lifecycle? |
| A08 Software or Data Integrity Failures | **Integrity test** — Is the integrity of code or data established before the system relies on it? |
| A09 Security Logging and Alerting Failures | **Accountability test** — Are required events attributable and delivered to the intended observer without disclosing sensitive data? |
| A10 Mishandling of Exceptional Conditions | **Failure test** — Do exceptional outcomes preserve protections and leave state recoverable? |

Continue beyond the web application categories. Apply the **availability test** to shared resources. Can supported work stay within agreed budgets and preserve service for other users? Include domain-specific guarantees even when no OWASP category fits.

## Decide

- **Accept** a demonstrated invariant violation with a bounded correction and isolated verification. Rank by impact, affected scope and evidence.
- **Reject** speculative concerns, guarantees already upheld by another control and missing tests alone. Route the last to coverage.
- **Defer** unclear requirements, conflicting evidence and cases that cannot be verified safely. Name the missing decision or evidence.

## Adversarial invariant verification

Verify the invariant under the identified adverse condition through the actual control or effective artifact. Record the method and sanitized result. A setup error or disabling the operation cannot establish success.

For a resource budget, use a small synthetic workload and deterministic accounting to verify the configured bound. For an audit confidentiality guarantee, check that the emitted record omits private data.

Preserve legitimate behaviour through regression coverage, focused checks and the repository gate.

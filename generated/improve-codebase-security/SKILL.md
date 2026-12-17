---
name: improve-codebase-security
description: "Apply the adversarial invariant test to security guarantees, using the OWASP Top 10:2025 as a coverage guide. Use only when explicitly invoked as $improve-codebase-security or by name, including by secure-codebase-workflow. Do not invoke automatically for related codebase work."
---

# Improve Codebase Security

**Adversarial invariant test** — What must remain true about this system, even when someone deliberately tries to make it false?

State each guarantee in domain terms. Identify what protects it, what evidence shows it falls short and what ordinary behaviour must survive the correction.

## Glossary

Preserve project vocabulary. See [LANGUAGE.md](LANGUAGE.md) for definitions and examples.

- **Security invariant** — a property that must hold under the relevant adverse conditions.
- **Asset** — the data, operation, service or trust relationship being protected.
- **Trust boundary** — where the assumptions a component may rely on change.
- **Control** — the mechanism responsible for upholding the invariant.
- **Adverse case** — a bounded, synthetic condition that exercises the guarantee.
- **Preservation case** — a legitimate outcome that must remain possible.

## Key principles

- **Invariant walkthrough** — Connect the asset and guarantee to the responsible control and observable outcome.
- **Supporting tests** — Select the questions in [SECURITY.md](SECURITY.md) that apply to this guarantee. Include the authority test when permissions matter.
- **Verification** — Show that the adverse case now satisfies the invariant and the preservation case still works.

Use `UBIQUITOUS_LANGUAGE.md` for domain terms and `docs/codebase_domains.md` and `docs/codebase_architecture.md` for ownership and boundaries.

## Process

When a codebase workflow requests discovery, follow its manifest and handoff instructions and skip the interactive discussion.

### 1. Explore

Read existing documentation first:

- `UBIQUITOUS_LANGUAGE.md` at the workspace root
- `{repo}/docs/codebase_domains.md`
- `{repo}/docs/codebase_architecture.md`
- Repository security policies, data classifications, threat models and relevant operational runbooks

If any of these files don't exist, proceed silently — don't flag their absence or suggest creating them upfront.

Then walk the codebase. Use subagents only when the user explicitly asks for parallel agent work. Don't follow rigid heuristics — explore organically and note where you experience friction:

- What must remain true about this system, even when someone deliberately tries to make it false?
- Which guarantees protect confidentiality, integrity and availability?
- What assumptions about identity, authority, data, software or configuration cross boundaries?
- Which guarantees must survive partial failure, concurrency and resource limits?
- What observable result demonstrates continued legitimate use?

Apply the **adversarial invariant test** and invariant walkthrough in [SECURITY.md](SECURITY.md). Consider each OWASP Top 10:2025 category and apply relevant supporting tests, including authority where applicable. Include availability and domain-specific guarantees. Require concrete evidence for the invariant and its violation. Use isolated synthetic fixtures or local artifact checks and sanitize evidence.

### 2. Present candidates

Present a numbered list of security opportunities. For each candidate:

- **Files** — which files/modules are involved
- **Invariant** — asset, required guarantee, adverse condition and basis
- **Problem** — observed violation and consequence
- **Evidence** — walkthrough, control owner, supporting tests and applicable OWASP IDs if any
- **Solution** — bounded correction in domain terms
- **Benefits** — guarantee restored and legitimate behaviour preserved
- **Verification** — adverse and preservation assertions before and after correction

**Use `UBIQUITOUS_LANGUAGE.md` vocabulary for the domain, repo architecture docs for module/domain placement, and the subject skill's `LANGUAGE.md` vocabulary for security.** If `UBIQUITOUS_LANGUAGE.md` defines a domain concept, name the asset or operation after that concept instead of inventing a file-shaped name.

**Architecture doc conflicts**: if a candidate contradicts repo architecture docs or conventions, only surface it when the security invariant violation is real enough to warrant revisiting the documented shape. Mark it clearly and explain what changed.

Hold implementation details until the user selects a candidate. Ask the user: "Which of these would you like to explore?"

### 3. Grilling loop

Once the user picks a candidate, drop into a grilling conversation. Walk the design tree with them — asset, invariant, evidence, adverse conditions, control ownership, failure behaviour and verification.

Doc updates happen only when the user has asked for implementation or explicitly authorizes doc edits:

- **Naming an asset or operation after a domain concept not in `UBIQUITOUS_LANGUAGE.md`?** Add the term there only when it is meaningful to product/business/domain experts, preserve the existing table style, and update the last-updated date.
- **Sharpening a fuzzy domain term during the conversation?** Update `UBIQUITOUS_LANGUAGE.md` or its flagged ambiguities only with user agreement.
- **Changing repo structure, module ownership, or architecture behavior?** Update `{repo}/docs/codebase_domains.md` and `{repo}/docs/codebase_architecture.md` when the change affects those docs.
- **Clarifying an accepted security policy?** Record its owner, scope and required effects in the repository's existing policy location only when authorized.
- **User rejects the candidate with a load-bearing reason?** Offer to record it in the relevant architecture/conventions docs only when future security reviews would otherwise re-suggest the same thing. Skip ephemeral reasons and self-evident ones.
- **Exploring alternative controls?** Use [SECURITY-DESIGN.md](SECURITY-DESIGN.md).

---
name: improve-codebase-security
description: "Identify defensive improvements to established repository security controls and their regression coverage. Use only when explicitly invoked as $improve-codebase-security or by name, including by secure-codebase-workflow. Do not invoke automatically for related codebase work."
---

# Improve Codebase Security

Ground each proposal in a repository policy, its implementation and a way to verify the required behaviour. Use project vocabulary for domain concepts and [LANGUAGE.md](LANGUAGE.md) for security terms.

## Glossary

- **Policy** defines the required treatment of a resource, action or data item.
- **Enforcement point** is where code or configuration applies the policy.
- **Control gap** is a demonstrated difference between required and implemented behaviour.
- **Coverage gap** is a missing assertion for an existing protection.
- **Paired cases** exercise the restricted outcome and the permitted behaviour that must survive the change.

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

- Which component owns identity, permission and tenant decisions for each protected action?
- How do existing controls preserve data classification across storage, responses, logs and audit events?
- Which configuration defaults, service permissions and build settings implement documented restrictions?
- What must happen when policy inputs are missing or a required control is unavailable?
- Which assertions verify the protected effect and continued authorized use?

Apply [SECURITY.md](SECURITY.md) to the scoped repository artifacts. Use isolated synthetic fixtures only. Keep sensitive values out of all evidence. Rank confirmed candidates by impact, affected scope and strength of evidence.

### 2. Present candidates

Present a numbered list of security opportunities. For each candidate:

- **Files** — which files/modules are involved
- **Policy** — source, protected resource and required outcome
- **Control** — owner, enforcement point and affected callers
- **Evidence** — control or coverage gap, concrete references and impact
- **Outcome** — proposed improvement and behaviour to preserve
- **Verification** — paired cases and observable effects

**Use `UBIQUITOUS_LANGUAGE.md` vocabulary for the domain, repo architecture docs for module/domain placement, and the subject skill's `LANGUAGE.md` vocabulary for security controls.** If `UBIQUITOUS_LANGUAGE.md` defines a domain concept, name the protected resource or action after that concept instead of inventing a file-shaped name.

**Architecture doc conflicts**: if a candidate contradicts repo architecture docs or conventions, only surface it when the policy conflict is real enough to warrant revisiting the documented shape. Mark it clearly and explain what changed.

Hold implementation details until the user selects a candidate. Ask the user: "Which of these would you like to explore?"

### 3. Grilling loop

Once the user picks a candidate, drop into a grilling conversation. Walk the design tree with them — policy authority, protected resource, enforcement point, allowed use, failure behaviour, observable effects and verification.

Doc updates happen only when the user has asked for implementation or explicitly authorizes doc edits:

- **Naming a protected resource or action after a domain concept not in `UBIQUITOUS_LANGUAGE.md`?** Add the term there only when it is meaningful to product/business/domain experts, preserve the existing table style, and update the last-updated date.
- **Sharpening a fuzzy domain term during the conversation?** Update `UBIQUITOUS_LANGUAGE.md` or its flagged ambiguities only with user agreement.
- **Changing repo structure, module ownership, or architecture behavior?** Update `{repo}/docs/codebase_domains.md` and `{repo}/docs/codebase_architecture.md` when the change affects those docs.
- **Clarifying an accepted security policy?** Record its owner, scope and required effects in the repository's existing policy location only when authorized.
- **User rejects the candidate with a load-bearing reason?** Offer to record it in the relevant architecture/conventions docs only when future security reviews would otherwise re-suggest the same thing. Skip ephemeral reasons and self-evident ones.
- **Exploring alternative controls?** Use [SECURITY-DESIGN.md](SECURITY-DESIGN.md).

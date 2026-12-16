---
name: improve-codebase-security
description: "Find security improvements by comparing permitted authority with observable effects across trust boundaries. Use only when explicitly invoked as $improve-codebase-security or by name, including by secure-codebase-workflow. Do not invoke automatically for related codebase work."
---

# Improve Codebase Security

Surface **security opportunities** by comparing what an actor may do with the effects the system permits. The aim is to keep each read, change and delegated action within the actor's authority while preserving legitimate use.

## Glossary

Preserve the project's domain vocabulary. See [LANGUAGE.md](LANGUAGE.md) for definitions and examples.

- **Actor** — the person, service or job exercising authority.
- **Authority** — the actions allowed on a resource in a particular context.
- **Trust boundary** — where the identity, authority or audience changes.
- **Protected effect** — information delivered, state changed or work initiated.
- **Enforcement point** — where the system constrains the effect.
- **Authority gap** — an observable effect outside the actor's authority.
- **Invariant** — a legitimate effect or protection that must survive the change.

Key principles (see [LANGUAGE.md](LANGUAGE.md) for the full list):

- **Authority test** — Can an actor read data, change state or initiate work beyond their authority?
- **Boundary walkthrough** — Follow one operation from actor to protected effect. Account for every component acting on the actor's behalf.
- **Effect test** — Judge the decision by what was disclosed, changed or initiated.
- **Verification** — Repeat the walkthrough with restricted and permitted cases. Show that the excess effect is gone and the legitimate effect remains.

Use `UBIQUITOUS_LANGUAGE.md` for actors and resources, and `docs/codebase_domains.md` and `docs/codebase_architecture.md` for ownership and trust boundaries.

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

- Can an actor read data, change state or initiate work beyond their authority?
- Which domain relationships establish who may act on this resource?
- Which fields may each audience receive?
- Which component owns the decision before a change takes effect?
- Whose authority governs work handed to another component?
- When must permission still be valid?
- What observable result proves that permitted use remains intact?

Apply the **authority test** and **boundary walkthrough** in [SECURITY.md](SECURITY.md). Check scope, audience, delegation, lifetime, effect and preservation. Establish the intended limit from explicit rules or corroborating domain evidence. Require a concrete excess effect. Defer ambiguous grants and keep coverage-only work in the coverage skill. Use isolated synthetic fixtures and sanitize all evidence.

### 2. Present candidates

Present a numbered list of security opportunities. For each candidate:

- **Files** — which files/modules are involved
- **Boundary** — actor, action, resource, context and intended authority
- **Problem** — which protected effect exceeds that authority and its impact
- **Evidence** — basis for the limit and walkthrough from decision to observable effect
- **Solution** — plain English description of the correction and its owner
- **Benefits** — excess effect removed and legitimate behaviour preserved
- **Verification** — restricted and permitted outcomes before and after the change

**Use `UBIQUITOUS_LANGUAGE.md` vocabulary for the domain, repo architecture docs for module/domain placement, and the subject skill's `LANGUAGE.md` vocabulary for security.** If `UBIQUITOUS_LANGUAGE.md` defines a domain concept, name the protected resource or action after that concept instead of inventing a file-shaped name.

**Architecture doc conflicts**: if a candidate contradicts repo architecture docs or conventions, only surface it when the authority gap is real enough to warrant revisiting the documented shape. Mark it clearly and explain what changed.

Hold implementation details until the user selects a candidate. Ask the user: "Which of these would you like to explore?"

### 3. Grilling loop

Once the user picks a candidate, drop into a grilling conversation. Walk the design tree with them — actor, authority, resource, trust boundary, protected effect, enforcement point, invariants and verification.

Doc updates happen only when the user has asked for implementation or explicitly authorizes doc edits:

- **Naming a protected resource or action after a domain concept not in `UBIQUITOUS_LANGUAGE.md`?** Add the term there only when it is meaningful to product/business/domain experts, preserve the existing table style, and update the last-updated date.
- **Sharpening a fuzzy domain term during the conversation?** Update `UBIQUITOUS_LANGUAGE.md` or its flagged ambiguities only with user agreement.
- **Changing repo structure, module ownership, or architecture behavior?** Update `{repo}/docs/codebase_domains.md` and `{repo}/docs/codebase_architecture.md` when the change affects those docs.
- **Clarifying an accepted security policy?** Record its owner, scope and required effects in the repository's existing policy location only when authorized.
- **User rejects the candidate with a load-bearing reason?** Offer to record it in the relevant architecture/conventions docs only when future security reviews would otherwise re-suggest the same thing. Skip ephemeral reasons and self-evident ones.
- **Exploring alternative controls?** Use [SECURITY-DESIGN.md](SECURITY-DESIGN.md).

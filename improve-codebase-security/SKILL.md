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

Read the sibling `../improve-codebase/SKILL.md` completely and run its process with these values. Stop and report the missing dependency if unavailable. During workflow discovery, use the workflow's manifest and handoff in place of interactive presentation and discussion.

### Subject values

- `<<opportunity kind>>`: security
- `<<subject>>`: security controls
- `<<named thing>>`: protected resource or action
- `<<friction>>`: policy conflict
- `<<proposal hold>>`: Hold implementation details until the user selects a candidate.
- `<<design tree>>`: policy authority, protected resource, enforcement point, allowed use, failure behaviour, observable effects and verification
- `<<naming subject>>`: a protected resource or action
- `<<review kind>>`: security

#### `<<extra reading>>`

- Repository security policies, data classifications, threat models and relevant operational runbooks

#### `<<exploration questions>>`

- Which component owns identity, permission and tenant decisions for each protected action?
- How do existing controls preserve data classification across storage, responses, logs and audit events?
- Which configuration defaults, service permissions and build settings implement documented restrictions?
- What must happen when policy inputs are missing or a required control is unavailable?
- Which assertions verify the protected effect and continued authorized use?

#### `<<exploration method>>`

Apply [SECURITY.md](SECURITY.md) to the scoped repository artifacts. Use isolated synthetic fixtures only. Keep sensitive values out of all evidence. Rank confirmed candidates by impact, affected scope and strength of evidence.

#### `<<candidate fields>>`

- **Policy** — source, protected resource and required outcome
- **Control** — owner, enforcement point and affected callers
- **Evidence** — control or coverage gap, concrete references and impact
- **Outcome** — proposed improvement and behaviour to preserve
- **Verification** — paired cases and observable effects

#### `<<durable rule>>`

- **Clarifying an accepted security policy?** Record its owner, scope and required effects in the repository's existing policy location only when authorized.

#### `<<design alternatives>>`

- **Exploring alternative controls?** Use [SECURITY-DESIGN.md](SECURITY-DESIGN.md).

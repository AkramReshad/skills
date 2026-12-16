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

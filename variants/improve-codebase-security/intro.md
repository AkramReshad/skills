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

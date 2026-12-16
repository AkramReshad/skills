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

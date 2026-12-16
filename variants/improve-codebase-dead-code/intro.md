---
name: improve-codebase-dead-code
description: "Find dead-code opportunities in a codebase, informed by project domain language in UBIQUITOUS_LANGUAGE.md and repo architecture docs such as docs/codebase_domains.md and docs/codebase_architecture.md. Use only when explicitly invoked as $improve-codebase-dead-code or by name. Do not invoke automatically for related codebase work."
---

# Improve Codebase Dead Code

Surface dead code and propose **dead-code opportunities** — removals of elements that no live entry point reaches. The aim is a codebase that contains only what it uses.

## Glossary

Use these terms consistently when discussing dead code. Preserve repo-local and domain vocabulary where it is already canonical. Full definitions in [LANGUAGE.md](LANGUAGE.md).

- **Element** — a file, export, function, branch, flag, route, job, or compatibility shim.
- **Entry point** — where execution enters the system: a route, job, command, event handler, public interface consumed outside the repository, or registry.
- **Live** — reachable from at least one entry point.
- **Reference** — a use of an element: an import, call, registration, configuration entry, or string lookup.
- **Dynamic reference** — a reference resolved at runtime: a string lookup, registry, reflection, configuration value, serialized name, or framework convention.
- **Dead closure** — the element plus everything only it reaches, including tests that exist only to exercise it.
- **Residue** — aliases, shims, wrappers, and compatibility paths whose last user is gone.
- **Invariant** — behaviour that must remain unchanged: results, ordering, isolation, transaction semantics, error modes, freshness, or determinism of every live path.
- **Verification** — evidence that removing the element changes no live behaviour: no entry point reaches it, no dynamic reference resolves to it, and the correctness gate stays green.

Key principles (see [LANGUAGE.md](LANGUAGE.md) for the full list):

- **Reachability walkthrough**: trace the element back from every live entry point. Identify every static and dynamic reference.
- **Removal test**: delete the element. If no entry point loses behaviour and the gate stays green, it was dead.
- **Dynamic-reference test**: before removal, rule out string lookups, registries, reflection, configuration, serialized names, and framework conventions.
- **Verification matches the removal.** Remove the element and its dead closure, then verify the gate and the dynamic-reference check.

This skill is _informed_ by the project's domain language and architecture docs. `UBIQUITOUS_LANGUAGE.md` gives names to elements and entry points, while repo-local `docs/codebase_domains.md` and `docs/codebase_architecture.md` show the runtime shape and domain ownership.

---
name: improve-codebase-typing
description: "Find typing opportunities in a codebase, informed by project domain language in UBIQUITOUS_LANGUAGE.md and repo architecture docs such as docs/codebase_domains.md and docs/codebase_architecture.md. Use only when explicitly invoked as $improve-codebase-typing or by name. Do not invoke automatically for related codebase work."
---

# Improve Codebase Typing

Surface typing friction and propose **typing opportunities** — changes that make declared types match what values can actually be at runtime. The aim is types that state what is true.

## Glossary

Use these terms consistently when discussing typing. Preserve repo-local and domain vocabulary where it is already canonical. Full definitions in [LANGUAGE.md](LANGUAGE.md).

- **Value flow** — the route a value takes from where it enters to where it is used.
- **Entry** — where a value enters typed code: external input, a parse, a library return, or an untyped module.
- **Declared type** — the type the code states for a value.
- **Runtime value** — what a value can actually be when the code runs.
- **Boundary** — where untrusted or untyped data enters typed code.
- **Parse** — runtime validation that turns untrusted data into a typed value or an explicit failure.
- **Escape** — a construct that turns checking off: `Any`, unchecked `unknown`, casts, non-null assertions, or ignore comments.
- **Narrowing** — a checked refinement of a type through control flow, a type guard, or a parse.
- **Invariant** — behaviour that must remain unchanged: results, ordering, isolation, transaction semantics, error modes, freshness, or determinism.
- **Verification** — evidence that declared types match runtime values: the type checker establishes them without the escape, and boundaries reject invalid input, while invariants remain intact.

Key principles (see [LANGUAGE.md](LANGUAGE.md) for the full list):

- **Type walkthrough**: trace a value from its entry to its uses. Compare the declared type at each step with what the runtime value can be.
- **Truth test**: a declared type is wrong when a runtime value can violate it.
- **Boundary-parse test**: data entering typed code is parsed at the boundary, not cast.
- **Verification matches the escape.** Remove the escape, let the type checker establish the type, and test invalid input at the boundary.

This skill is _informed_ by the project's domain language and architecture docs. `UBIQUITOUS_LANGUAGE.md` gives names to values and their types, while repo-local `docs/codebase_domains.md` and `docs/codebase_architecture.md` show the runtime shape and domain ownership.

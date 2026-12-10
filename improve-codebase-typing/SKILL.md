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

## Process

This skill holds what is specific to this subject. The process itself lives in the `improve-codebase` skill, installed beside this skill at `../improve-codebase/`.

1. Read the `improve-codebase` skill's `SKILL.md` completely.
2. Run its process as written, substituting the values below for its `<<placeholders>>`.
3. If `improve-codebase` is unavailable, stop and report the missing dependency.

### Subject values

- `<<opportunity kind>>`: typing
- `<<subject>>`: typing
- `<<named thing>>`: type or value
- `<<friction>>`: typing friction
- `<<proposal hold>>`: Do NOT propose implementation details yet.
- `<<design tree>>`: value flow, entry, boundary parse, declared types, escapes, invariants, and verification
- `<<naming subject>>`: a type
- `<<review kind>>`: typing

#### `<<extra reading>>`

none

#### `<<exploration questions>>`

- Where do `Any`, unchecked `unknown`, untyped dictionaries, or raw JSON flow through code that treats them as known shapes?
- Where do casts, non-null assertions, or type conversions claim a type that no check establishes?
- Where does external data — requests, files, environment, database rows, library returns — enter without runtime parsing?
- Where are optional values treated as present, or always-present values declared optional?
- Where do plain strings, numbers, or dictionaries stand in for a known union, literal set, or structured type?
- Where does an imprecise type from one module spread through inference into its callers?
- Where do ignore comments or suppressions hide disagreements the checker would otherwise report?
- Where do type guards or assertions claim a narrowing they do not check?

#### `<<exploration method>>`

Start from tool output. Inspect the repository for its type checkers and typing standard and use them at the repository's configured strictness. If none exists, choose the best checker for the repository's languages and run it without adding it to the project's dependencies or configuration. Measure findings against the repository's own typing standard; do not raise it. Treat checker output as candidates, not proof. Explore for what checkers cannot see: casts and assertions that satisfy the checker but are false at runtime, and boundaries without runtime parsing.

Apply the **type-walkthrough**, **truth**, **boundary-parse**, **escape**, **narrowing**, **nullability**, **precision**, **propagation**, and **suppression** tests in [TYPING.md](TYPING.md). Require a concrete value flow where the declared type can disagree with the runtime value; checker strictness preference alone is not a candidate. Trace entries, conversions, and uses before attributing the defect to one location.

#### `<<candidate fields>>`

- **Value flow** — the entry, the conversions it passes through, and its uses
- **Problem** — where the declared type and the runtime value can disagree
- **Evidence** — concrete escapes, casts, unparsed boundaries, or inference paths establishing the defect
- **Solution** — plain English description of what would change
- **Benefits** — explained in terms of type truth, boundary parsing, and checker coverage
- **Verification** — how the type checker and boundary parse tests would establish the declared types and preserved invariants

#### `<<durable rule>>`

- **Establishing a durable typing contract, such as checker strictness for a module?** Record it only when the user accepts the contract and the repository has an appropriate durable location.

#### `<<design alternatives>>`

- **Want to explore alternative typing designs for the chosen value flow?** See [TYPING-DESIGN.md](TYPING-DESIGN.md).

---
name: improve-codebase-coverage
description: "Find coverage opportunities in a codebase, informed by project domain language in UBIQUITOUS_LANGUAGE.md and repo architecture docs such as docs/codebase_domains.md and docs/codebase_architecture.md. Use only when explicitly invoked as $improve-codebase-coverage or by name. Do not invoke automatically for related codebase work."
---

# Improve Codebase Coverage

Surface coverage gaps and propose **coverage opportunities** — tests that protect contracts callers rely on but no existing test would catch breaking. The aim is that every important contract fails a test when it breaks.

## Glossary

Use these terms consistently when discussing coverage. Preserve repo-local and domain vocabulary where it is already canonical. Full definitions in [LANGUAGE.md](LANGUAGE.md).

- **Contract** — a behaviour callers rely on: results, effects, ordering, error modes, and edge cases.
- **Caller** — code, a user, or an operator that depends on a contract.
- **Test surface** — the interface through which a test exercises a contract.
- **Gap** — a contract that no existing test would catch breaking.
- **Mutation** — a deliberate change that breaks one contract while leaving the rest of the code intact.
- **Assertion** — the check a test makes about observable behaviour.
- **Invariant** — behaviour that must remain unchanged: coverage work does not change production behaviour.
- **Verification** — evidence that each new test passes on current code and fails when its contract is mutated.

Key principles (see [LANGUAGE.md](LANGUAGE.md) for the full list):

- **Contract walkthrough**: list a module's contracts from its interface and callers, and map each contract to the test that would fail if it broke.
- **Mutation test**: if this behaviour broke, which test would fail? If none would, the contract is a gap.
- **Interface-surface test**: test a contract through the interface its callers use, not through internals.
- **Verification matches the contract.** A new test passes on current code and fails when its contract is mutated.

This skill is _informed_ by the project's domain language and architecture docs. `UBIQUITOUS_LANGUAGE.md` gives names to contracts and behaviour, while repo-local `docs/codebase_domains.md` and `docs/codebase_architecture.md` show the runtime shape and domain ownership.

## Process

This skill holds what is specific to this subject. The process itself lives in the `improve-codebase` skill, installed beside this skill at `../improve-codebase/`.

1. Read the `improve-codebase` skill's `SKILL.md` completely.
2. Run its process as written, substituting the values below for its `<<placeholders>>`.
3. If `improve-codebase` is unavailable, stop and report the missing dependency.

### Subject values

- `<<opportunity kind>>`: coverage
- `<<subject>>`: coverage
- `<<named thing>>`: contract or flow
- `<<friction>>`: coverage gap
- `<<proposal hold>>`: Do NOT propose implementation details yet.
- `<<design tree>>`: contract, callers, test surface, edge cases, error modes, mutations, and verification
- `<<naming subject>>`: a contract
- `<<review kind>>`: coverage

#### `<<extra reading>>`

none

#### `<<exploration questions>>`

- Which behaviours do callers rely on that no test exercises?
- Where would a changed result, effect, or ordering pass every existing test?
- Which error modes, rejections, or fallbacks have no test?
- Which boundaries — empty, maximum, missing, duplicate, time, or precision edges — lack coverage?
- Which fixed defects have no regression test?
- Where do tests run code but make no assertion that could fail?
- Where do tests reach past the interface into internals, leaving the caller's contract untested?

#### `<<exploration method>>`

Start from tool output. Inspect the repository for configured coverage and mutation testing and use them. If none exists, choose the best tools for the repository's languages and run them without adding them to the project's dependencies or configuration. Treat uncovered code and surviving mutants as candidates, not proof. Explore for what these tools cannot see: executed code whose behaviour no assertion checks, and contracts callers rely on across modules.

Apply the **contract-walkthrough**, **mutation**, **caller-reliance**, **edge**, **error-mode**, **regression**, **assertion-strength**, and **interface-surface** tests in [COVERAGE.md](COVERAGE.md). Require a concrete contract a caller relies on; a coverage percentage or an unexecuted line alone is not a candidate. Trace callers and existing tests before declaring a gap.

#### `<<candidate fields>>`

- **Contract** — the behaviour callers rely on and the callers that rely on it
- **Problem** — which mutation of the contract would pass every existing test
- **Evidence** — concrete callers, existing tests, and the mutation that survives them
- **Solution** — plain English description of what would change
- **Benefits** — explained in terms of contracts protected and mutations caught
- **Verification** — how each new test would be shown to pass on current code and fail under mutation

#### `<<durable rule>>`

none

#### `<<design alternatives>>`

- **Want to explore alternative test designs for the chosen contract?** See [COVERAGE-DESIGN.md](COVERAGE-DESIGN.md).

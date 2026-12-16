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

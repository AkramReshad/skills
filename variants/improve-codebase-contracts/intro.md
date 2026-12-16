---
name: improve-codebase-contracts
description: "Find contract-consistency opportunities in a codebase, informed by project domain language in UBIQUITOUS_LANGUAGE.md and repo architecture docs such as docs/codebase_domains.md and docs/codebase_architecture.md. Use only when explicitly invoked as $improve-codebase-contracts or by name. Do not invoke automatically for related codebase work."
---

# Improve Codebase Contracts

Surface contract drift and propose **contract-consistency opportunities** — changes that make every consumer of a boundary contract agree with its producer. The aim is agreement across language and process boundaries.

## Glossary

Use these terms consistently when discussing contracts. Preserve repo-local and domain vocabulary where it is already canonical. Full definitions in [LANGUAGE.md](LANGUAGE.md).

- **Boundary contract** — a contract with a producer and consumers across a language or process boundary: an API and its client, an event and its handler, a schema and its ORM.
- **Producer** — the side that defines and emits the contract. Its definition is the source of truth.
- **Consumer** — a side that reads, parses, or depends on the contract.
- **Definition** — where a side declares the contract: a schema, model, type, parser, or serializer.
- **Drift** — any disagreement between the producer's definition or output and a consumer's definition.
- **Source of truth** — the single definition from which other definitions are generated or derived.
- **Runtime parse** — consumer-side validation of contract data at the boundary.
- **Invariant** — behaviour that must remain unchanged: producer output, results, ordering, error modes, and compatibility for consumers outside the change.
- **Verification** — evidence that each targeted consumer parses real producer output with its own schema or parser and agrees field by field, while invariants remain intact.

Key principles (see [LANGUAGE.md](LANGUAGE.md) for the full list):

- **Contract trace**: read the producer's definition and every consumer's, and compare them field by field.
- **Source-of-truth test**: one definition, with the others generated or derived from it.
- **The producer is the source of truth.** Consumers are corrected to match.
- **Verification parses real producer output.** Parse producer output with the consumer's schema or parser and assert agreement.

This skill is _informed_ by the project's domain language and architecture docs. `UBIQUITOUS_LANGUAGE.md` gives names to contracts and their fields, while repo-local `docs/codebase_domains.md` and `docs/codebase_architecture.md` show the runtime shape and domain ownership.

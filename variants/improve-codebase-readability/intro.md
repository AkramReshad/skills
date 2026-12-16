---
name: improve-codebase-readability
description: "Find readability opportunities in a codebase, informed by project domain language in UBIQUITOUS_LANGUAGE.md and repo architecture docs such as docs/codebase_domains.md and docs/codebase_architecture.md. Use only when explicitly invoked as $improve-codebase-readability or by name. Do not invoke automatically for related codebase work."
---

# Improve Codebase Readability

Surface comprehension friction and propose **readability opportunities** — refactors that reduce the context a reader must retain to understand or safely change behaviour. The aim is local reasoning and maintainability.

## Glossary

Use these terms consistently when discussing readability. Preserve repo-local and domain vocabulary where it is already canonical. Full definitions in [LANGUAGE.md](LANGUAGE.md).

- **Reading task** — a representative question a maintainer must answer about behaviour, such as which fallback wins, when a write occurs, or what a change would affect.
- **Cognitive load** — concepts, choices, context switches, and hidden facts a developer must hold to complete the task.
- **Local reasoning** — understanding a decision and its consequences from a small, coherent body of code and explicit contracts.
- **Responsibility** — a coherent purpose with its own rules and reasons to change.
- **State** — values and effects whose current meaning depends on the execution path so far.
- **Abstraction level** — the level of detail at which code describes intent, policy, orchestration, or mechanics.
- **Contract** — what a reader must know about an operation: inputs, results, effects, ordering, invariants, and error modes.
- **Invariant** — behaviour that must remain unchanged: results, ordering, isolation, transaction semantics, error modes, freshness, or determinism.
- **Verification** — evidence that the reading task became easier while behaviour and ownership remained intact.

Key principles (see [LANGUAGE.md](LANGUAGE.md) for the full list):

- **The change-context test**: "To change this decision safely, how much unrelated code must I understand?"
- **The reading walkthrough**: trace a representative question through the code. Identify what must be remembered, inferred, revisited, or opened elsewhere.
- **The extraction test**: a helper earns its place when its name and contract let the reader understand the caller without reconstructing the helper's implementation.
- **Verification matches the friction.** Explain which facts the reader no longer needs to retain and which rules become explicit.

Anchor each proposal in a concrete difficulty understanding existing behavior. Choose changes that directly reduce that difficulty. Keep structural changes proportional to the readability problem, and explain how they make the behavior easier to follow.

This skill is _informed_ by the project's domain language and architecture docs. `UBIQUITOUS_LANGUAGE.md` gives names to behaviour and decisions, while repo-local `docs/codebase_domains.md` and `docs/codebase_architecture.md` show the runtime shape and domain ownership.

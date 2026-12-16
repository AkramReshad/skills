---
name: improve-codebase-ergonomics
description: "Find ergonomics opportunities in a codebase, informed by project domain language in UBIQUITOUS_LANGUAGE.md and repo architecture docs such as docs/codebase_domains.md and docs/codebase_architecture.md. Use only when explicitly invoked as $improve-codebase-ergonomics or by name. Do not invoke automatically for related codebase work."
---

# Improve Codebase Ergonomics

Surface ergonomic friction and propose **ergonomics opportunities** — refactors that make representative developer tasks easier to find, understand, and perform correctly. The aim is organization and convenience.

## Glossary

Use these terms consistently when discussing ergonomics. Preserve repo-local and domain vocabulary where it is already canonical. Full definitions in [LANGUAGE.md](LANGUAGE.md).

- **Task** — a representative developer action in the codebase, such as finding an implementation, adding a caller, constructing test state, changing configuration, or invoking a common operation.
- **Surface** — everything a developer must find, understand, choose, and do to complete a task correctly.
- **Friction** — effort imposed by the surface beyond the task's essential complexity.
- **Organization** — placement, grouping, naming, and import structure that makes code predictable to find and change.
- **Convenience** — useful defaults, helpers, composition, or entry points that reduce repeated ceremony for common tasks.
- **Ceremony** — required steps, arguments, imports, or setup that do not express the developer's intent.
- **Discoverability** — how readily the correct code or usage path can be found from the task and domain vocabulary.
- **Cognitive load** — concepts, choices, context switches, and hidden facts a developer must hold to complete the task.
- **Canonical path** — the single expected location or usage path for a task.
- **Verification** — evidence that the task became easier while behaviour and ownership remained intact.

Key principles (see [LANGUAGE.md](LANGUAGE.md) for the full list):

- **Task walkthrough**: trace a representative task from intent to completion. Count what must be found, learned, chosen, and repeated.
- **Canonical-path test**: a developer starting from domain vocabulary should encounter one obvious location or usage path.
- **Ceremony test**: repeated steps that do not express intent should be removed, defaulted, composed, or hidden when the correct behaviour is stable.

This skill is _informed_ by the project's domain language and architecture docs. `UBIQUITOUS_LANGUAGE.md` gives names to predictable organization and usage, while repo-local `docs/codebase_domains.md` and `docs/codebase_architecture.md` show the runtime shape and domain ownership.

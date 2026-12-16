---
name: improve-codebase-error-handling
description: "Find error-handling opportunities in a codebase, informed by project domain language in UBIQUITOUS_LANGUAGE.md and repo architecture docs such as docs/codebase_domains.md and docs/codebase_architecture.md. Use only when explicitly invoked as $improve-codebase-error-handling or by name. Do not invoke automatically for related codebase work."
---

# Improve Codebase Error Handling

Surface failure-handling friction and propose **error-handling opportunities** — changes that make every failure reach its observer explicitly, in a consistent shape, with its cause intact. The aim is explicit and consistent failure surfacing.

## Glossary

Use these terms consistently when discussing error handling. Preserve repo-local and domain vocabulary where it is already canonical. Full definitions in [LANGUAGE.md](LANGUAGE.md).

- **Failure** — an operation's inability to produce its intended result: an I/O error, parse error, dependency failure, timeout, or invariant violation.
- **Failure path** — the route a failure takes from its origin to its observer.
- **Origin** — where a failure first occurs.
- **Observer** — where a failure is finally seen and acted on: a caller, user, operator, or log.
- **Handler** — code that catches, converts, wraps, logs, retries, or drops a failure.
- **Owning layer** — the layer with the context to decide how a failure is handled.
- **Error shape** — the type, status, code, and payload a failure surfaces as.
- **Cause** — the original error and the context in which it occurred.
- **Invariant** — behaviour that must remain unchanged: success-path results, ordering, isolation, transaction semantics, freshness, or determinism.
- **Verification** — evidence that the failure reaches its observer explicitly, in the standard shape, with its cause, while invariants remain intact.

Key principles (see [LANGUAGE.md](LANGUAGE.md) for the full list):

- **Failure walkthrough**: trace a representative failure from origin to observer. Identify every point where it is caught, converted, wrapped, logged, or dropped.
- **Substitution test**: a failure must never become a value the observer cannot distinguish from success.
- **Ownership test**: handle a failure at the layer with the context to decide, and nowhere else.
- **Verification matches the failure.** Inject the failure and assert what the observer receives.

This skill is _informed_ by the project's domain language and architecture docs. `UBIQUITOUS_LANGUAGE.md` gives names to failures and their outcomes, while repo-local `docs/codebase_domains.md` and `docs/codebase_architecture.md` show the runtime shape and domain ownership.

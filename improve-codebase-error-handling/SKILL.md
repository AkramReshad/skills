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

## Process

This skill holds what is specific to this subject. The process itself lives in the `improve-codebase` skill, installed beside this skill at `../improve-codebase/`.

1. Read the `improve-codebase` skill's `SKILL.md` completely.
2. Run its process as written, substituting the values below for its `<<placeholders>>`.
3. If `improve-codebase` is unavailable, stop and report the missing dependency.

### Subject values

- `<<opportunity kind>>`: error-handling
- `<<subject>>`: error handling
- `<<named thing>>`: failure or flow
- `<<friction>>`: failure-handling friction
- `<<proposal hold>>`: Do NOT propose implementation details yet.
- `<<design tree>>`: failure path, origin, owning layer, error shape, cause preservation, invariants, and verification
- `<<naming subject>>`: a failure or error shape
- `<<review kind>>`: error-handling

#### `<<extra reading>>`

none

#### `<<exploration questions>>`

- Where does a handler return a default, empty collection, zero, `None`, or stale value that the observer cannot distinguish from success?
- Where is a failure logged and then discarded, so the caller continues as if the operation succeeded?
- Where do rethrows, wraps, or translations drop the original error or its context?
- Where does the same kind of failure surface as different types, statuses, codes, or payloads?
- Where do broad catches absorb failures the handler does not actually handle?
- Where is a failure handled below the layer with the context to decide, or passed through the layer that should decide?
- Where do retries, fallbacks, or partial results hide that an operation failed?
- Where do boundaries accept external input without surfacing parse or validation failures?

#### `<<exploration method>>`

Apply the **failure-walkthrough**, **substitution**, **cause**, **shape**, **ownership**, **catch-scope**, **fallback**, and **partial-result** tests in [ERROR-HANDLING.md](ERROR-HANDLING.md). Require a concrete failure path from origin to observer; a missing handler or stylistic preference alone is not a candidate. Trace callers, handlers, and observers before attributing the defect to one location.

#### `<<candidate fields>>`

- **Failure path** — the origin, the handlers it passes through, and the observer
- **Problem** — what the observer receives instead of an explicit failure in the standard shape with its cause
- **Evidence** — concrete handlers, conversions, catches, or call paths establishing the defect
- **Solution** — plain English description of what would change
- **Benefits** — explained in terms of explicitness, cause preservation, shape consistency, and ownership
- **Verification** — how the injected failure and preserved invariants would be checked

#### `<<durable rule>>`

- **Establishing a durable error contract, such as a standard error shape for a domain?** Record it only when the user accepts the contract and the repository has an appropriate durable location.

#### `<<design alternatives>>`

- **Want to explore alternative handling designs for the chosen failure path?** See [ERROR-HANDLING-DESIGN.md](ERROR-HANDLING-DESIGN.md).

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

## Process

This skill holds what is specific to this subject. The process itself lives in the `improve-codebase` skill, installed beside this skill at `../improve-codebase/`.

1. Read the `improve-codebase` skill's `SKILL.md` completely.
2. Run its process as written, substituting the values below for its `<<placeholders>>`.
3. If `improve-codebase` is unavailable, stop and report the missing dependency.

### Subject values

- `<<opportunity kind>>`: dead-code
- `<<subject>>`: dead code
- `<<named thing>>`: element or flow
- `<<friction>>`: dead code
- `<<proposal hold>>`: Do NOT propose implementation details yet.
- `<<design tree>>`: element, entry points, static and dynamic references, flags, dead closure, invariants, and verification
- `<<naming subject>>`: none
- `<<review kind>>`: dead-code

#### `<<extra reading>>`

none

#### `<<exploration questions>>`

- Which files, exports, or functions have no remaining importers or callers?
- Which branches depend on conditions that can never be true on any live path?
- Which flags are permanently on or off in every environment?
- Which elements are referenced only by their own tests?
- Which aliases, shims, wrappers, or compatibility paths have lost their last user?
- Which routes, jobs, commands, or handlers are defined but never registered or scheduled?
- Which configuration keys, constants, or types does nothing read?

#### `<<exploration method>>`

Start from tool output. Inspect the repository for configured dead-code analysis and use it. If none exists, choose the best analyzer for the repository's languages and run it without adding it to the project's dependencies or configuration. Treat analyzer output as candidates, not proof. Explore for what analyzers cannot see: dynamic references, cross-language references, consumers outside the repository, and settled flags.

Apply the **reachability**, **reference**, **condition**, **flag**, **test-only**, **dynamic-reference**, and **residue** tests in [DEAD-CODE.md](DEAD-CODE.md). Require a concrete reachability trace; unfamiliar code or low usage alone is not a candidate. Trace entry points, references, and dynamic lookups before declaring an element dead.

#### `<<candidate fields>>`

- **Element** — what would be removed and its dead closure
- **Problem** — why no live entry point reaches it
- **Evidence** — missing references, impossible conditions, settled flag values, and the dynamic-reference search
- **Solution** — plain English description of what would change
- **Benefits** — explained in terms of code no longer read, maintained, built, or tested
- **Verification** — how the removal and preserved live behaviour would be checked

#### `<<durable rule>>`

none

#### `<<design alternatives>>`

- **Want to explore alternative removal designs for the chosen element?** See [DEAD-CODE-DESIGN.md](DEAD-CODE-DESIGN.md).

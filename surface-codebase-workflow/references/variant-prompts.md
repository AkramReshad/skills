---
read_when: Read with codebase-workflow/references/agent-prompts.md before spawning discovery, implementation, review, resolution, or closure agents for the surface-codebase workflow.
last_updated: 2026-12-10
---

# Variant Prompt Values

Values for the `<<placeholders>>` in the `codebase-workflow` prompt contracts. Placeholders not listed here are defined in this variant's `SKILL.md`.

- `<<kind>>`: codebase error-handling
- `<<discovery subject>>`: failure paths, from origin through handlers to observer,
- `<<apply tests>>`: Apply the failure-walkthrough, substitution, cause, shape, ownership, catch-scope, fallback, and partial-result tests.
- `<<design references>>`: error-handling-design
- `<<implementer trace>>`: Trace the failure path, origin, handlers, observer, callers, and tests.
- `<<implementer rules>>`: Preserve unrelated and pre-existing changes, success-path behaviour, domain meaning, and accepted ownership. Remove handlers the candidate replaces. Update affected durable docs and regression coverage.
- `<<implementer report>>`: Report exact commands and key output, including evidence that the injected failure reaches its observer explicitly, in the standard error shape, with its cause.
- `<<reviewer verification>>`: Verify the implementation against the manifest entry, failure path, defect evidence, owning layer, error shape, cause preservation, preserved success-path behaviour and ownership, repository contracts, callers, tests, migrations, runtime behaviour, and failure modes. Confirm that replaced handlers are removed and that the verification injects the failure at its origin and asserts what the observer receives.
- `<<rebuttal evidence>>`: code/test/failure-walkthrough
- `<<preserved>>`: success-path behaviour, domain meaning, accepted ownership
- `<<closure confirmation>>`: Confirm the targeted failure still reaches its observer explicitly, in the standard error shape, with its cause.

### `<<candidate fields>>`

- failure path, current observer outcome, defect category, and evidence;
- proposed handling change, owning layer, and error shape;
- preserved success-path behaviour and ownership;
- failure-injection verification and test impact;

### `<<record fields>>`

```text
Failure path: [PATH]
Defect and category: [DEFECT + CATEGORY]
Baseline failure walkthrough: [EVIDENCE]
```

---
read_when: Read with codebase-workflow/references/agent-prompts.md before spawning discovery, implementation, review, resolution, or closure agents for the cover-codebase workflow.
last_updated: 2026-12-10
---

# Variant Prompt Values

Values for the `<<placeholders>>` in the `codebase-workflow` prompt contracts. Placeholders not listed here are defined in this variant's `SKILL.md`.

- `<<kind>>`: codebase coverage
- `<<discovery subject>>`: contracts, from its interfaces and the callers that rely on them,
- `<<apply tests>>`: Apply the contract-walkthrough, mutation, caller-reliance, edge, error-mode, regression, assertion-strength, and interface-surface tests.
- `<<design references>>`: coverage-design
- `<<implementer trace>>`: Trace the contract, its interface, callers, and existing tests.
- `<<implementer rules>>`: Preserve unrelated and pre-existing changes, production behaviour, domain meaning, and accepted ownership. Do not change production code. Replace weak or misplaced tests the candidate names. Update affected durable docs. If current behaviour appears defective, stop and report it instead of locking it in with a test.
- `<<implementer report>>`: Report exact commands and key output, including evidence that each new test passes on current code and fails when its contract is mutated.
- `<<reviewer verification>>`: Verify the implementation against the manifest entry, contract, gap evidence, test surface, mutations caught, preserved production behaviour and ownership, repository contracts, callers, tests, migrations, runtime behaviour, and failure modes. Confirm that production code is unchanged, replaced tests are removed, and each new test fails when its contract is mutated.
- `<<rebuttal evidence>>`: code/test/mutation
- `<<preserved>>`: production behaviour, domain meaning, accepted ownership
- `<<closure confirmation>>`: Confirm each new test still passes on current code and fails when its contract is mutated.

### `<<candidate fields>>`

- contract, callers relying on it, gap category, and evidence;
- proposed tests, test surface, and the mutations they catch;
- preserved production behaviour and ownership;
- mutation verification and test impact;

### `<<record fields>>`

```text
Contract: [CONTRACT]
Gap and category: [GAP + CATEGORY]
Baseline contract walkthrough: [EVIDENCE]
```

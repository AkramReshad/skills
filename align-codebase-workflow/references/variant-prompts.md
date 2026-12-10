---
read_when: Read with codebase-workflow/references/agent-prompts.md before spawning discovery, implementation, review, resolution, or closure agents for the align-codebase workflow.
last_updated: 2026-12-10
---

# Variant Prompt Values

Values for the `<<placeholders>>` in the `codebase-workflow` prompt contracts. Placeholders not listed here are defined in this variant's `SKILL.md`.

- `<<kind>>`: codebase contract-consistency
- `<<discovery subject>>`: boundary contracts, with their producers and consumers,
- `<<apply tests>>`: Apply the contract-trace, source-of-truth, field, optionality, enum, error-shape, runtime-parse, version, and unused-field tests.
- `<<design references>>`: contracts-design
- `<<implementer trace>>`: Trace the boundary contract, the producer's definition and output, every consumer, callers, and tests.
- `<<implementer rules>>`: Preserve unrelated and pre-existing changes, producer output, domain meaning, and accepted ownership. Remove duplicated definitions the candidate replaces. Update affected durable docs and regression coverage.
- `<<implementer report>>`: Report exact commands and key output, including evidence that each targeted consumer parses real producer output and agrees field by field.
- `<<reviewer verification>>`: Verify the implementation against the manifest entry, boundary contract, drift evidence, source of truth, preserved producer output and ownership, repository contracts, callers, tests, migrations, runtime behaviour, and failure modes. Confirm that replaced definitions are removed and that the verification parses real producer output with the consumer's schema or parser.
- `<<rebuttal evidence>>`: code/test/contract-trace
- `<<preserved>>`: producer output, domain meaning, accepted ownership
- `<<closure confirmation>>`: Confirm every targeted consumer still agrees with real producer output.

### `<<candidate fields>>`

- boundary contract, producer, consumers, drift category, and evidence;
- proposed consumer correction and source of truth;
- preserved producer output and ownership;
- contract verification and test impact;

### `<<record fields>>`

```text
Boundary contract: [CONTRACT]
Drift and category: [DRIFT + CATEGORY]
Baseline contract trace: [EVIDENCE]
```

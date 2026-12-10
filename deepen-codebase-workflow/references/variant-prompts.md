---
read_when: Read with codebase-workflow/references/agent-prompts.md before spawning discovery, implementation, review, resolution, or closure agents for the deepen-codebase workflow.
last_updated: 2026-12-10
---

# Variant Prompt Values

Values for the `<<placeholders>>` in the `codebase-workflow` prompt contracts. Placeholders not listed here are defined in this variant's `SKILL.md`.

- `<<kind>>`: architecture deepening
- `<<discovery subject>>`: major responsibilities, module boundaries, and dependency relationships
- `<<apply tests>>`: Apply the deletion test.
- `<<design references>>`: interface-design
- `<<implementer trace>>`: Trace the current implementation and tests.
- `<<implementer rules>>`: Preserve unrelated and pre-existing changes. Update affected durable docs and regression coverage.
- `<<implementer report>>`: Report exact commands and key output.
- `<<reviewer verification>>`: Verify the implementation against the manifest entry, repository contracts, callers, tests, migrations, runtime behavior, and failure modes.
- `<<rebuttal evidence>>`: code/test
- `<<preserved>>`: none
- `<<closure confirmation>>`: none

### `<<candidate fields>>`

- problem, proposed deepening, locality/leverage, and test impact;

### `<<record fields>>`

none

---
read_when: Read with codebase-workflow/references/agent-prompts.md before spawning discovery, implementation, review, resolution, or closure agents for the clarify-codebase workflow.
last_updated: 2026-12-10
---

# Variant Prompt Values

Values for the `<<placeholders>>` in the `codebase-workflow` prompt contracts. Placeholders not listed here are defined in this variant's `SKILL.md`.

- `<<kind>>`: codebase readability
- `<<discovery subject>>`: major reading tasks and code paths
- `<<apply tests>>`: Apply the change-context, reading-walkthrough, responsibility, state, ordering, abstraction-level, naming, and extraction tests.
- `<<design references>>`: readability-design
- `<<implementer trace>>`: Trace the reading task, current implementation, callers, helpers, and tests.
- `<<implementer rules>>`: Preserve unrelated and pre-existing changes, runtime behaviour, domain meaning, and accepted ownership. Update affected durable docs and add regression coverage where behavioural invariants lack protection. Walk the same reading task before and after the change, including relevant callers and helpers.
- `<<implementer report>>`: Report the reading walkthrough with code references separately from exact focused-check commands and key output. Explain how the reading task became easier, accounting for added calls, contracts, and navigation.
- `<<reviewer verification>>`: Verify the implementation against the manifest entry, reading task, friction evidence, preserved behaviour and ownership, repository contracts, callers, tests, migrations, runtime behaviour, and failure modes. Repeat the reading task against the baseline and final code. Assess the claimed improvement yourself, including added calls, contracts, and navigation. Verify that the walkthrough addresses the identified friction and that correctness evidence protects the preserved behaviour.
- `<<rebuttal evidence>>`: code/test/reading-walkthrough
- `<<preserved>>`: runtime behaviour, domain meaning, accepted ownership
- `<<closure confirmation>>`: Confirm the readability improvement still holds for the complete reading task.

### `<<candidate fields>>`

- reading task, current reading walkthrough, friction category, and evidence;
- proposed readability improvement and the context it would make easier to understand;
- preserved behaviour and ownership;
- reading-task verification and test impact;

### `<<record fields>>`

```text
Reading task: [TASK]
Friction and category: [FRICTION + CATEGORY]
Baseline reading walkthrough: [EVIDENCE]
```

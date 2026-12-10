---
read_when: Read with codebase-workflow/references/agent-prompts.md before spawning discovery, implementation, review, resolution, or closure agents for the tighten-codebase workflow.
last_updated: 2026-12-10
---

# Variant Prompt Values

Values for the `<<placeholders>>` in the `codebase-workflow` prompt contracts. Placeholders not listed here are defined in this variant's `SKILL.md`.

- `<<kind>>`: codebase typing
- `<<discovery subject>>`: value flows, from entry through conversions to use,
- `<<apply tests>>`: Apply the type-walkthrough, truth, boundary-parse, escape, narrowing, nullability, precision, propagation, and suppression tests.
- `<<design references>>`: typing-design
- `<<implementer trace>>`: Trace the value flow, entry, conversions, uses, callers, and tests.
- `<<implementer rules>>`: Preserve unrelated and pre-existing changes, valid-input behaviour, domain meaning, and accepted ownership. Remove escapes the candidate replaces. Update affected durable docs and regression coverage.
- `<<implementer report>>`: Report exact commands and key output, including evidence that the type checker establishes the declared types without the removed escapes and that boundaries reject invalid input.
- `<<reviewer verification>>`: Verify the implementation against the manifest entry, value flow, defect evidence, boundary parse, declared types, removed escapes, preserved valid-input behaviour and ownership, repository contracts, callers, tests, migrations, runtime behaviour, and failure modes. Confirm that replaced escapes are removed and that the verification establishes the declared types through the type checker and boundary parse tests.
- `<<rebuttal evidence>>`: code/test/type-walkthrough
- `<<preserved>>`: valid-input behaviour, domain meaning, accepted ownership
- `<<closure confirmation>>`: Confirm the targeted value flow's declared types still match its runtime values.

### `<<candidate fields>>`

- value flow, declared-versus-runtime disagreement, defect category, and evidence;
- proposed typing change, boundary parse, and declared type;
- preserved valid-input behaviour and ownership;
- type-truth verification and test impact;

### `<<record fields>>`

```text
Value flow: [FLOW]
Defect and category: [DEFECT + CATEGORY]
Baseline type walkthrough: [EVIDENCE]
```

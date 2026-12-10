---
read_when: Read with codebase-workflow/references/agent-prompts.md before spawning discovery, implementation, review, resolution, or closure agents for the streamline-codebase workflow.
last_updated: 2026-12-10
---

# Variant Prompt Values

Values for the `<<placeholders>>` in the `codebase-workflow` prompt contracts. Placeholders not listed here are defined in this variant's `SKILL.md`.

- `<<kind>>`: codebase ergonomics
- `<<discovery subject>>`: representative tasks and the code organization and usage surfaces they traverse
- `<<apply tests>>`: Apply the task-walkthrough, canonical-path, organization, discoverability, ceremony, choice, common-path, and residue tests.
- `<<design references>>`: ergonomic-design
- `<<implementer trace>>`: Trace the representative task, current organization or usage surface, callers, and tests.
- `<<implementer rules>>`: Preserve unrelated and pre-existing changes, runtime behaviour, domain meaning, and accepted ownership. Migrate representative callers and delete obsolete paths and residue. Update affected durable docs and regression coverage.
- `<<implementer report>>`: Report exact commands and key output, including evidence that the representative task became easier and the canonical path is singular.
- `<<reviewer verification>>`: Verify the implementation against the manifest entry, representative task, friction evidence, canonical path, preserved behaviour and ownership, repository contracts, callers, tests, migrations, runtime behaviour, and failure modes. Confirm that obsolete paths and residue are removed and that the verification surface matches the claimed friction reduction.
- `<<rebuttal evidence>>`: code/test/task-walkthrough
- `<<preserved>>`: runtime behaviour, domain meaning, accepted ownership
- `<<closure confirmation>>`: Confirm the ergonomic improvement still holds with one canonical path and no material residue.

### `<<candidate fields>>`

- representative task, current surface, friction category, and evidence;
- proposed organization or convenience improvement and canonical path;
- preserved behaviour and ownership;
- representative-task verification and test impact;

### `<<record fields>>`

```text
Representative task: [TASK]
Friction and category: [FRICTION + CATEGORY]
Baseline task walkthrough: [EVIDENCE]
```

---
read_when: Read with codebase-workflow/references/agent-prompts.md before spawning discovery, implementation, review, resolution, or closure agents for the prune-codebase workflow.
last_updated: 2026-12-10
---

# Variant Prompt Values

Values for the `<<placeholders>>` in the `codebase-workflow` prompt contracts. Placeholders not listed here are defined in this variant's `SKILL.md`.

- `<<kind>>`: codebase dead-code
- `<<discovery subject>>`: elements and the entry points that reach them
- `<<apply tests>>`: Apply the reachability, reference, condition, flag, test-only, dynamic-reference, and residue tests.
- `<<design references>>`: dead-code-design
- `<<implementer trace>>`: Trace the element, entry points, static and dynamic references, callers, and tests.
- `<<implementer rules>>`: Preserve unrelated and pre-existing changes, live behaviour, domain meaning, and accepted ownership. Remove the elements and their dead closure. Update affected durable docs and regression coverage.
- `<<implementer report>>`: Report exact commands and key output, including evidence that no live entry point reaches the removed elements and no dynamic reference resolves to them.
- `<<reviewer verification>>`: Verify the implementation against the manifest entry, element, reachability evidence, static and dynamic references, preserved live behaviour and ownership, repository contracts, callers, tests, migrations, runtime behaviour, and failure modes. Confirm that the dead closure is removed and that the verification rules out every dynamic reference.
- `<<rebuttal evidence>>`: code/test/reachability-walkthrough
- `<<preserved>>`: live behaviour, domain meaning, accepted ownership
- `<<closure confirmation>>`: Confirm no live entry point reaches the removed elements.

### `<<candidate fields>>`

- element, current reachability walkthrough, dead-code category, and evidence;
- proposed removal set and dead closure;
- preserved live behaviour and ownership;
- removal verification and test impact;

### `<<record fields>>`

```text
Element: [ELEMENT]
Dead-code category: [CATEGORY]
Baseline reachability walkthrough: [EVIDENCE]
```

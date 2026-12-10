---
name: cover-codebase-workflow
description: "Orchestrate codebase coverage improvements end to end: run one forked improve-codebase-coverage discovery subagent per codebase domain to build an ordered opportunity manifest, then implement accepted candidates in parallel worktrees through a fresh implementer, mutation verification, focused checks, independent review, finding resolution, closure review, and a scoped coverage(domain) commit, then one full repository gate after every candidate is integrated. Use only when explicitly invoked as $cover-codebase-workflow or by name. Do not invoke automatically for related codebase work."
---

# Cover Codebase Workflow

This skill is the coverage variant of `codebase-workflow`. It holds only what is specific to this variant.

1. Read the `codebase-workflow` skill completely: its `SKILL.md` and `references/agent-prompts.md`. It is installed beside this skill, at `../codebase-workflow/`.
2. Read [references/variant-prompts.md](references/variant-prompts.md) completely.
3. Run `codebase-workflow` as written, substituting the values below and in `references/variant-prompts.md` for its `<<placeholders>>`.
4. If `codebase-workflow` is unavailable, stop and report the missing dependency.

## Variant values

- `<<decision area>>`: coverage
- `<<discovery skill>>`: `improve-codebase-coverage`
- `<<discovery skill scope>>`: contract walkthroughs, gap classification, coverage discipline, and test design
- `<<commit prefix>>`: `coverage`
- `<<verification>>`: mutation verification
- `<<discovery evidence>>`: code or contract-walkthrough
- `<<reconcile list>>`: overlaps, sequencing dependencies, naming, shared test modules, shared fixtures, and incompatible ownership
- `<<baseline step>>`: Record the baseline contract walkthrough and the mutations existing tests miss using the candidate's verification surface.
- `<<baseline evidence>>`: baseline contract walkthrough
- `<<implementer requirement>>`: implement the candidate end to end, replace weak or misplaced tests the candidate names, update affected durable docs, run the mutation verification, and run focused checks
- `<<implementer evidence>>`: exact verification and focused-check commands with key output
- `<<severity high>>`: functional defect, likely regression, broken contract, ownership violation, production code change, test that passes under mutation, test that locks in a defect, false coverage claim, or failure to deliver the accepted candidate.
- `<<severity medium>>`: brittleness, test-surface, fixture, documentation, or test-runtime weakness with plausible impact.

### `<<invariants>>`

- Preserve production behaviour, domain meaning, and documented ownership. Change no production code.
- Do not accept added tests, raised coverage percentages, or repeated assertions without verified mutation detection.

### `<<failure handling>>`

- If mutation verification cannot mutate the covered contract or a new test passes under mutation, revise the verification design before accepting the implementation.
- If current behaviour appears defective, report it instead of locking it in with a test.
- If testing the contract requires changing production code, domain ownership, or introducing a seam, report the required scope change before proceeding.

### `<<completion conditions>>`

- every targeted contract has a test that passes on current code and fails when the contract is mutated;
- production behaviour, domain meaning, and accepted ownership remain intact;
- durable architecture/convention docs reflect implemented test conventions where affected;

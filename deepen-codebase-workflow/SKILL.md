---
name: deepen-codebase-workflow
description: "Orchestrate architecture deepening end to end: run one forked improve-codebase-architecture discovery subagent per codebase domain to build an ordered opportunity manifest, then implement accepted candidates in parallel worktrees through a fresh implementer, focused checks, independent review, finding resolution, closure review, and a scoped deepening(domain) commit, then one full repository gate after every candidate is integrated. Use only when explicitly invoked as $deepen-codebase-workflow or by name. Do not invoke automatically for related codebase work."
---

# Deepen Codebase Workflow

This skill is the architecture variant of `codebase-workflow`. It holds only what is specific to this variant.

1. Read the `codebase-workflow` skill completely: its `SKILL.md` and `references/agent-prompts.md`. It is installed beside this skill, at `../codebase-workflow/`.
2. Read [references/variant-prompts.md](references/variant-prompts.md) completely.
3. Run `codebase-workflow` as written, substituting the values below and in `references/variant-prompts.md` for its `<<placeholders>>`.
4. If `codebase-workflow` is unavailable, stop and report the missing dependency.

## Variant values

- `<<decision area>>`: architecture
- `<<discovery skill>>`: `improve-codebase-architecture`
- `<<discovery skill scope>>`: deletion tests, dependency classification, and interface design
- `<<commit prefix>>`: `deepening`
- `<<verification>>`: none
- `<<discovery evidence>>`: code, dependency, or deletion-test
- `<<reconcile list>>`: overlaps, sequencing dependencies, naming, and incompatible ownership
- `<<baseline step>>`: none
- `<<baseline evidence>>`: none
- `<<implementer requirement>>`: implement the candidate end to end, update affected durable docs, add regression coverage, and run focused checks
- `<<implementer evidence>>`: exact focused-check commands and key output
- `<<severity high>>`: functional defect, likely regression, broken contract, race, or failure to deliver the accepted candidate.
- `<<severity medium>>`: maintainability, performance, observability, or test weakness with plausible impact.

### `<<invariants>>`

none

### `<<failure handling>>`

none

### `<<completion conditions>>`

- durable architecture/convention docs reflect implemented ownership;

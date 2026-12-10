---
name: optimize-codebase-workflow
description: "Orchestrate performance optimization end to end: run one forked improve-codebase-performance discovery subagent per codebase domain to build an ordered opportunity manifest, then implement accepted candidates in parallel worktrees through a fresh implementer, focused checks, mechanism-matched performance verification, independent review, finding resolution, closure review, and a scoped optimization(domain) commit, then one full repository gate after every candidate is integrated. Use only when explicitly invoked as $optimize-codebase-workflow or by name. Do not invoke automatically for related codebase work."
---

# Optimize Codebase Workflow

This skill is the performance variant of `codebase-workflow`. It holds only what is specific to this variant.

1. Read the `codebase-workflow` skill completely: its `SKILL.md` and `references/agent-prompts.md`. It is installed beside this skill, at `../codebase-workflow/`.
2. Read [references/variant-prompts.md](references/variant-prompts.md) completely.
3. Run `codebase-workflow` as written, substituting the values below and in `references/variant-prompts.md` for its `<<placeholders>>`.
4. If `codebase-workflow` is unavailable, stop and report the missing dependency.

## Variant values

- `<<decision area>>`: performance
- `<<discovery skill>>`: `improve-codebase-performance`
- `<<discovery skill scope>>`: evidence categories, cost models, optimization mechanisms, invariants, and verification design
- `<<commit prefix>>`: `optimization`
- `<<verification>>`: mechanism-matched performance verification
- `<<discovery evidence>>`: code, cost-model, or measurement
- `<<reconcile list>>`: overlaps, sequencing dependencies, naming, incompatible workload assumptions, and shared cost centers
- `<<baseline step>>`: Record the candidate's baseline evidence using its verification surface. Use structural proof or cost-model evidence when a repeatable numeric baseline is unavailable or disproportionate.
- `<<baseline evidence>>`: baseline performance evidence
- `<<implementer requirement>>`: implement the candidate end to end, update affected durable docs, add regression coverage, run the mechanism-matched performance verification, and run focused checks
- `<<implementer evidence>>`: exact verification and focused-check commands with key output
- `<<severity high>>`: functional defect, likely regression, broken invariant, race, false performance claim, material cost regression, or failure to deliver the accepted candidate.
- `<<severity medium>>`: maintainability, observability, verification, residual-cost, or test weakness with plausible impact.

### `<<invariants>>`

- Do not require wall-time measurements when structural proof or a more direct verification surface establishes the cost reduction.

### `<<failure handling>>`

- If performance verification is unstable, mismatched to the mechanism, or incapable of proving the accepted optimization, revise the verification design before accepting the implementation. Do not substitute a noisy timing assertion for direct evidence.

### `<<completion conditions>>`

- the targeted cost reduction is verified with evidence matched to its mechanism;
- all stated invariants remain satisfied;
- durable architecture/convention/performance docs reflect implemented behavior where affected;

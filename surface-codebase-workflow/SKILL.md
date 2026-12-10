---
name: surface-codebase-workflow
description: "Orchestrate codebase error-handling improvements end to end: run one forked improve-codebase-error-handling discovery subagent per codebase domain to build an ordered opportunity manifest, then implement accepted candidates in parallel worktrees through a fresh implementer, failure-injection verification, focused checks, independent review, finding resolution, closure review, and a scoped error-handling(domain) commit, then one full repository gate after every candidate is integrated. Use only when explicitly invoked as $surface-codebase-workflow or by name. Do not invoke automatically for related codebase work."
---

# Surface Codebase Workflow

This skill is the error-handling variant of `codebase-workflow`. It holds only what is specific to this variant.

1. Read the `codebase-workflow` skill completely: its `SKILL.md` and `references/agent-prompts.md`. It is installed beside this skill, at `../codebase-workflow/`.
2. Read [references/variant-prompts.md](references/variant-prompts.md) completely.
3. Run `codebase-workflow` as written, substituting the values below and in `references/variant-prompts.md` for its `<<placeholders>>`.
4. If `codebase-workflow` is unavailable, stop and report the missing dependency.

## Variant values

- `<<decision area>>`: error-handling
- `<<discovery skill>>`: `improve-codebase-error-handling`
- `<<discovery skill scope>>`: failure walkthroughs, defect classification, handling discipline, and handling design
- `<<commit prefix>>`: `error-handling`
- `<<verification>>`: failure-injection verification
- `<<discovery evidence>>`: code or failure-walkthrough
- `<<reconcile list>>`: overlaps, sequencing dependencies, naming, competing error shapes, shared failure paths, and incompatible ownership
- `<<baseline step>>`: Record the baseline failure walkthrough and what the observer receives using the candidate's verification surface.
- `<<baseline evidence>>`: baseline failure walkthrough
- `<<implementer requirement>>`: implement the candidate end to end, remove handlers the candidate replaces, update affected durable docs, add regression coverage, run the failure-injection verification, and run focused checks
- `<<implementer evidence>>`: exact verification and focused-check commands with key output
- `<<severity high>>`: functional defect, likely regression, broken contract, ownership violation, silent failure, lost cause, false error-handling claim, or failure to deliver the accepted candidate.
- `<<severity medium>>`: error-shape consistency, documentation, observability, or test weakness with plausible impact.

### `<<invariants>>`

- Preserve success-path behaviour, domain meaning, and documented ownership unless the accepted candidate explicitly changes them.
- Do not accept added handlers, logging, or new error types without verified explicit failure surfacing at the observer.

### `<<failure handling>>`

- If failure-injection verification cannot trigger the failure at its origin or asserts only handler internals, revise the verification design before accepting the implementation.
- If implementation requires changing domain ownership, introducing a seam, or changing success-path behaviour beyond the accepted scope, report the required scope change before proceeding.

### `<<completion conditions>>`

- every targeted failure reaches its observer explicitly, in the standard error shape, with its cause, verified by failure injection;
- success-path behaviour, domain meaning, and accepted ownership remain intact;
- durable architecture/convention docs reflect implemented error contracts where affected;

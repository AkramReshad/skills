---
name: prune-codebase-workflow
description: "Orchestrate codebase dead-code removal end to end: run one forked improve-codebase-dead-code discovery subagent per codebase domain to build an ordered opportunity manifest, then implement accepted candidates in parallel worktrees through a fresh implementer, removal verification, focused checks, independent review, finding resolution, closure review, and a scoped dead-code(domain) commit, then one full repository gate after every candidate is integrated. Use only when explicitly invoked as $prune-codebase-workflow or by name. Do not invoke automatically for related codebase work."
---

# Prune Codebase Workflow

This skill is the dead-code variant of `codebase-workflow`. It holds only what is specific to this variant.

1. Read the `codebase-workflow` skill completely: its `SKILL.md` and `references/agent-prompts.md`. It is installed beside this skill, at `../codebase-workflow/`.
2. Read [references/variant-prompts.md](references/variant-prompts.md) completely.
3. Run `codebase-workflow` as written, substituting the values below and in `references/variant-prompts.md` for its `<<placeholders>>`.
4. If `codebase-workflow` is unavailable, stop and report the missing dependency.

## Variant values

- `<<decision area>>`: dead-code
- `<<discovery skill>>`: `improve-codebase-dead-code`
- `<<discovery skill scope>>`: reachability walkthroughs, dead-code classification, removal discipline, and removal design
- `<<commit prefix>>`: `dead-code`
- `<<verification>>`: removal verification
- `<<discovery evidence>>`: code or reachability-walkthrough
- `<<reconcile list>>`: overlaps, sequencing dependencies, naming, overlapping removal sets, shared references, and incompatible ownership
- `<<baseline step>>`: Record the baseline reachability walkthrough and dynamic-reference evidence using the candidate's verification surface.
- `<<baseline evidence>>`: baseline reachability walkthrough
- `<<implementer requirement>>`: implement the candidate end to end, remove the elements and their dead closure, update affected durable docs, add regression coverage, run the removal verification, and run focused checks
- `<<implementer evidence>>`: exact verification and focused-check commands with key output
- `<<severity high>>`: functional defect, likely regression, broken contract, ownership violation, removed live code, unverified dynamic reference, false dead-code claim, or failure to deliver the accepted candidate.
- `<<severity medium>>`: residual dead closure, documentation, observability, or test weakness with plausible impact.

### `<<invariants>>`

- Preserve live behaviour, domain meaning, and documented ownership unless the accepted candidate explicitly changes them.
- Do not accept a removal without a reachability walkthrough and a dynamic-reference check that rule out every live use.

### `<<failure handling>>`

- If removal verification cannot rule out a dynamic reference or relies only on static search, revise the verification design before accepting the implementation.
- If implementation requires changing domain ownership, introducing a seam, or changing live behaviour beyond the accepted scope, report the required scope change before proceeding.

### `<<completion conditions>>`

- every removed element is unreachable from every live entry point, verified by the reachability walkthrough and the dynamic-reference check;
- live behaviour, domain meaning, and accepted ownership remain intact;
- durable architecture/convention docs no longer describe removed elements;

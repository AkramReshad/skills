---
name: streamline-codebase-workflow
description: "Orchestrate codebase ergonomics improvements end to end: run one forked improve-codebase-ergonomics discovery subagent per codebase domain to build an ordered opportunity manifest, then implement accepted candidates in parallel worktrees through a fresh implementer, representative-task verification, focused checks, independent review, finding resolution, closure review, and a scoped ergonomics(domain) commit, then one full repository gate after every candidate is integrated. Use only when explicitly invoked as $streamline-codebase-workflow or by name. Do not invoke automatically for related codebase work."
---

# Streamline Codebase Workflow

This skill is the ergonomics variant of `codebase-workflow`. It holds only what is specific to this variant.

1. Read the `codebase-workflow` skill completely: its `SKILL.md` and `references/agent-prompts.md`. It is installed beside this skill, at `../codebase-workflow/`.
2. Read [references/variant-prompts.md](references/variant-prompts.md) completely.
3. Run `codebase-workflow` as written, substituting the values below and in `references/variant-prompts.md` for its `<<placeholders>>`.
4. If `codebase-workflow` is unavailable, stop and report the missing dependency.

## Variant values

- `<<decision area>>`: ergonomics
- `<<discovery skill>>`: `improve-codebase-ergonomics`
- `<<discovery skill scope>>`: task walkthroughs, friction classification, canonical-path discipline, and ergonomic design
- `<<commit prefix>>`: `ergonomics`
- `<<verification>>`: representative-task verification
- `<<discovery evidence>>`: code or task-walkthrough
- `<<reconcile list>>`: overlaps, sequencing dependencies, naming, competing canonical paths, and incompatible ownership
- `<<baseline step>>`: Record the baseline task walkthrough and its friction evidence using the candidate's verification surface.
- `<<baseline evidence>>`: baseline task walkthrough
- `<<implementer requirement>>`: implement the candidate end to end, migrate representative callers, delete obsolete paths and residue, update affected durable docs, add regression coverage, run the representative-task verification, and run focused checks
- `<<implementer evidence>>`: exact verification and focused-check commands with key output
- `<<severity high>>`: functional defect, likely regression, broken contract, ownership violation, competing canonical path, false ergonomics claim, material residue, or failure to deliver the accepted candidate.
- `<<severity medium>>`: discoverability, ceremony, cognitive-load, documentation, observability, or test weakness with plausible impact.

### `<<invariants>>`

- Preserve runtime behaviour, domain meaning, and documented ownership unless the accepted candidate explicitly changes them.
- Do not accept aesthetic preference, file movement, helper addition, or line-count reduction without verified friction reduction and a canonical path.

### `<<failure handling>>`

- If representative-task verification does not establish reduced friction or relies on a brittle syntax/line-count assertion, revise the verification design before accepting the implementation.
- If implementation requires changing ownership, introducing a seam, concentrating distributed invariants, or optimizing runtime cost beyond the accepted candidate, stop and report that the candidate crosses into architecture or performance work.

### `<<completion conditions>>`

- the representative task has a verified reduction in friction;
- one canonical path remains and obsolete residue is removed;
- runtime behaviour, domain meaning, and accepted ownership remain intact;
- durable architecture/convention docs reflect implemented organization and canonical usage where affected;

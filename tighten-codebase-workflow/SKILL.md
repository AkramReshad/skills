---
name: tighten-codebase-workflow
description: "Orchestrate codebase typing improvements end to end: run one forked improve-codebase-typing discovery subagent per codebase domain to build an ordered opportunity manifest, then implement accepted candidates in parallel worktrees through a fresh implementer, type-truth verification, focused checks, independent review, finding resolution, closure review, and a scoped typing(domain) commit, then one full repository gate after every candidate is integrated. Use only when explicitly invoked as $tighten-codebase-workflow or by name. Do not invoke automatically for related codebase work."
---

# Tighten Codebase Workflow

This skill is the typing variant of `codebase-workflow`. It holds only what is specific to this variant.

1. Read the `codebase-workflow` skill completely: its `SKILL.md` and `references/agent-prompts.md`. It is installed beside this skill, at `../codebase-workflow/`.
2. Read [references/variant-prompts.md](references/variant-prompts.md) completely.
3. Run `codebase-workflow` as written, substituting the values below and in `references/variant-prompts.md` for its `<<placeholders>>`.
4. If `codebase-workflow` is unavailable, stop and report the missing dependency.

## Variant values

- `<<decision area>>`: typing
- `<<discovery skill>>`: `improve-codebase-typing`
- `<<discovery skill scope>>`: type walkthroughs, defect classification, typing discipline, and typing design
- `<<commit prefix>>`: `typing`
- `<<verification>>`: type-truth verification
- `<<discovery evidence>>`: code or type-walkthrough
- `<<reconcile list>>`: overlaps, sequencing dependencies, naming, competing type definitions, shared value flows, and incompatible ownership
- `<<baseline step>>`: Record the baseline type walkthrough and its escapes using the candidate's verification surface.
- `<<baseline evidence>>`: baseline type walkthrough
- `<<implementer requirement>>`: implement the candidate end to end, remove escapes the candidate replaces, update affected durable docs, add regression coverage, run the type-truth verification, and run focused checks
- `<<implementer evidence>>`: exact verification and focused-check commands with key output
- `<<severity high>>`: functional defect, likely regression, broken contract, ownership violation, false type claim, unparsed boundary, or failure to deliver the accepted candidate.
- `<<severity medium>>`: precision, documentation, observability, or test weakness with plausible impact.

### `<<invariants>>`

- Preserve valid-input behaviour, domain meaning, and documented ownership unless the accepted candidate explicitly changes them.
- Do not accept added annotations, casts, or suppressions without verified agreement between declared types and runtime values.

### `<<failure handling>>`

- If type-truth verification relies on a remaining escape or only restates what the type checker already proves, revise the verification design before accepting the implementation.
- If implementation requires changing domain ownership, introducing a seam, or changing valid-input behaviour beyond the accepted scope, report the required scope change before proceeding.

### `<<completion conditions>>`

- every targeted value flow's declared types match its runtime values, verified by the type checker and boundary parse tests;
- valid-input behaviour, domain meaning, and accepted ownership remain intact;
- durable architecture/convention docs reflect implemented type contracts where affected;

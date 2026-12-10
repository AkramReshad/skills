---
name: clarify-codebase-workflow
description: "Orchestrate codebase readability improvements end to end: run one forked improve-codebase-readability discovery subagent per codebase domain to build an ordered opportunity manifest, then implement accepted candidates in parallel worktrees through a fresh implementer, reading-task verification, focused checks, independent review, finding resolution, closure review, and a scoped readability(domain) commit, then one full repository gate after every candidate is integrated. Use only when explicitly invoked as $clarify-codebase-workflow or by name. Do not invoke automatically for related codebase work."
---

# Clarify Codebase Workflow

This skill is the readability variant of `codebase-workflow`. It holds only what is specific to this variant.

1. Read the `codebase-workflow` skill completely: its `SKILL.md` and `references/agent-prompts.md`. It is installed beside this skill, at `../codebase-workflow/`.
2. Read [references/variant-prompts.md](references/variant-prompts.md) completely.
3. Run `codebase-workflow` as written, substituting the values below and in `references/variant-prompts.md` for its `<<placeholders>>`.
4. If `codebase-workflow` is unavailable, stop and report the missing dependency.

## Variant values

- `<<decision area>>`: readability
- `<<discovery skill>>`: `improve-codebase-readability`
- `<<discovery skill scope>>`: reading walkthroughs, responsibilities, state, ordering, contracts, invariants, and verification design
- `<<commit prefix>>`: `readability`
- `<<verification>>`: reading-task verification
- `<<discovery evidence>>`: code or reading-walkthrough
- `<<reconcile list>>`: overlaps, sequencing dependencies, naming, shared reading paths, and incompatible ownership
- `<<baseline step>>`: Record the baseline reading walkthrough and its friction evidence using the candidate's verification surface. Include relevant callers and helpers.
- `<<baseline evidence>>`: baseline reading walkthrough
- `<<implementer requirement>>`: implement the candidate end to end, update affected durable docs, add regression coverage where behavioural invariants lack protection, run the reading-task verification, and run focused checks
- `<<implementer evidence>>`: a before-and-after reading walkthrough with code references, plus exact focused-check commands and key output
- `<<severity high>>`: functional defect, likely regression, broken contract, ownership violation, material readability regression, or failure to deliver the accepted candidate.
- `<<severity medium>>`: cognitive-load, navigation, contract, documentation, observability, or test weakness with plausible impact.

### `<<invariants>>`

- Preserve runtime behaviour, domain meaning, and documented ownership unless the user explicitly accepts a broader change.
- Do not accept aesthetic preference, file movement, helper addition, or line-count reduction without demonstrated improvement in the complete reading task.
- Report readability evidence and correctness evidence separately. Use the before-and-after reading walkthrough to assess comprehension and focused checks and the final full gate to verify preserved behaviour.

### `<<failure handling>>`

- If reading-task verification does not establish improved comprehension or relies on a brittle syntax/line-count assertion, revise the verification design before accepting the implementation.
- If implementation requires changing domain ownership, introducing a seam, or changing runtime behaviour beyond the accepted scope, report the required scope change before proceeding.

### `<<completion conditions>>`

- the same reading task has a demonstrated improvement in comprehension, accounting for added calls, contracts, and navigation;
- runtime behaviour, domain meaning, and accepted ownership remain intact;
- durable architecture/convention docs reflect implemented contracts where affected;

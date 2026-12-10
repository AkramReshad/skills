---
name: align-codebase-workflow
description: "Orchestrate codebase contract-consistency improvements end to end: run one forked improve-codebase-contracts discovery subagent per codebase domain to build an ordered opportunity manifest, then implement accepted candidates in parallel worktrees through a fresh implementer, contract verification, focused checks, independent review, finding resolution, closure review, and a scoped contracts(domain) commit, then one full repository gate after every candidate is integrated. Use only when explicitly invoked as $align-codebase-workflow or by name. Do not invoke automatically for related codebase work."
---

# Align Codebase Workflow

This skill is the contract variant of `codebase-workflow`. It holds only what is specific to this variant.

1. Read the `codebase-workflow` skill completely: its `SKILL.md` and `references/agent-prompts.md`. It is installed beside this skill, at `../codebase-workflow/`.
2. Read [references/variant-prompts.md](references/variant-prompts.md) completely.
3. Run `codebase-workflow` as written, substituting the values below and in `references/variant-prompts.md` for its `<<placeholders>>`.
4. If `codebase-workflow` is unavailable, stop and report the missing dependency.

## Variant values

- `<<decision area>>`: contract
- `<<discovery skill>>`: `improve-codebase-contracts`
- `<<discovery skill scope>>`: contract traces, drift classification, contract discipline, and contract design
- `<<commit prefix>>`: `contracts`
- `<<verification>>`: contract verification
- `<<discovery evidence>>`: code or contract-trace
- `<<reconcile list>>`: overlaps, sequencing dependencies, naming, competing sources of truth, shared boundary contracts, and incompatible ownership
- `<<baseline step>>`: Record the baseline contract trace and the drift it shows using the candidate's verification surface.
- `<<baseline evidence>>`: baseline contract trace
- `<<implementer requirement>>`: implement the candidate end to end, remove duplicated definitions the candidate replaces, update affected durable docs, add regression coverage, run the contract verification, and run focused checks
- `<<implementer evidence>>`: exact verification and focused-check commands with key output
- `<<severity high>>`: functional defect, likely regression, broken contract, ownership violation, remaining drift, competing source of truth, false contract claim, or failure to deliver the accepted candidate.
- `<<severity medium>>`: runtime-parse, versioning, documentation, observability, or test weakness with plausible impact.

### `<<invariants>>`

- Preserve producer output, domain meaning, and documented ownership unless the accepted candidate explicitly changes them.
- Do not accept renamed types, added shared types, or new definitions without verified consumer agreement with real producer output.

### `<<failure handling>>`

- If contract verification does not parse real producer output or compares only hand-written fixtures, revise the verification design before accepting the implementation.
- If implementation requires changing producer output, changing domain ownership, or introducing a seam beyond the accepted scope, report the required scope change before proceeding.

### `<<completion conditions>>`

- every targeted consumer agrees with real producer output, verified by contract verification;
- producer output, domain meaning, and accepted ownership remain intact;
- durable architecture/convention docs reflect implemented contracts and sources of truth where affected;

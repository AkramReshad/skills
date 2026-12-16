---
name: secure-codebase-workflow
description: "Orchestrate defensive security improvements across codebase domains using improve-codebase-security, an ordered manifest, isolated implementation, security regression tests, independent review, and scoped security(domain) commits. Use only when explicitly invoked as $secure-codebase-workflow or by name. Do not invoke automatically for related codebase work."
---

# Secure Codebase Workflow

1. Read the sibling `../codebase-workflow/SKILL.md` and its `references/agent-prompts.md` completely. Stop and report the missing dependency if unavailable.
2. Read [references/variant-prompts.md](references/variant-prompts.md) completely.
3. Run `codebase-workflow` as written with these values and the variant prompt values.

## Variant values

- `<<decision area>>`: security
- `<<discovery skill>>`: `improve-codebase-security`
- `<<discovery skill scope>>`: policy interpretation, control ownership, and security regression testing
- `<<commit prefix>>`: `security`
- `<<verification>>`: security regression tests
- `<<discovery evidence>>`: policy and code
- `<<reconcile list>>`: shared enforcement points, policy ownership, overlapping tests, and dependencies between controls
- `<<baseline step>>`: Record the established policy, current control and test coverage, and observed outcomes for restricted and permitted cases using the candidate's isolated verification plan. Mark unavailable results pending in the baseline and implementer prompt. Require the implementer to supply them against unchanged baseline code before production edits. Record those results before review.
- `<<baseline evidence>>`: policy, control, coverage and baseline results
- `<<implementer requirement>>`: implement the accepted control or coverage change, verify both outcomes with existing or new assertions in one or more tests, run the security regression tests and focused checks, and update affected durable documentation
- `<<implementer evidence>>`: exact safe commands, sanitized baseline and final outcomes for both cases, and focused-check results
- `<<severity high>>`: weakened enforcement, broken authorized use, or failure to deliver the accepted protection.
- `<<severity medium>>`: plausible regression from incomplete coverage, configuration drift, or misleading audit evidence.

### `<<invariants>>`

- Preserve policy ownership, authorized behaviour, existing protections and required audit events. Never infer new permissions or restrictions from a proposed change.
- Use repository artifacts and isolated local tests with synthetic data. Exclude live probing, external services and real credentials from security verification.
- Keep sensitive values out of all artifacts, including prompts, command arguments, manifests, logs, diffs and reports. Refer to controls by file and symbol.
- Before every handoff, including review and closure, provide paths and sanitized evidence. For sensitive changes, replace raw patches with locally redacted diffs covering additions, deletions and context. Reviewers verify the change locally with output filtered before display.
- Check repository-supplied commands, including the full gate, for isolation and safe output before execution. If a required command would expose sensitive values or require live access, pause for an approved safe verification plan. Apply these constraints to every agent, including gate repair.

### `<<failure handling>>`

- If the policy is ambiguous or the change needs a new policy decision, pause the run before integration, retain the candidate worktree and status, and ask the user for the missing decision. On clarification, revise the entry and restart the candidate cycle with a fresh implementer using the recorded baseline. Preserve existing work.
- If the baseline already meets policy, revisit the candidate. A coverage-only candidate must establish a missing assertion and leave production behaviour unchanged.
- If tests bypass the real control, pass for an unrelated reason, or cannot run in isolation, revise verification before proceeding.

### `<<completion conditions>>`

- every targeted control satisfies its established policy in the restricted case and preserves the permitted case, including observable effects;
- regression tests exercise the actual enforcement point and all recorded evidence is sanitized;

# Codebase Workflow Skills

How the codebase improvement skills are split between shared skills and the skills that vary by subject.

## Layout

| Skill | Role |
| --- | --- |
| `codebase-workflow` | Shared workflow: per-domain discovery into an opportunity manifest, reconciliation, parallel-worktree implementation, review, resolution, closure, scoped commits, and one full gate. Holds the shared prompt contracts in `references/agent-prompts.md`. |
| `<variant>-codebase-workflow` | Variant of `codebase-workflow`: align, clarify, cover, deepen, optimize, prune, secure, streamline, surface, tighten. Holds only variant values. |
| `repair-codebase-workflow` | Standalone workflow. It does not use `codebase-workflow`. |
| `improve-codebase` | Shared discovery process: explore, present candidates, grilling loop. |
| `improve-codebase-<subject>` | Subject of `improve-codebase`: architecture, contracts, coverage, dead-code, ergonomics, error-handling, performance, readability, security, typing. Holds the glossary, principles, subject values, and reference files such as `LANGUAGE.md`. |
| `improve-codebase-quality` | Standalone discovery skill used by `repair-codebase-workflow`. It does not use `improve-codebase`. |

Each variant workflow names one subject skill as its discovery skill. `repair-codebase-workflow` uses `improve-codebase-quality`.

## Placeholders

A shared skill marks every subject-specific part with a `<<placeholder>>`. The variant or subject skill that invokes it defines a value for each one.

- A variant workflow defines workflow values in its `SKILL.md` and prompt values in `references/variant-prompts.md`.
- A subject skill defines its values in its `SKILL.md`.
- A value of `none` removes the clause, list item, prompt line, or step that contains the placeholder. `deepen-codebase-workflow` uses this for verification and baseline evidence, which it does not have.

The shared skills are not invoked directly. Each states that it runs only when a variant or subject skill directs an agent to it.

## Working folder

Each run writes its manifest to `.codebase_workflows/<commit prefix>/manifest.md` in the target repository, created from the workflow's `references/manifest-template.md`. `repair-codebase-workflow` uses `.codebase_workflows/repair/`. A run overwrites the manifest left by an earlier run with the same prefix. Each candidate's or group's Git worktree lives under `.codebase_workflows/<commit prefix>/worktrees/` and is removed once its commit is integrated. The workflows never stage or commit the folder and do not delete it; ignoring it in Git and in linters is configured per repository.

## Repository workflow instructions

A repository can hold `.codebase_workflows/<commit prefix>/instructions.md` to state the tools, commands, limits, and constraints a workflow must use there, such as a specific mutation tool or a cap on parallel candidates. The file is written by the repository's maintainers; the workflows never create or edit it.

Only the main agent reads the file. It applies the instructions through the commands, limits, and `Constraints to follow` line it puts in subagent prompts.

Precedence, highest first: the user's prompt when invoking the workflow, the repository workflow instructions, then the workflow and the skills it uses.

## Repair

`repair-codebase-workflow` is the original workflow and covers every quality category. The variant workflows were extracted from it one subject at a time. It stays standalone because its structure differs from the variants:

- The main agent runs `improve-codebase-quality` across every domain, with that skill's own reviewers and validation agents, in place of one discovery agent per domain.
- The unit of work is a domain/severity group (`critical`, `high`, `remaining`), where a variant's unit is one accepted candidate.
- It keeps `.codebase_workflows/code_review/` issue files, revalidates each source issue before implementation, and removes resolved entries at commit.

## Adding a variant workflow

1. Create or choose the `improve-codebase-<subject>` skill it discovers with.
2. Create `<variant>-codebase-workflow/SKILL.md` with the variant values and `references/variant-prompts.md` with the prompt values. Define every placeholder the shared files use.
3. Run `scripts/link-skills`.

Change shared behaviour in `codebase-workflow` or `improve-codebase`. Add a placeholder only when variants need different text at that point.

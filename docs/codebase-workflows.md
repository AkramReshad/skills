# Codebase Workflow Skills

The installer links committed skills from `generated/`. Each workflow contains its full instructions, prompt contracts and manifest template. It delegates discovery to the named sibling skill. Bracketed fields such as `[DOMAIN]` still take facts from the current run.

## Sources

- `templates/codebase-workflow/` holds the shared workflow, prompts and manifest.
- `templates/improve-codebase/` holds the shared discovery process.
- `variants/<skill>/` holds the skill's front matter and introduction in `intro.md`, template values in `values.yaml`, client metadata and reference files.
- `repair-codebase-workflow` and `improve-codebase-quality` have standalone sources under `variants/`. The build copies both unchanged.

## Build and verify

Edit the sources, run `scripts/build-skills` with uv and commit the changed sources and generated files together. The script declares its build dependencies inline. Installation only needs the checkout and Bash.

The build requires exactly the keys referenced by each family's Jinja templates. Use YAML block scalars for Markdown and `null` for optional text. Guard optional clauses with `{% if field is defined %}` and include punctuation and line breaks inside the guard. List values include their own Markdown bullets.

Run `scripts/build-skills --check` to compare the expected files with the committed directory without writing. Remove obsolete outputs after reviewing the paths. CI runs this check and `python3 scripts/test-codebase-skills.py`.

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

1. Create or choose the discovery skill under `variants/improve-codebase-<subject>/`.
2. Copy a sibling workflow source into `variants/<verb>-codebase-workflow/`. Update the name, introduction, metadata and values, including the discovery skill and commit prefix.
3. Run `scripts/build-skills`, inspect the generated diff and run `scripts/link-skills` for the desired clients.

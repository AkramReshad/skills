# Personal Agent Skills

This repository is the canonical source for personal skills. Skills live at the top level and in `generated/`. The [codebase workflow guide](docs/codebase-workflows.md) describes how to edit and build the generated skills. OpenAI-managed system skills are excluded.

## Install

Clone the repository, then link its skills into the clients used on that machine:

```bash
./scripts/link-skills codex claude
```

The linker supports these targets:

| Target | Personal skill directory |
| --- | --- |
| `codex` | `${CODEX_HOME:-$HOME/.codex}/skills` |
| `claude` | `$HOME/.claude/skills` |
| `gemini` | `${GEMINI_HOME:-$HOME/.gemini}/config/skills` |
| `agent` | `$HOME/.agent/skills` |
| `agents` | `$HOME/.agents/skills` |

Omit the targets to link all five locations. The linker updates links from this checkout to the generated skills and removes obsolete links to the two shared templates. Use `./scripts/link-skills --migrate-only` to migrate existing links without installing additional skills.

On a machine that already has local copies, adopt them once:

```bash
./scripts/link-skills --dry-run --adopt
./scripts/link-skills --adopt
```

Adoption moves each conflicting entry into a timestamped directory under `$HOME/.skill-backups`, then creates the symlink. It does not delete the backup.

## UI review

Edit `templates/ui-review/prompt.md` and run `scripts/build-skills --install-codex-ui-review` to rebuild both agents and install the global Codex copy. Run the same command after pulling prompt changes. Codex needs a regular TOML file because it can reject symlinks when spawning an agent.

For Claude, link `.claude/agents/ui-review.md` into `~/.claude/agents/` once if the directory is not already linked. Both agents contain the full prompt. Run `scripts/build-skills --check --install-codex-ui-review` to verify the generated files and global Codex copy.

## Standalone code review

From the root of a trusted, persistent clone, link the coordinator and its 18 specialists.
The coordinator can read role definitions from the Codex directory when it cannot select
agents by name. Keep the TOML links even on a Claude Code machine for that fallback.

```bash
mkdir -p "${CODEX_HOME:-$HOME/.codex}/agents" "$HOME/.claude/agents"
ln -s "$PWD"/.codex/agents/code-reviewer.toml "$PWD"/.codex/agents/review-*.toml "${CODEX_HOME:-$HOME/.codex}/agents/"
ln -s "$PWD"/.claude/agents/code-reviewer.md "$PWD"/.claude/agents/review-*.md "$HOME/.claude/agents/"
```

In a new session, ask `code-reviewer` to review the repository and specify the Git range.

## Maintenance

Create and edit skills in this repository. The installed paths are symlinks, so every client reads the repository files directly.

After pulling the migration to generated skills, run `scripts/link-skills --migrate-only` once per checkout to update installed links. For codebase skills, edit `templates/` or `variants/`, run `scripts/build-skills` and commit the generated changes alongside the sources.

For top-level skills, use the following workflow.

```bash
git pull --ff-only
$EDITOR <skill-directory>/SKILL.md
git add <skill-directory>
git commit
git push
```

On another machine, `git pull --ff-only` updates the active skills immediately. Run `scripts/link-skills` again after adding a skill; existing correct links are left unchanged.

Keep client-neutral instructions in `SKILL.md`. Client-specific metadata can remain in optional files such as `agents/openai.yaml`; clients that do not use those files ignore them.

The open Agent Skills specification defines the portable core: YAML frontmatter with `name` and `description`, followed by Markdown instructions, with optional `scripts`, `references`, and `assets` directories.

## Workspace notes

Run `python3.13 scripts/install-notes codex claude` from a persistent checkout. Select either client individually for a cloud image. The installer creates a hook environment, links both skills, and merges missing hooks into the client profile. Existing skill copies move to a backup directory in the client profile. Restart the client and trust the hooks if prompted.

Provide the selected client's authentication, `TYPESAFE_API_KEY` (or the macOS Keychain entry), and `ste-lint` on PATH. With access to ContextHealth/workspace, install the linter using `uv tool install "git+https://github.com/ContextHealth/workspace#subdirectory=linters/ste100"`. Codex uses its catalog default unless you set `NOTES_CODEX_MODEL`. Jev receives note text for review and recent conversation context for retrieval.

Before compaction the writer proposes zero or more notes. Jev reviews candidates and compares survivors with repository notes. Only selected text reaches an isolated rewrite call. The hook validates and publishes accepted Markdown under `notes/`. A temporary recovery journal under `$XDG_STATE_HOME/workspace-notes` (default `~/.local/state/workspace-notes`) lets the next run finish an interrupted publication. Prompt submission supplies relevant entries inline once per compaction window.

Use `$prune-notes` for full cleanup. From the target repository, preview with `/path/to/skills/hooks/.venv/bin/python /path/to/skills/hooks/prune_notes.py --client codex --dry-run` or invoke the skill and request a preview. Full pruning can compare every pair of retained notes. Preview runs model calls without editing files. No scheduled workflow is required.

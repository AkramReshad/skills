---
name: prune-notes
description: Manually prune or consolidate the current repository's entire notes/ collection with Jev. Use on explicit requests for bulk cleanup or a preview.
---

Run from the repository root. Resolve this skill directory through symlinks and use its sibling hooks directory.

Run `<hooks>/.venv/bin/python <hooks>/prune_notes.py --client codex` (use `claude` in Claude Code). Add `--dry-run` for a preview. The command only edits notes. Report its results and follow repository rules for publishing changes.

Jev makes all admission and consolidation decisions. Do not scan the codebase, manually second-guess decisions, or substitute another model if the command fails.

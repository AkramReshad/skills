import io
import json
import os
import runpy
import shlex
from pathlib import Path
import tempfile
import unittest
from unittest.mock import Mock, patch

import load_relevant_notes as retrieval
import note_pass as notes


def draft(name, content):
    return {"filename": name, "content": content}


class NotesTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.enterContext(patch.dict(os.environ, {"XDG_STATE_HOME": tmp.name}))
        self.folder = self.root / "notes"
        self.folder.mkdir()
        self.client = Mock()
        self.key = self.enterContext(patch.object(notes, "typesafe_api_key", return_value="key"))
        self.ask = self.enterContext(patch.object(notes, "ask_jev"))
        self.finish = self.enterContext(patch.object(notes, "finish_note", side_effect=lambda c, d, n, text, s: text))

    def decisions(self, *batches):
        self.ask.side_effect = [
            {str(i): {"type": "choice", "choice": action} for i, action in enumerate(batch.split())}
            for batch in batches
        ]

    def test_empty_and_discard(self):
        notes.review(self.client, self.root, [])
        self.key.assert_not_called()
        self.decisions("discard")
        notes.review(self.client, self.root, [draft("a.md", "temporary")])
        self.finish.assert_not_called()
        self.assertEqual(notes.snapshot(self.folder), {})

    def test_review_only_receives_notes(self):
        self.client.generate.return_value = {"notes": [draft("a.md", "lesson")]}
        self.decisions("keep")
        notes.run_note_pass(self.client, self.root, [{"text": "transcript-only"}], Mock())
        self.assertNotIn("transcript-only", str(self.ask.call_args))
        self.assertEqual(notes.snapshot(self.folder), {"a.md": "lesson"})

    def test_collision_and_same_session_duplicate(self):
        (self.folder / "a.md").write_text("old")
        self.decisions("keep keep", "separate", "separate duplicate")
        notes.review(self.client, self.root, [draft("a.md", "new"), draft("b.md", "copy")])
        self.assertEqual(notes.snapshot(self.folder), {"a.md": "old", "a_2.md": "new"})

    def test_only_selected_notes_reach_rewrite(self):
        for name in ("merge", "supersedes", "separate", "obsolete"):
            (self.folder / f"{name}.md").write_text(name)
        self.decisions("rewrite", "merge obsolete separate supersedes")
        notes.review(self.client, self.root, [draft("result.md", "new")])
        self.assertEqual(self.finish.call_args.args[-1], ["new", "merge"])
        self.assertEqual(notes.snapshot(self.folder), {"result.md": "new", "separate.md": "separate"})

    def test_bulk_preview_and_apply(self):
        for name in ("a", "b", "c"):
            (self.folder / f"{name}.md").write_text(name)
        self.decisions("discard keep keep", "duplicate", "discard keep keep", "duplicate")
        preview = notes.review(self.client, self.root, dry_run=True)
        self.assertEqual(len(notes.snapshot(self.folder)), 3)
        self.assertEqual(preview, notes.review(self.client, self.root))
        self.assertEqual(notes.snapshot(self.folder), {"b.md": "b"})

    def test_incomplete_review_never_publishes(self):
        (self.folder / "a.md").write_text("original")
        self.decisions("keep keep", "supersedes", "invalid")
        with self.assertRaises(ValueError):
            notes.review(self.client, self.root, [draft("first.md", "1"), draft("second.md", "2")])
        self.assertEqual(notes.snapshot(self.folder), {"a.md": "original"})

    def test_stale_snapshot(self):
        (self.folder / "a.md").write_text("changed")
        with self.assertRaises(RuntimeError):
            notes.publish(self.folder, {"a.md": "original"}, {})
        self.assertEqual(notes.snapshot(self.folder), {"a.md": "changed"})

    def test_recovery_after_interrupted_merge(self):
        (self.folder / "old.md").write_text("old")
        before = notes.snapshot(self.folder)
        after = {"new.md": "merged"}
        unlink = Path.unlink

        def interrupt(path, **kwargs):
            if path.name == "old.md":
                raise InterruptedError
            unlink(path, **kwargs)

        with patch.object(Path, "unlink", interrupt), self.assertRaises(InterruptedError):
            notes.publish(self.folder, before, after)
        self.assertTrue(notes.journal_path(self.folder).exists())
        with notes.note_lock(self.folder):
            self.assertEqual(notes.snapshot(self.folder), after)
        self.assertFalse(notes.journal_path(self.folder).exists())

    def test_upgrade_preserves_profile(self):
        script = Path(__file__).resolve().parents[1] / "scripts/install-notes"
        install = runpy.run_path(str(script))["install"]
        old = self.root / "skills/workspace-notes"
        old.mkdir(parents=True)
        (old / "custom").write_text("keep")
        config = self.root / "hooks.json"
        config.write_text('{"custom": true}')
        with patch.dict(os.environ, {"CODEX_HOME": str(self.root)}):
            install("codex")
            install("codex")
        self.assertTrue(old.is_symlink())
        self.assertEqual(next(self.root.glob("notes-backup-*/workspace-notes/custom")).read_text(), "keep")
        settings = json.loads(config.read_text())
        self.assertTrue(settings["custom"])
        self.assertEqual(len(settings["hooks"]["PreCompact"]), 1)

    def test_upgrade_legacy_claude_hooks(self):
        hooks = Path(__file__).resolve().parent
        install = runpy.run_path(str(hooks.parent / "scripts/install-notes"))["install"]
        config = self.root / ".claude/settings.json"
        config.parent.mkdir()
        legacy = json.loads((hooks / "claude_hooks.json").read_text())
        custom = {"type": "command", "command": "echo pre_compact_notes.py"}
        legacy["hooks"]["PreCompact"][0]["hooks"].append(custom)
        config.write_text(json.dumps(legacy))
        with patch.dict(os.environ, {"HOME": str(self.root)}):
            install("claude")
            install("claude")
        updated = json.loads(config.read_text())["hooks"]
        self.assertEqual(updated["PreCompact"][0]["hooks"][1], custom)
        for groups in updated.values():
            self.assertEqual(len(groups), 1)
            args = shlex.split(groups[0]["hooks"][0]["command"])
            self.assertEqual(Path(args[1]).parent, hooks)

    def test_invalid_path(self):
        self.client.generate.return_value = {"notes": [draft("../a.md", "lesson")]}
        with self.assertRaises(ValueError):
            notes.generate(self.client, "write", [])

    def test_inline_retrieval(self):
        (self.folder / "a.md").write_text("lesson")
        event = {"hook_event_name": "UserPromptSubmit", "cwd": str(self.root),
                 "session_id": "test", "prompt": "task", "transcript_path": str(self.root / "missing")}
        output = io.StringIO()
        stdin = io.StringIO(json.dumps(event))
        with patch("sys.stdin", stdin), patch("sys.stdout", output), \
             patch.object(retrieval, "state_path", return_value=self.root / "state"), \
             patch.object(retrieval, "typesafe_api_key"), \
             patch.object(retrieval, "typesafe_request", side_effect=lambda messages, items, key: (items, [])):
            retrieval.main(self.client, Mock())
            stdin.seek(0)
            retrieval.main(self.client, Mock())
        first, second = map(json.loads, output.getvalue().splitlines())
        self.assertIn("lesson", first["hookSpecificOutput"]["additionalContext"])
        self.assertNotIn("hookSpecificOutput", second)

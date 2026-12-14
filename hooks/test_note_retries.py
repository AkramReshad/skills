import io
import json
from pathlib import Path
import socket
import ssl
import tempfile
import unittest
from unittest.mock import Mock, call, patch
from urllib.error import HTTPError, URLError

import load_relevant_notes as retrieval
import note_pass
import pre_compact_notes
import note_relevance as jev


def response(answer):
    return io.BytesIO(json.dumps({"answers": answer}).encode())


def error(code):
    return HTTPError(jev.API_URL, code, "unavailable", {}, None)


class RetryTests(unittest.TestCase):
    def setUp(self):
        self.open = self.enterContext(patch.object(jev.urllib.request, "urlopen"))
        self.sleep = self.enterContext(patch.object(jev.time, "sleep"))
        self.enterContext(patch.object(jev.random, "uniform", return_value=1.1))
        self.enterContext(patch.object(jev, "NOTE_BATCH_SIZE", 1))
        self.enterContext(patch.object(note_pass, "NOTE_BATCH_SIZE", 1))
        self.enterContext(patch.object(note_pass, "typesafe_api_key", return_value="test"))
        tmp = self.enterContext(tempfile.TemporaryDirectory())
        self.root = Path(tmp)
        self.enterContext(patch.dict("os.environ", XDG_STATE_HOME=tmp))
        self.folder = self.root / "notes"
        self.folder.mkdir()

    def test_retryable_errors(self):
        for exc in [error(n) for n in (429, 500, 502, 503, 504, 529)] + [
            ConnectionResetError(), URLError(TimeoutError()), URLError(socket.gaierror(socket.EAI_AGAIN, "retry")),
            jev.IncompleteRead(b"partial")
        ]:
            with self.subTest(error=exc):
                self.sleep.reset_mock()
                self.open.side_effect = [exc, error(529), response({"ok": True})]
                self.assertEqual(jev.ask_jev({}, {}, "test"), {"ok": True})
                self.assertEqual(self.sleep.call_args_list, [call(1.1), call(2.2)])

    def test_permanent_errors(self):
        for exc in (error(401), error(400), URLError(ssl.SSLCertVerificationError()), ValueError()):
            self.open.side_effect = exc
            with self.assertRaises(type(exc)):
                jev.ask_jev({}, {}, "test")
        self.sleep.assert_not_called()

    def test_retrieval_only_retries_missing_batch_and_continues(self):
        for name in "abc":
            (self.folder / f"{name}.md").write_text(name)
        answer = {"note_0": {"type": "noul", "noul": 1}}
        self.open.side_effect = [response(answer), error(529), error(529), error(529), response(answer)]
        event = {"hook_event_name": "UserPromptSubmit", "cwd": str(self.root),
                 "session_id": "test", "prompt": "task", "transcript_path": str(self.root / "missing")}
        output = io.StringIO()
        activity = Mock()
        state = self.root / "included"
        with patch("sys.stdin", io.StringIO(json.dumps(event))), patch("sys.stdout", output), \
             patch.object(retrieval, "state_path", return_value=state), patch.object(retrieval, "typesafe_api_key", return_value="test"):
            retrieval.main(Mock(), activity)
        result = json.loads(output.getvalue())
        self.assertTrue(result["continue"])
        self.assertNotIn("systemMessage", result)
        self.assertEqual(jev.included_notes(state), {"a.md", "c.md"})
        self.assertEqual(activity.finish.call_args.kwargs["failed_batches"][0]["offset"], 1)
        sent = [json.loads(c.args[0].data)["questions"]["note_0"]["instructions"]["note"] for c in self.open.call_args_list]
        self.assertEqual(sent, list("abbbc"))

    def test_exhausted_compaction_is_silent_and_logged_as_partial(self):
        self.open.side_effect = [error(529), error(529), error(529)]
        transcript = self.root / "transcript"
        transcript.touch()
        event = {"hook_event_name": "PreCompact", "cwd": str(self.root), "transcript_path": str(transcript)}
        client, activity = Mock(), Mock()
        client.conversation_from_transcript.return_value = [{"text": "task"}]
        client.generate.return_value = {"notes": [{"filename": "a.md", "content": "lesson"}]}
        output = io.StringIO()
        with patch("sys.stdin", io.StringIO(json.dumps(event))), patch("sys.stdout", output):
            pre_compact_notes.main(client, activity)
        self.assertEqual(json.loads(output.getvalue()), {"continue": True})
        self.assertEqual(activity.finish.call_args.args, ("partial",))
        self.assertEqual(activity.finish.call_args.kwargs["reason"], "batch_failure")
        self.assertEqual(activity.finish.call_args.kwargs["failed_batches"][0]["phase"], "quality")
        self.assertEqual(note_pass.snapshot(self.folder), {})

    def test_exhausted_pruning_preserves_unreviewed_notes(self):
        for name in "abc":
            (self.folder / f"{name}.md").write_text(name)
        discard = {"0": {"type": "choice", "choice": "discard"}}
        self.open.side_effect = [response(discard), error(503), error(503), error(503), response(discard)]
        result = note_pass.review(Mock(), self.root)
        self.assertEqual(result["deleted_notes"], ["a.md", "c.md"])
        self.assertEqual(note_pass.snapshot(self.folder), {"b.md": "b"})

    def test_partial_comparison_never_deletes_existing_notes(self):
        for name in "ab":
            (self.folder / f"{name}.md").write_text(name)
        self.open.side_effect = [
            response({"0": {"type": "choice", "choice": "keep"}}),
            response({"0": {"type": "choice", "choice": "supersedes"}}),
            TimeoutError(), TimeoutError(), TimeoutError(),
        ]
        result = note_pass.review(Mock(), self.root, [{"filename": "c.md", "content": "c"}])
        self.assertEqual(result["failed_batches"][0]["phase"], "comparison")
        self.assertEqual(note_pass.snapshot(self.folder), {"a.md": "a", "b.md": "b"})

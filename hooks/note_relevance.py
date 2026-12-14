import errno
from http.client import IncompleteRead
import json
import os
import pwd
import random
import socket
import ssl
import subprocess
import time
import urllib.error
import urllib.request

import certifi


API_URL = "https://api.typesafe.ai/v1/systemone"
RELEVANCE_CUTOFF = 0.9
NOTE_BATCH_SIZE = 100


def included_notes(path):
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        return set()
    if not isinstance(value, list) or not all(isinstance(item, str) for item in value):
        raise RuntimeError("Invalid included-note state")
    return set(value)


def save_included_notes(path, names):
    path.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    temporary = path.with_suffix(".tmp")
    temporary.write_text(json.dumps(sorted(names)), encoding="utf-8")
    temporary.replace(path)


def typesafe_api_key():
    key = os.environ.get("TYPESAFE_API_KEY")
    if key:
        return key
    account = pwd.getpwuid(os.getuid()).pw_name
    result = subprocess.run(
        ["security", "find-generic-password", "-a", account, "-s", "TYPESAFE_API_KEY", "-w"],
        text=True,
        capture_output=True,
        timeout=30,
        check=False,
    )
    if result.returncode != 0 or not result.stdout.strip():
        raise RuntimeError("TYPESAFE_API_KEY is unavailable from macOS Keychain")
    return result.stdout.strip()


def typesafe_batch(messages, notes, api_key, deadline):
    questions = {
        f"note_{index}": {
            "type": "noul",
            "instructions": {
                "question": "Would including this note give the assistant useful context for answering the final user message in `state.messages`?",
                "note": content,
            },
        }
        for index, (_path, content) in enumerate(notes)
    }
    answers = ask_jev({"messages": messages}, questions, api_key, deadline=deadline)
    relevant = []
    for index, note in enumerate(notes):
        answer = answers.get(f"note_{index}")
        if not isinstance(answer, dict) or answer.get("type") != "noul":
            raise RuntimeError(f"TypeSafe returned no Noul answer for note_{index}")
        probability = answer.get("noul")
        if not isinstance(probability, (int, float)) or isinstance(probability, bool):
            raise RuntimeError(f"TypeSafe returned an invalid Noul answer for note_{index}")
        if probability >= RELEVANCE_CUTOFF:
            relevant.append(note)
    return relevant


class JevUnavailable(RuntimeError):
    pass


def typesafe_request(messages, notes, api_key):
    deadline = time.monotonic() + 105
    relevant, failures = [], []
    for start in range(0, len(notes), NOTE_BATCH_SIZE):
        batch = notes[start:start + NOTE_BATCH_SIZE]
        try:
            relevant.extend(typesafe_batch(messages, batch, api_key, deadline))
        except JevUnavailable as exc:
            failures.append({"offset": start, "error": str(exc)})
    return relevant, failures


def transient_error(exc):
    if isinstance(exc, urllib.error.HTTPError):
        return exc.code in {429, 500, 502, 503, 504, 529}
    if isinstance(exc, urllib.error.URLError):
        exc = exc.reason
    return (isinstance(exc, (ConnectionError, TimeoutError, IncompleteRead, ssl.SSLEOFError))
            or isinstance(exc, socket.gaierror) and exc.errno == socket.EAI_AGAIN
            or isinstance(exc, OSError) and exc.errno in {errno.ENETUNREACH, errno.EHOSTUNREACH, errno.ENETDOWN})


def ask_jev(state, questions, api_key, *, deadline=None):
    body = json.dumps(
        {"model": "jev-latest", "state": state, "questions": questions}
    ).encode("utf-8")
    request = urllib.request.Request(
        API_URL,
        data=body,
        headers={"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"},
        method="POST",
    )
    context = ssl.create_default_context(cafile=certifi.where())
    for attempt in range(3):
        remaining = deadline - time.monotonic() if deadline is not None else 120
        if remaining <= 0:
            raise JevUnavailable("Jev retrieval deadline reached")
        try:
            with urllib.request.urlopen(request, timeout=min(30, remaining), context=context) as response:
                result = json.load(response)
            break
        except (OSError, IncompleteRead) as exc:
            if not transient_error(exc):
                raise
            if isinstance(exc, urllib.error.HTTPError):
                exc.close()
            if attempt == 2:
                raise JevUnavailable(f"Jev failed after 3 attempts: {exc}") from exc
            delay = (2 ** attempt) * random.uniform(0.8, 1.2)
            if deadline is not None and time.monotonic() + delay >= deadline:
                raise JevUnavailable("Jev retrieval deadline reached") from exc
            time.sleep(delay)
    answers = result.get("answers")
    if not isinstance(answers, dict):
        raise RuntimeError("TypeSafe returned no answers")
    return answers

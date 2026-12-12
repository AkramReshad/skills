#!/usr/bin/env python3
"""Run ste-lint on note files, ignoring any `exclude` patterns of the workspace config."""

import re
import shutil
import subprocess
import sys
import tempfile
import tomllib
from pathlib import Path

FALLBACK_CONFIG = Path.home() / "src/Context_health/ste-lint.toml"


def technical_terms(workspace):
    for config in (workspace / "ste-lint.toml", FALLBACK_CONFIG):
        if config.is_file():
            return tomllib.loads(config.read_text(encoding="utf-8")).get("technical_terms", [])
    return []


def main(paths):
    if not paths:
        print("usage: ste_lint_notes.py NOTE.md [NOTE.md ...]", file=sys.stderr)
        return 2
    if shutil.which("ste-lint") is None:
        print("ste-lint is not installed", file=sys.stderr)
        return 2
    workspace = Path.cwd()
    terms = ", ".join('"' + re.sub(r'(["\\])', r"\\\1", term) + '"' for term in technical_terms(workspace))
    with tempfile.TemporaryDirectory() as scratch:
        scratch = Path(scratch)
        (scratch / "ste-lint.toml").write_text(f"exclude = []\ntechnical_terms = [{terms}]\n", encoding="utf-8")
        names = []
        for index, path in enumerate(paths):
            name = f"{index}_{Path(path).name}"
            shutil.copy(path, scratch / name)
            names.append(name)
        result = subprocess.run(["ste-lint", *names], cwd=scratch, capture_output=True, text=True)
    output = result.stdout
    for index, path in enumerate(paths):
        output = output.replace(f"{index}_{Path(path).name}:", f"{path}:")
    sys.stdout.write(output)
    sys.stderr.write(result.stderr)
    return result.returncode


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

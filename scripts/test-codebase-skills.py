"""Exercise the compiler and installer against temporary copies of the skill sources."""

import os
import re
import shutil
import subprocess
import tempfile
import tomllib
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class SkillTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name).resolve()
        for folder in ("variants", "templates"):
            shutil.copytree(ROOT / folder, self.root / folder)
        self.scripts = self.root / "scripts"
        self.scripts.mkdir()
        for script in ("build-skills", "link-skills"):
            shutil.copy2(ROOT / "scripts" / script, self.scripts)
        self.output = self.root / "generated"

    def build(self, *args, error=None):
        result = subprocess.run(
            [self.scripts / "build-skills", *args], text=True, capture_output=True,
            env={**os.environ, "CODEX_HOME": str(self.root / "codex-home")},
        )
        if error:
            self.assertNotEqual(result.returncode, 0)
            self.assertIn(error, result.stderr)
        else:
            self.assertEqual(result.returncode, 0, result.stderr)

    def test_install_standalone_ui_review(self):
        self.build()
        agent = self.root / "codex-home/agents/ui-review.toml"
        agent.parent.mkdir(parents=True)
        agent.symlink_to(self.root / ".codex/agents/ui-review.toml")
        install = "--install-codex-ui-review"
        self.build(install)
        self.assertFalse(agent.is_symlink())
        prompt = (self.root / "templates/ui-review/prompt.md").read_text()
        self.assertEqual(tomllib.loads(agent.read_text())["developer_instructions"], prompt)
        agent.write_text(agent.read_text() + "# stale\n")
        self.build("--check", install, error=f"scripts/build-skills {install}")
        self.build(install)
        self.build("--check", install)

    def test_render(self):
        self.build()
        self.build("--check")
        for source in (self.root / "variants").iterdir():
            if not source.is_dir():
                continue
            skill = self.output / source.name
            self.assertTrue((skill / "SKILL.md").is_file())
            for path in skill.rglob("*.md"):
                text = path.read_text()
                self.assertNotIn("variant-prompts.md", text)
                self.assertNotIn("- - ", text)
                for link in re.findall(r"\]\(([^)]+)\)", text):
                    if not link.startswith(("http:", "https:", "#")):
                        self.assertTrue((path.parent / link.split("#")[0]).exists(), link)
        deep = self.output / "deepen-codebase-workflow"
        self.assertIn("4. Mark the candidate", (deep / "SKILL.md").read_text())
        self.assertNotIn("[COMMAND_OR_METHOD]", (deep / "references/agent-prompts.md").read_text())
        secure = self.output / "secure-codebase-workflow"
        self.assertIn("Required adversarial invariant verification:", (secure / "references/agent-prompts.md").read_text())
        manifest = (secure / "references/manifest-template.md").read_text()
        self.assertIn("- asset, security invariant, adverse condition", manifest)
        self.assertIn("adversarial invariant verification method and expected observable result", manifest)
        discovery = self.output / "improve-codebase-security"
        question = "What must remain true about this system, even when someone deliberately tries to make it false?"
        for path in (secure / "SKILL.md", discovery / "SKILL.md", secure / "references/agent-prompts.md"):
            self.assertIn(question, path.read_text())
        guidance = (discovery / "SECURITY.md").read_text()
        self.assertEqual(re.findall(r"^\| (A\d{2}) ", guidance, re.M), [f"A{i:02}" for i in range(1, 11)])
        self.assertIn("**Authority test**", guidance)
        self.assertIn("**availability test**", guidance)
        performance = self.output / "improve-codebase-performance/SKILL.md"
        self.assertNotIn("**Naming ", performance.read_text())

    def test_reject_invalid_values(self):
        path = self.root / "variants/secure-codebase-workflow/values.yaml"
        original = path.read_text()
        for change, error in [
            (original.replace("decision_area:", "typo:"), "missing ['decision_area']"),
            (original.replace("improve-codebase-security", "improve-codebase-typo"), "invalid discovery_skill"),
            (original + "extra: value\n", "unknown ['extra']"),
            (original + "decision_area: duplicate\n", "duplicate key"),
            (original.replace("  security\n", "  <<unresolved>>\n"), "unresolved"),
        ]:
            with self.subTest(error=error):
                path.write_text(change)
                self.build(error=error)
                self.assertFalse(self.output.exists())

    def test_front_matter(self):
        intro = self.root / "variants/secure-codebase-workflow/intro.md"
        original = intro.read_text()
        intro.write_text(original.replace("---", "--", 1))
        self.build(error="invalid front matter")
        intro.write_text(original.replace("description:", "other:"))
        self.build(error="missing description")

    def test_check_is_read_only(self):
        self.build()
        changed = self.output / "secure-codebase-workflow/SKILL.md"
        changed.write_text("stale")
        extra = self.output / "extra.md"
        extra.touch()
        self.build("--check", error="extra.md")
        self.assertEqual(changed.read_text(), "stale")
        extra.unlink()
        self.build("--check", error="secure-codebase-workflow/SKILL.md")
        self.build()
        self.build("--check")

    def test_reject_symlinks(self):
        self.build()
        outside = self.root / "outside"
        outside.write_text("unchanged")
        for tree in ("variants", "generated"):
            path = self.root / tree / "secure-codebase-workflow/agents/openai.yaml"
            original = path.read_bytes()
            path.unlink()
            path.symlink_to(outside)
            self.build(error="Unexpected symlink")
            self.assertEqual(outside.read_text(), "unchanged")
            path.unlink()
            path.write_bytes(original)

        self.output.rename(self.root / "outside-tree")
        self.output.symlink_to(self.root / "outside-tree")
        self.build(error="Unexpected symlink")

    def test_link_migration(self):
        self.build()
        regular = self.root / "regular"
        regular.mkdir()
        (regular / "SKILL.md").touch()
        links = self.root / "client/skills"
        links.mkdir(parents=True)
        name = "secure-codebase-workflow"
        (self.root / name).mkdir()
        (links / name).symlink_to(self.root / name)
        retired = links / "codebase-workflow"
        retired.symlink_to(self.root / retired.name)
        foreign = links / "improve-codebase"
        foreign.symlink_to(self.root / "elsewhere")
        for flags in [("--dry-run", "--migrate-only"), ("--migrate-only",), (), ()]:
            result = subprocess.run(
                [self.scripts / "link-skills", "codex", *flags], text=True,
                env=dict(os.environ, CODEX_HOME=str(links.parent)), capture_output=True,
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(foreign.readlink(), self.root / "elsewhere")
            dry = "--dry-run" in flags
            self.assertEqual(retired.is_symlink(), dry)
            self.assertEqual((links / name).readlink(), (self.root if dry else self.output) / name)
            self.assertEqual((links / "improve-codebase-security").is_symlink(), not flags)
            self.assertEqual((links / "regular").is_symlink(), not flags)

    def test_link_gemini_target(self):
        self.build()
        home = self.root / "home"
        home.mkdir()
        base_env = {k: v for k, v in os.environ.items() if k not in ("CODEX_HOME", "GEMINI_HOME")}
        base_env["HOME"] = str(home)

        default_result = subprocess.run(
            [self.scripts / "link-skills"],
            text=True,
            env=base_env,
            capture_output=True,
        )
        self.assertEqual(default_result.returncode, 0, default_result.stderr)
        self.assertEqual(
            (home / ".gemini/config/skills/secure-codebase-workflow").readlink(),
            self.output / "secure-codebase-workflow",
        )

        custom_gemini = self.root / "custom-gemini"
        custom_result = subprocess.run(
            [self.scripts / "link-skills", "gemini"],
            text=True,
            env={**base_env, "GEMINI_HOME": str(custom_gemini)},
            capture_output=True,
        )
        self.assertEqual(custom_result.returncode, 0, custom_result.stderr)
        self.assertEqual(
            (custom_gemini / "config/skills/secure-codebase-workflow").readlink(),
            self.output / "secure-codebase-workflow",
        )


if __name__ == "__main__":
    unittest.main()

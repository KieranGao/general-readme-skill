import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from install import install as installer


class InstallTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.project = Path(temp.name) / "target project"
        self.project.mkdir()
        self.skills = self.project / ".agents" / "skills"

    def test_cli_from_another_directory(self):
        subprocess.run([sys.executable, installer.__file__, str(self.project)],
                       cwd=self.project, capture_output=True, check=True)
        for name, script in (("readme-write", "check_readme.py"),
                             ("readme-update", "git_readme_delta.py")):
            target = self.skills / name
            self.assertIn(f"name: {name}\n", (target / "SKILL.md").read_text(encoding="utf-8"))
            self.assertTrue(list((target / "references").glob("*.md")))
            self.assertFalse(list(target.rglob("__pycache__")))
            subprocess.run([sys.executable, str(target / "scripts" / script), "--help"],
                           cwd=self.project, capture_output=True, check=True)

    def test_conflict_in_second_skill_prevents_partial_install(self):
        existing = self.skills / "readme-update"
        existing.mkdir(parents=True)
        local = existing / "SKILL.md"
        local.write_text("custom")
        with self.assertRaises(FileExistsError):
            installer.install(self.project)
        self.assertEqual(local.read_text(), "custom")
        self.assertFalse((self.skills / "readme-write").exists())

    def test_copy_failure_rolls_back_both_skills(self):
        other = self.skills / "other"
        other.mkdir(parents=True)
        with patch.object(installer, "SKILLS", {**installer.SKILLS, "readme-update": self.project}):
            with self.assertRaises(FileNotFoundError):
                installer.install(self.project)
        self.assertEqual(list(self.skills.iterdir()), [other])

    def test_missing_project(self):
        with self.assertRaises(NotADirectoryError):
            installer.install(self.project / "missing")

    def test_redirected_skills_directory(self):
        try:
            self.skills.parent.symlink_to(self.project, target_is_directory=True)
        except OSError as error:
            self.skipTest(str(error))
        with self.assertRaises(OSError):
            installer.install(self.project)
        self.assertFalse((self.project / "skills").exists())

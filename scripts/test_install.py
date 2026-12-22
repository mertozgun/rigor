#!/usr/bin/env python3
"""install.sh, run against copies of this clone in a throwaway home."""
import os
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


class InstallTests(unittest.TestCase):
    def setUp(self):
        scratch = tempfile.TemporaryDirectory()
        self.addCleanup(scratch.cleanup)
        self.base = Path(scratch.name).resolve()
        self.home = self.base / "home"
        self.dirs = [self.home / ".claude/skills", self.home / ".agents/skills"]
        self.clone = self.copy("clone with 'quotes' and $dollar")
        self.shipped = {p.parent.name for p in self.clone.glob("skills/*/SKILL.md")}

    def copy(self, name):
        return Path(shutil.copytree(ROOT, self.base / name, ignore=shutil.ignore_patterns(".git", "__pycache__")))

    def install(self, clone=None, *args):
        result = subprocess.run([str((clone or self.clone) / "install.sh"), *args],
                                env={**os.environ, "HOME": str(self.home)}, text=True, capture_output=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        return result

    def names(self):
        return [{p.name for p in d.iterdir()} for d in self.dirs]

    def test_install_rerun_and_uninstall_leave_other_skills_alone(self):
        (self.dirs[0] / "mine").mkdir(parents=True)
        self.install()
        self.install()
        self.assertEqual(self.names(), [self.shipped | {"mine"}, self.shipped])
        for d in self.dirs:
            self.assertEqual((d / "rigor").resolve(), self.clone / "skills/rigor")
        self.install(None, "--uninstall")
        self.assertEqual(self.names(), [{"mine"}, set()])

    def test_a_skill_of_yours_with_the_same_name_is_kept(self):
        own = self.dirs[0] / "arena"
        own.mkdir(parents=True)
        (own / "SKILL.md").write_text("mine\n")
        self.assertIn("skipped", self.install().stderr)
        self.assertEqual((own / "SKILL.md").read_text(), "mine\n")
        self.assertTrue((self.dirs[1] / "arena").is_symlink())

    def test_a_second_clone_takes_over_and_retires_what_it_does_not_ship(self):
        old = self.copy("old")
        (old / "skills/retired").mkdir()
        (old / "skills/retired/SKILL.md").write_text("---\nname: retired\n---\n")
        self.install(old)
        self.assertIn("retired", self.names()[0])
        self.install()
        self.assertEqual(self.names(), [self.shipped, self.shipped])
        self.assertEqual((self.dirs[0] / "rigor").resolve(), self.clone / "skills/rigor")

    def test_a_moved_clone_is_repaired(self):
        self.install()
        moved = self.base / "moved"
        self.clone.rename(moved)
        self.install(moved)
        self.assertEqual((self.dirs[1] / "rigor").resolve(), moved / "skills/rigor")


if __name__ == "__main__":
    unittest.main()

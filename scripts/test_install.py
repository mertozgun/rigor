import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest


ROOT = Path(__file__).resolve().parent.parent


class InstallTests(unittest.TestCase):
    def setUp(self):
        self.scratch = tempfile.TemporaryDirectory()
        self.addCleanup(self.scratch.cleanup)
        self.base = Path(self.scratch.name)
        self.clone = self.base / "clone-$rigor_path with 'quotes'"
        shutil.copytree(ROOT, self.clone, ignore=shutil.ignore_patterns(".git", "node_modules", "__pycache__"))
        self.home = self.base / "home"
        self.env = {**os.environ, "HOME": str(self.home), "CODEX_HOME": str(self.home / ".codex")}
        self.env.pop("RIGOR_NESTED", None)
        self.env.pop("rigor_path", None)

    def install(self, *args):
        return subprocess.run([str(self.clone / "install.sh"), *args], env=self.env,
                              text=True, capture_output=True)

    def test_installed_hooks_activate_from_shell_sensitive_path(self):
        installed = self.install()
        self.assertEqual(installed.returncode, 0, installed.stderr)
        for host, path in (("claude", ".claude/settings.json"), ("codex", ".codex/hooks.json")):
            with self.subTest(host=host):
                config = json.loads((self.home / path).read_text())
                command = config["hooks"]["UserPromptSubmit"][0]["hooks"][0]["command"]
                result = subprocess.run(["bash", "-c", command], env=self.env, text=True,
                                        capture_output=True, input=json.dumps({
                                            "hook_event_name": "UserPromptSubmit",
                                            "session_id": host, "prompt": "$rigor audit"}))
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertIn("rigor is on", result.stdout, result.stderr)
                self.assertTrue((self.home / ".rigor/sessions" / host).is_file())

    def test_invalid_hook_groups_fail_before_installing_anything(self):
        config = self.home / ".codex/hooks.json"
        config.parent.mkdir(parents=True)
        for groups in (None, {}, [None], [{"hooks": None}], [{"hooks": [None]}]):
            with self.subTest(groups=groups):
                original = json.dumps({"hooks": {"UserPromptSubmit": groups}})
                config.write_text(original)
                result = self.install()
                self.assertNotEqual(result.returncode, 0, result.stdout)
                self.assertIn("hooks.py:", result.stderr)
                self.assertEqual(config.read_text(), original)
                self.assertFalse((self.home / ".agents/skills").exists())

    def test_removed_agents_are_reconciled_without_deleting_foreign_agents(self):
        self.check_removed_agent()

    def test_uninstall_removes_agents_absent_from_current_sources(self):
        self.check_removed_agent("--uninstall")

    def test_uninstall_removes_what_it_can_and_reports_a_broken_config(self):
        result = self.install()
        self.assertEqual(result.returncode, 0, result.stderr)
        config = self.home / ".codex/hooks.json"
        original = '{"hooks":{"UserPromptSubmit":null}}'
        config.write_text(original)
        result = self.install("--uninstall")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("hooks.py:", result.stderr)
        self.assertEqual(config.read_text(), original)
        self.assertFalse((self.home / ".agents/skills/rigor").exists())
        self.assertNotIn("mode-hook.py", (self.home / ".claude/settings.json").read_text())

    def test_upgrade_keeps_an_existing_hook_command_byte_identical(self):
        # Codex trusts a hook by a hash of its command, so rewriting an installed entry silently
        # turns rigor off in Codex until the user re-trusts it.
        script = "/Users/example/.local/share/rigor/skills/rigor/scripts/mode-hook.py"
        entry = {"hooks": [{"type": "command", "command": f'python3 "{script}" || true'}]}
        config = self.home / ".codex/hooks.json"
        config.parent.mkdir(parents=True)
        original = json.dumps({"hooks": {"UserPromptSubmit": [entry], "SessionStart": [entry]}}, indent=2) + "\n"
        config.write_text(original)
        result = subprocess.run(["python3", str(self.clone / "scripts/hooks.py"), "add", str(config), script],
                                text=True, capture_output=True)
        self.assertEqual(result.returncode, 1, result.stderr)
        self.assertEqual(config.read_text(), original)

    def test_upgrade_leaves_a_user_hook_after_rigors_in_place(self):
        # Codex also keys trust by position (event:group:handler), so moving rigor's group breaks it.
        script = "/Users/example/.local/share/rigor/skills/rigor/scripts/mode-hook.py"
        rigor = {"type": "command", "command": f'python3 "{script}" || true'}
        mine = {"type": "command", "command": "echo mine"}
        config = self.home / ".codex/hooks.json"
        config.parent.mkdir(parents=True)
        for groups in ([{"hooks": [rigor]}, {"hooks": [mine]}], [{"hooks": [rigor, mine]}]):
            with self.subTest(groups=groups):
                original = json.dumps({"hooks": {"UserPromptSubmit": [{"hooks": [rigor]}],
                                                  "SessionStart": groups}}, indent=2) + "\n"
                config.write_text(original)
                result = subprocess.run(["python3", str(self.clone / "scripts/hooks.py"), "add", str(config), script],
                                        text=True, capture_output=True)
                self.assertEqual(result.returncode, 1, result.stderr)
                self.assertEqual(config.read_text(), original)

    def test_install_retires_what_another_existing_clone_still_has(self):
        old = self.base / "old clone"
        shutil.copytree(self.clone, old)
        (old / "skills/retired").mkdir()
        (old / "skills/retired/SKILL.md").write_text("---\nname: retired\n---\n")
        (old / "agents").mkdir()
        (old / "agents/retired.md").write_text("old\n")
        subprocess.run([str(old / "install.sh")], env=self.env, check=True, capture_output=True)
        agents = self.home / ".claude/agents"
        agents.mkdir(parents=True, exist_ok=True)
        (agents / "retired.md").symlink_to(old.resolve() / "agents/retired.md")
        mine = self.home / ".claude/skills/mine"
        mine.mkdir()
        result = self.install()
        self.assertEqual(result.returncode, 0, result.stderr)
        shipped = {p.parent.name for p in self.clone.glob("skills/*/SKILL.md")}
        self.assertEqual({p.name for p in (self.home / ".claude/skills").iterdir()}, shipped | {"mine"})
        self.assertEqual({p.name for p in (self.home / ".agents/skills").iterdir()}, shipped)
        self.assertEqual(list(agents.iterdir()), [])

    def test_auto_update_can_be_turned_off_right_after_install(self):
        self.assertEqual(self.install().returncode, 0)
        subprocess.run(["touch", str(self.home / ".rigor/no-auto-update")], check=True, capture_output=True)

    def check_removed_agent(self, *args):
        """Agents installed by an older version, which this clone no longer ships."""
        codex = self.home / ".codex/agents"
        claude = self.home / ".claude/agents"
        codex.mkdir(parents=True)
        claude.mkdir(parents=True)
        (codex / "rigor-agent.toml").write_text("# installed by rigor's install.sh from /old\nname = \"rigor-agent\"\n")
        (codex / "personal.toml").write_text('name = "personal"\n')
        (claude / "rigor-agent.md").symlink_to(self.clone.resolve() / "agents/rigor-agent.md")
        (claude / "personal.md").write_text("mine\n")
        result = self.install(*args)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual([p.name for p in codex.iterdir()], ["personal.toml"])
        self.assertEqual([p.name for p in claude.iterdir()], ["personal.md"])


if __name__ == "__main__":
    unittest.main()

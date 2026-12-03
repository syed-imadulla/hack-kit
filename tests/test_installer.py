"""Tests for bin/hack-kit.js, the npx installer. Skipped if Node.js isn't installed."""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BIN = ROOT / "bin" / "hack-kit.js"
NODE = shutil.which("node")


@unittest.skipUnless(NODE, "Node.js not installed")
class TestInstaller(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.home = Path(self.tmp.name) / "home"
        self.proj = Path(self.tmp.name) / "proj"
        self.home.mkdir()
        self.proj.mkdir()

    def tearDown(self):
        self.tmp.cleanup()

    def run_cli(self, *args):
        env = dict(os.environ, HOME=str(self.home), USERPROFILE=str(self.home))
        return subprocess.run([NODE, str(BIN), *args], cwd=self.proj, env=env, capture_output=True, text=True,
                              stdin=subprocess.DEVNULL, timeout=60)

    def test_antigravity_project(self):
        r = self.run_cli("antigravity")
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertTrue((self.proj / ".agents" / "skills" / "hack-kit" / "SKILL.md").exists())
        self.assertTrue((self.proj / ".agents" / "skills" / "hack-kit" / "scripts" / "next_step.py").exists())

    def test_antigravity_global(self):
        self.run_cli("antigravity", "--global")
        self.assertTrue((self.home / ".gemini" / "config" / "skills" / "hack-kit" / "SKILL.md").exists())

    def test_claude(self):
        self.run_cli("claude")
        self.assertTrue((self.home / ".claude" / "skills" / "hack-kit" / "SKILL.md").exists())

    def test_custom_dir_and_update(self):
        self.run_cli("--dir", str(self.proj / "x"))
        r = self.run_cli("--dir", str(self.proj / "x"))
        self.assertIn("updated", r.stdout)
        self.assertTrue((self.proj / "x" / "hack-kit" / "SKILL.md").exists())

    def test_non_interactive_default_is_this_project(self):
        self.run_cli()
        self.assertTrue((self.proj / ".agents" / "skills" / "hack-kit" / "SKILL.md").exists())

    def test_uninstall(self):
        self.run_cli("antigravity")
        r = self.run_cli("uninstall", "antigravity")
        self.assertIn("Removed", r.stdout)
        self.assertFalse((self.proj / ".agents" / "skills" / "hack-kit").exists())

    def test_installed_copy_matches_portable_skill(self):
        self.run_cli("antigravity")
        dest = self.proj / ".agents" / "skills" / "hack-kit"
        src = ROOT / "portable" / "hack-kit"
        a = sorted(p.relative_to(src).as_posix() for p in src.rglob("*") if p.is_file())
        b = sorted(p.relative_to(dest).as_posix() for p in dest.rglob("*") if p.is_file())
        self.assertEqual(a, b)

    def test_unknown_option_fails_with_help(self):
        r = self.run_cli("nonsense")
        self.assertNotEqual(r.returncode, 0)
        self.assertIn("Usage", r.stdout)

    def test_version_matches_plugin(self):
        r = self.run_cli("--version")
        plugin = json.loads((ROOT / ".claude-plugin" / "plugin.json").read_text())
        self.assertEqual(r.stdout.strip(), plugin["version"])


def run():
    suite = unittest.TestLoader().loadTestsFromTestCase(TestInstaller)
    r = unittest.TextTestRunner(verbosity=0).run(suite)
    print(f"{r.testsRun - len(r.failures) - len(r.errors) - len(r.skipped)} ok, {len(r.skipped)} skipped")
    return r.wasSuccessful()


if __name__ == "__main__":
    sys.exit(0 if run() else 1)

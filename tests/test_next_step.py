"""Tests for scripts/next_step.py, the brain of /hack:go."""
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(ROOT / "scripts"))
from next_step import next_step  # noqa: E402

PHASES = ["start", "decode", "pick", "users", "ideate", "validate", "compete", "stress",
          "improve", "lock", "plan", "verify", "pitch", "ship"]


def state(done=(), path=None, skip=None, extra=""):
    rows = "\n".join(f"| {i} | {p}{' (trial)' if p in ('pick', 'verify') else ''} | {'done' if p in done else 'not started'} | | |"
                     for i, p in enumerate(PHASES, 1))
    prof = ""
    if path:
        prof += f"| Path | {path} |\n"
    if skip:
        prof += f"| Skip phases | {skip} |\n"
    return f"# STATE\n\nSchema version: 2\n\n## Profile\n| Setting | Value |\n|---|---|\n{prof}\n## Phases\n| # | Phase | Status | When | Notes |\n|---|---|---|---|---|\n{rows}\n{extra}"


class TestNextStep(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.d = Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def write(self, name, text):
        p = self.d / name
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text, encoding="utf-8")

    def test_no_project_starts(self):
        r = next_step(self.d / "missing")
        self.assertEqual(r["next"], "/hack:start")
        self.assertTrue(any("research" in a for a in r["alternatives"]))

    def test_full_path_goes_in_order(self):
        self.write("STATE.md", state(done=["start", "decode"]))
        r = next_step(self.d)
        self.assertEqual(r["next"], "/hack:pick")
        self.assertTrue(r["trial"])
        self.assertGreater(r["agent_runs"], 0)

    def test_starter_path_skips_folded_phases(self):
        self.write("STATE.md", state(done=["start", "pick"], path="Starter path (5 commands)"))
        r = next_step(self.d)
        self.assertEqual(r["next"], "/hack:ideate")
        self.assertIn("starter step 3 of 5", r["reason"])

    def test_starter_ideathon_uses_lock(self):
        self.write("STATE.md", state(done=["start", "pick", "ideate"], path="Starter path", skip="plan, verify"))
        self.assertEqual(next_step(self.d)["next"], "/hack:lock")

    def test_profile_skips_are_respected(self):
        self.write("STATE.md", state(done=PHASES[:10], skip="plan, verify"))
        self.assertEqual(next_step(self.d)["next"], "/hack:pitch")

    def test_pending_merge_comes_first(self):
        self.write("STATE.md", state(done=["start"]))
        self.write("ASSUMPTIONS.md", "# A\n\n## Pending from Priya — 14:10\n| # | A |\n|---|---|\n| 1 | x |\n")
        self.assertEqual(next_step(self.d)["next"], "/hack:status --merge")

    def test_demo_check_suggested_before_pitch(self):
        self.write("STATE.md", state(done=PHASES[:12]))
        self.write("PLAN.md", "# PLAN\n")
        r = next_step(self.d)
        self.assertEqual(r["next"], "/hack:pitch")
        self.assertTrue(any("--demo" in a for a in r["alternatives"]))

    def test_all_done_then_retro(self):
        self.write("STATE.md", state(done=PHASES))
        self.write("PLAN.md", "# PLAN\n")
        self.write("DEMO.md", "# DEMO\n")
        self.assertEqual(next_step(self.d)["next"], "/hack:retro")
        self.write("RETRO.md", "# RETRO\n")
        self.assertEqual(next_step(self.d)["next"], "/hack:status")

    def test_research_interviews_then_synthesise(self):
        self.write("STATE.md", state(done=["start"]))
        shutil.copy(ROOT / "templates" / "research.md", self.d / "RESEARCH.md")
        self.assertEqual(next_step(self.d)["next"], "/hack:research --interview")
        for p in ("P001", "P002"):
            self.write(f"interviews/{p}.md", f"# INTERVIEW {p}\n\n| Field | Value |\n|---|---|\n| Source | field |\n")
        self.assertEqual(next_step(self.d)["next"], "/hack:research --synthesise")

    def test_illustrative_interviews_dont_count(self):
        self.write("STATE.md", state(done=["start"]))
        shutil.copy(ROOT / "templates" / "research.md", self.d / "RESEARCH.md")
        for p in ("P001", "P002"):
            self.write(f"interviews/{p}.md", f"# INTERVIEW {p}\n\n| Field | Value |\n|---|---|\n| Source | illustrative |\n")
        self.assertEqual(next_step(self.d)["next"], "/hack:research --interview")

    def test_finished_research_goes_to_ideation(self):
        r = next_step(ROOT / "examples" / "flova-research-illustrative" / ".hackathon")
        self.assertEqual(r["next"], "/hack:ideate")

    def test_examples_dont_crash(self):
        for ex in (ROOT / "examples").glob("*/.hackathon"):
            self.assertTrue(next_step(ex)["next"].startswith("/hack:"), ex)


def run():
    suite = unittest.TestLoader().loadTestsFromTestCase(TestNextStep)
    r = unittest.TextTestRunner(verbosity=0).run(suite)
    print(f"{r.testsRun - len(r.failures) - len(r.errors)} ok")
    return r.wasSuccessful()


if __name__ == "__main__":
    sys.exit(0 if run() else 1)

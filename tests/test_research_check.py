"""Tests for scripts/research_check.py: each research-integrity rule must fire on a broken copy of the fixture."""
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "scripts"))
from research_check import check  # noqa: E402

FIXTURE = HERE / "fixtures" / "research"


class TestResearchCheck(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self.tmp.name) / "r"
        shutil.copytree(FIXTURE, self.dir)

    def tearDown(self):
        self.tmp.cleanup()

    def edit(self, rel, old, new):
        p = self.dir / rel
        s = p.read_text(encoding="utf-8")
        self.assertIn(old, s, f"fixture text not found: {old}")
        p.write_text(s.replace(old, new, 1), encoding="utf-8")

    def errors(self):
        return " | ".join(check(self.dir)["errors"])

    def test_fixture_is_clean(self):
        res = check(self.dir)
        self.assertEqual(res["errors"], [])
        self.assertEqual(res["info"]["field"], 4)

    def test_invented_quote_is_caught(self):
        self.edit("RESEARCH.md", '"Payout day I know, but by Thursday it is gone."', '"I always run out of money by Thursday."')
        self.assertIn("isn't in the Quotes section", self.errors())

    def test_reworded_quote_is_caught(self):
        self.edit("RESEARCH.md", '"Payout day I know, but by Thursday it is gone."', '"On payout day I know, but by Thursday it\'s all gone."')
        self.assertIn("isn't in the Quotes section", self.errors())

    def test_quote_from_wrong_participant_is_caught(self):
        self.edit("RESEARCH.md", "| behaviour | P001, P002, P004 |", "| behaviour | P001, P004 |")
        self.assertIn("isn't in the Quotes section", self.errors())

    def test_finding_without_participants(self):
        self.edit("RESEARCH.md", "| workaround | P002, P004 |", "| workaround | — |")
        self.assertIn("cites no participants", self.errors())

    def test_unknown_participant(self):
        self.edit("RESEARCH.md", "| workaround | P002, P004 |", "| workaround | P002, P009 |")
        self.assertIn("unknown participant", self.errors())

    def test_strong_needs_three(self):
        self.edit("RESEARCH.md", "| workaround | P002, P004 | Gig workers, Vendors | moderate |", "| workaround | P002, P004 | Gig workers, Vendors | strong |")
        self.assertIn("Strong needs 3+", self.errors())

    def test_one_participant_is_weak(self):
        self.edit("RESEARCH.md", "| P001 | Gig workers | weak |", "| P001 | Gig workers | moderate |")
        self.assertIn("one participant is weak", self.errors())

    def test_generalising_from_one(self):
        self.edit("RESEARCH.md", "Fuel is estimated mentally, not recorded", "Riders never record fuel")
        self.assertIn("generalises", self.errors())

    def test_intent_is_not_adoption(self):
        self.edit("RESEARCH.md", "Short-term borrowing fills gaps before payout", "Workers would use a budgeting app")
        self.assertIn("Intent is weak evidence", self.errors())

    def test_sample_size_must_match(self):
        self.edit("RESEARCH.md", "**Sample:** 4 participants", "**Sample:** 12 participants")
        self.assertIn("says 12 participants", self.errors())

    def test_recruitment_must_be_disclosed(self):
        self.edit("RESEARCH.md", "recruited at one delivery hub and one market", "from around town")
        self.assertIn("recruited", self.errors())

    def test_contradictions_section_required(self):
        self.edit("RESEARCH.md", "## 9. Contradictions", "## 9. Other notes")
        self.assertIn("no Contradictions section", self.errors())

    def test_problem_statement_needs_real_findings(self):
        self.edit("RESEARCH.md", "| F1, F2 | weekly |", "| F1, F7 | weekly |")
        self.assertIn("don't exist: F7", self.errors())

    def test_missing_interview_file(self):
        (self.dir / "interviews" / "P004.md").unlink()
        self.assertIn("interviews/P004.md is missing", self.errors())

    def test_sections_must_stay_separate(self):
        self.edit("interviews/P003.md", "## Interpretations", "## Notes")
        self.assertIn("separate Quotes", self.errors())

    def test_personal_data_is_caught(self):
        self.edit("interviews/P002.md", "Borrowed from a friend", "Borrowed from a friend (call 9876543210)")
        self.assertIn("phone number", self.errors())

    def test_illustrative_interviews_are_not_evidence(self):
        for p in ("P001", "P002", "P004"):
            self.edit("PARTICIPANTS.md", f"interviews/{p}.md | verbal, notes only | field |", f"interviews/{p}.md | verbal, notes only | illustrative |")
            self.edit(f"interviews/{p}.md", "| Source | field |", "| Source | illustrative |")
        res = check(self.dir)
        self.assertIn("Strong needs 3+", " ".join(res["errors"]))
        self.assertTrue(any("not evidence" in w for w in res["warnings"]))

    def test_source_mismatch_is_caught(self):
        self.edit("interviews/P001.md", "| Source | field |", "| Source | illustrative |")
        self.assertIn("source is 'field'", self.errors())

    def test_assumption_validated_on_one_participant_warns(self):
        (self.dir / "ASSUMPTIONS.md").write_text(
            "# A\n\n| # | Assumption | Evidence | Status |\n|---|---|---|---|\n| 1 | Riders skip fuel records | [T] P001 | validated |\n",
            encoding="utf-8")
        self.assertTrue(any("partly supported" in w for w in check(self.dir)["warnings"]))

    def test_no_research_file_is_fine(self):
        (self.dir / "RESEARCH.md").unlink()
        self.assertEqual(check(self.dir)["errors"], [])

    def test_problem_statement_without_solution(self):
        self.edit("RESEARCH.md", "need to see cash spent", "need a budgeting app to see cash spent")
        self.assertIn("names a solution", self.errors())

    def test_problem_evidence_not_stronger_than_findings(self):
        self.edit("RESEARCH.md", "| F1, F2 | weekly | medium | payout screen, memory | moderate |", "| F2 | weekly | medium | payout screen, memory | strong |")
        self.assertIn("stronger than its strongest finding", self.errors())


def run():
    suite = unittest.TestLoader().loadTestsFromTestCase(TestResearchCheck)
    r = unittest.TextTestRunner(verbosity=0).run(suite)
    print(f"{r.testsRun - len(r.failures) - len(r.errors)} ok")
    return r.wasSuccessful()


if __name__ == "__main__":
    sys.exit(0 if run() else 1)

"""Regression and CLI checks with fictional sources only."""
import json
from pathlib import Path
import runpy
import subprocess
import sys
import tempfile
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "scripts/check_claims.py"
helpers = runpy.run_path(str(SCRIPT))
review, mapped = helpers["review"], helpers["mapped_review"]
BASE = "Supported 12 regional leads through regular check-ins."


class ClaimAudit(unittest.TestCase):
    def test_three_changes(self):
        flags = list(review("Led 12 regions through weekly check-ins.", BASE))
        self.assertCountEqual([v for _, _, v in flags], ["Led", "12 regions", "weekly"])

    def test_shared_or_negated_leadership(self):
        for fact in ["Co-led the project.", "My manager led the project.",
                     "The project was led by my supervisor.", "I never led the project.",
                     "We led the project.", "The team led the project."]:
            with self.subTest(fact=fact):
                self.assertIn((1, "check personal responsibility", "Led"),
                              list(review("Led the project.", fact)))

    def test_frequency_and_scope(self):
        for draft, fact in [
            ("Met monthly.", "Met regularly."), ("Met weekly.", "Met bi-weekly."),
            ("Met weekly.", "We did not meet weekly."), ("Reached 15 markets.", "Reached 15 offices."),
            ("每周联系12个区域。", "定期联系12名区域负责人。"),
            ("每週聯繫12個區域。", "定期聯繫12名區域負責人。"),
        ]:
            with self.subTest(draft=draft):
                self.assertTrue(list(review(draft, fact)))

    def test_supported_paraphrases(self):
        for draft, fact in [
            (BASE, BASE), ("Met weekly.", "Met every week."),
            ("Led the project.", "I led the project."),
            ("Co-led the project.", "Co-led the project."),
            ("Met bi-weekly.", "Met every two weeks."),
            ("定期联系12名区域负责人。", "定期联系12名区域负责人。"),
            ("Supported 12 regional leads.", BASE),
            ("Project lead", "Project lead"),
        ]:
            with self.subTest(draft=draft):
                self.assertEqual(list(review(draft, fact)), [])

    def test_chinese_responsibility(self):
        for draft, fact in [("主导项目", "协助项目"), ("負責課程", "參與課程"),
                            ("负责跟进", "协助区域负责人跟进")]:
            self.assertTrue(any("responsibility" in k for _, k, _ in review(draft, fact)))

    def test_other_project_cannot_supply_evidence(self):
        data = {"sources": {"A": BASE, "B": "Led weekly calls in 12 regions."},
                "lines": {"2": ["A"]}}
        draft = "Experience\nLed weekly calls in 12 regions."
        flags = list(mapped(draft, data))
        self.assertEqual(len(flags), 5)
        self.assertIn(("-", "check omitted additional evidence", "B"), flags)
        self.assertIn((2, "check lost quantity or date", "A: 12 regional leads"), flags)
        self.assertEqual({v for _, k, v in flags if k not in
                          ("check omitted additional evidence", "check lost quantity or date")},
                         {"Led", "12 regions", "weekly"})
        # Only project A is relevant. B still cannot supply the claims on line 2.
        plan = {"B": {"source": data["sources"]["B"], "omit": "Different project"}}
        self.assertEqual(len(list(mapped(draft, data, plan=plan))), 4)
        self.assertFalse(list(mapped("Experience\n" + BASE, data, plan=plan)))

    def test_missing_evidence_and_stale_mappings(self):
        for refs in [{}, {"1": []}, {"1": ["X"]}, {"1": ["blank"]}]:
            result = list(mapped(BASE, {"sources": {"blank": " "}, "lines": refs}))
            self.assertEqual(result[0][1], "missing evidence")
        with self.assertRaises(ValueError):
            list(mapped(BASE, {"sources": {"X": BASE}, "lines": {"2": ["X"]}}))

    def test_cli_and_pdf_text(self):
        with tempfile.TemporaryDirectory() as folder:
            d = Path(folder)
            def call(*args):
                return subprocess.run([sys.executable, "-I", str(SCRIPT), "resume.txt", *args],
                                      cwd=d, text=True, capture_output=True)
            (d / "facts.txt").write_text(BASE)
            (d / "map.json").write_text(json.dumps({"sources": {"E1": BASE}, "lines": {"1": ["E1"]}}))
            (d / "resume.txt").write_text(BASE)
            args = ("--strict", "--map", "map.json", "--rendered-text", "extracted.txt")
            (d / "extracted.txt").write_text("• " + BASE.replace("through", "\nthrough"))
            self.assertEqual(call(*args).returncode, 0)
            (d / "extracted.txt").write_text(BASE.replace("12", "22"))
            mismatch = call(*args)
            self.assertEqual(mismatch.returncode, 1)
            self.assertIn("PDF text mismatch", mismatch.stdout)
            (d / "resume.txt").write_text("Led 12 regions through weekly check-ins.")
            self.assertEqual(call("facts.txt").returncode, 0)
            self.assertEqual(call("--map", "map.json", "--strict").returncode, 1)
            self.assertEqual(call("--map", "facts.txt").returncode, 2)
            self.assertEqual(call().returncode, 2)

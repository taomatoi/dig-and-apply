"""Exercise offline coverage arithmetic and the handoff rules with synthetic data."""
import json
from pathlib import Path
import re
import runpy
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts/search_coverage.py"
report = runpy.run_path(str(SCRIPT))["report"]


def guide(path):
    return (ROOT / path).read_text(encoding="utf-8")


def row(source, hits, status="checked", market="HK"):
    return dict(source=source, market=market, direction="Training",
                titles=["Trainer", " trainer "], status=status, hits=hits)


class Coverage(unittest.TestCase):
    def test_documented_example(self):
        docs = guide("references/search-and-verification.md")
        sample = re.search(r"```json\n(.*?)\n```", docs, re.S)[1]
        result = subprocess.check_output([sys.executable, "-I", str(SCRIPT)], input=sample, text=True)
        data = json.loads(result)
        self.assertEqual((data["sources_checked"], data["sources_blocked_only"]), (2, 1))
        self.assertEqual(data["sources_with_limits"], ["employer b"])
        self.assertEqual((data["observations"], data["duplicates"], data["unique"]), (4, 1, 3))
        self.assertEqual((data["verified_new"], data["pending"], data["prior"]), (1, 1, 1))
        self.assertEqual(data["distinct_titles"], 2)

    def test_large_run(self):
        labels = ["excluded"]*76 + ["pending"]*13 + ["shown"]*20 + ["unseen"]*15
        decisions = {str(i): outcome for i, outcome in enumerate(labels)}
        hits = list(decisions) + list(decisions)[:32]
        rows = [row(str(index), hits[index::5]) for index in range(5)]
        data = report(dict(searches=rows, decisions=decisions))
        self.assertEqual(data["sources_checked"], 5)
        self.assertEqual((data["observations"], data["duplicates"], data["unique"]), (156, 32, 124))
        self.assertEqual((data["verified_new"], data["shown"], data["unseen"]), (35, 20, 15))

    def test_sources_markets_and_history(self):
        rows = [row("Board", ["a"]), row("BOARD", ["a", "b"], market="CN"),
                row("Board", [], "blocked"), row("Elsewhere", [], "blocked")]
        data = report(dict(searches=rows, decisions={"a":"applied", "b":"prior"}))
        self.assertEqual(data["checked_by_market"], {"cn":1, "hk":1})
        self.assertEqual(data["titles_by_direction"], {"training":1})
        self.assertEqual((data["sources_checked"], data["sources_blocked_only"]), (1, 1))
        self.assertEqual((data["verified_new"], data["applied"], data["prior"]), (0, 1, 1))

    def test_empty_search_vs_unavailable(self):
        empty = report(dict(searches=[row("A", [])], decisions={}))
        blocked = report(dict(searches=[row("A", [], "blocked")], decisions={}))
        self.assertTrue(empty["listings_accessible"])
        self.assertFalse(blocked["listings_accessible"])
        self.assertEqual((empty["sources_checked"], blocked["sources_checked"]), (1, 0))
        self.assertEqual((empty["distinct_titles"], blocked["distinct_titles"]), (1, 0))

    def test_inconsistent_reports_fail(self):
        for status, decisions in [("checked", {}), ("checked", {"a":"maybe"}),
                                  ("checked", {"a":"shown","b":"unseen"}),
                                  ("blocked", {"a":"shown"}), ("other", {"a":"shown"})]:
            with self.subTest(status=status, decisions=decisions), self.assertRaises(ValueError):
                report(dict(searches=[row("A", ["a"], status)], decisions=decisions))
        invalid = '{"searches": [], "decisions": {"a":"shown","a":"prior"}}'
        result = subprocess.run([sys.executable, "-I", str(SCRIPT)], input=invalid,
                                capture_output=True, text=True)
        self.assertNotEqual(result.returncode, 0)

    def test_search_policy(self):
        for file in ["SKILL.md", "modules/job-search/guide.md", "modules/job-search/scheduling.md",
                     "references/search-and-verification.md"]:
            text = " ".join(guide(file).replace("\n> ", " ").split())
            self.assertIn("5 independent sources", text)
            self.assertIn("5–10", text)
            self.assertIn("coverage", text)
            self.assertIn("employer", text)

    def test_handoff(self):
        text = guide("modules/experience/guide.md")
        self.assertIn("STAR interview answers are opt-in", text)
        self.assertIn("Interview handoff", text)
        library = guide("shared/material-library.md")
        for expected in ("Experience_Library.md", "Experience_Library.pdf",
                         "this session only", "copyable Markdown", "Omit STAR answers"):
            self.assertIn(expected, library)

import json
from pathlib import Path
import re
import runpy
import unittest

ROOT = Path(__file__).resolve().parents[1]
report = runpy.run_path(str(ROOT / "scripts/gap_summary.py"))["report"]


def issue(key, category="Skill", level="required", status="missing"):
    return dict(key=key, category=category, level=level, status=status)


def job(job_id, *items, scope="relevant"):
    return dict(id=job_id, scope=scope, issues=items)


class InsightTests(unittest.TestCase):
    def test_guide_example(self):
        text = (ROOT / "modules/career-insights/guide.md").read_text(encoding="utf-8")
        example = json.loads(re.search(r"```json\n(.*?)\n```", text, re.S)[1])
        result = report(example)["current"]
        self.assertEqual((result["top"][0]["count"], result["learning_base"]), (1, 2))
        self.assertEqual((result["blocked"], result["market_base"]), (1, 3))

    def test_duplicates_across_runs_and_mandatory_precedence(self):
        a = job("A", issue("  SQL ", level="preferred"), issue("sql"))
        result = report(dict(current=["A", "A"], jobs=[a, a, job("B")]))
        self.assertEqual(result["current"]["learning_base"], 1)
        self.assertEqual(result["overall"]["learning_base"], 2)
        row = result["overall"]["top"][0]
        self.assertEqual((row["count"], row["required"], row["preferred"]), (1, 1, 0))

    def test_exclusions_and_multiple_market_reasons(self):
        data = [job("A", issue("SQL"), issue("Visa", "Market"),
                    issue("Location", "Market"), scope="blocked"),
                job("B", issue("SQL"), scope="pending"),
                job("C", issue("SQL"), scope="excluded"),
                job("D", issue("SQL", status="closed"),
                    issue("LMS", status="needs confirming"))]
        r = report(dict(current=[], jobs=data))["overall"]
        self.assertEqual((r["learning_base"], r["market_base"], r["blocked"]), (1, 2, 1))
        self.assertEqual((r["excluded"], r["pending"]), (1, 1))
        self.assertEqual(len(r["market_reasons"]), 2)
        self.assertFalse(r["top"])

    def test_top_three_count_then_required(self):
        data = [job("1", issue("a", "Evidence", "preferred"), issue("b", "Resume"),
                    issue("c", "Experience"), issue("d", "Skill")),
                job("2", issue("a", "Evidence", "preferred"), issue("b", "Resume"))]
        rows = report(dict(current=[], jobs=data))["overall"]["top"]
        self.assertEqual([r["key"] for r in rows], ["b", "a", "c"])

    def test_reject_conflicts_and_unresolved_ids(self):
        for data in [dict(current=["missing"], jobs=[]),
                     dict(current=[], jobs=[job("a"), job("a", issue("sql"))]),
                     dict(current=[], jobs=[job("b", issue("visa", "Market"))]),
                     dict(current=[], jobs=[job("c", issue("sql"), issue("SQL", "Evidence"))])]:
            with self.assertRaises(ValueError):
                report(data)

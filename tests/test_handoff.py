"""Regression checks for changes of subject and completed handoffs."""
from pathlib import Path
import runpy
import unittest

ROOT = Path(__file__).resolve().parents[1]
checks = runpy.run_path(str(ROOT / "scripts/check_claims.py"))
attribution = checks["attribution_review"]
mapped_review = checks["mapped_review"]


class HandoffTests(unittest.TestCase):
    def test_change_of_subject(self):
        rows = [
            ("主管決定替代場地。我逐一致電組長。", "主管決定替代場地後，逐一致電組長。",
             "主管決定替代場地後，我逐一致電組長。"),
            ("主管定下後備場地。我逐一打電話給組長。", "主管定下後備場地後，逐一打電話給組長。",
             "主管定下後備場地後，我逐一打電話給組長。"),
            ("The director booked the room. I called four leads.",
             "After the director booked the room, called four leads.",
             "Called four leads after the director booked the room."),
            ("The director reserved the hall. I sent invitations.",
             "After the director reserved the hall, sent invitations.",
             "Sent invitations after the director reserved the hall."),
            ("主管选好地点。我发送通知。", "主管选好地点后，发送通知。", "主管选好地点后，我发送通知。"),
            ("主管預訂會場。我致電組長。", "主管預訂會場後，致電組長。", "主管預訂會場後，我致電組長。"),
            ("主管预订会场。我打电话给组长。", "主管预订会场后，打电话给组长。",
             "主管预订会场后，我打电话给组长。"),
        ]
        for source, ambiguous, clear in rows:
            with self.subTest(line=ambiguous):
                flags = [kind for kind, _ in attribution(ambiguous, source)]
                self.assertIn("review omitted subject", flags)
                self.assertEqual(list(attribution(clear, source)), [])

    def test_actor_and_completion_are_separate(self):
        cases = [
            ("I flagged 17 duplicate pairs. My supervisor merged the pairs.",
             "Flagged 17 duplicate pairs for my supervisor to merge.",
             "Flagged 17 duplicate pairs. My supervisor merged them.",
             ["17", "supervisor", ["supervisor merged", "merged by my supervisor"]]),
            ("我標記 17 對記錄。主管已合併記錄。", "標記 17 對記錄，交由主管合併。",
             "標記 17 對記錄，主管已合併記錄。", ["17", "主管", ["主管已合併", "主管完成合併"]]),
        ]
        mapping = {"sources": {}, "lines": {"1": ["a"]}}
        for source, short, full, keep in cases:
            with self.subTest(line=short):
                def check(line, required):
                    plan = {"a": {"source": source, "keep": required}}
                    return list(mapped_review(line, mapping, plan=plan))

                self.assertEqual(check(short, keep[:2]), [])
                self.assertIn("check lost detail", [kind for _, kind, _ in check(short, keep)])
                self.assertEqual(check(full, keep), [])

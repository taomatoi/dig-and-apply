import runpy
import unittest
from pathlib import Path

review = runpy.run_path(str(Path(__file__).resolve().parents[1] / "scripts/check_claims.py"))["review"]


class ReviewTests(unittest.TestCase):
    def test_mismatches(self):
        for draft, source in [
            ("20", "120"), ("20", "20+"), ("20+", "20"),
            ("20%", "20"), ("20", "20%"), ("1.5", "11.5"),
            ("$20", "20"), ("3 years", "3 months"), ("3 years", "nearly 3 years"),
            ("10 users", "10 teams"), ("2020–2025", "2020–2024"),
            ("Jan 2020 – Mar 2023", "Jan 2020 – May 2023"),
            ("Jan 2020 – Present", "Jan 2020 – Mar 2023"),
            ("Used SQL", "Used MySQL"), ("CRM", "some text"), ("C++", "C"),
            ("Built in PowerPoint", "Built in Power BI"), ("HTML5", "HTML4")
        ]:
            with self.subTest(draft=draft, source=source):
                self.assertTrue(list(review(draft, source)))

    def test_normalizations(self):
        for a, b in [("1,200 users", "1200 users"), ("20 %", "20%"),
                     ("2020–2025", "2020 - 2025"), ("20+ leads", "20+ leads"),
                     ("Jan 2020 – Present", "Jan 2020-Present"), ("SQL", "sql")]:
            with self.subTest(a=a):
                self.assertEqual(list(review(a, b)), [])

    def test_every_line_including_uppercase(self):
        self.assertEqual([i for i, _, _ in review("20\nSKILLS\nSQL\n50%", "")], [1, 3, 4])


if __name__ == "__main__":
    unittest.main()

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

    def test_fictional_resume_edits(self):
        for draft, source in [
            ("Trained 60 interns.", "Our event had 60 attendees."),
            ("Delivered 3 corporate workshops.", "Taught 3 classes."),
            ("Published 12 tutorials.", "Drafted 12 articles."),
            ("Produced 12 training videos.", "Drafted 12 help articles."),
            ("Resolved 150 issues.", "The team handled 150 tickets."),
            ("Tableau dashboards", "Used Excel."),
            ("Python scripts", "Used Excel."),
            ("-12 participants", "12 participants"),
        ]:
            with self.subTest(draft=draft):
                self.assertTrue(list(review(draft, source)))

    def test_supported_edits(self):
        for draft, source in [
            ("Created a sign-in sheet for a club event with 60 attendees.",
             "I made a sign-in sheet. Our event had 60 attendees."),
            ("Revised practice exercises for 3 classes of 24 students each.",
             "I taught 3 classes of 24 students each and revised practice exercises."),
            ("Drafted 12 help articles.", "I drafted 12 help articles."),
            ("- 12 help articles", "12 help articles"),
            ("Tableau dashboards", "Used Tableau."),
        ]:
            with self.subTest(draft=draft):
                self.assertEqual(list(review(draft, source)), [])

    def test_draft_status(self):
        for source in ("Drafted 12 help articles. I don't know if the articles were published.",
                       "Drafted 12 help articles.", "12 help articles, not yet published.",
                       "12 help articles in progress.", "12 help articles, never published."):
            with self.subTest(source=source):
                flags = list(review("Published 12 help articles.", source))
                self.assertTrue(any("release status" in kind for _, kind, _ in flags))
        for source in ("Drafted and published 12 help articles.", "Published 12 help articles."):
            self.assertEqual(list(review("Published 12 help articles.", source)), [])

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

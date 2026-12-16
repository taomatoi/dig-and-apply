"""Check the text instructions shipped to agents. Host conversations need separate tests."""
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]


def read(name):
    return (ROOT / name).read_text(encoding="utf-8")


class InterviewChoices(unittest.TestCase):
    def test_choice_before_first_question_in_both_interviews(self):
        for module in ("experience", "career-explorer"):
            samples = read(f"modules/{module}/guide.md")
            block = " ".join(s[2:] for s in samples.splitlines() if s.startswith("> "))
            for end, controls in (("？", ("花点时间", "跳过这题", "不想说了", "「跳过」")),
                                  ("?", ("take a while", "skip this question", "“skip”"))):
                with self.subTest(module=module, end=end):
                    for option in controls:
                        self.assertLess(block.index(option), block.index(end))

    def test_skip_pause_cancel_and_scope(self):
        controls = read("references/onboarding.md")
        for key, action in [("跳过这题", "Do not rephrase"), ("不想说了", "across modules"),
                            ("先暂停", "Resume only on request"), ("全部取消", "Stop the entire task"),
                            ("跳过采访", "Skip the library export")]:
            self.assertTrue(any(key in line and action in line for line in controls.splitlines()))
        self.assertIn("zero remaining questions", read("SKILL.md"))
        self.assertIn("Skip all prompts", read("modules/experience/guide.md"))
        self.assertIn("without a follow-up", read("modules/job-search/tracker.md"))
        self.assertIn("without asking for more", read("modules/resume-tailor/guide.md"))

    def test_matching_preferences_and_optional_feedback(self):
        guide = read("references/matching.md")
        for term in ("精准匹配", "广泛探索 (default)", "转行探索", "Direct", "Transferable",
                     "Cross-industry", "Interest-led", "feedback only", "early interview exits",
                     "silence are neutral", "Never count", "hard requirement"):
            self.assertIn(term, guide)
        for module in ("career-explorer", "job-search", "career-insights"):
            self.assertIn("references/matching.md", read(f"modules/{module}/guide.md"))

    def test_example_ends_without_prompt(self):
        branch = read("examples/walkthrough.md").split("### If Alex chooses")[1].split("## From evidence")[0]
        self.assertNotIn("?", branch)
        self.assertIn("unconfirmed", branch)

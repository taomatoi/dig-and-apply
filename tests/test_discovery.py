"""Offline consistency checks for the instructions shipped to each host."""
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]


def content(path):
    return " ".join((ROOT / path).read_text(encoding="utf-8").split())


class DiscoveryGuides(unittest.TestCase):
    def test_directions_and_aliases(self):
        explorer = content("modules/career-explorer/guide.md")
        self.assertIn("8–15", explorer)
        self.assertIn("at least two related job titles", explorer)
        self.assertIn("Expand beyond 15", explorer)
        self.assertNotIn("1–3 directions", explorer)
        for name in ("industries", "companies", "roles"):
            self.assertIn(name, explorer)

    def test_shortlist_defaults(self):
        for path in ("SKILL.md", "modules/job-search/guide.md",
                     "modules/job-search/scheduling.md", "shared/profile-template.md",
                     "README.md", "README.zh-CN.md"):
            with self.subTest(path=path):
                text = content(path)
                self.assertIn("15–20", text)
                self.assertNotIn("up to five verified new jobs", text)
        safety = content("references/search-and-verification.md")
        self.assertNotIn("up to ~3 result pages", safety)
        self.assertIn("2 LinkedIn sessions a day", safety)
        self.assertIn("40 full job descriptions", safety)

    def test_selection_is_separate_from_batch_size(self):
        guide = content("modules/job-search/guide.md")
        self.assertLess(guide.index("| Why it fits |"), guide.index("until the user selects roles"))
        self.assertLess(guide.index("until the user selects roles"), guide.index("| Resume |"))
        self.assertIn("5 resumes per batch by default", guide)
        self.assertIn("overrides the saved batch size", guide)
        self.assertIn("5 + 5 + 2", guide)
        self.assertIn("8 + 4", guide)
        self.assertIn("Resumes per batch (default 5", content("shared/profile-template.md"))
        self.assertIn("Never auto-select", content("modules/job-search/scheduling.md"))

    def test_voice_opening(self):
        guide = (ROOT / "modules/experience/guide.md").read_text(encoding="utf-8")
        chinese, english = guide.split("**中文示例**")[1].split("**English example**")
        self.assertEqual(chinese.count("？"), 1)
        self.assertEqual(english.split("## Check for missing evidence")[0].count("?"), 1)
        for keyword in ("简历素材库", "语音输入", "打字", "细节", "不同岗位"):
            self.assertIn(keyword, chinese)
        self.assertIn("voice dictation", english)
        self.assertIn("Skip the introduction", guide)

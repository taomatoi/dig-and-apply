"""Structural checks for the shipped instructions. Host behavior needs live trials."""
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
MODULES = ["experience", "career-explorer", "job-search", "resume-tailor", "career-insights"]


def read(path):
    return (ROOT / path).read_text(encoding="utf-8")


def prose(path):
    return " ".join(read(path).split())


class Navigation(unittest.TestCase):
    def test_consistent_numbering(self):
        routes = re.findall(r"^\| (\d) \| .*?`modules/([\w-]+)/guide.md`", read("references/navigation.md"), re.M)
        visible = re.findall(r"^\| (\d) \|?\s*\[.*?\]\(modules/([\w-]+)/guide.md\)", read("README.md"), re.M)
        expected = [(str(i), name) for i, name in enumerate(MODULES, 1)]
        self.assertEqual(routes, expected)
        self.assertEqual(visible, expected)
        self.assertEqual(re.findall(r"^\| `modules/([\w-]+)/guide.md`", read("SKILL.md"), re.M), MODULES)

    def test_handoffs(self):
        for name in MODULES:
            self.assertIn("references/navigation.md", read(f"modules/{name}/guide.md"))
        nav = read("references/navigation.md")
        menus = [line for line in nav.splitlines() if line.startswith("> **1**") and "**5**" in line]
        self.assertEqual(len(menus), 2)
        for menu in menus:
            self.assertEqual(re.findall(r"\*\*(\d)\*\*", menu), list("12345"))
        self.assertIn("outside the exports", prose("shared/material-library.md"))

    def test_context_and_protection(self):
        nav = prose("references/navigation.md")
        for rule in ("immediately after offering", "“3” is a quantity", "“J03” is a job reference",
                     "early interview exits", "scheduled runs", "No automatic search",
                     "only when welcome", "Never assume cross-chat memory"):
            self.assertIn(rule, nav)
        for command in ("菜单", "查看进度", "下一步", "继续", "体验一下", "带我走一遍"):
            self.assertIn(command, read("README.md"))
            self.assertIn(command, nav)

    def test_demo_is_separate(self):
        demo = prose("references/demo.md")
        for rule in ("fictional example only", "No setup", "file writes", "Preserve any paused",
                     "D01", "D02", "原始简历", "模拟岗位表", "简历节选", "看差距"):
            self.assertIn(rule, demo)
        self.assertNotRegex(demo, r"https?://|mailto:|\bJ\d\d\b")
        self.assertIn("references/demo.md", read("SKILL.md"))
        self.assertIn("references/demo.md", read("references/onboarding.md"))

    def test_entry_paste_prompts(self):
        first = read("README.md").split("**复制这句发给 AI**", 1)[1].split("\n\n想先看", 1)[0]
        self.assertIn("五个功能", first)
        self.assertNotIn("Quick Mode", first)
        self.assertIn("clear request goes directly", prose("SKILL.md"))

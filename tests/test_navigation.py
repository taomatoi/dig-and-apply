"""Structural checks for the shipped instructions. Host behavior needs live trials."""
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
GUIDES = ("README.md", "README.zh-CN.md")
MODULES = ["experience", "career-explorer", "job-search", "resume-tailor", "career-insights"]


def read(path):
    return (ROOT / path).read_text(encoding="utf-8")


def prose(path):
    return " ".join(read(path).split())


class Navigation(unittest.TestCase):
    def test_consistent_numbering(self):
        routes = re.findall(r"^\| (\d) \| .*?`modules/([\w-]+)/guide.md`", read("references/navigation.md"), re.M)
        expected = [(str(i), name) for i, name in enumerate(MODULES, 1)]
        self.assertEqual(routes, expected)
        for guide in GUIDES:
            with self.subTest(guide=guide):
                visible = re.findall(r"^\| (\d) \|?\s*\[.*?\]\(modules/([\w-]+)/guide.md\)",
                                     read(guide), re.M)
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
        for guide, commands in (
            ("README.md", ("menu", "progress", "next step", "resume where we left off", "demo", "guide me")),
            ("README.zh-CN.md", ("菜单", "查看进度", "下一步", "继续", "体验一下", "带我走一遍")),
        ):
            for command in commands:
                self.assertIn(command, read(guide))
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
        for guide, options in (("README.md", "five options"), ("README.zh-CN.md", "五个功能")):
            with self.subTest(guide=guide):
                first = next(line for line in read(guide).splitlines() if line.startswith("> "))
                self.assertIn("https://github.com/taomatoi/dig-and-apply", first)
                self.assertIn("SKILL.md", first)
                self.assertIn(options, first)
                self.assertNotIn("Quick Mode", first)
        self.assertIn("clear request goes directly", prose("SKILL.md"))

    def test_language_switch_and_downloads(self):
        downloads = set()
        for guide, other in (GUIDES, GUIDES[::-1]):
            text = read(guide)
            self.assertIn(f"]({other})", text.split("## ", 1)[0])
            assets = set(re.findall(r"releases/download/[^)\s]+", text))
            self.assertEqual({url.split("/")[-1] for url in assets},
                             {"dig-and-apply.zip", "example-zh-CN.pdf", "example-zh-HK.pdf"})
            if downloads:
                self.assertEqual(assets, downloads)
            downloads = assets

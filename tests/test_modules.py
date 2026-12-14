"""Check that one installed skill can reach all five module guides."""
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
ENTRY = (ROOT / "SKILL.md").read_text(encoding="utf-8")
FILES = re.findall(r"^\| `([\w./-]+)` \|", ENTRY, re.M)


class ModuleTests(unittest.TestCase):
    def test_single_entry_and_five_guides(self):
        self.assertEqual(list(ROOT.rglob("SKILL.md")), [ROOT / "SKILL.md"])
        self.assertCountEqual([f for f in FILES if f.endswith("/guide.md")], [
            f"modules/{name}/guide.md" for name in
            ("experience", "career-explorer", "resume-tailor", "job-search", "career-insights")
        ])
        self.assertIn("at most two total per request", ENTRY)

    def test_package_manifest_is_complete(self):
        expected = [p.relative_to(ROOT).as_posix()
                    for folder in ("modules", "references", "shared", "assets", "scripts")
                    for p in (ROOT / folder).rglob("*") if p.suffix in {".md", ".html", ".py"}]
        self.assertCountEqual(expected, FILES)
        for filename in ["SKILL.md"] + FILES:
            if filename.endswith(".md"):
                body = (ROOT / filename).read_text(encoding="utf-8")
                for link in re.findall(r"(?:modules|references|shared|assets|scripts)/[\w./-]+\.(?:md|py|html)", body):
                    self.assertIn(link, FILES, filename)

    def test_search_handoffs(self):
        guide = (ROOT / "modules/job-search/guide.md").read_text(encoding="utf-8")
        for module in ("resume-tailor", "career-insights"):
            self.assertIn(f"modules/{module}/guide.md", guide)
        self.assertIn("| Company | Role | What the job is | Location | Pay | Apply link | Resume |", guide)

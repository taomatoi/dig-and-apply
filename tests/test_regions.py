"""Offline checks for the regional directory and skill manifest."""
from pathlib import Path
import re
import unittest
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
GUIDE = (ROOT / "references/regional-search.md").read_text(encoding="utf-8")


class RegionalDirectory(unittest.TestCase):
    def test_coverage(self):
        eu = "AT BE BG HR CY CZ DK EE FI FR DE GR HU IE IT LV LT LU MT NL PL PT RO SK SI ES SE".split()
        expected = eu + "GB CH NO IS LI HK SG US CA".split()
        detailed = re.findall(r"^### ([A-Z]{2}) · ", GUIDE, re.M)
        directory = re.findall(r"^\| ([A-Z]{2}) · ", GUIDE, re.M)
        self.assertCountEqual(detailed, "HK GB IE NL DE SG US CA".split())
        self.assertCountEqual(detailed + directory, expected)

    def test_local_sources(self):
        sections, directory = GUIDE.split("## 4. Additional European markets")
        profiles = re.split(r"^### ", sections, flags=re.M)[1:]
        rows = re.findall(r"^\| [A-Z]{2} · .+$", directory, re.M)
        for row in rows:
            self.assertEqual(len(row.strip("|").split("|")), 4)
        for entry in profiles + rows:
            links = re.findall(r"\]\(([^)]+)\)", entry)
            self.assertTrue(links, entry[:40])
            for link in links:
                self.assertEqual(urlsplit(link).scheme, "https")
                self.assertTrue(urlsplit(link).hostname)

    def test_packaged_reference(self):
        skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        self.assertIn("| `references/regional-search.md` |", skill)
        for filename in ["search-and-verification", "resume-writing", "scheduling"]:
            text = (ROOT / f"references/{filename}.md").read_text(encoding="utf-8")
            self.assertIn("regional-search.md", text)


if __name__ == "__main__":
    unittest.main()

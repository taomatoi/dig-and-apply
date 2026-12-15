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
        expected = eu + "GB CH NO IS LI HK CN SG JP KR AU NZ US CA".split()
        detailed = re.findall(r"^### ([A-Z]{2}) · ", GUIDE, re.M)
        directory = re.findall(r"^\| ([A-Z]{2}) · ", GUIDE, re.M)
        self.assertCountEqual(detailed, "HK CN GB IE NL DE FI SG JP KR AU NZ US CA".split())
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

    def test_hong_kong_and_mainland_are_separate(self):
        profiles = dict(re.findall(r"^### ([A-Z]{2}) · (.*?)(?=^##)", GUIDE, re.M | re.S))
        mainland = profiles["CN"]
        hk = profiles["HK"]
        for term in ("cpjobs.com", "jobmarket.com.hk", "jobs.hku.hk", "polyu.edu.hk",
                     "hkust.edu.hk", "HKD", "粵語", "普通話", "fresh graduates"):
            self.assertIn(term, hk)
        for term in ("zhipin.com", "51job.com", "liepin.com", "zhaopin.com",
                     "ncss.cn", "shixiseng.com", "gaoxiaojob.com", "CNY", "13薪", "校招"):
            self.assertIn(term, mainland)
        self.assertNotIn("HKD", mainland)
        self.assertNotIn("CNY", hk)
        self.assertNotIn("TW", profiles)

    def test_finland_profile(self):
        entry = GUIDE.split("### FI · Finland", 1)[1].split("\n### ", 1)[0]
        hosts = {urlsplit(url).hostname for url in re.findall(r"\]\(([^)]+)\)", entry)}
        self.assertTrue({"www.workinfinland.com", "tyomarkkinatori.fi", "duunitori.fi",
                         "www.jobly.fi", "jobsinhelsinki.com"} <= hosts)
        for cue in ("Finnish", "Swedish", "katsotaan eduksi", "Etätyö Suomessa",
                    "applications from abroad", "residence permit", "€/kk", "€/h"):
            self.assertIn(cue, entry)

    def test_asia_pacific_profiles(self):
        profiles = dict(re.findall(r"^### ([A-Z]{2}) · (.*?)(?=^##)", GUIDE, re.M | re.S))
        for code, currency, authority in [
            ("JP", "JPY", "www.mofa.go.jp"),
            ("KR", "KRW", "www.visa.go.kr"),
            ("AU", "AUD", "immi.homeaffairs.gov.au"),
            ("NZ", "NZD", "www.immigration.govt.nz"),
        ]:
            with self.subTest(market=code):
                entry = profiles[code]
                self.assertIn(currency, entry)
                hosts = {urlsplit(url).hostname for url in re.findall(r"\]\(([^)]+)\)", entry)}
                self.assertIn(authority, hosts)
                self.assertGreaterEqual(len(hosts), 3)

    def test_packaged_reference(self):
        skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        self.assertIn("| `references/regional-search.md` |", skill)
        for filename in ["references/search-and-verification", "modules/resume-tailor/guide", "modules/job-search/scheduling"]:
            text = (ROOT / f"{filename}.md").read_text(encoding="utf-8")
            self.assertIn("regional-search.md", text)


if __name__ == "__main__":
    unittest.main()

"""Check the install manifest and both public download paths offline."""
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]


def read(path):
    return (ROOT / path).read_text(encoding="utf-8")


class ReleaseTests(unittest.TestCase):
    def test_package_manifest_and_links(self):
        skill = read("SKILL.md")
        manifest = re.findall(r"^\| `([\w./-]+)` \|", skill, re.M)
        files = {
            path.relative_to(ROOT).as_posix()
            for folder in ("modules", "assets", "references", "scripts", "shared")
            for path in (ROOT / folder).rglob("*")
            if path.suffix in (".md", ".py", ".html") and path.is_file()
        }
        self.assertCountEqual(manifest, files)
        links = r"(?:modules|references|shared|assets|scripts)/[\w./-]+\.(?:md|py|html)"
        for page in ["SKILL.md"] + [p for p in manifest if p.endswith(".md")]:
            with self.subTest(page=page):
                self.assertFalse(set(re.findall(links, read(page))) - files)

    def test_current_versions_and_links(self):
        heading = read("CHANGELOG.md").split("\n## ", 1)[1].splitlines()[0]
        tag = heading.split()[0]
        self.assertIn(f"Installable version {tag.removeprefix('v')}\n", read("SKILL.md"))
        version = re.search(r"Chat Version ([\d.]+)", heading)[1]
        chat = f"docs/Dig-and-Apply-Chat-v{version}.txt"
        self.assertTrue(read(chat).splitlines()[0].endswith(f"Chat Version {version}"))
        for doc in ("README.md", "README.zh-CN.md"):
            with self.subTest(doc=doc):
                data = read(doc)
                links = re.findall(r"\((docs/Dig-and-Apply-Chat-v[\d.]+\.txt)\)", data)
                self.assertEqual(set(links), {chat})
                tags = re.findall(r"/releases/download/(v[^/\s]+)/dig-and-apply.zip", data)
                self.assertEqual(set(tags), {tag})

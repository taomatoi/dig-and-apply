"""Fictional original CVs. Keep fact and omission checks independent."""
import json
from pathlib import Path
import runpy
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts/check_claims.py"
mapped = runpy.run_path(str(SCRIPT))["mapped_review"]
HK = {
    "R1": {
        "A": "按管理員首次登入、設定權限及匯出報表的操作次序，編寫 8 份圖文指引，交由產品同事核對畫面及操作步驟。",
        "B": "每月整理客戶支援紀錄，按問題類別及使用情境歸納查詢，將重複出現的操作問題加入培訓示範。",
        "C": "協助籌辦 12 場網上工作坊，負責報名確認及會後跟進，將未能即場解答的問題轉交同事跟進。",
    },
    "R2": {
        "D": "核對 6 個班別的報名名單及出席紀錄，整理補課申請供課程主任審批，並按確認結果通知學員。",
        "E": "整理學員在課前提出的查詢，製作一頁網上課室登入指引，供導師隨開課通知發送。",
    },
}


def audit(original, rows):
    lines = {str(i): keys for i, (text, keys) in enumerate(rows, 1)}
    text = "\n".join(t for t, _ in rows)
    return list(mapped(text, {"sources": {}, "lines": lines}, original))


class CoverageTests(unittest.TestCase):
    def test_two_jobs_same_original(self):
        original = {k: v for group in HK.values() for k, v in group.items()}
        for order in ("ABCDE", "CBAED"):
            self.assertEqual(audit(HK, [(original[k], [k]) for k in order]), [])

    def test_shortened_without_changing_count(self):
        short = ["編寫圖文指引。", "整理客戶查詢。", "協助籌辦網上工作坊。", "核對報名名單。", "製作登入指引。"]
        results = audit(HK, [(v, [k]) for k, v in zip("ABCDE", short)])
        self.assertEqual(sum("shortening" in f for _, f, _ in results), 2)
        self.assertEqual(sum("lost quantity" in f for _, f, _ in results), 3)

    def test_deleted_contributions_and_role(self):
        few = audit(HK, [("編寫圖文指引。", ["A"]), ("核對報名名單。", ["D"])])
        self.assertEqual(sum("omitted contribution" in f for _, f, _ in few), 3)
        self.assertIn(("-", "check omitted role or project", "R2"),
                      audit(HK, [(HK["R1"]["A"], ["A"])]))

    def test_merges_and_splits(self):
        original = {"P": {"A": "核对报名记录。", "B": "整理讲师反馈。"}}
        self.assertFalse(audit(original, [("核对报名记录，整理讲师反馈。", ["A", "B"])]))
        short = audit(original, [("整理报名和反馈。", ["A", "B"])])
        self.assertTrue(any("shortening" in k for _, k, _ in short))
        self.assertFalse(audit({"P": {"A": "核对报名记录，整理讲师反馈。"}},
                               [("核对报名记录。", ["A"]), ("整理讲师反馈。", ["A"])]))

    def test_numbers_are_local_to_a_citation(self):
        original = {"P": {"A": "Wrote 8 guides for learners.", "B": "Revised 8 guides."}}
        result = audit(original, [("Wrote guides for new learners.", ["A"]),
                                  ("Revised 8 guides.", ["B"])])
        self.assertEqual(result, [(1, "check lost quantity or date", "P / A: 8 guides")])

    def test_different_scripts(self):
        result = audit({"P": {"A": "Wrote 8 illustrated guides for new hires at the store."}},
                       [("編寫新員工圖文指引。", ["A"])])
        self.assertFalse(any("shortening" in k for _, k, _ in result))
        self.assertTrue(any("lost quantity" in k for _, k, _ in result))

    def test_invented_details_still_flagged(self):
        flags = audit(HK, [("獨立主導 20 場網上工作坊。", ["C"])])
        self.assertTrue(any("responsibility" in k for _, k, _ in flags))
        self.assertTrue(any("quantity or date" == k for _, k, _ in flags))

    def test_bad_inventory_or_overwrite(self):
        for data in [{}, {"R": {}}, {"R": {"A": ""}}, {"R": {"A": "x"}, "P": {"A": "y"}}]:
            with self.assertRaises(ValueError):
                audit(data, [("x", ["A"])])
        with self.assertRaises(ValueError):
            list(mapped("x", {"sources": {"A": "x"}, "lines": {"1": ["A"]}}, HK))

    def test_cli_requires_map_and_accepts_pdf_check(self):
        with tempfile.TemporaryDirectory() as folder:
            def check(*args):
                return subprocess.run([sys.executable, "-IB", str(SCRIPT), "draft.txt",
                                       "--strict", "--baseline", "original.json", *args],
                                      cwd=folder, capture_output=True, text=True)
            d = Path(folder)
            text = HK["R1"]["A"]
            (d / "draft.txt").write_text(text, encoding="utf-8")
            (d / "map.json").write_text('{"sources":{},"lines":{"1":["A"]}}')
            self.assertEqual(check("draft.txt").returncode, 2)
            for data, code in [(None, 2), (HK, 1), ({"R": {"A": text}}, 0)]:
                (d / "original.json").write_text(json.dumps(data))
                result = check("--map", "map.json", "--rendered-text", "draft.txt")
                self.assertEqual(result.returncode, code, result.stdout + result.stderr)

    def test_all_full_cv_paths(self):
        guide = (ROOT / "modules/resume-tailor/guide.md").read_text(encoding="utf-8")
        self.assertIn("--baseline original.json", guide)
        self.assertIn("same complete original", guide)
        self.assertIn("Too short", guide)
        for old in ["Keep each resume one page", "- One page.", "usually 2–3 bullets"]:
            self.assertNotIn(old, guide)
        self.assertNotIn("Keep the one-page default",
                         (ROOT / "references/regional-search.md").read_text(encoding="utf-8"))

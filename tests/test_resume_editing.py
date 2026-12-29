"""Fictional editing regressions. Run with unittest, no model or network needed."""
import json
from pathlib import Path
import runpy
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts/check_claims.py"
helpers = runpy.run_path(str(SCRIPT))
attribution = helpers["attribution_review"]
edit = helpers["editing_review"]


class Attribution(unittest.TestCase):
    def assert_swaps(self, examples):
        for good, wrong in examples:
            with self.subTest(good=good):
                self.assertEqual(list(attribution(good, good)), [])
                flags = list(attribution(wrong, good))
                self.assertGreaterEqual(len(flags), 2, flags)

    def test_swapped_english(self):
        self.assert_swaps([
            ("I flagged duplicate records. My supervisor merged the records.",
             "My supervisor flagged duplicate records and I merged the records."),
            ("I reproduced the issue. Engineers fixed the login error.",
             "Engineers reproduced the issue and I fixed the login error."),
            ("I notified group leads. My supervisor chose the venue.",
             "My supervisor notified group leads and I chose the venue."),
            ("I designed the exercises. Two instructors used the exercises with volunteers.",
             "Two instructors designed the exercises and I used the exercises with volunteers."),
        ])

    def test_swapped_chinese(self):
        self.assert_swaps([
            ("我标记重复记录，主管合并记录。", "主管标记重复记录，我合并记录。"),
            ("我复现登录问题，技术人员修复故障。", "技术人员复现登录问题，我修复故障。"),
            ("我通知小组负责人，主管选择新场地。", "主管通知小组负责人，我选择新场地。"),
            ("我设计练习，两位老师使用练习。", "两位老师设计练习，我使用练习。"),
            ("我核對資料，主管合併資料。", "主管核對資料，我合併資料。"),
            ("我聯絡義工，主管選定場地。", "主管聯絡義工，我選定場地。"),
        ])

    def test_implicit_actor_and_translation(self):
        for source, wrong, right in [
            ("我标记重复记录，主管合并记录。", "Flagged and merged records.",
             "Flagged duplicate records and sent them to my supervisor for merging."),
            ("I flagged records. My supervisor merged the records.",
             "標記並合併紀錄。", "標記紀錄後交主管合併。"),
            ("I reproduced the issue. Engineers fixed it.",
             "Reproduced and fixed the issue.", "Reproduced the issue that engineers fixed."),
            ("Two instructors used my exercises with volunteers.",
             "Used my exercises with volunteers.", "Designed exercises used by two instructors."),
        ]:
            with self.subTest(wrong=wrong):
                self.assertTrue(list(attribution(wrong, source)))
                self.assertFalse(list(attribution(right, source)))

    def test_negative_and_coordinated_clauses(self):
        source = "I verified the records. The director approved and published the report."
        for valid in ("I verified the records but never published the report.",
                      "Verified records. The manager approved and released the report.",
                      "The report was approved by the director."):
            self.assertFalse(list(attribution(valid, source)))
        self.assertTrue(list(attribution("Verified records and published the report.", source)))
        self.assertFalse(list(attribution("使用 Google Slides 设计练习。", "我设计练习。老师使用练习。")))

    def test_omitted_return_to_candidate(self):
        examples = [
            ("主管選定替代場地。我逐一致電 4 位小組負責人，確認各人已收到更改場地的通知。",
             "活動開始前 90 分鐘突遇停水，主管選定替代場地後，逐一致電 4 位小組負責人，確認各人已收到更改場地的通知。",
             "主管選定替代場地後，我逐一致電 4 位小組負責人，確認各人已收到更改場地的通知。"),
            ("主管选择场地。我联系四位负责人。",
             "主管选择场地后，联系四位负责人。", "主管选择场地后，我联系四位负责人。"),
            ("技术人员修复了故障。我核对了记录。",
             "技术人员修复故障，随后核对记录。", "技术人员修复故障后，我核对了记录。"),
            ("兩位教師審閱教材。我修改了三處歧義。",
             "兩位教師審閱教材後再修改三處歧義。", "兩位教師審閱教材後，我修改了三處歧義。"),
            ("主管確認地點。我致電組長。", "主管確認地點後，致電組長。", "主管確認地點後，我致電組長。"),
            ("The manager confirmed the room. I contacted the hosts.",
             "Once the manager confirmed the room, contacted the hosts.",
             "Contacted the hosts once the manager confirmed the room."),
            ("My supervisor chose the venue. I called four group leads.",
             "After my supervisor chose the venue, called four group leads.",
             "Called four group leads after my supervisor chose the venue."),
            ("I checked the records. Engineers fixed the issue.",
             "Engineers fixed the issue, then checked the records.",
             "Checked the records after engineers fixed the issue."),
            ("The director approved the notice. I sent it to learners.",
             "After the notice was approved by the director, sent it to learners.",
             "Sent the notice to learners after the director approved it."),
            ("主管批准了通知。我把通知发给了学员。",
             "Once the supervisor approved the notice, sent it to learners.",
             "Sent the notice to learners once the supervisor approved it."),
        ]
        for source, draft, clear in examples:
            with self.subTest(draft=draft):
                self.assertEqual([kind for kind, _ in attribution(draft, source)],
                                 ["review omitted subject"])
                self.assertEqual(list(attribution(clear, source)), [])

    def test_same_actor_and_independent_bullets(self):
        for source, draft in [
            ("我核對資料，標記重複紀錄。", "核對資料，標記重複紀錄。"),
            ("I checked and flagged the records.", "Checked the records, then flagged duplicates."),
            ("主管選定場地。主管致電組長。", "主管選定場地後，逐一致電組長。"),
            ("My supervisor chose the venue and called each lead.",
             "My supervisor chose the venue, then called each lead."),
            ("My supervisor chose the venue. I called each lead.",
             "My supervisor chose the venue. Called each lead."),
            ("主管批准通知。我发给学生。", "主管批准后，我发给学生。"),
            ("The director approved the notice. My colleagues sent it.",
             "After the director approved the notice, my colleagues sent it."),
        ]:
            with self.subTest(draft=draft):
                self.assertEqual(list(attribution(draft, source)), [])

    def test_omission_uses_specific_citations(self):
        data = {"sources": {"a": "主管選定場地。我致電組長。", "b": "主管選定場地。主管致電組長。"},
                "lines": {"1": ["a"], "2": ["b"]}}
        rows = "主管選定場地後，逐一致電組長。\n主管選定場地，致電組長。"
        alerts = list(helpers["mapped_review"](rows, data))
        self.assertEqual([i for i, k, _ in alerts if k == "review omitted subject"], [1])

    def test_mapped_not_pooled(self):
        m = {"sources": {"S1": "I marked records and my supervisor merged them.",
                         "S2": "I merged files."}, "lines": {"1": ["S1"], "2": ["S2"]}}
        flags = list(helpers["mapped_review"]("Marked and merged records.\nMerged files.", m))
        actor_lines = [i for i, kind, detail in flags if kind == "check actor for action"]
        self.assertEqual(actor_lines, [1])


class Editing(unittest.TestCase):
    def test_length_cues_respect_boundaries(self):
        rows = ["- " + "填 " * 60, "• " + "例" * 61, "- " + "one " * 30,
                "1. " + "two " * 31, "Heading " * 40]
        result = list(edit("\n".join(rows), {"lines": {}}))
        self.assertEqual([n for n, _, _ in result], [2, 4])

    def test_group_distinct_lines_by_story(self):
        mapping = {"lines": {"1": ["a", "b"], "2": ["c"], "3": ["d"], "4": ["b"]}}
        bank = {k: {"story": "E" if k != "c" else "X"} for k in "abcd"}
        rows = "- Checked records.\n- Scheduled shifts.\n- Flagged pairs."
        self.assertEqual(list(edit(rows, mapping, bank)), [])
        flags = list(edit(rows + "\n- Routed pairs for review.", mapping, bank))
        self.assertEqual(len(flags), 1)
        self.assertIn("lines [1, 3, 4]", flags[0][2])

    def test_longest_secondary(self):
        mapping = {"lines": {"1": ["a"], "2": ["b"]}}
        role = {"duties": [{"selected": ["a"]}]}
        rows = "- 核对原始报名记录。\n- " + "辅助经历" * 10
        self.assertEqual(list(edit(rows, mapping)), [])
        self.assertEqual([i for i, _, _ in edit(rows, mapping, role=role)], [2])
        role["duties"][0]["selected"].append("b")
        self.assertEqual(list(edit(rows, mapping, role=role)), [])

    def test_review_total_space_before_accepting_split(self):
        bank = {k: {"story": story} for k, story in
                [("a", "core"), ("b", "support"), ("c", "support")]}
        mapping = {"lines": {"1": ["a"], "2": ["b"], "3": ["c"]}}
        role = {"duties": [{"selected": ["a"]}]}
        lines = "- " + "主" * 45 + "\n- " + "輔" * 27 + "\n- " + "例" * 28
        self.assertEqual(list(edit(lines, mapping, bank, role)),
                         [(2, "review total space for secondary story", "support")])
        flags = list(edit(lines[:-20], mapping, bank, role))
        self.assertEqual(flags, [(2, "review split secondary story", "support")])
        role["duties"][0]["selected"].append("b")
        self.assertEqual(list(edit(lines, mapping, bank, role)), [])

    def test_cli_edit_flag_is_opt_in(self):
        with tempfile.TemporaryDirectory() as tmp:
            line = " ".join(["example"] * 31)
            data = {"sources": {"a": line}, "lines": {"1": ["a"]}}
            (Path(tmp)/"resume").write_text("- " + line, encoding="utf-8")
            (Path(tmp)/"map").write_text(json.dumps(data), encoding="utf-8")
            def check(*args):
                return subprocess.run([sys.executable, "-IB", str(SCRIPT), "resume",
                                       "--strict", *args], cwd=tmp, capture_output=True, text=True)
            self.assertEqual(check("--edit").returncode, 2)
            self.assertEqual(check("--map", "map").returncode, 0)
            result = check("--map", "map", "--edit")
            self.assertEqual(result.returncode, 1)
            self.assertIn("review long bullet", result.stdout)

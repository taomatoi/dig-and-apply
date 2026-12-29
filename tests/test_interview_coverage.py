"""Offline checks for full resumes, using fictional evidence only."""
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

CV = "Answered onboarding questions from new hires by email."
GUIDES = "Created 16 onboarding guides with annotated screenshots."
USE = "Two team leads used the guides to train new hires."
BASE = {"R1": {"A": CV}}
FACTS = {"A": CV, "E1": GUIDES, "E2": USE}
PLAN = {
    "E1": {"source": GUIDES, "keep": ["16", "annotated screenshots"]},
    "E2": {"source": USE, "keep": ["two team leads", "train new hires"]},
    "E3": {"source": "Booked a party venue.", "omit": "Unrelated to onboarding."},
}


def audit(rows, plan=PLAN, baseline=BASE):
    mapping = {"sources": {}, "lines": {str(i): ids for i, (_, ids) in enumerate(rows, 1)}}
    return list(mapped("\n".join(text for text, _ in rows), mapping, baseline, plan))


class InterviewCoverage(unittest.TestCase):
    def cli(self, draft, data, baseline=None, plan=None, rendered=None):
        with tempfile.TemporaryDirectory() as folder:
            d = Path(folder)
            (d / "draft.txt").write_text(draft, encoding="utf-8")
            cmd = [sys.executable, "-IB", str(SCRIPT), "draft.txt", "--strict"]
            for name, obj in (("map", data), ("baseline", baseline), ("plan", plan),
                              ("rendered-text", rendered)):
                if obj is not None:
                    path = d / name
                    path.write_text(obj if isinstance(obj, str) else json.dumps(obj), encoding="utf-8")
                    cmd.extend(["--" + name, str(path)])
            return subprocess.run(cmd, cwd=d, capture_output=True, text=True)

    def test_six_original_cases_without_new_options(self):
        for label, old, kept, expected in [
            ("missing both interview facts", ["A"], ["A"], ["additional evidence | E1", "additional evidence | E2"]),
            ("same facts in old CV", list(FACTS), ["A"], ["omitted contribution | R1 / E1",
                                                          "omitted contribution | R1 / E2", "substantial shortening"]),
            ("no old CV", [], ["A"], ["additional evidence | E1", "additional evidence | E2"]),
            ("complete", ["A"], list(FACTS), []),
            ("only adoption missing", ["A"], ["A", "E1"], ["additional evidence | E2"]),
            ("invented number", ["A"], ["A", "E1"], ["quantity or date | 60",
                                                    "lost quantity or date | E1: 16", "additional evidence | E2"]),
        ]:
            with self.subTest(case=label):
                draft = "\n".join(FACTS[k] for k in kept)
                if label == "invented number":
                    draft = draft.replace("16", "60")
                data = {"sources": {k: v for k, v in FACTS.items() if k not in old},
                        "lines": {str(i): [k] for i, k in enumerate(kept, 1)}}
                result = self.cli(draft, data, {"R1": {k: FACTS[k] for k in old}} if old else None)
                self.assertEqual(result.returncode, int(bool(expected)), result.stderr)
                self.assertIn(f"{len(expected)} flags.", result.stdout)
                for alert in expected:
                    self.assertIn(alert, result.stdout)

    def test_plan_survives_empty_draft_sources(self):
        result = self.cli(CV, {"sources": {}, "lines": {"1": ["A"]}}, BASE, PLAN)
        self.assertEqual(result.returncode, 1)
        self.assertIn("2 flags.", result.stdout)
        self.assertIn("E1", result.stdout)
        self.assertIn("E2", result.stdout)
        self.assertNotIn("E3", result.stdout)

    def test_citations_alone_do_not_count(self):
        flags = audit([("Supported onboarding.", ["E1", "E2"])], baseline=None)
        self.assertIn((1, "check lost detail", "E2: train new hires"), flags)
        self.assertIn((1, "check lost detail", "E1: annotated screenshots"), flags)

    def test_method_missing_despite_right_number(self):
        flags = audit([("Created 16 onboarding guides.", ["E1"]), (USE, ["E2"])], baseline=None)
        self.assertEqual(flags, [(1, "check lost detail", "E1: annotated screenshots")])

    def test_merged_new_resume_and_final_export(self):
        draft = "Created 16 onboarding guides with annotated screenshots that two team leads used to train new hires."
        data = {"sources": {}, "lines": {"1": ["E1", "E2"]}}
        ok = self.cli(draft, data, plan=PLAN, rendered=draft.replace("with ", "with\n"))
        self.assertEqual(ok.returncode, 0, ok.stdout + ok.stderr)
        bad = self.cli(draft, data, plan=PLAN, rendered=GUIDES)
        self.assertEqual(bad.returncode, 1)
        self.assertIn("PDF text mismatch", bad.stdout)

    def test_detail_must_be_on_its_own_line(self):
        flags = audit([(GUIDES, ["E1"]), ("Used the guides.", ["E2"]),
                       ("Two team leads used the guides to train new hires.", ["E1"])], baseline=None)
        self.assertIn((2, "check lost detail", "E2: two team leads"), flags)

    def test_job_specific_omission(self):
        other = dict(PLAN, E2={"source": USE, "omit": "Limit this version to authoring work."})
        rows = [(CV, ["A"]), (GUIDES, ["E1"])]
        self.assertFalse(audit(rows, plan=other))
        self.assertEqual(audit(rows), [("-", "check omitted additional evidence", "E2")])
        self.assertIn((3, "check citation of excluded evidence", "E2"),
                      audit(rows + [(USE, ["E2"])], plan=other))

    def test_chinese_and_traditional(self):
        for source, method in [("制作16份带截图的指南。", "带截图"), ("製作16份帶截圖的指南。", "帶截圖")]:
            plan = {"E1": {"source": source, "keep": ["16", method]}}
            self.assertFalse(audit([(source, ["E1"])], plan, None))
            flags = audit([(source.replace(method, ""), ["E1"])], plan, None)
            self.assertIn((1, "check lost detail", "E1: " + method), flags)

    def test_no_partial_word_or_number_matches(self):
        plan = {"X": {"source": "16 guides", "keep": ["16", "use"]}}
        flags = audit([("Reuse 116 guides.", ["X"])], plan, None)
        self.assertEqual(sum(k == "check lost detail" for _, k, _ in flags), 2)

    def test_invalid_decisions_and_duplicate_ids(self):
        data = {"sources": {}, "lines": {"1": ["A"]}}
        for bad in [{}, {"X": {"source": "fact", "omit": " "}},
                    {"X": {"source": "fact", "keep": []}}, {"X": {"source": "fact", "keep": "x"}},
                    {"X": {"source": "fact", "keep": ["x"], "omit": "conflict"}},
                    {"A": PLAN["E1"]}, '{"X": {}, "X":{"source":"fact","omit":"cut"}}']:
            with self.subTest(bad=bad):
                self.assertEqual(self.cli(CV, data, BASE, bad).returncode, 2)
        data["sources"]["E1"] = "Changed story."
        self.assertEqual(self.cli(CV, data, BASE, PLAN).returncode, 2)

    def test_chat_workflow_and_downloads(self):
        path = "docs/Dig-and-Apply-Chat-v1.3.2.txt"
        chat = (ROOT / path).read_text(encoding="utf-8")
        self.assertNotRegex(chat, r"https?://|SKILL\.md|scripts/|modules/")
        for i, name in enumerate(["挖掘经历", "探索方向", "搜索岗位", "定制简历", "职业复盘"], 1):
            self.assertEqual(chat.count(f"【{i}　{name}】"), 1)
        body = chat.split("【4　定制简历】")[1].split("【5　职业复盘】")[0]
        for phrase in ("本次访谈", "没有原 CV", "先定选材再写", "换岗位重选",
                       "实际采用情况", "补回原意再复查", "只要正文或文件", "没用及原因"):
            self.assertIn(phrase, body)
        for doc in ("README.md", "README.zh-CN.md"):
            readme = (ROOT / doc).read_text(encoding="utf-8")
            self.assertIn(f"]({path})", readme)
            self.assertIn("/v0.15.2-beta/dig-and-apply.zip", readme)

    def test_installed_workflow(self):
        for name in ("modules/resume-tailor/guide.md", "shared/fact-checking.md"):
            guide = (ROOT / name).read_text(encoding="utf-8")
            self.assertIn("--plan plan.json", guide)
            self.assertIn("--baseline original.json", guide)

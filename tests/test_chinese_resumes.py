"""Simplified and Traditional Chinese cases. All examples are fictional."""
from pathlib import Path
import runpy
import unittest

ROOT = Path(__file__).resolve().parents[1]
helpers = runpy.run_path(str(ROOT / "scripts/check_claims.py"))
review = helpers["review"]


class ChineseClaimTests(unittest.TestCase):
    def assert_flags(self, kind, pairs):
        for source, draft in pairs:
            with self.subTest(source=source, draft=draft):
                flags = list(review(draft, source))
                self.assertTrue(any(kind in reason for _, reason, _ in flags), flags)

    def test_status_and_intent(self):
        self.assert_flags("release status", [
            ("录制了教程，尚未发布", "发布了教程"),
            ("錄製了教學影片，尚未發佈。", "發佈了教學影片。"),
            ("預計下月上線", "課程已上線"),
            ("视频是否发布还不确定", "视频已发布"),
            ("完成了课程上线前的测试", "课程正式上线"),
            ("发布了介绍文章", "系统上线"),
            ("提交试用方案", "方案已被采用"),
            ("協助發佈通告", "發佈通告"),
            ("已完成审批申请", "方案获批"),
        ])

    def test_ownership(self):
        self.assert_flags("personal", [
            ("协助组织课程", "组织课程"),
            ("協助籌備講座", "獨立策劃講座"),
            ("团队共同设计了教材", "设计教材"),
            ("參與製作課件", "製作課件"),
            ("协助经理统筹培训", "统筹培训"),
            ("主管負責排期", "負責排期"),
            ("协助同事使用 Excel 制作表格", "使用 Excel 制作表格"),
        ])

    def test_outcomes(self):
        self.assert_flags("outcome", [
            ("设计清单，旨在提升效率", "设计清单，提升了效率"),
            ("計劃縮短處理時間", "縮短處理時間"),
            ("编写入职手册", "降低错误率"),
            ("提高完成率", "提高满意度"),
            ("提升使用率", "使用率翻倍"),
            ("未能證實效率提升", "效率提升"),
            ("团队提升了完成率", "提升了完成率"),
        ])

    def test_scope_and_cadence(self):
        self.assert_flags("scope", [
            ("协助区域试点", "推广至全国"),
            ("跟進部分流程", "跟進全流程"),
            ("支援兩家分店", "支援全港分店"),
            ("部分员工试用", "全员使用"),
        ])
        self.assert_flags("frequency", [
            ("每周一次", "每周两次"),
            ("定期联络", "每星期联络"),
            ("每週一次", "每週兩次"),
            ("計劃每週舉辦", "每週舉辦"),
        ])

    def test_tools_without_spaces(self):
        self.assert_flags("tool", [
            ("使用Excel整理档案", "使用Python整理档案"),
            ("使用MySQL导出数据", "使用SQL导出数据"),
            ("使用電子表格", "用Excel整理"),
            ("整理客户资料", "用企业微信整理客户资料"),
        ])

    def test_units_and_precision(self):
        self.assert_flags("counted subject", [
            ("涉及约20名用户", "涉及20名用户"),
            ("覆盖80人次", "覆盖80人"),
            ("上升3个百分点", "上升3%"),
            ("逾12位學員", "12位學員"),
            ("制作10份指南", "制作10门课程"),
            ("每场约30人", "每场30人"),
            ("支援20多名客戶", "支援20名客戶"),
            ("负责5万用户", "负责5万次"),
            ("跟进3个月", "跟进3年"),
        ])
        self.assert_flags("quantity", [("三次", "五次"), ("兩名學員", "兩個團隊")])

    def test_valid_rewrites(self):
        for source, draft in [
            ("我用 Excel 制作了表格", "制作了表格"),
            ("我使用Excel整理名单", "使用 Excel 整理名单"),
            ("我协助设计培训课程", "协助设计培训课程"),
            ("尚未上线", "尚未上线"),
            ("錄製教學影片，尚未發佈", "錄製教學影片"),
            ("已發佈課程", "發佈課程"),
            ("已发布教程", "发布教程"),
            ("提高了完成率", "提升完成率"),
            ("使用清单，目標是提高效率", "使用清单，旨在提高效率"),
            ("约 20 名用户", "约20名用户"),
            ("每週兩次", "每週兩次"),
            ("服务12人次", "服务 12 人次"),
            ("協助區域負責人", "協助區域負責人"),
        ]:
            with self.subTest(draft=draft):
                self.assertEqual(list(review(draft, source)), [])

    def test_source_isolation_and_chinese_headings(self):
        data = {"sources":{"a":"录制入职视频", "b":"发布其他资料"}, "lines":{"2":["a"]}}
        flags = list(helpers["mapped_review"]("实习经历\n发布入职视频", data))
        self.assertEqual(len(flags), 2)
        self.assertIn(("-", "check omitted additional evidence", "b"), flags)
        self.assertEqual(flags[0][0], 2)
        self.assertIn("release status", flags[0][1])
        self.assertTrue(list(helpers["mapped_review"]("工作經驗\n組織活動",
                                                     {"sources":{}, "lines":{}})))

    def test_rendered_text(self):
        rendered = helpers["rendered_content"]
        self.assertEqual(rendered("學員支援"), rendered("學員\n支援"))
        self.assertNotEqual(rendered("20人次"), rendered("20人"))
        self.assertNotEqual(rendered("12人"), rendered("1 2人"))

    def test_localized_layout(self):
        html = (ROOT / "assets/resume-zh.html").read_text()
        self.assertIn("size: A4", html)
        self.assertIn("Noto Sans CJK HK", html)
        self.assertNotIn("<script", html.lower())
        self.assertNotIn("https://", html)
        for name in ["SKILL.md", "modules/resume-tailor/guide.md"]:
            doc = (ROOT / name).read_text()
            self.assertIn("references/resume-zh.md", doc)
            self.assertIn("assets/resume-zh.html", doc)

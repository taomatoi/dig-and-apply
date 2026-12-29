"""Deterministic checks with fictional facts. No LLM or external service."""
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


def fact(story, kind, source, *tags):
    return dict(story=story, kind=kind, source=source, tags=list(tags))


def choose(bank, picks):
    return {key: {"source": row["source"], **(
        {"keep": picks[key]} if key in picks else {"omit": "Outside the requested deliverable."}
    )} for key, row in bank.items()}


def audit(bank, picks, rows, duties=None, plan=None, job="J1", base=None):
    data = {"job": job, "sources": {}, "lines": {str(i): keys.split()
            for i, (_, keys) in enumerate(rows, 1)}}
    role = {"job": "J1", "duties": duties} if duties is not None else None
    if plan is None:
        plan = choose(bank, picks)
    return list(mapped("\n".join(t for t, _ in rows), data, base, plan, bank, role))


def duty(task, hint, candidates, selected, **options):
    return dict(task=task, hints=[hint], candidates=candidates.split(),
                selected=selected.split(), **options)


GUIDE = "Created 16 onboarding guides with annotated screenshots."
USE = "Two team leads used the guides to train new hires."
BANK = {"A": fact("E1", "deliverable", GUIDE, "job aids", "customer education"),
        "B": fact("E1", "adoption", USE)}
PICKS = {"A": ["16", "annotated screenshots"], "B": ["two team leads", ["train new hires", "onboard new hires"]]}
ROWS = [(GUIDE, "A"), (USE, "B")]


class Quality(unittest.TestCase):
    def test_preselection_loss(self):
        plan = choose(BANK, PICKS)
        del plan["B"]
        flags = audit(BANK, PICKS, ROWS[:1], plan=plan)
        self.assertIn(("-", "missing selection decision", "B"), flags)

    def test_vague_or_all_excluded(self):
        for reason in ("N/A", "不相关", "Other", "not needed"):
            plan = choose(BANK, {})
            plan["B"]["omit"] = reason
            flags = audit(BANK, {}, [("Answered email.", "R")], plan=plan,
                          base={"intern": {"R": "Answered email."}})
            self.assertTrue(any("unexplained omission" in kind for _, kind, _ in flags))
            self.assertTrue(any("exclusion of all" in kind for _, kind, _ in flags))

    def test_cannot_rewrite_source_or_drop_plan(self):
        plan = choose(BANK, PICKS)
        plan["A"]["source"] = "Created 16 guides."
        self.assertIn(("-", "changed inventory source", "A"), audit(BANK, PICKS, ROWS, plan=plan))
        self.assertIn(("-", "unlisted extra source", "B"),
                      audit({"A": BANK["A"]}, PICKS, ROWS, plan=plan))

    def test_job_identity_and_real_gap(self):
        duties = [duty("Build courses", "curriculum", "", "", gap="Only documentation is confirmed.")]
        self.assertFalse(audit(BANK, PICKS, ROWS, duties))
        self.assertIn(("-", "wrong or missing job in line map", "J1"),
                      audit(BANK, PICKS, ROWS, duties, job="J9"))
        duties[0].pop("gap")
        self.assertIn(("-", "unexplained duty gap", "Build courses"), audit(BANK, PICKS, ROWS, duties))

    def test_skipped_candidate_and_priority(self):
        d = [duty("Prove use", "two team leads", "B", "B"), duty("Author", "job aids", "A", "A")]
        self.assertTrue(any("visibility" in k for _, k, _ in audit(BANK, PICKS, ROWS, d)))
        self.assertFalse(audit(BANK, PICKS, ROWS[::-1], d))
        d[0].update(selected=[], gap="No uptake documented.")
        self.assertTrue(any("skipped candidates" in k for _, k, _ in audit(BANK, PICKS, ROWS, d)))

    def test_tags_not_evidence(self):
        rows = [(GUIDE[:-1] + " for customer education.", "A"), ROWS[1]]
        flags = audit(BANK, PICKS, rows)
        self.assertTrue(any("search label" in k for _, k, _ in flags))

    def test_wrong_actors_intent_and_impact(self):
        for claim, flag in [
            ("Created 16 onboarding guides with annotated screenshots and trained two team leads to train new hires.", "trainer"),
            ("Created 16 onboarding guides with annotated screenshots for two team leads to train new hires.", "actual use"),
            ("Created 16 onboarding guides with annotated screenshots that two team leads used to train new hires, reducing onboarding time.", "new effect")]:
            with self.subTest(claim=claim):
                self.assertTrue(any(flag in k for _, k, _ in audit(BANK, PICKS, [(claim, "A B")])))

    def test_safe_paraphrase_and_repetition(self):
        self.assertFalse(audit(BANK, PICKS, [(GUIDE, "A"), (USE.replace("train", "onboard"), "B")]))
        self.assertTrue(any("repeated" in k for _, k, _ in audit(BANK, PICKS, ROWS+ROWS[:1])))

    def test_quantity_switch(self):
        bank = {"A": fact("E", "action", "Wrote 12 guides for staff."),
                "B": fact("E", "action", "Edited 4 guides for students.")}
        flags = audit(bank, {"A": ["guides"], "B": ["guides"]},
                      [("Wrote 4 guides for staff and edited 12 guides for students.", "A B")])
        self.assertTrue(any("each number" in k for _, k, _ in flags))

    def test_cross_story(self):
        bank = dict(BANK, B=fact("E2", "adoption", "Two team leads used a video to train new hires."))
        flags = audit(bank, PICKS, [(GUIDE[:-1]+" that two team leads used to train new hires.", "A B")])
        self.assertTrue(any("cross-story" in k for _, k, _ in flags))

    def test_role_status_purpose(self):
        for kind, source, claim, flag in [
            ("title", "Marketing intern", "Senior marketing manager", "seniority"),
            ("action", "Recorded a training video.", "Published a training video.", "release status"),
            ("collaborator", "我整理了问答。由老师授课。", "整理问答并授课。", "trainer"),
            ("purpose", "Goal was to improve retention.", "Improved retention.", "purpose versus result")]:
            with self.subTest(claim=claim):
                bank = {"A": fact("E", kind, source)}
                self.assertTrue(any(flag in k for _, k, _ in audit(bank, {"A": [claim]}, [(claim, "A")])))

    def test_unreviewed_ids_and_invalid_tags(self):
        with self.assertRaises(ValueError):
            audit(BANK, PICKS, ROWS, [duty("Teach", "instructor", "A", "B")])
        with self.assertRaises(ValueError):
            audit(dict(BANK, A=dict(BANK["A"], tags="not a list")), PICKS, ROWS)

    def test_cli_documented_examples(self):
        guide = (ROOT / "shared/fact-checking.md").read_text(encoding="utf-8")
        examples = [json.loads(s.split('```')[0]) for s in guide.split('```json\n')[1:5]]
        with tempfile.TemporaryDirectory() as tmp:
            args = [sys.executable, "-IB", str(SCRIPT), "draft", "--strict"]
            for flag, item in zip(("inventory", "role", "plan", "map"), examples):
                (Path(tmp)/flag).write_text(json.dumps(item))
                args += ["--"+flag, flag]
            def run():
                return subprocess.run(args, cwd=tmp, capture_output=True, text=True)
            (Path(tmp)/"draft").write_text(GUIDE[:-1] + " that two team leads used to train new hires.")
            result = run()
            self.assertEqual(result.returncode, 0, result.stdout+result.stderr)
            (Path(tmp)/"draft").write_text("Supported onboarding.")
            self.assertEqual(run().returncode, 1)
            (Path(tmp)/"inventory").write_text('{"X":{}}')
            self.assertEqual(run().returncode, 2)

    def test_chat_compatibility_and_pass_order(self):
        chat = (ROOT / "docs/Dig-and-Apply-Chat-v1.3.2.txt").read_text(encoding="utf-8")
        for word in ["DA/1", "不要求重建", "检索标签（非证据）", "最强的落选事实", "目标",
                     "保留原编号", "他人分工", "不调用外部评审", "重查受影响的事实"]:
            self.assertIn(word, chat)
        self.assertLess(chat.index("招聘者复审"), chat.index("事实复审"))
        self.assertLess(chat.index("事实复审"), chat.index("编辑复审"))


class FiveRoles(unittest.TestCase):
    def test_five_roles_three_variants(self):
        # Handwritten controls. They test omission detection, not hiring decisions.
        examples = [
            ("Customer educator", "self-service", "Wrote a setup guide for new customers.", "setup guide"),
            ("Training coordinator", "logistics", "Scheduled workshop rooms and confirmed registrations.", "registrations"),
            ("Operations associate", "data quality", "Reconciled 800 enrollment records.", "800"),
            ("Learning designer", "assessment", "Built branching exercises for new staff.", "exercises"),
            ("Support agent", "troubleshooting", "Resolved login issues by email.", "login issues"),
        ]
        inv = {f"E{i}": fact(f"E{i}", "action", source, tag)
               for i, (_, tag, source, _) in enumerate(examples, 1)}
        for i, (title, tag, source, phrase) in enumerate(examples, 1):
            with self.subTest(title=title):
                key = f"E{i}"
                picks = {key: [phrase]}
                aligned = [duty(title, tag, key, key)]
                rows = [(source, key)]
                self.assertEqual(audit(inv, picks, rows, aligned), [])
                plan = choose(inv, picks)
                del plan[key]
                wrong = next(k for k in inv if k != key)
                other = [(inv[wrong]["source"], wrong)]
                plan[wrong] = {"source": other[0][0], "keep": [other[0][0]]}
                missing = audit(inv, {}, other, plan=plan)
                self.assertIn(("-", "missing selection decision", key), missing)
                skipped = audit(inv, {wrong: [other[0][0]]}, other, [duty(title, tag, wrong, wrong)])
                self.assertTrue(any("overlooked candidate" in k for _, k, _ in skipped))

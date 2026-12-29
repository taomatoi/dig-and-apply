"""Surface possible discrepancies for human review, never certify facts."""
import argparse
import json
from pathlib import Path
import re
import unicodedata

# Compare whole quantities, including common English qualifiers, units and time spans.
NUMBER = r"(?:\d{1,3}(?:,\d{3})+|\d+)(?:\.\d+)?"
VALUE = rf"[$£€]?[+-]?{NUMBER}(?:\s*[-–—]\s*{NUMBER})?\+?"
UNIT = (r"years?|months?|weeks?|days?|hours?|minutes?|seconds?|hrs?|mins?|"
        r"people|users?|teams?|students?|learners?|employees?|clients?|"
        r"(?:regional|team|project|sales|department|country|local|area|site)[ \t]+(?:leads?|managers?|directors?|coordinators?)|"
        r"teaching[ \t]+assistants?|regions?|offices?|markets?|sites?|branches|branch|departments?|locations?|countries|country|"
        r"documents?|sections?|files?|managers?|supervisors?|assistants?|groups?|schools?|"
        r"participants?|leads?|projects?|guides?|sessions?|courses?|"
        r"attendees?|interns?|classes|class|workshops?|articles?|tutorials?|"
        r"tickets?|issues?|videos?|reports?|instructors?|teachers?|customers?|"
        r"(?:help|training|support|corporate)[ \t]+(?:articles?|videos?|tickets?|workshops?)|"
        r"percent(?:age points?)?|million|billion|[kKmM]")
HAN = r"[\u3400-\u9fff]"
ZH_UNIT = (
    r"(?:名|位|个|個|家|份|场|場|所|次|篇|门|門|条|條|套|部|节|節|间|間|项|項|支|批|座)?"
    r"(?:区域负责人|區域負責人|地区负责人|地區負責人|负责人|負責人|区域|區域|地区|地區|"
    r"团队|團隊|员工|員工|学生|學生|学员|學員|客户|客戶|项目|項目|文档|文件|指南|课程|課程|"
    r"培训|培訓|用户|用戶|学校|學校|国家|國家|部门|部門|门店|門店|分店|城市|社群|工作坊|"
    r"讲座|講座|活动|活動|报告|報告|订单|訂單|工单|工單|视频|視頻|影片|教程|教材|"
    r"百分点|百分點|人次|人|次|小时|小時|分钟|分鐘|天|周|週|个月|個月|年|月|日|元|企业|企業)"
    r"|人次|人|次|场|場|份|家|篇|条|條|倍|[万萬亿億](?:人次|人|元|名?用户|名?用戶|次|份)?")
ZH_APPROX = r"(?:大约|大約|约|約|近|超过|超過|超|逾|至少|至多|最多|不足|不到|将近|將近|不超过|不超過|累计约|累計約)"
QUANTITY = re.compile(
    rf"(?<![\d.])(?:(?:about|nearly|around|approximately|up to|at least|over|"
    rf"more than|less than|under)\s+|[~<>≤≥]\s*|{ZH_APPROX}[ \t]*)?{VALUE}"
    rf"(?:[ \t]*%|[ \t-]*(?:{UNIT})\b|[ \t]*(?:[多余餘]?[ \t]*(?:{ZH_UNIT})|[多余餘]))?"
    rf"(?:以上|以下|左右)?", re.IGNORECASE)
# Keep written counts as written. Equating 二十 with 20 is a human review decision.
ZH_COUNT = re.compile(
    rf"(?:{ZH_APPROX})?[零〇一二两兩三四五六七八九十百千万萬亿億]{{1,16}}[多余餘]?"
    rf"(?:{ZH_UNIT})(?:以上|以下|左右)?")
MONTH = (r"(?:Jan(?:uary)?|Feb(?:ruary)?|Mar(?:ch)?|Apr(?:il)?|May|Jun(?:e)?|"
         r"Jul(?:y)?|Aug(?:ust)?|Sep(?:t(?:ember)?)?|Oct(?:ober)?|Nov(?:ember)?|Dec(?:ember)?)")
DATE = rf"{MONTH}\.?\s+\d{{4}}"
PERIOD = re.compile(rf"\b{DATE}(?:\s*(?:[-–—]|to)\s*(?:{DATE}|present))?\b", re.I)
TERM = re.compile(r"(?<![a-zA-Z0-9_])[A-Z][a-zA-Z0-9]*(?:\.[a-zA-Z0-9]+)*[+#]*(?![a-zA-Z0-9_+#])")
# Title-case nouns at the start of a line can be tools as well as verbs.
TOOLS = {"tableau", "excel", "python", "salesforce", "workday", "slack", "figma",
         "notion", "moodle", "canva", "zendesk", "jira", "asana", "hubspot"}
# Moving from a draft to a public release needs explicit evidence.
RELEASE = re.compile(r"\b(?:publish(?:ed|es|ing)?|launch(?:ed|es|ing)?|released)\b", re.I)
NEGATED_RELEASE = re.compile(
    r"\b(?:never|not|yet to|plan(?:ned)? to)\s+(?:yet\s+)?(?:been\s+)?"
    + RELEASE.pattern, re.I)
UNCERTAIN_RELEASE = re.compile(
    r"\b(?:unknown|unsure|unclear|don't know|do not know|not sure)\b[^.\n]{0,80}"
    + RELEASE.pattern, re.I)
HEADINGS = {"education", "summary", "skills", "experience", "work experience",
            "projects", "professional experience", "selected projects", "languages",
            "求职意向", "求職意向", "个人简介", "個人簡介", "教育背景", "教育经历", "教育經歷",
            "工作经历", "工作經歷", "工作經驗", "实习经历", "實習經歷", "實習經驗", "项目经历",
            "实习与志愿经历", "實習與義工經驗", "項目經歷", "專案經驗", "校园经历", "校園經歷", "技能与证书", "技能與證書",
            "专业技能", "專業技能", "技能", "技能與資格", "语言能力", "語言能力"}


# Each pattern describes a claim that needs explicit evidence. Keep the
# original wording for review. Common English and Chinese patterns only.
OWNERSHIP = {
    "lead": r"\b(?:led(?!\s+to\b)|spearheaded|headed|directed|oversaw|lead(?=\s+(?:\d|the\b|a\b|an\b)))\b|主导|主導|带领|帶領|牵头|牽頭|统筹|統籌",
    "manage": r"\b(?:managed|supervised)\b|管理了|主管了",
    "own": r"\b(?:owned|took ownership of|was responsible for)\b|负责(?!人)|負責(?!人)",
    "independent": r"\b(?:independently|single[- ]handedly|solely)\b|独立(?!站|学院)|獨立(?!站|學院)",
}
CADENCE = {
    "daily": r"\b(?:daily|every day|each day|once a day)\b|每天|每日",
    "weekly": r"\b(?:weekly|every week|each week|once (?:a|per) week)\b|每周|每週|每星期|每[个個]星期|按[周週]",
    "biweekly": r"\b(?:bi[- ]?weekly|every (?:two|other) weeks?)\b|每[两兩二2][周週]|隔[周週]",
    "monthly": r"\b(?:monthly|every month|each month|once a month)\b|每月",
    "quarterly": r"\b(?:quarterly|every quarter|each quarter)\b|每季度?",
    "yearly": r"\b(?:yearly|annually|every year|each year)\b|每年",
}
WEAK_PREFIX = re.compile(
    r"(?:\b(?:never|not|wasn't|weren't|co|helped|assisted|supported|team|manager|"
    r"supervisor|we|they|she|he|jointly|together|planned to|expected to)[ -]+|"
    r"(?:没有|沒有|并未|並未|未|不|协助|協助|参与|參與|共同|团队|團隊|经理|經理|主管|计划|計劃|協同|协同|配合|上司|同事|组长|組長|非))\s*$",
    re.I)
WEAK_SUFFIX = re.compile(r"\s+by\b|\s*(?:未确认|未確認|待确认|待確認)", re.I)
STRONG_PATTERNS = {k: re.compile(v, re.I) for k, v in OWNERSHIP.items()}
FREQUENCY_PATTERNS = {k: re.compile(v, re.I) for k, v in CADENCE.items()}
NEGATIVE_FREQUENCY = re.compile(
    r"(?:\b(?:not|never|no|didn't|don't|possibly|maybe|unknown if)(?:\s+\w+){0,3}\s+|"
    r"(?:并非|並非|不是|非|未确认|未確認))$", re.I)


def claim_terms(text, patterns, *, ownership=False):
    for key, pattern in patterns.items():
        for m in pattern.finditer(text):
            before = text[max(0, m.start() - 45):m.start()]
            after = text[m.end():m.end() + 20]
            if ownership:
                if WEAK_PREFIX.search(before) or WEAK_SUFFIX.match(after):
                    continue
                if re.search(HAN, m.group()) and (ZH_UNCERTAIN.search(before) or ZH_OTHER.search(before)):
                    continue
            elif re.search(HAN, m.group()) and ZH_UNCERTAIN.search(before):
                continue
            elif NEGATIVE_FREQUENCY.search(before) or re.search(r"\bbi-$", before, re.I):
                continue
            yield key, m.group()


def normalize(s):
    s = unicodedata.normalize("NFKC", s).casefold().replace("–", "-").replace("—", "-")
    s = re.sub(r"(?<=\d),(?=\d{3}\b)", "", s)
    s = re.sub(r"\s*-\s*", "-", s)
    s = re.sub(rf"(?<={HAN})[ \t]+(?=\d)|(?<=[\d+])[ \t]+(?={HAN})", "", s)
    return " ".join(s.split()).replace(" %", "%")


def quantities(s):
    for pattern in (QUANTITY, ZH_COUNT, PERIOD):
        for match in pattern.finditer(s):
            yield match.group()


# Review cues for Chinese clauses. The keys distinguish different kinds of
# assertions even when one line cites several excerpts about the same event.
ZH_CUES = {
    "check release status against this specific source": {
        "published": r"发[布佈]|發[布佈]|发[表行]|發[表行]|刊登",
        "live": r"上线|上線|上架|投产|投產|正式启用|正式啟用",
        "adopted": r"采[用纳]|採[用納]|落地|投入使用|投入運作",
        "approval": r"获批|獲批|通过审核|通過審核",
    },
    "check scope": {
        "country": r"全国|全國",
        "hong-kong": r"全港",
        "global": r"全球|世界各地",
        "organization": r"全公司|全集团|全集團|全校|全院|全员|全員|全体员工|全體員工",
        "all": r"所有|全部|全数|全數|全量",
        "end-to-end": r"全流程|全链路|全鏈路|端到端|从零到一|從零到一|全程",
    },
    "check measured outcome": {
        "increase": r"提升|提高|增长|增長|上升|增加|改善",
        "double": r"翻倍",
        "decrease": r"降低|下降|减少|減少|缩短|縮短|节省|節省|节约|節約|下跌",
    },
    "check tool": {tool: re.escape(tool) for tool in (
        "飞书", "飛書", "企业微信", "企業微信", "钉钉", "釘釘", "剪映", "腾讯会议", "騰訊會議")},
}
ZH_PATTERNS = [(kind, key, re.compile(pattern)) for kind, cues in ZH_CUES.items()
               for key, pattern in cues.items()]
ZH_UNCERTAIN = re.compile(
    r"(?:尚未|未曾|未能|未|并非|並非|不曾|没有|沒有|不确定|不確定|尚无|尚無|是否|"
    r"拟|擬|准备|準備|预计|預計|计划|計劃|打算|待|可能|即将|即將|将于|將於|目标|目標|希望|"
    r"預期|预期|有助于|有助於|"
    r"旨在|以便|用于|用於|为了|為了|意在|有望|力求|可望|预定|預定)[^，。！？；,;\n]{0,9}$")
ZH_UNCERTAIN_AFTER = re.compile(
    r"^(?:前|准备|準備|計劃|计划|草案|排期|流程|测试|測試|中|申请|申請|目标|目標|与否|與否|"
    r"后续计划|待确认|待確認|尚未确认|尚未確認|尚不确定|尚不確定|情况未知|情況未知)")
ZH_OTHER = re.compile(r"(?:协助|協助|参与|參與|配合|团队|團隊|同事|导师|導師|主管|经理|經理|"
                      r"组长|組長|共同|协同|協同|支持|我们|我們)[^，。！？；,;\n]{0,16}$")
ZH_TASK = re.compile(r"组织|組織|策划|策劃|设计|設計|开发|開發|主持|制作|製作|搭建|撰写|撰寫|"
                     r"编写|編寫|运营|營運|授课|授課|讲授|講授|协调|協調|执行|執行")
ZH_RATE = re.compile(r"每(?:天|日|周|週|星期|月|季度?|年)[ \t]*[零一二两兩三四五六七八九十\d]+[ \t]*次")
ZH_METRIC = re.compile(r"效率|准确率|準確率|满意度|滿意度|转化率|轉化率|完成率|使用率|"
                       r"成本|时间|時間|时长|時長|工時|工时|错误率|錯誤率|收入|销量|銷量")


def zh_markers(text, *, evidence=False):
    """Return supported assertion types and the original text to display."""
    found = {}
    if not re.search(HAN, text):
        return found
    for clause in re.split(r"[，。！？；,;\n]", text):
        for kind, cue, pattern in ZH_PATTERNS:
            for m in pattern.finditer(clause):
                key = cue
                before, after = clause[max(0, m.start()-28):m.start()], clause[m.end():m.end()+18]
                if kind.startswith(("check release", "check measured")):
                    if (ZH_UNCERTAIN.search(before) or ZH_UNCERTAIN_AFTER.match(after)
                            or before.endswith(("以", "将", "將"))):
                        continue
                if kind == "check measured outcome":
                    metric = ZH_METRIC.search(after[:10]) or ZH_METRIC.search(before[-10:])
                    if metric:
                        key = (key, metric.group())
                if kind.startswith(("check release", "check measured")) and ZH_OTHER.search(before):
                    key = ("shared", key)
                found[kind, key] = m.group()
        for m in ZH_TASK.finditer(clause):
            before = clause[:m.start()].strip()
            if ZH_OTHER.search(before) or ZH_UNCERTAIN.search(before):
                continue
            # Avoid treating a role title such as “课程设计实习生” as a direct assertion.
            # Allow evidence like “我用 Excel 制作…”, but flag dropped assistance
            # only for a direct assertion or a tool-led verb in the draft.
            if evidence or re.fullmatch(
                    r"(?:我|本人|并|並|负责|負責|独立|獨立|亲自|親自)*(?:(?:使用|用|通过|透過|利用).{1,16})?", before):
                found["check personal action", m.group()] = m.group()
        for m in ZH_RATE.finditer(clause):
            if not ZH_UNCERTAIN.search(clause[:m.start()]):
                found["check frequency", normalize(m.group())] = m.group()
    return found


# A deliberately small bilingual vocabulary. Match action families across
# translations, and attribute each predicate separately within the cited line.
# Unknown phrasing still requires a person to check the original.
ACTION_CUES = {
    "flag": r"\b(?:flagged|marked|identified)\b|标记|標記|标出|標出|筛出|篩出",
    "check": r"\b(?:verified|checked|reviewed|validated|confirmed)\b|确认|確認|核对|核對|核查|核实|核實|复核|覆核|审阅|審閱",
    "merge": r"\b(?:merged|deduplicated|consolidated)\b|合并|合併|归并|歸併",
    "reproduce": r"\b(?:reproduced|replicated|recreated)\b|复现|復現|重现|重現",
    "repair": r"\b(?:fixed|repaired|resolved|patched)\b|修复|修復|修好|修正|解决|解決",
    "choose": r"\b(?:chose|chosen|selected|picked|secured|decided on)\b|选定|選定|选择|選擇|挑选|挑選|敲定|选好|選好|(?:決定|决定|定下)(?=[^。！？,，]{0,9}(?:場地|场地|地點|地点|會場|会场))",
    "reserve": r"\b(?:booked|reserved)\b|預訂|预订|預約|预约",
    "send": r"\b(?:sent|emailed|distributed)\b|发送|發送|寄给|寄給|发给|發給",
    "update": r"\b(?:updated|revised)\b|更新|修改",
    "notify": r"\b(?:notified|informed|called|contacted)\b|通知|联络|聯絡|联系|聯繫|致电|致電|打电话|打電話|用电话|用電話",
    "create": r"\b(?:created|designed|developed|wrote|built|authored)\b|设计|設計|製作|制作|撰写|撰寫|编写|編寫",
    "use": r"\b(?:used|adopted)\b|使用|采用|採用|采纳|採納",
    "teach": r"\b(?:taught|trained|instructed|coached|facilitated)\b|授课|授課|讲授|講授|主讲|主講",
    "approve": r"\b(?:approved|authorized|signed off)\b|审批|審批|批准|核准",
    "release": r"\b(?:released|published|launched)\b|发布|發佈|發布|上线|上線",
}
ACTOR_CUES = {
    "self": r"\bI\b|我(?!们|們|的)|本人",
    "manager": r"\b(?:supervisors?|managers?|directors?|team leads?|team leaders?|boss)\b|主管|经理|經理|组长|組長|上司|馆长|館長",
    "technical_staff": r"\b(?:engineers?|engineering(?: team)?|technical (?:staff|team|support)|technicians?|developers?)\b|工程师|工程師|技术(?:人员|同事|团队)|技術(?:人員|同事|團隊)",
    "instructor": r"\b(?:instructors?|trainers?|teachers?|facilitators?)\b|老师|老師|教师|教師|讲师|講師|导师|導師",
    "team": r"\b(?:colleagues?|coworkers?|co-workers?|teammates?|we|our team)\b|同事|团队|團隊|我们|我們",
}
ACTION_RE = re.compile("|".join(f"(?P<{k}>{v})" for k, v in ACTION_CUES.items()), re.I)
ACTOR_RE = re.compile("|".join(f"(?P<{k}>{v})" for k, v in ACTOR_CUES.items()), re.I)
CLAUSE_END = re.compile(r"[。！？；;!?\n]|(?<!\d)\.(?!\d)")
NEGATIVE_ACTION = re.compile(
    r"\b(?:not|never|didn't|did not|wasn't|was not|hasn't|hadn't)(?:\s+\w+){0,2}\s*$"
    r"|(?:不曾|未|没|沒有|没有|并非|並非|不是|并未|並未)(?:由我|由本人|我|亲自|親自|负责|負責|独立|獨立|曾|能|经|經)*$", re.I)


def action_mentions(text):
    """Yield (action, likely actor, possible previous subject) per predicate."""
    for clause in CLAUSE_END.split(text):
        owner, last, previous = "self", 0, None
        for verb in ACTION_RE.finditer(clause):
            prefix = clause[last:verb.start()]
            last = verb.end()
            # The subject of a coordinated verb can carry over. A new explicit
            # subject takes priority. Ignore object nouns before a conjunction.
            part = re.split(r"[,，]|\band\b|然后|然後|随后|隨後|并且|並且", prefix, flags=re.I)[-1]
            # “Based on colleagues' feedback, I corrected…” does not make
            # those colleagues the people who made the correction.
            part = re.sub(r"(?:按|根据|根據|依照|依據|依据)[^，,。]{0,30}(?:意见|意見|反馈|反饋|建议|建議|描述)", "", part)
            subjects = list(ACTOR_RE.finditer(part))
            # A comma can start a new resume clause, but it cannot tell the
            # reader that the speaker took over from the named collaborator.
            carry = None
            if (not subjects and previous and previous != "self"
                    and re.search(r"[,，]|[后後]|\bthen\b", prefix, re.I)):
                carry = previous
            if subjects:
                owner = subjects[-1].lastgroup.replace("_", " ")
            elif re.search(r"[,，]", prefix):
                owner = "self"
            tail = clause[verb.end():verb.end()+50]
            by = re.match(r"\s+by\s+(?:(?:my|the|our|two|\d+|bilingual|project|program)\s+){0,4}", tail, re.I)
            agent = ACTOR_RE.match(tail, by.end()) if by else None
            if NEGATIVE_ACTION.search(part) or ZH_UNCERTAIN.search(part) or re.search(
                    r"(?:协助|協助|配合|参与|參與|帮忙|幫忙|待|拟|擬|计划|計劃|用于|用於|旨在|尚未|预期|預期)[^，,]{0,9}$", part):
                continue
            if re.match(r"的(?:流程|方法|权限|權限)|前|与否|與否|申请|申請|情况|情況|人员|人員", tail):
                continue
            # “收到換場通知” names a notice, not a second act of calling.
            if verb.group() == "通知" and (
                    part.endswith(("的", "换场", "換場", "变更", "變更", "邮件", "電郵"))
                    or re.search(r"(?:收到|接到|发出|發出|发送|發送|寄出)[^，,]{0,15}$",
                                 clause[:verb.start()])):
                continue
            # In Chinese “使用 Excel” identifies the method, not an adopter.
            if verb.lastgroup == "use" and re.match(
                    r"\s*(?:Excel|Google|Canva|PowerPoint|SQL|Python|Word|Sheets|Slides|Figma|Tableau)\b", tail, re.I):
                continue
            # “... for the manager to merge” leaves execution open.
            if re.search(r"(?:交由|交给|交給|转交|轉交|提交给|提交給|送交)[^，,]{1,12}$", part):
                continue
            if agent:
                previous = agent.lastgroup.replace("_", " ")
                yield verb.lastgroup, previous, None
            elif not re.search(r"\b(?:was|were|been|is|are)\s*$", part, re.I):
                previous = owner
                yield verb.lastgroup, owner, carry


def action_pairs(text):
    for action, actor, _ in action_mentions(text):
        yield action, actor


def attribution_review(line, evidence):
    expected = {}
    for action, actor in action_pairs(evidence):
        expected.setdefault(action, set()).add(actor)
    for action, actor, carry in dict.fromkeys(action_mentions(line)):
        owners = expected.get(action, set())
        # A continuation by the same colleague can be correct. Flag a
        # plausible return to the applicant as ambiguity, not as proof
        # that the draft has reversed the two people's responsibilities.
        if carry and ("self" in owners or not owners):
            yield "review omitted subject", f"{action}: clarify who acted after {carry}"
        elif owners and actor not in owners and carry not in owners:
            yield "check actor for action", f"{action}: {actor} vs {', '.join(sorted(owners))}"


# Editing cues are separate from factual errors. Leave the original text and
# evidence decisions untouched, including legitimate exceptions to length.
BULLET = re.compile(r"^\s*(?:[-*•●▪‧]|\d+[.)、])\s*(.+)$")


def editing_review(resume, mapping, inventory=None, role=None):
    """Check physical bullet lines. Never estimate rendered page length."""
    stories, sizes = {}, []
    chosen = {key for duty in (role or {}).get("duties", []) for key in duty["selected"]}
    bank = inventory or {}
    for n, line in enumerate(resume.splitlines(), 1):
        bullet = BULLET.match(line)
        if not bullet:
            continue
        content = bullet[1]
        chinese = re.search(HAN, content)
        size = (len(re.sub(r"\s+", "", content)) if chinese else
                len(re.findall(r"\b\w+(?:[.,'’@-]\w+)*\b", content)))
        limit, unit = (60, "characters") if chinese else (30, "words")
        if size > limit:
            yield n, "review long bullet", f"{size} {unit}"
        ids = mapping["lines"].get(str(n), [])
        for story in sorted({bank[key]["story"] for key in ids if key in bank}):
            stories.setdefault(story, []).append(n)
        if ids and chosen:
            sizes.append((size / limit, n, bool(chosen.intersection(ids))))
    for story, locations in stories.items():
        if len(locations) > 2:
            yield locations[2], "review related steps for merging", f"{story}: lines {locations}"
    # A long secondary example may hide behind several short bullets.
    # A story selected for any core duty is relevant as a whole.
    direct_stories = {bank[key]["story"] for key in chosen if key in bank}
    if direct_stories:
        weights = {n: size for size, n, _ in sizes}
        totals = {story: sum(weights.get(n, 0) for n in locations)
                  for story, locations in stories.items()}
        strongest = max((totals.get(story, 0) for story in direct_stories), default=0)
        for story, locations in stories.items():
            if story in direct_stories or len(locations) < 2:
                continue
            if strongest and totals[story] > strongest:
                yield locations[0], "review total space for secondary story", story
            elif len(locations) == 2:
                yield locations[0], "review split secondary story", story
    primary = [size for size, _, direct in sizes if direct]
    if primary:
        for size, n, direct in sizes:
            if not direct and size > max(0.5, max(primary)):
                yield n, "review space for secondary evidence", "longer than every selected duty bullet"


def review(resume, facts):
    known = {normalize(value) for value in quantities(facts)}
    library = normalize(facts)
    roles = {key for key, _ in claim_terms(facts, STRONG_PATTERNS, ownership=True)}
    frequencies = {key for key, _ in claim_terms(facts, FREQUENCY_PATTERNS)}
    known_numbers = {m.group() for value in known for m in re.finditer(VALUE, value)}
    zh_evidence = set(zh_markers(facts, evidence=True))
    check_release = (NEGATED_RELEASE.search(facts) or UNCERTAIN_RELEASE.search(facts)
                     or not RELEASE.search(facts))
    for i, line in enumerate(resume.splitlines(), 1):
        line = re.sub(r"^(?:[•*]\s*|-\s+)", "", line.strip())
        if not line or normalize(line) in HEADINGS:
            continue
        for kind, detail in attribution_review(line, facts):
            yield i, kind, detail
        for key, wording in claim_terms(line, STRONG_PATTERNS, ownership=True):
            if key not in roles:
                yield i, "check personal responsibility", wording
        for key, wording in claim_terms(line, FREQUENCY_PATTERNS):
            if key not in frequencies:
                yield i, "check frequency", wording
        for marker, wording in zh_markers(line).items():
            kind, key = marker
            if isinstance(key, tuple) and key[0] == "shared" and (kind, key[1]) in zh_evidence:
                continue
            if marker not in zh_evidence:
                yield i, marker[0], wording
        if check_release:
            for verb in RELEASE.finditer(NEGATED_RELEASE.sub("", line)):
                yield i, "check release status against this specific source", verb.group()
        for value in quantities(line):
            if normalize(value) not in known:
                number = re.search(VALUE, normalize(value))
                if number and number.group() in known_numbers and not PERIOD.fullmatch(value):
                    yield i, "check counted subject, unit or qualifier", value
                else:
                    yield i, "quantity or date", value
        for m in TERM.finditer(line):
            term = m.group()
            # Skip likely sentence-initial verbs, retain acronyms and mixed-case tools.
            if (m.start() == 0 and term.istitle() and term.isalpha()
                    and term.casefold() not in TOOLS):
                continue
            if not re.search(r"(?<![a-z0-9_+#])" + re.escape(normalize(term)) + r"(?![a-z0-9_+#])", library):
                yield i, "possible name or tool", term


def original_sources(baseline):
    """Validate a separate pre-draft inventory grouped by role or project."""
    if not isinstance(baseline, dict) or not baseline:
        raise ValueError("empty original inventory")
    entries = {}
    for group, items in baseline.items():
        if not isinstance(group, str) or not group.strip() or not isinstance(items, dict) or not items:
            raise ValueError("invalid original group")
        for key, excerpt in items.items():
            if (not isinstance(key, str) or not key.strip() or key in entries
                    or not isinstance(excerpt, str) or not excerpt.strip()):
                raise ValueError("invalid or duplicate original source")
            entries[key] = excerpt
    return entries


def coverage_review(baseline, lines, citations):
    """Review reverse coverage. A citation alone cannot establish semantic retention."""
    for group, items in baseline.items():
        used = sorted({n for key in items for n in citations.get(key, ())})
        if not used:
            yield "-", "check omitted role or project", group
            continue
        for key, source in items.items():
            if key not in citations:
                yield "-", "check omitted contribution", f"{group} / {key}"
                continue
            # A figure from an unrelated job cannot stand in for this one.
            values = {normalize(v) for i in citations[key] for v in quantities(lines[i-1])}
            for value in dict.fromkeys(quantities(source)):
                if normalize(value) not in values:
                    yield citations[key][0], "check lost quantity or date", f"{group} / {key}: {value}"

        # Count a merged line once. A large cut warrants a second look, never padding.
        original = "".join("".join(items.values()).split())
        draft = "".join("".join(lines[i-1] for i in used).split())
        # Raw character ratios are especially misleading across Chinese and English.
        if bool(re.search(HAN, original)) == bool(re.search(HAN, draft)):
            if len(draft) * 10 < len(original) * 7:
                yield used[0], "check substantial shortening", f"{group}: {len(original)} -> {len(draft)}"


def read_json(path):
    """A repeated source ID or line number must never erase an earlier entry."""
    def unique(pairs):
        result = dict(pairs)
        if len(result) != len(pairs):
            raise ValueError("duplicate key")
        return result
    data = json.loads(path.read_text(encoding="utf-8-sig"), object_pairs_hook=unique)
    if not isinstance(data, dict):
        raise ValueError("expected a JSON object")
    return data


def nonempty(value):
    return isinstance(value, str) and bool(value.strip())


# A library is indexed before reading the job. These are factual roles,
# never search labels or a license to claim a competency.
KINDS = {"action", "method", "deliverable", "adoption", "outcome", "context",
         "collaborator", "purpose", "title", "scope"}
VAGUE = {"", "-", "n/a", "na", "none", "other", "skip", "omit", "not needed",
         "irrelevant", "not relevant", "unrelated", "无", "略", "其他", "不需要",
         "不相关", "不適用", "不适用", "暂无", "无关", "不採用", "不采用", "tbd"}


def specific(value):
    return nonempty(value) and normalize(value).strip(" .。!！") not in VAGUE


def text_list(value):
    return isinstance(value, list) and all(nonempty(x) for x in value)


def inventory_review(inventory, extras, plan, original):
    """Compare the frozen, job-independent source list to the per-job plan."""
    for key, row in inventory.items():
        if (not nonempty(key) or not isinstance(row, dict)
                or set(row) - {"source", "story", "kind", "tags"}
                or not text_list(row.get("tags", []))
                or not nonempty(row.get("source")) or not nonempty(row.get("story"))
                or row.get("kind") not in KINDS or key in original):
            raise ValueError("invalid or colliding inventory record")
        if key not in plan:
            yield "-", "missing selection decision", key
        if key in extras and extras[key] != row["source"]:
            yield "-", "changed inventory source", key
    if inventory and plan and all("omit" in item for item in plan.values()):
        yield "-", "review exclusion of all additional facts", "compare strongest alternatives"
    for key in sorted(extras.keys() - inventory.keys()):
        yield "-", "unlisted extra source", key


def duty_review(role, mapping, sources, citations, plan, inventory):
    """Check decisions, never derive suitability from a count of keywords."""
    duties = role.get("duties")
    if not nonempty(role.get("job")) or not isinstance(duties, list) or not duties:
        raise ValueError("expected a job and ordered duties")
    if mapping.get("job") != role["job"]:
        yield "-", "wrong or missing job in line map", role["job"]
    seen, first_lines = set(), []
    for duty in duties:
        if not isinstance(duty, dict) or not nonempty(duty.get("task")):
            raise ValueError("missing duty")
        task = duty["task"]
        if normalize(task) in seen:
            raise ValueError("repeated duty")
        seen.add(normalize(task))
        candidates, selected = duty.get("candidates"), duty.get("selected")
        for ids in (candidates, selected):
            if not text_list(ids) or len(ids) != len(set(ids)):
                raise ValueError("invalid duty IDs")
        if any(k not in sources and k not in inventory for k in candidates) or not set(selected) <= set(candidates):
            raise ValueError("unknown or unreviewed choice")
        # Compare hints with all indexed records. An alert invites comparison
        # only. Never treat tags, keyword overlap or the job as evidence.
        hints = duty.get("hints", [])
        if not text_list(hints):
            raise ValueError("expected a list of search phrases")
        for key in sorted(sources.keys() | inventory.keys()):
            source = inventory[key]["source"] if key in inventory else sources[key]
            tags = inventory.get(key, {}).get("tags", [])
            if key not in candidates and any(
                    contains_detail(field, hint) for field in [source, *tags] for hint in hints):
                yield "-", "review overlooked candidate", f"{task} / {key}"
        if not selected:
            if not specific(duty.get("gap")):
                yield "-", "unexplained duty gap", task
            elif candidates:
                yield "-", "review skipped candidates for duty", task
        locations = []
        for key in selected:
            if "omit" in plan.get(key, {}) or key not in citations:
                yield "-", "selected evidence missing for duty", f"{task} / {key}"
            else:
                locations.extend(citations[key])
        if locations:
            first_lines.append((min(locations), task))
    if first_lines and min(n for n, _ in first_lines) < first_lines[0][0]:
        yield first_lines[0][0], "review visibility of primary duty", first_lines[0][1]


def plan_sources(plan):
    """Private, per-job decisions made before drafting. Keep them independent of line IDs."""
    if not isinstance(plan, dict) or not plan:
        raise ValueError("empty evidence plan")
    for key, item in plan.items():
        if not nonempty(key) or not isinstance(item, dict) or not nonempty(item.get("source")):
            raise ValueError("invalid plan source")
        if set(item) == {"source", "omit"} and nonempty(item["omit"]):
            continue
        if (set(item) != {"source", "keep"} or not isinstance(item["keep"], list)
                or not item["keep"] or not all(nonempty(x) or (x and text_list(x))
                                               for x in item["keep"])):
            raise ValueError("provide details to keep or a reason to omit")
    return {key: item["source"] for key, item in plan.items()}


def contains_detail(line, phrase):
    # Literal cues in the target language, never a semantic verdict.
    token = re.escape(normalize(phrase))
    if re.match("[a-z0-9]", token):
        token = r"(?<![a-z0-9])" + token
    if re.search("[a-z0-9]$", token):
        token += r"(?![a-z0-9])"
    return re.search(token, normalize(line)) is not None


def library_review(extras, plan, lines, citations):
    """Every additional fact needs a destination or a reason, even without a CV."""
    for key, source in extras.items():
        decision = plan.get(key, {})
        used = citations.get(key, [])
        if "omit" in decision:
            if used:
                yield used[0], "check citation of excluded evidence", key
            continue
        if not used:
            yield "-", "check omitted additional evidence", key
            continue
        targets = [lines[i-1] for i in used]
        for phrase in decision.get("keep", []):
            options = phrase if isinstance(phrase, list) else [phrase]
            if not any(contains_detail(line, option) for option in options for line in targets):
                yield used[0], "check lost detail", f"{key}: {' / '.join(options)}"
        values = {normalize(v) for line in targets for v in quantities(line)}
        for value in dict.fromkeys(quantities(source)):
            if normalize(value) not in values:
                yield used[0], "check lost quantity or date", f"{key}: {value}"


# Narrow review cues only. A reviewer still compares the original sentences.
USES = re.compile(r"\b(?:used|uses|adopted|adopts|relied on|implemented)\b|使用|采用|採用|用来|用來|沿用", re.I)
TRAINED = re.compile(r"\b(?:trained|instructed|coached|taught)\b|(?:^|并|並|，|、)(?:亲自|親自)?(?:授课|授課|讲授|講授)", re.I)
IMPACT = re.compile(r"\b(?:reduc(?:ed|ing)|increas(?:ed|ing)|improv(?:ed|ing)|saved|boosted|cut(?:ting)?|shortened)\b", re.I)
RANK = re.compile(r"\b(?:senior|director|manager|principal|head of|chief)\b|高级|高級|总监|總監|经理|經理", re.I)
JUNIOR = re.compile(r"\b(?:intern|trainee|assistant|volunteer)\b|实习|實習|志愿者|義工", re.I)


def relationship_review(line, cited, sources, inventory, original_groups):
    records = [inventory[k] for k in cited if k in inventory]
    stories = {r["story"] for r in records} | {original_groups[k] for k in cited if k in original_groups}
    if len(stories) > 1:
        yield "review cross-story merge", ", ".join(sorted(stories))
    kinds = {r["kind"] for r in records}
    excerpts = [sources[k] for k in cited]
    text = " ".join(excerpts)
    for tag in sorted({tag for row in records for tag in row.get("tags", [])}):
        if contains_detail(line, tag) and not contains_detail(text, tag):
            yield "verify search label against the actual facts", tag
    if ("adoption" in kinds and (not USES.search(line)
            or re.search(r"\b(?:never|not|didn't) (?:use|adopt)\b|(?:尚未|未|没有|沒有)(?:采用|使用|採用)", line, re.I))):
        yield "verify actual use versus purpose", "check who used the deliverable"
    if "purpose" in kinds and "outcome" not in kinds and IMPACT.search(line):
        yield "check purpose versus result", "verify measured effect"
    elif IMPACT.search(line) and not IMPACT.search(text):
        yield "check new effect", "verify outcome and attribution"
    if TRAINED.search(line) and (not TRAINED.search(text) or
            (kinds & {"adoption", "collaborator"} and
             not any(TRAINED.search(r["source"]) and r["kind"] == "action" for r in records)
             and normalize(line) != normalize(text))):
        yield "check trainer versus author", "verify who delivered training"
    if (JUNIOR.search(text) and RANK.search(line) and not RANK.search(text)
            and not JUNIOR.search(line)):
        yield "check changed seniority", "preserve the official role"
    if ("title" in kinds and not any(normalize(r["source"]) in normalize(line)
                                    for r in records if r["kind"] == "title")):
        yield "verify official title", "compare with approved wording"
    # Pooled counts can look correct even when swapped between two activities.
    numbered = [s for s in excerpts if any(quantities(s))]
    if len(numbered) > 1 and not all(normalize(s).rstrip(" .。") in normalize(line)
                                     for s in numbered):
        yield "verify each number against its action", ", ".join(cited)


def mapped_review(resume, mapping, baseline=None, plan=None, inventory=None, role=None):
    """Check claims and reverse coverage of the CV and additional facts separately."""
    sources, refs = mapping["sources"], mapping["lines"]
    if not isinstance(sources, dict) or not isinstance(refs, dict):
        raise ValueError("expected sources and lines objects")
    original = original_sources(baseline) if baseline is not None else {}
    planned = plan_sources(plan) if plan is not None else {}
    if original.keys() & planned.keys():
        raise ValueError("use distinct CV and interview IDs")
    fixed = {**original, **planned}
    if any(sources[k] != fixed[k] for k in sources.keys() & fixed.keys()):
        raise ValueError("conflicting source IDs")
    sources = {**fixed, **sources}
    extras = {key: s for key, s in sources.items() if key not in original}
    if any(not nonempty(k) or not isinstance(v, str) for k, v in extras.items()):
        raise ValueError("invalid additional source")
    if inventory is not None:
        yield from inventory_review(inventory, extras, plan or {}, original)
    original_groups = {k: group for group, entries in (baseline or {}).items() for k in entries}
    for key, item in (plan or {}).items():
        if "omit" in item and not specific(item["omit"]):
            yield "-", "unexplained omission", key
    citations, seen = {}, {}
    lines = resume.splitlines()
    if not any(line.strip() for line in lines):
        raise ValueError("empty resume")
    numbered = {str(i) for i, line in enumerate(lines, 1) if line.strip()}
    if refs.keys() - numbered:
        raise ValueError("source map contains a stale or blank line number")
    for i, line in enumerate(lines, 1):
        if not line.strip() or normalize(line) in HEADINGS:
            continue
        cited = refs.get(str(i))
        if not isinstance(cited, list) or not cited:
            yield i, "missing evidence", "cite a confirmed source for this line"
            continue
        if not all(isinstance(k, str) and k.strip() and isinstance(sources.get(k), str)
                   and sources[k].strip() for k in cited):
            yield i, "missing evidence", "unknown or empty source"
            continue
        clean = normalize(re.sub(r"^\s*(?:[-•*]\s*)?", "", line)).rstrip(" .。")
        if clean in seen and len(clean) >= 12:
            yield i, "check repeated claim", f"also line {seen[clean]}"
        seen[clean] = i
        for key in dict.fromkeys(cited):
            citations.setdefault(key, []).append(i)
        for kind, detail in relationship_review(line, cited, sources, inventory or {}, original_groups):
            yield i, kind, detail
        for _, kind, detail in review(line, "\n".join(sources[k] for k in cited)):
            yield i, kind, detail
    if baseline is not None:
        yield from coverage_review(baseline, lines, citations)
    yield from library_review(extras, plan or {}, lines, citations)
    if role is not None:
        yield from duty_review(role, mapping, sources, citations, plan or {}, inventory or {})


def rendered_content(text):
    # Only layout whitespace and leading bullet markers may change at export.
    text = unicodedata.normalize("NFC", text)
    text = re.sub(r"(?m)^[ \t]*(?:[•*]|-[ \t])", "", text)
    # PDF extraction inserts spaces at CJK line wraps. Keep Latin word boundaries.
    text = re.sub(rf"(?<={HAN})\s+(?={HAN})", "", text)
    return " ".join(text.split())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("resume", type=Path)
    parser.add_argument("confirmed_sources", nargs="*", type=Path,
                        help="Confirmed facts only. Exclude pending and disallowed claims.")
    parser.add_argument("--map", dest="evidence", type=Path,
                        help="JSON with sources and line references. Use instead of pooled files.")
    parser.add_argument("--baseline", type=Path,
                        help="Original CV inventory JSON grouped by role. Use with --map for full CV edits.")
    parser.add_argument("--plan", type=Path,
                        help="Per-job interview and library decisions made before drafting. Use with --map.")
    parser.add_argument("--inventory", type=Path,
                        help="Job-independent confirmed facts outside the CV. Use with --map and --plan.")
    parser.add_argument("--role", type=Path,
                        help="Job ID, ordered duties and matching candidates. Use with --map.")
    parser.add_argument("--rendered-text", type=Path,
                        help="Compare the checked draft with text extracted from the final PDF.")
    parser.add_argument("--edit", action="store_true",
                        help="Review compactness and job emphasis in mapped bullet lines.")
    parser.add_argument("--strict", action="store_true", help="Exit 1 if any flags need review.")
    args = parser.parse_args()
    if (args.baseline or args.plan or args.role or args.inventory) and not args.evidence:
        parser.error("structured checks require --map")
    if args.edit and not args.evidence:
        parser.error("--edit requires --map")
    if args.inventory and not args.plan:
        parser.error("--inventory requires --plan")
    if bool(args.evidence) == bool(args.confirmed_sources):
        parser.error("provide either --map or one or more confirmed source files")
    try:
        text = args.resume.read_text(encoding="utf-8-sig")
        if not text.strip():
            raise ValueError("empty input")
        if args.evidence:
            mapping = read_json(args.evidence)
            baseline = read_json(args.baseline) if args.baseline else None
            plan = read_json(args.plan) if args.plan else None
            inventory = read_json(args.inventory) if args.inventory else None
            role = read_json(args.role) if args.role else None
            flags = list(mapped_review(text, mapping, baseline, plan, inventory, role))
            if args.edit:
                flags.extend(editing_review(text, mapping, inventory, role))
        else:
            facts = "\n".join(p.read_text(encoding="utf-8-sig") for p in args.confirmed_sources)
            if not facts.strip():
                raise ValueError("empty input")
            flags = list(review(text, facts))
        if args.rendered_text:
            rendered = args.rendered_text.read_text(encoding="utf-8-sig")
            if not rendered.strip() or rendered_content(text) != rendered_content(rendered):
                flags.append(("-", "PDF text mismatch", "compare extracted text with the checked draft"))
    except (OSError, ValueError, TypeError, KeyError):
        parser.error("check UTF-8 files, inventory, role, plan decisions, unique source IDs and line numbers")
    if args.plan and not args.inventory:
        print("No independent inventory. Facts absent from both the plan and map cannot be detected.")
    if args.evidence and not args.role:
        print("No job criteria supplied. Job alignment was not checked.")
    if not args.plan:
        if args.evidence:
            print("No pre-draft plan. Checking only the supplied map and any original inventory.")
        else:
            print("Pooled claims only. No omission check.")
    if not args.baseline:
        print("Original CV coverage not checked. Use --map with --baseline for a full CV edit.")
    for number, kind, value in flags:
        print(f"Line {number} | {kind} | {value}")
    print(f"{len(flags)} flags. Manually verify every claim against its specific source.")
    if args.strict and flags:
        raise SystemExit(1)


if __name__ == "__main__":
    main()

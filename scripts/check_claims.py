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
ZH_UNIT = (r"(?:名|位|个|個|家|份|场|場|所|次|篇)?(?:区域负责人|區域負責人|地区负责人|地區負責人|"
           r"负责人|負責人|区域|區域|地区|地區|团队|團隊|员工|員工|学生|學生|学员|學員|客户|客戶|"
           r"项目|項目|文档|文件|指南|课程|課程|培训|培訓|用户|用戶|学校|學校|国家|國家|部门|部門)")
QUANTITY = re.compile(
    rf"(?<![\d.])(?:(?:about|nearly|around|approximately|up to|at least|over|"
    rf"more than|less than|under)\s+|[~<>≤≥]\s*)?{VALUE}"
    rf"(?:\s*%|[ \t-]*(?:{UNIT})\b|[ \t]*{ZH_UNIT})?", re.IGNORECASE)
MONTH = (r"(?:Jan(?:uary)?|Feb(?:ruary)?|Mar(?:ch)?|Apr(?:il)?|May|Jun(?:e)?|"
         r"Jul(?:y)?|Aug(?:ust)?|Sep(?:t(?:ember)?)?|Oct(?:ober)?|Nov(?:ember)?|Dec(?:ember)?)")
DATE = rf"{MONTH}\.?\s+\d{{4}}"
PERIOD = re.compile(rf"\b{DATE}(?:\s*(?:[-–—]|to)\s*(?:{DATE}|present))?\b", re.I)
TERM = re.compile(r"(?<!\w)[A-Z][a-zA-Z0-9]*(?:[+#]+|\.[a-zA-Z0-9]+)*\b[+#]*")
# Title-case nouns at the start of a line can be tools as well as verbs.
TOOLS = {"tableau", "excel", "python", "salesforce", "workday", "slack", "figma",
         "notion", "moodle", "canva", "zendesk", "jira", "asana", "hubspot"}
# Moving from a draft to a public release needs explicit evidence.
DRAFT = re.compile(r"\b(?:draft(?:ed|s|ing)?|unpublished|in progress|prototype[sd]?)\b", re.I)
RELEASE = re.compile(r"\b(?:publish(?:ed|es|ing)?|launch(?:ed|es|ing)?|released)\b", re.I)
NEGATED_RELEASE = re.compile(
    r"\b(?:never|not|yet to|plan(?:ned)? to)\s+(?:yet\s+)?(?:been\s+)?"
    + RELEASE.pattern, re.I)
UNCERTAIN_RELEASE = re.compile(
    r"\b(?:unknown|unsure|unclear|don't know|do not know|not sure)\b[^.\n]{0,80}"
    + RELEASE.pattern, re.I)
HEADINGS = {"education", "summary", "skills", "experience", "work experience",
            "projects", "professional experience", "selected projects", "languages"}


# Each pattern describes a claim that needs explicit evidence. Keep the
# original wording for review. Common English and Chinese patterns only.
OWNERSHIP = {
    "lead": r"\b(?:led(?!\s+to\b)|spearheaded|headed|directed|oversaw|lead(?=\s+(?:\d|the\b|a\b|an\b)))\b|主导|主導|带领|帶領|牵头|牽頭",
    "manage": r"\b(?:managed|supervised)\b|管理了|主管了",
    "own": r"\b(?:owned|took ownership of|was responsible for)\b|负责(?!人)|負責(?!人)",
    "independent": r"\b(?:independently|single[- ]handedly|solely)\b|独立完成|獨立完成",
}
CADENCE = {
    "daily": r"\b(?:daily|every day|each day|once a day)\b|每天|每日",
    "weekly": r"\b(?:weekly|every week|each week|once (?:a|per) week)\b|每周|每週",
    "biweekly": r"\b(?:bi[- ]?weekly|every (?:two|other) weeks?)\b|每两周|每兩週",
    "monthly": r"\b(?:monthly|every month|each month|once a month)\b|每月",
    "quarterly": r"\b(?:quarterly|every quarter|each quarter)\b|每季度?",
    "yearly": r"\b(?:yearly|annually|every year|each year)\b|每年",
}
WEAK_PREFIX = re.compile(
    r"(?:\b(?:never|not|wasn't|weren't|co|helped|assisted|supported|team|manager|"
    r"supervisor|we|they|she|he|jointly|together|planned to|expected to)[ -]+|"
    r"(?:没有|沒有|并未|並未|未|不|协助|協助|参与|參與|共同|团队|團隊|经理|經理|主管|计划|計劃))$",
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
            elif NEGATIVE_FREQUENCY.search(before) or re.search(r"\bbi-$", before, re.I):
                continue
            yield key, m.group()


def normalize(s):
    s = unicodedata.normalize("NFKC", s).casefold().replace("–", "-").replace("—", "-")
    s = re.sub(r"(?<=\d),(?=\d{3}\b)", "", s)
    s = re.sub(r"\s*-\s*", "-", s)
    return " ".join(s.split()).replace(" %", "%")


def quantities(s):
    for pattern in (QUANTITY, PERIOD):
        for match in pattern.finditer(s):
            yield match.group()


def review(resume, facts):
    known = {normalize(value) for value in quantities(facts)}
    library = normalize(facts)
    roles = {key for key, _ in claim_terms(facts, STRONG_PATTERNS, ownership=True)}
    frequencies = {key for key, _ in claim_terms(facts, FREQUENCY_PATTERNS)}
    known_numbers = {m.group() for value in known for m in re.finditer(VALUE, value)}
    check_release = (bool(NEGATED_RELEASE.search(facts) or UNCERTAIN_RELEASE.search(facts)) or
                     (bool(DRAFT.search(facts)) and not RELEASE.search(facts)))
    for i, line in enumerate(resume.splitlines(), 1):
        line = re.sub(r"^(?:[•*]\s*|-\s+)", "", line.strip())
        if not line or normalize(line) in HEADINGS:
            continue
        for key, wording in claim_terms(line, STRONG_PATTERNS, ownership=True):
            if key not in roles:
                yield i, "check personal responsibility", wording
        for key, wording in claim_terms(line, FREQUENCY_PATTERNS):
            if key not in frequencies:
                yield i, "check frequency", wording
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
            if not re.search(r"(?<![\w+#])" + re.escape(normalize(term)) + r"(?![\w+#])", library):
                yield i, "possible name or tool", term


def mapped_review(resume, mapping):
    """Check each logical line against only the source excerpts cited for it."""
    sources, refs = mapping["sources"], mapping["lines"]
    if not isinstance(sources, dict) or not isinstance(refs, dict):
        raise ValueError("expected sources and lines objects")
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
        for _, kind, detail in review(line, "\n".join(sources[k] for k in cited)):
            yield i, kind, detail


def rendered_content(text):
    # Only layout whitespace and leading bullet markers may change at export.
    text = unicodedata.normalize("NFC", text)
    text = re.sub(r"(?m)^[ \t]*(?:[•*]|-[ \t])", "", text)
    return " ".join(text.split())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("resume", type=Path)
    parser.add_argument("confirmed_sources", nargs="*", type=Path,
                        help="Confirmed facts only. Exclude pending and disallowed claims.")
    parser.add_argument("--map", dest="evidence", type=Path,
                        help="JSON with sources and line references. Use instead of pooled files.")
    parser.add_argument("--rendered-text", type=Path,
                        help="Compare the checked draft with text extracted from the final PDF.")
    parser.add_argument("--strict", action="store_true", help="Exit 1 if any flags need review.")
    args = parser.parse_args()
    if bool(args.evidence) == bool(args.confirmed_sources):
        parser.error("provide either --map or one or more confirmed source files")
    try:
        text = args.resume.read_text(encoding="utf-8-sig")
        if not text.strip():
            raise ValueError("empty input")
        if args.evidence:
            mapping = json.loads(args.evidence.read_text(encoding="utf-8-sig"))
            flags = list(mapped_review(text, mapping))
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
        parser.error("check input files, UTF-8 text, source IDs and line numbers")
    for number, kind, value in flags:
        print(f"Line {number} | {kind} | {value}")
    print(f"{len(flags)} flags. Manually verify every claim against its specific source.")
    if args.strict and flags:
        raise SystemExit(1)


if __name__ == "__main__":
    main()

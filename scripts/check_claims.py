"""Surface possible discrepancies for human review, never certify facts."""
import argparse
from pathlib import Path
import re
import unicodedata

# Compare whole quantities, including common English qualifiers, units and time spans.
NUMBER = r"(?:\d{1,3}(?:,\d{3})+|\d+)(?:\.\d+)?"
VALUE = rf"[$£€]?[+-]?{NUMBER}(?:\s*[-–—]\s*{NUMBER})?\+?"
UNIT = (r"years?|months?|weeks?|days?|hours?|minutes?|seconds?|hrs?|mins?|"
        r"people|users?|teams?|students?|learners?|employees?|clients?|"
        r"participants?|leads?|projects?|guides?|sessions?|courses?|"
        r"attendees?|interns?|classes|class|workshops?|articles?|tutorials?|"
        r"tickets?|issues?|videos?|reports?|instructors?|teachers?|customers?|"
        r"(?:help|training|support|corporate)[ \t]+(?:articles?|videos?|tickets?|workshops?)|"
        r"percent(?:age points?)?|million|billion|[kKmM]")
QUANTITY = re.compile(
    rf"(?<![\d.])(?:(?:about|nearly|around|approximately|up to|at least|over|"
    rf"more than|less than|under)\s+|[~<>≤≥]\s*)?{VALUE}"
    rf"(?:\s*%|[ \t-]*(?:{UNIT})\b)?", re.IGNORECASE)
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
    check_release = (bool(NEGATED_RELEASE.search(facts) or UNCERTAIN_RELEASE.search(facts)) or
                     (bool(DRAFT.search(facts)) and not RELEASE.search(facts)))
    for i, line in enumerate(resume.splitlines(), 1):
        line = re.sub(r"^(?:[•*]\s*|-\s+)", "", line.strip())
        if not line or normalize(line) in HEADINGS:
            continue
        if check_release:
            for verb in RELEASE.finditer(NEGATED_RELEASE.sub("", line)):
                yield i, "check release status against this specific source", verb.group()
        for value in quantities(line):
            if normalize(value) not in known:
                yield i, "quantity or date", value
        for m in TERM.finditer(line):
            term = m.group()
            # Skip likely sentence-initial verbs, retain acronyms and mixed-case tools.
            if (m.start() == 0 and term.istitle() and term.isalpha()
                    and term.casefold() not in TOOLS):
                continue
            if not re.search(r"(?<![\w+#])" + re.escape(normalize(term)) + r"(?![\w+#])", library):
                yield i, "possible name or tool", term


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("resume", type=Path)
    parser.add_argument("confirmed_sources", nargs="+", type=Path,
                        help="Confirmed facts only. Exclude pending and disallowed claims.")
    args = parser.parse_args()
    facts = "\n".join(p.read_text(encoding="utf-8") for p in args.confirmed_sources)
    flags = list(review(args.resume.read_text(encoding="utf-8"), facts))
    for number, kind, value in flags:
        print(f"Line {number} | {kind} | {value}")
    print(f"{len(flags)} flags. Manually verify every claim against its specific source.")


if __name__ == "__main__":
    main()

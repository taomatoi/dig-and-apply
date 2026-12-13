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
    for i, line in enumerate(resume.splitlines(), 1):
        line = line.strip().lstrip("•-* ").strip()
        if not line or normalize(line) in HEADINGS:
            continue
        for value in quantities(line):
            if normalize(value) not in known:
                yield i, "quantity or date", value
        for m in TERM.finditer(line):
            term = m.group()
            # Skip likely sentence-initial verbs, retain acronyms and mixed-case tools.
            if m.start() == 0 and term.istitle() and term.isalpha():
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

"""Flag numbers and names/terms on a resume that don't appear in the material library.
Usage: python3 -I check_claims.py resume.txt materials.md [profile.md]
It is a helper, not a proof: every flagged item must be checked by hand, and
passing items can still be wrong in meaning."""
import re, sys
lines = open(sys.argv[1]).read().splitlines()
lib = " ".join(open(p).read() for p in sys.argv[2:]).lower()
body = [l for i, l in enumerate(lines) if i not in (0, 2) and l.strip() and not l.isupper()]  # skip name and contact line, and headings
text = "\n".join(body)
nums = set(re.findall(r'\d[\d,.%+]*\d|\d', text))
terms = set()
for l in body:
    words = l.strip().lstrip('•-* ').split(' ')
    for m in re.finditer(r'\b[A-Z][A-Za-z+#.]*(?:[ ][A-Z][A-Za-z+#.]*)*', l.strip().lstrip('•-* ')):
        if m.start() == 0 and ' ' not in m.group(0):
            continue  # sentence-initial single word (usually a verb)
        terms.add(m.group(0).strip('.'))
missing = [n for n in sorted(nums) if n.lower() not in lib] + sorted(t for t in terms if t.lower() not in lib)
print("Check these by hand (not found word-for-word in the library):" if missing else "All numbers and names found in the library.")
for m in missing: print(" -", m)

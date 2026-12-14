"""Count normalized, reviewed findings locally. No network or persistent state."""

from collections import Counter
import json
import sys

CATEGORIES = {"Skill", "Evidence", "Resume", "Experience", "Market"}
SCOPES = {"relevant", "blocked", "pending", "excluded"}


def identifier(value):
    if not isinstance(value, str) or not value.strip():
        raise ValueError("Each job ID and requirement key must be a nonempty string")
    return value.strip()


def normalize(job):
    """Reconcile duplicate mentions without guessing a category or status."""
    scope = job["scope"]
    if scope not in SCOPES:
        raise ValueError("Unknown job scope")
    by_key = {}
    for item in job["issues"]:
        key = " ".join(identifier(item["key"]).casefold().split())
        category, status, level = item["category"], item["status"], item["level"]
        if category not in CATEGORIES or status not in {"missing", "needs confirming", "closed"}:
            raise ValueError("Unknown category or status")
        if level not in {"required", "preferred"}:
            raise ValueError("Unknown requirement level")
        required = level == "required"
        if key in by_key:
            old_category, old_status, old_required = by_key[key]
            if (old_category, old_status) != (category, status):
                raise ValueError("Resolve conflicting evidence before counting")
            required = required or old_required
        by_key[key] = category, status, required
    active = {(category, key): required for key, (category, status, required)
              in by_key.items() if status == "missing"}
    blocked = any(category == "Market" for category, key in active)
    if scope in {"relevant", "blocked"} and blocked != (scope == "blocked"):
        raise ValueError("Check market blockers against job scope")
    return scope, active


def summarize(records):
    counts, totals, mandatory = Counter(), Counter(), Counter()
    for scope, issues in records:
        counts[scope] += 1
        if scope in {"pending", "excluded"}:
            continue
        for finding, required in issues.items():
            if (finding[0] == "Market") == (scope == "blocked"):
                totals[finding] += 1
                mandatory[finding] += int(required)

    rows, reasons = [], []
    for finding in sorted(totals, key=lambda k: (-totals[k], -mandatory[k], k)):
        category, key = finding
        row = dict(category=category, key=key, count=totals[finding],
                   required=mandatory[finding], preferred=totals[finding] - mandatory[finding])
        (reasons if category == "Market" else rows).append(row)
    return dict(learning_base=counts["relevant"], top=rows[:3],
                market_base=counts["relevant"] + counts["blocked"],
                blocked=counts["blocked"], market_reasons=reasons,
                pending=counts["pending"], excluded=counts["excluded"])


def report(data):
    jobs = {}
    if not isinstance(data["current"], list) or not isinstance(data["jobs"], list):
        raise ValueError("Expected lists of current IDs and jobs")
    for job in data["jobs"]:
        key = identifier(job["id"])
        value = normalize(job)
        if key in jobs and jobs[key] != value:
            raise ValueError("Merge different snapshots of the same posting first")
        jobs[key] = value
    current = {identifier(key) for key in data["current"]}
    if current - jobs.keys():
        raise ValueError("A current job is missing from the reviewed records")
    return dict(current=summarize(jobs[key] for key in current), overall=summarize(jobs.values()))


if __name__ == "__main__":
    try:
        print(json.dumps(report(json.load(sys.stdin)), ensure_ascii=False, indent=2))
    except (KeyError, TypeError, ValueError):
        sys.exit("Cannot count these records. Check fields, job IDs, scopes and conflicting snapshots.")

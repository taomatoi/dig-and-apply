"""Count observed search activity for one run. Read private JSON from stdin."""
import json
import sys

DECISIONS = ("applied", "prior", "excluded", "pending", "shown", "unseen")


def label(value):
    if not isinstance(value, str) or not value.strip():
        raise ValueError("expected a nonempty name")
    return " ".join(value.split()).casefold()


def report(data):
    searches = data["searches"]
    decisions = data["decisions"]
    if not isinstance(searches, list) or not isinstance(decisions, dict):
        raise ValueError("expected searches and decisions")

    reached, blocked, partial = set(), set(), set()
    terms, observed = set(), set()
    directions, markets = {}, {}
    raw = 0
    for search in searches:
        source = label(search["source"])
        market = label(search["market"])
        direction = label(search["direction"])
        status = search["status"]
        titles, hits = search["titles"], search["hits"]
        if status not in ("checked", "partial", "blocked"):
            raise ValueError("unknown search status")
        if not isinstance(titles, list) or not isinstance(hits, list):
            raise ValueError("expected titles and hits arrays")
        markets.setdefault(market, set())
        directions.setdefault(direction, set())
        if status == "blocked":
            if hits:
                raise ValueError("use partial when listings were inspected")
            blocked.add(source)
            continue
        if status == "partial":
            partial.add(source)
        reached.add(source)
        markets[market].add(source)
        used = {label(title) for title in titles}
        directions[direction].update(used)
        terms.update(used)
        for job in hits:
            if not isinstance(job, str) or not job or job.strip() != job:
                raise ValueError("expected a stable posting ID")
            observed.add(job)
            raw += 1

    if set(decisions) != observed:
        raise ValueError("each observed posting needs one final decision")
    counts = dict.fromkeys(DECISIONS, 0)
    for result in decisions.values():
        if result not in counts:
            raise ValueError("unknown decision")
        counts[result] += 1
    return {
        "listings_accessible": bool(reached),
        "sources_checked": len(reached), "sources_blocked_only": len(blocked - reached),
        "sources_with_limits": sorted(partial | (blocked & reached)),
        "checked_by_market": {k: len(v) for k, v in markets.items()},
        "distinct_titles": len(terms),
        "titles_by_direction": {k: len(v) for k, v in directions.items()},
        "observations": raw, "duplicates": raw - len(observed),
        "unique": len(observed), **counts,
        "verified_new": counts["shown"] + counts["unseen"],
    }


def unique_keys(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate JSON key")
        result[key] = value
    return result


if __name__ == "__main__":
    try:
        result = report(json.load(sys.stdin, object_pairs_hook=unique_keys))
    except (ValueError, TypeError, KeyError):
        sys.exit("Invalid run. Check searches, statuses, unique keys and posting decisions.")
    print(json.dumps(result, ensure_ascii=False, indent=2))

#!/usr/bin/env python3
"""Count error categories in JSON Lines without printing messages, URLs or identifiers."""
import argparse
from collections import Counter
import json
import sys

LEVELS = {"DEBUG", "INFO", "WARN", "WARNING", "ERROR", "CRITICAL"}
CATEGORIES = {"timeout", "validation", "dependency", "permission", "resource", "unknown"}
MAX_LINE = 2**20
MAX_BYTES = 20 * 2**20


def summarize(stream):
    levels, errors = Counter(), Counter()
    malformed = blank = observed = total_bytes = 0
    while True:
        line = stream.readline(MAX_LINE + 1)
        if not line:
            break
        observed += 1
        total_bytes += len(line)
        if len(line) > MAX_LINE or total_bytes > MAX_BYTES or observed > 100000:
            raise ValueError("input exceeds report limits")
        if not line.strip():
            blank += 1
            continue
        try:
            record = json.loads(line)
            if not isinstance(record, dict):
                raise ValueError
        except (ValueError, UnicodeError, RecursionError):
            malformed += 1
            continue
        raw_level = record.get("level")
        level = raw_level.strip().upper() if isinstance(raw_level, str) else ""
        level = "WARNING" if level == "WARN" else level
        if level not in LEVELS:
            level = "UNRECOGNIZED"
        levels[level] += 1
        if level in {"ERROR", "CRITICAL"}:
            raw_category = record.get("category")
            category = raw_category.lower().strip() if isinstance(raw_category, str) else "unknown"
            errors[category if category in CATEGORIES else "unknown"] += 1
    return {"lines": observed, "blank": blank, "malformed": malformed,
            "levels": dict(sorted(levels.items())), "error_categories": dict(sorted(errors.items())),
            "errors_total": sum(errors.values())}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("jsonl")
    args = p.parse_args()
    try:
        with open(args.jsonl, "rb") as f:
            print(json.dumps(summarize(f), indent=2))
    except (OSError, ValueError):
        print("Could not read bounded JSONL input.", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())

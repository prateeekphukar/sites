#!/usr/bin/env python3
"""Compare two explicit CSV snapshots by a unique business key; never guess duplicate matches."""
import argparse
from collections import Counter
import csv
import json
import sys


def collect(reader, key, columns):
    header = reader.fieldnames or []
    if not header or len(set(header)) != len(header) or "" in header:
        raise ValueError("bad header")
    if key not in header or not set(columns).issubset(header) or key in columns:
        raise ValueError("unknown key or comparison field")
    records, duplicate, blank_keys = {}, set(), 0
    for i, row in enumerate(reader, 2):
        if None in row or any(v is None for v in row.values()):
            raise ValueError(f"malformed row {i}")
        business_key = row[key]  # preserve whitespace, case and leading zeros
        if not business_key.strip():
            blank_keys += 1
        elif business_key in records:
            duplicate.add(business_key)
        else:
            records[business_key] = tuple(row[c] for c in columns)
    return records, duplicate, blank_keys


def compare(before, after, key, columns, show_keys=False):
    if not columns or len(columns) != len(set(columns)):
        raise ValueError("supply at least one distinct comparison field")
    a, dup_a, blank_a = collect(before, key, columns)
    b, dup_b, blank_b = collect(after, key, columns)
    duplicate = dup_a | dup_b
    ka, kb = set(a)-duplicate, set(b)-duplicate
    common = ka & kb
    changed = {k for k in common if a[k] != b[k]}
    field_counts = Counter(c for k in changed for i, c in enumerate(columns) if a[k][i] != b[k][i])
    result = {"added": len(kb-ka), "removed": len(ka-kb), "unchanged": len(common-changed),
              "changed": len(changed), "ambiguous_keys": len(duplicate),
              "duplicate_keys_before": len(dup_a), "duplicate_keys_after": len(dup_b),
              "blank_keys_before": blank_a, "blank_keys_after": blank_b,
              "changed_fields": {c: field_counts[c] for c in columns}}
    if show_keys:
        result["keys"] = {"added": sorted(kb-ka), "removed": sorted(ka-kb),
                          "changed": sorted(changed), "ambiguous": sorted(duplicate)}
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("before")
    parser.add_argument("after")
    parser.add_argument("--key", required=True)
    parser.add_argument("--compare", required=True, nargs="+", metavar="COLUMN")
    parser.add_argument("--show-keys", action="store_true", help="include local business keys (may be sensitive)")
    args = parser.parse_args()
    try:
        with open(args.before, newline="", encoding="utf-8-sig") as a, open(args.after, newline="", encoding="utf-8-sig") as b:
            result = compare(csv.DictReader(a), csv.DictReader(b), args.key, args.compare, args.show_keys)
        print(json.dumps(result, indent=2))
    except (OSError, ValueError, csv.Error, UnicodeError):
        print("Invalid snapshots, key or comparison fields.", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())

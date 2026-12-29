#!/usr/bin/env python3
"""Build a deterministic group summary for finite decimal values in explicit CSV columns."""
import argparse
import csv
from decimal import Decimal, InvalidOperation, localcontext
import json
import re
import sys

VALUE = re.compile(r"[+-]?\d{1,12}(?:\.\d{1,6})?\Z")


def summarize(reader, groups, field):
    header = reader.fieldnames or []
    if not groups or len(groups) != len(set(groups)) or field in groups or len(set(header)) != len(header):
        raise ValueError("invalid group columns or header")
    if not set([*groups, field]).issubset(header):
        raise ValueError("missing columns")
    data = {}
    blank = 0
    with localcontext() as ctx:
        ctx.prec = 40
        for number, row in enumerate(reader, 2):
            if number > 100001 or None in row or any(v is None for v in row.values()):
                raise ValueError("input limit or malformed row")
            key = tuple(row[k] for k in groups)
            raw = row[field]
            if not raw.strip():
                blank += 1
                continue
            if not VALUE.fullmatch(raw):
                raise ValueError(f"invalid decimal at row {number}")
            amount = Decimal(raw)
            entry = data.setdefault(key, [0, Decimal(0), amount, amount])
            entry[0] += 1
            entry[1] += amount
            entry[2] = min(entry[2], amount)
            entry[3] = max(entry[3], amount)
        return {"excluded_blank_amounts": blank, "groups": [
            {"group": dict(zip(groups, key)), "count": v[0], "sum": str(v[1]),
             "min": str(v[2]), "max": str(v[3])} for key, v in sorted(data.items())
        ]}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("csv")
    p.add_argument("--group", nargs="+", required=True, metavar="COLUMN")
    p.add_argument("--value", required=True, metavar="COLUMN")
    args = p.parse_args()
    try:
        with open(args.csv, newline="", encoding="utf-8-sig") as f:
            print(json.dumps(summarize(csv.DictReader(f), args.group, args.value), indent=2))
    except (OSError, ValueError, InvalidOperation, csv.Error, UnicodeError):
        print("Invalid CSV or decimal fields; use the documented format.", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())

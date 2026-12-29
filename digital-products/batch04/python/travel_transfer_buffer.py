#!/usr/bin/env python3
"""Calculate planned and observed transfer slack from explicit offset-aware timestamps."""
import argparse
import csv
from datetime import datetime, timedelta
import json
import sys

FIELDS = {"transfer_id", "planned_arrival", "actual_arrival", "next_departure", "minimum_minutes"}


def instant(value):
    value = value.strip()
    dt = datetime.fromisoformat(value.replace("Z", "+00:00"))
    if dt.tzinfo is None or dt.utcoffset() is None:
        raise ValueError("timestamps must include an explicit UTC offset")
    return dt


def evaluate(rows):
    results = []
    seen = set()
    for number, row in enumerate(rows, 2):
        try:
            if None in row or any(v is None for v in row.values()):
                raise ValueError
            identifier = row["transfer_id"].strip()
            if not identifier or identifier in seen:
                raise ValueError
            minimum = int(row["minimum_minutes"])
            if not 0 <= minimum <= 1440:
                raise ValueError
            planned = instant(row["planned_arrival"])
            actual = instant(row["actual_arrival"]) if row["actual_arrival"].strip() else None
            departure = instant(row["next_departure"])
            # floor ensures a sub-minute shortfall cannot be rounded up to zero.
            slack = lambda arrival: (departure - arrival - timedelta(minutes=minimum)) // timedelta(minutes=1)
            planned_slack = slack(planned)
            observed_slack = slack(actual) if actual is not None else None
            results.append({
                "transfer_id": identifier,
                "minimum_minutes": minimum,
                "planned_slack_minutes": planned_slack,
                "observed_slack_minutes": observed_slack,
                "planned_status": "SHORT" if planned_slack < 0 else "MEETS_MINIMUM",
                "observed_status": "UNKNOWN" if observed_slack is None else "SHORT" if observed_slack < 0 else "MEETS_MINIMUM",
            })
            seen.add(identifier)
        except (KeyError, ValueError, TypeError, OverflowError, AttributeError):
            raise ValueError(f"invalid or duplicate record at row {number}") from None
    return {"transfers": results, "short_planned": sum(r["planned_status"] == "SHORT" for r in results),
            "short_observed": sum(r["observed_status"] == "SHORT" for r in results),
            "observations_missing": sum(r["observed_status"] == "UNKNOWN" for r in results)}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("csv")
    args = p.parse_args()
    try:
        with open(args.csv, newline="", encoding="utf-8-sig") as f:
            reader = csv.DictReader(f)
            if set(reader.fieldnames or []) != FIELDS or len(reader.fieldnames) != len(FIELDS):
                raise ValueError("unexpected CSV header")
            result = evaluate(reader)
        print(json.dumps(result, indent=2))
    except (OSError, ValueError, csv.Error, UnicodeError) as e:
        print("Input check failed; use the documented CSV format.", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())

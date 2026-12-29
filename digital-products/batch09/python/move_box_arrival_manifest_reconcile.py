"""Peedeefff original offline, read-only evidence review utility."""
import argparse
import csv
import json
from collections import Counter, defaultdict
from datetime import datetime, timezone
from decimal import Decimal, InvalidOperation

def rows(path, fields):
    with open(path, encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f, strict=True)
        if not reader.fieldnames or len(set(reader.fieldnames)) != len(reader.fieldnames) or not set(fields.split()) <= set(reader.fieldnames):
            raise ValueError("missing or duplicate headers")
        data = list(reader)
        if any(None in r or any(v is None for v in r.values()) for r in data):
            raise ValueError("malformed CSV row")
        return [{k:v.strip() for k,v in r.items()} for r in data]

def stamp(value):
    d = datetime.fromisoformat(value.replace("Z", "+00:00"))
    if d.tzinfo is None or d.utcoffset() is None:
        raise ValueError("explicit timezone required")
    return d.astimezone(timezone.utc)

def units(value, minimum=1):
    if not value or not value.isascii() or not value.isdigit() or len(value) > 7:
        raise ValueError("integer required")
    n = int(value)
    if not minimum <= n <= 1000000:
        raise ValueError("quantity out of range")
    return n

def duplicates(records, key):
    counts = Counter(r[key] for r in records)
    return {k for k,n in counts.items() if n > 1 or not k}

def require(*values):
    if not all(values):
        raise ValueError("blank identifier or evidence")

def main():
    p = argparse.ArgumentParser(description=TITLE)
    for name in INPUTS:
        p.add_argument(name)
    p.add_argument("--as-of", required=True, help="Explicit timezone-aware snapshot timestamp")
    a = p.parse_args()
    try:
        result = run(*(getattr(a,n) for n in INPUTS), stamp(a.as_of))
    except (ValueError, OSError, OverflowError, csv.Error, InvalidOperation):
        p.exit(2, "Invalid input: check files, headers, timezone and numeric bounds.\n")
    print(json.dumps(result, indent=2, sort_keys=True))


TITLE = "Moving box arrival manifest reconciliation"
INPUTS = ["dispatch", "arrival"]

def run(dispatch, arrival, now):
    dispatched = rows(dispatch, "box_id destination_room dispatched_at")
    arrived = rows(arrival, "box_id arrival_room arrived_at")
    bad = duplicates(dispatched,"box_id") | duplicates(arrived,"box_id")
    d = {r["box_id"]:r for r in dispatched if r["box_id"] not in bad}
    a = {r["box_id"]:r for r in arrived if r["box_id"] not in bad}
    results = {}
    for code in sorted(set(d)|set(a)|bad):
        actual, expected = a.get(code), d.get(code)
        if code in bad:
            results[code] = "hold_duplicate_or_blank"
            continue
        try:
            if expected:
                require(expected["destination_room"])
                dispatch_time = stamp(expected["dispatched_at"])
                if dispatch_time > now: raise ValueError()
            if actual:
                require(actual["arrival_room"])
                arrive_time = stamp(actual["arrived_at"])
                if arrive_time > now or (expected and arrive_time < dispatch_time): raise ValueError()
            if not expected:
                status = "unexpected_arrival"
            elif not actual:
                status = "missing_arrival"
            elif expected["destination_room"] != actual["arrival_room"]:
                status = "wrong_room"
            else:
                status = "matched"
        except ValueError:
            status = "hold_invalid_record"
        results[code] = status
    return {"boxes":results,"counts":dict(sorted(Counter(results.values()).items())),
            "all_matched": bool(results) and all(s=="matched" for s in results.values())}

if __name__ == "__main__":
    main()

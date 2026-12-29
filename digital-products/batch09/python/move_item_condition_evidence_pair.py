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


TITLE = "Before/after recorded item condition evidence pairing"
INPUTS = ["evidence"]

def run(evidence, now):
    data = rows(evidence, "item_id phase recorded_at condition evidence_ref")
    duplicate_refs = duplicates(data, "evidence_ref")
    grouped = defaultdict(list)
    for r in data: grouped[r["item_id"]].append(r)
    result = {}
    for item, records in sorted(grouped.items()):
        if not item or any(r["evidence_ref"] in duplicate_refs for r in records):
            status = "hold_duplicate_or_blank_reference"
        else:
            try:
                for r in records:
                    require(r["phase"],r["evidence_ref"])
                    if r["phase"] not in {"before","after"} or r["condition"] not in {"good","fair","damaged","unusable"} or stamp(r["recorded_at"]) > now:
                        raise ValueError()
                phases = {r["phase"]:r for r in records}
                if len(phases)!=len(records): status = "hold_duplicate_phase"
                elif len(phases)!=2: status = "hold_missing_pair"
                elif stamp(phases["before"]["recorded_at"]) >= stamp(phases["after"]["recorded_at"]): status = "hold_time_order"
                elif phases["before"]["condition"] != phases["after"]["condition"]: status = "changed_recorded_condition"
                else: status = "matching_recorded_condition"
            except ValueError: status = "hold_invalid_record"
        result[item] = status
    return {"items":result,"counts":dict(sorted(Counter(result.values()).items())),
            "all_pairs_complete":bool(result) and all(s in {"changed_recorded_condition","matching_recorded_condition"} for s in result.values())}

if __name__ == "__main__":
    main()

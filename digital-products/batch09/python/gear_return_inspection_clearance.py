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


TITLE = "Gear returned component and inspection evidence review"
INPUTS = ["checkout", "returns"]

def run(checkout, returns, now):
    required = rows(checkout,"loan_id component_id expected_units")
    returned = rows(returns,"return_id loan_id component_id returned_units condition inspection inspection_ref")
    bad_returns = duplicates(returned,"return_id") | set()
    refs = duplicates(returned,"inspection_ref")
    expected = defaultdict(list)
    actual = defaultdict(list)
    for r in required: expected[r["loan_id"]].append(r)
    for r in returned: actual[r["loan_id"]].append(r)
    results = {}
    for loan in sorted(set(expected)|set(actual)):
        wanted, observed = expected[loan],actual[loan]
        issues = []
        targets = {}
        totals = defaultdict(int)
        try:
            require(loan)
            if not wanted: raise ValueError()
            for r in wanted:
                component = r["component_id"]; require(component)
                if component in targets: raise ValueError()
                targets[component] = units(r["expected_units"])
        except ValueError: issues.append("hold_checkout_identity_or_quantity")
        for r in observed:
            try:
                require(r["component_id"],r["inspection_ref"])
                if r["return_id"] in bad_returns or r["inspection_ref"] in refs: raise ValueError()
                if r["component_id"] not in targets: raise ValueError()
                count = units(r["returned_units"])
                if r["condition"] not in {"intact","damaged","unknown"} or r["inspection"] not in {"ready","pending","failed"}: raise ValueError()
                totals[r["component_id"]] += count
                if r["condition"] != "intact" or r["inspection"] != "ready":
                    issues.append("hold_inspection_or_condition")
            except ValueError:
                issues.append("hold_return_identity_quantity_or_evidence")
        if any(totals[k]!=v for k,v in targets.items()):
            issues.append("hold_component_quantity_mismatch")
        results[loan] = {"state":"hold" if issues else "recorded_evidence_complete",
                         "expected_units":dict(sorted(targets.items())),
                         "counted_return_units":dict(sorted(totals.items())),
                         "issues":sorted(set(issues))}
    return {"loans":results}

if __name__ == "__main__":
    main()

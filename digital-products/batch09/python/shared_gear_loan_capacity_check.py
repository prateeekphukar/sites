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


TITLE = "Shared gear quantity-aware loan capacity review"
INPUTS = ["pools", "loans"]

def run(pools, loans, now):
    stock = rows(pools,"pool_id usable_units")
    requests = rows(loans,"loan_id pool_id start end units state")
    bad_pools = duplicates(stock,"pool_id")
    bad_ids = duplicates(requests,"loan_id")
    by_pool = defaultdict(list)
    for r in requests: by_pool[r["pool_id"]].append(r)
    pool_map = {r["pool_id"]:r for r in stock if r["pool_id"] not in bad_pools}
    unassigned = sorted({r["loan_id"] for r in requests if not r["pool_id"] or (r["pool_id"] not in pool_map and r["pool_id"] not in bad_pools)})
    results = {}
    for pool in sorted(set(pool_map)|set(by_pool)|bad_pools):
        record, related = pool_map.get(pool), by_pool[pool]
        if not pool or pool in bad_pools or not record:
            results[pool] = {"state":"hold_pool","peak_confirmed_units":None,"excess_units":None}
            continue
        events = defaultdict(int)
        held = list(unassigned)
        try: cap = units(record["usable_units"],0)
        except ValueError:
            results[pool] = {"state":"hold_pool","peak_confirmed_units":None,"excess_units":None}
            continue
        for r in related:
            try:
                if r["loan_id"] in bad_ids: raise ValueError()
                start,end = stamp(r["start"]),stamp(r["end"])
                count = units(r["units"])
                if start>=end or r["state"] not in {"confirmed","cancelled"}: raise ValueError()
                if r["state"]=="confirmed" and end>now:
                    events[max(start,now)] += count
                    events[end] -= count
            except ValueError: held.append(r["loan_id"])
        # Net changes at equal timestamps: ending loans release capacity before
        # the half-open interval starting at the exact same instant.
        in_use = peak = 0
        for t in sorted(events):
            in_use += events[t]
            peak = max(peak, in_use)
        excess = max(0,peak-cap)
        results[pool] = {"state":"hold_incomplete" if held else ("over_capacity" if excess else "within_recorded_capacity"),
                         "usable_units":cap,"peak_confirmed_units":None if held else peak,
                         "known_peak_lower_bound":peak,"excess_units":None if held else excess,
                         "held_loan_ids":sorted(set(held))}
    return {"pools":results,"unassignable_loan_ids":unassigned}

if __name__ == "__main__":
    main()

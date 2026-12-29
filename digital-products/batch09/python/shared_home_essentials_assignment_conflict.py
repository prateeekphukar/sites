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


TITLE = "Shared-home essentials commitment conflict check"
INPUTS = ["essentials", "commitments"]

def run(essentials, commitments, now):
    items = rows(essentials,"item_id scope needed_quantity owner")
    plans = rows(commitments,"commitment_id item_id party_id quantity state")
    bad_items = duplicates(items,"item_id")
    bad_plans = duplicates(plans,"commitment_id")
    item_map = {r["item_id"]:r for r in items if r["item_id"] not in bad_items}
    by_item = defaultdict(list)
    for r in plans: by_item[r["item_id"]].append(r)
    results = {}
    for item in sorted(set(item_map)|set(by_item)|bad_items):
        record, related = item_map.get(item), by_item[item]
        if item in bad_items or any(r["commitment_id"] in bad_plans for r in related):
            results[item] = {"state":"hold_duplicate_or_blank","committed_units":None}
            continue
        if not item or record is None:
            results[item] = {"state":"hold_unknown_item","committed_units":None}
            continue
        try:
            need = units(record["needed_quantity"])
            if record["scope"] not in {"shared","personal"}: raise ValueError()
            active = []
            for r in related:
                require(r["party_id"])
                qty = units(r["quantity"])
                if r["state"] not in {"committed","purchased","withdrawn"}: raise ValueError()
                if r["state"] != "withdrawn": active.append((r["party_id"],qty))
            if record["scope"] == "personal":
                results[item] = {"state":"personal_excluded","committed_units":None}
                continue
            total = sum(q for _,q in active)
            flags = []
            if not record["owner"]: flags.append("missing_owner")
            if len(active)>1: flags.append("multiple_active_commitments")
            if any(p != record["owner"] for p,_ in active): flags.append("owner_conflict")
            if total!=need: flags.append("quantity_mismatch")
            results[item] = {"state":"review" if flags else "aligned", "committed_units":total,"needed_units":need,"flags":flags}
        except ValueError:
            results[item] = {"state":"hold_invalid_record","committed_units":None}
    return {"items":results}

if __name__ == "__main__":
    main()

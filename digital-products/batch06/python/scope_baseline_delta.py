#!/usr/bin/env python3
"""Review quantity changes against one explicitly approved scope snapshot without editing it."""
import argparse
import csv
import json
import sys

def read_csv(file, fields):
    reader=csv.DictReader(file)
    if set(reader.fieldnames or [])!=set(fields) or len(reader.fieldnames or [])!=len(fields):
        raise ValueError
    for row in reader:
        if None in row or any(v is None or not v.strip() for v in row.values()):
            raise ValueError
        yield row

def quantity(value):
    if not value.isascii() or not value.isdigit() or len(value)>9:
        raise ValueError
    return int(value)

def review(baseline, requests, version):
    if not version.strip():
        raise ValueError
    approved={}
    for row in baseline:
        key=row["deliverable_id"]
        if key in approved or row["baseline_version"]!=version:
            raise ValueError("duplicate line or mixed baseline versions")
        approved[key]=quantity(row["approved_units"])
    if not approved:
        raise ValueError("baseline is empty")
    pending={}
    seen=set()
    for row in requests:
        key=row["deliverable_id"]
        if row["request_id"] in seen:
            raise ValueError
        seen.add(row["request_id"])
        pending.setdefault(key,[]).append((row["request_id"],row["expected_baseline_version"],quantity(row["requested_total_units"])))
    output=[]
    for key, rows in sorted(pending.items()):
        for rid, expected, new in sorted(rows):
            current=approved.get(key)
            if len(rows)>1:
                status="HOLD_COMPETING_REQUESTS"
            elif expected!=version:
                status="HOLD_STALE_BASELINE"
            elif current is None:
                status="HOLD_NEW_SCOPE"
            elif current==new:
                status="NO_QUANTITY_CHANGE"
            else:
                status="REVIEW_QUANTITY_DELTA"
            output.append({"request_id":rid,"deliverable_id":key,"expected_baseline_version":expected,
                           "approved_units":current,"requested_total_units":new,
                           "delta_units":new-current if status in {"NO_QUANTITY_CHANGE","REVIEW_QUANTITY_DELTA"} else None,
                           "status":status})
    return {"reviewed_baseline_version":version,"requests":output,
            "rule":"requested totals are alternatives, not incremental or approved; baseline unchanged"}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("baseline")
    p.add_argument("requests")
    p.add_argument("--version",required=True)
    a=p.parse_args()
    try:
        with open(a.baseline,encoding="utf-8-sig",newline="") as base,open(a.requests,encoding="utf-8-sig",newline="") as req:
            print(json.dumps(review(read_csv(base,("deliverable_id","baseline_version","approved_units")),
                                    read_csv(req,("request_id","deliverable_id","expected_baseline_version","requested_total_units")),a.version),indent=2))
    except (OSError,UnicodeError,ValueError,csv.Error):
        print("Invalid scope input: check version, unique IDs, columns and non-negative whole quantities.",file=sys.stderr)
        return 2
    return 0

if __name__=="__main__":
    sys.exit(main())

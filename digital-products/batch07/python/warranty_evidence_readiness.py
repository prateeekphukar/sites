#!/usr/bin/env python3
"""Check supplied purchase/issue evidence and date consistency, not warranty eligibility."""
import argparse
import csv
from datetime import date
import json
import re
import sys

FIELDS={"item_id","purchase_date","purchase_proof_ref","policy_ref","stated_end_date","issue_date","issue_ref"}
ISO=re.compile(r"\d{4}-\d{2}-\d{2}\Z")

def parse(value):
    if not ISO.fullmatch(value):
        raise ValueError
    return date.fromisoformat(value)

def review(rows,as_of):
    seen=set()
    output=[]
    for row in rows:
        if None in row or any(v is None for v in row.values()) or not row["item_id"].strip() or row["item_id"] in seen:
            raise ValueError
        seen.add(row["item_id"])
        missing=[k for k in sorted(FIELDS-{"item_id"}) if not row[k].strip()]
        bad=[]
        values={}
        for field in ("purchase_date","stated_end_date","issue_date"):
            if row[field].strip():
                try:values[field]=parse(row[field])
                except ValueError:bad.append(field)
        purchase,end,issue=(values.get(k) for k in ("purchase_date","stated_end_date","issue_date"))
        if purchase and purchase>as_of:bad.append("purchase_in_future")
        if issue and issue>as_of:bad.append("issue_in_future")
        if purchase and issue and issue<purchase:bad.append("issue_before_purchase")
        if purchase and end and end<purchase:bad.append("stated_end_before_purchase")
        date_review=bool(end and (as_of>end or (issue and issue>end)))
        status=("HOLD_INVALID_DATES" if bad else "HOLD_MISSING_EVIDENCE" if missing else
                "RECORDED_DATE_REVIEW_REQUIRED" if date_review else "RECORDED_PACKET_COMPLETE")
        output.append({"item_id":row["item_id"],"status":status,"missing_fields":missing,
                       "date_issues":bad,"stated_end_passed_as_of":bool(end and as_of>end),
                       "issue_after_stated_end":bool(end and issue and issue>end)})
    return {"as_of":as_of.isoformat(),"items":sorted(output,key=lambda x:x["item_id"]),
            "rule":"reference presence and user-supplied dates only; no entitlement, filing, legal advice or proof verification"}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("csv")
    p.add_argument("--as-of",required=True)
    a=p.parse_args()
    try:
        with open(a.csv,encoding="utf-8-sig",newline="") as f:
            r=csv.DictReader(f)
            if set(r.fieldnames or [])!=FIELDS or len(r.fieldnames or [])!=len(FIELDS):raise ValueError
            print(json.dumps(review(r,parse(a.as_of)),indent=2))
    except (OSError,UnicodeError,ValueError,csv.Error):
        print("Invalid warranty-evidence input: check headers, unique IDs and as-of date.",file=sys.stderr)
        return 2
    return 0
if __name__=="__main__":
    sys.exit(main())

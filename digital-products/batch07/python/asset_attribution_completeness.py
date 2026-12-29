#!/usr/bin/env python3
"""Compare recorded source and credit fields with explicit per-usage displayed credit references."""
import argparse
import csv
from collections import defaultdict
import json
import sys

def read_csv(f,fields,optional=()):
    r=csv.DictReader(f)
    if set(r.fieldnames or [])!=set(fields) or len(r.fieldnames or [])!=len(fields):raise ValueError
    for row in r:
        if None in row or any(v is None or (k not in optional and not v.strip()) for k,v in row.items()):raise ValueError
        yield row

def review(sources,uses):
    index=defaultdict(list)
    required=("source_ref","title","credit_id","credit_text","credit_format")
    for r in sources:
        index[r["asset_id"],r["asset_version"]].append(r)
    results=[];seen=set()
    for u in uses:
        uid=u["usage_id"]
        if uid in seen:raise ValueError
        seen.add(uid)
        values=index[u["asset_id"],u["asset_version"]]
        issues=[]
        if not values:status="HOLD_NO_SOURCE_VERSION_RECORD"
        elif len(values)>1:status="HOLD_MULTIPLE_SOURCE_RECORDS"
        else:
            source=values[0]
            issues=[k for k in required if not source[k].strip()]
            if issues:status="HOLD_INCOMPLETE_SOURCE_FIELDS"
            elif not u["displayed_credit_id"].strip() or not u["displayed_credit_format"].strip():
                status="HOLD_MISSING_USAGE_CREDIT"
            elif (u["displayed_credit_id"],u["displayed_credit_format"])!=(source["credit_id"],source["credit_format"]):
                status="HOLD_USAGE_CREDIT_MISMATCH"
            else:status="RECORDED_ATTRIBUTION_FIELDS_MATCH"
        results.append({"usage_id":uid,"asset_id":u["asset_id"],"missing_source_fields":issues,"status":status})
    return {"usage_reviews":sorted(results,key=lambda r:r["usage_id"]),
            "rule":"matches supplied labels and references only; does not verify or invent author, license, source or legal compliance"}

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("sources");p.add_argument("uses");a=p.parse_args()
    try:
        with open(a.sources,encoding="utf-8-sig",newline="") as f,open(a.uses,encoding="utf-8-sig",newline="") as u:
            result=review(read_csv(f,("asset_id","asset_version","source_ref","title","credit_id","credit_text","credit_format"),
                                   ("source_ref","title","credit_id","credit_text","credit_format")),
                          read_csv(u,("usage_id","asset_id","asset_version","displayed_credit_id","displayed_credit_format"),
                                   ("displayed_credit_id","displayed_credit_format")))
            print(json.dumps(result,indent=2))
    except (OSError,UnicodeError,ValueError,csv.Error):
        print("Invalid attribution input: verify required headers, asset/version identifiers and unique usage IDs.",file=sys.stderr);return 2
    return 0
if __name__=="__main__":
    sys.exit(main())

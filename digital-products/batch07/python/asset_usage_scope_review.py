#!/usr/bin/env python3
"""Compare usage plans to recorded permission statements by asset version, channel and explicit date."""
import argparse
import csv
from datetime import date
import json
import re
import sys

ISO=re.compile(r"\d{4}-\d{2}-\d{2}\Z")

def parse(value):
    if not ISO.fullmatch(value):raise ValueError
    return date.fromisoformat(value)

def read_csv(f,fields):
    r=csv.DictReader(f)
    if set(r.fieldnames or [])!=set(fields) or len(r.fieldnames or [])!=len(fields):raise ValueError
    for row in r:
        if None in row or any(v is None or not v.strip() for v in row.values()):raise ValueError
        yield row

def review(permissions,uses):
    index={};seen=set()
    for r in permissions:
        pid=r["permission_id"]
        if pid in seen or r["decision"] not in {"allowed","denied","unknown"}:raise ValueError
        seen.add(pid)
        start,end=parse(r["valid_from"]),parse(r["valid_until"])
        if end<start:raise ValueError
        index.setdefault(r["asset_id"],[]).append((r["asset_version"],r["channel"],start,end,r["decision"],pid))
    result=[];seen=set()
    for r in uses:
        key=r["usage_id"];planned=parse(r["usage_date"])
        if key in seen or r["channel"]=="*":raise ValueError
        seen.add(key)
        asset=index.get(r["asset_id"],[])
        matches=[(d,pid) for ver,ch,start,end,d,pid in asset if ver==r["asset_version"] and ch in {"*",r["channel"]} and start<=planned<=end]
        decisions={d for d,_ in matches}
        status=("HOLD_NO_APPLICABLE_RECORD" if not decisions else
                "HOLD_CONFLICT_OR_UNKNOWN" if "unknown" in decisions or len(decisions)>1 else
                "HOLD_RECORDED_DENIAL" if decisions=={"denied"} else "RECORDED_PERMISSION_MATCH")
        result.append({"usage_id":key,"asset_id":r["asset_id"],"matched_record_ids":sorted(pid for _,pid in matches),
                       "existing_asset_record_count":len(asset),"status":status})
    return {"usage_reviews":sorted(result,key=lambda r:r["usage_id"]),
            "rule":"recorded statements only; no permission grant, rights determination, license parsing or legal advice"}

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("permissions");p.add_argument("uses");a=p.parse_args()
    try:
        with open(a.permissions,encoding="utf-8-sig",newline="") as f,open(a.uses,encoding="utf-8-sig",newline="") as u:
            print(json.dumps(review(read_csv(f,("permission_id","asset_id","asset_version","channel","valid_from","valid_until","decision")),
                                    read_csv(u,("usage_id","asset_id","asset_version","channel","usage_date"))),indent=2))
    except (OSError,UnicodeError,ValueError,csv.Error):
        print("Invalid permission input: confirm distinct IDs, explicit date windows and enumerated decisions.",file=sys.stderr);return 2
    return 0
if __name__=="__main__":
    sys.exit(main())

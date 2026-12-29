#!/usr/bin/env python3
"""Order recorded pantry label dates for review, without judging food safety or disposal."""
import argparse
import csv
from datetime import date,timedelta
from decimal import Decimal
import json
import re
import sys

FIELDS={"item_id","quantity","unit","label_date","label_type"}
NUMBER=re.compile(r"[0-9]{1,7}(?:\.[0-9]{1,4})?\Z")
ISO=re.compile(r"\d{4}-\d{2}-\d{2}\Z")
LABELS={"best_before","use_by","other","unknown"}

def parse(value):
    if not ISO.fullmatch(value):raise ValueError
    return date.fromisoformat(value)

def review(rows,as_of,horizon=7):
    if not 0<=horizon<=365:raise ValueError
    until=as_of+timedelta(days=horizon)
    results=[];unknown=[];invalid=[];empty=[];seen=set()
    for row in rows:
        if None in row or any(v is None for v in row.values()) or not row["item_id"].strip() or row["item_id"] in seen:
            raise ValueError
        seen.add(row["item_id"])
        errors=[]
        quantity=row["quantity"]
        valid_qty=bool(NUMBER.fullmatch(quantity))
        if not valid_qty:errors.append("invalid_quantity")
        if not row["unit"].strip():errors.append("missing_unit")
        if row["label_type"] not in LABELS:errors.append("invalid_label_type")
        label_date=None
        if row["label_date"].strip():
            try:label_date=parse(row["label_date"])
            except ValueError:errors.append("invalid_label_date")
        item={"item_id":row["item_id"],"quantity":quantity if valid_qty else None,"unit":row["unit"] or None}
        if errors:
            invalid.append(dict(item,status="HOLD_INVALID",issues=errors))
        elif Decimal(quantity)==0:
            empty.append(dict(item,status="ZERO_RECORDED_QUANTITY"))
        elif label_date is None or row["label_type"]=="unknown":
            unknown.append(dict(item,status="VERIFY_LABEL_INFORMATION"))
        else:
            state="DATE_REVIEW_DUE" if label_date<=as_of else "UPCOMING_REVIEW" if label_date<=until else "LATER_REVIEW"
            results.append(dict(item,label_date=label_date.isoformat(),label_type=row["label_type"],
                                days_from_as_of=(label_date-as_of).days,status=state))
    return {"as_of":as_of.isoformat(),"horizon_days":horizon,"dated_items":sorted(results,key=lambda r:(r["label_date"],r["item_id"])),
            "unknown":sorted(unknown,key=lambda r:r["item_id"]),"invalid":sorted(invalid,key=lambda r:r["item_id"]),
            "zero_quantity":sorted(empty,key=lambda r:r["item_id"]),
            "rule":"recorded dates are review prompts only; no advice on food safety, use, storage or disposal; units never aggregated"}

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("csv");p.add_argument("--as-of",required=True);p.add_argument("--horizon",type=int,default=7)
    a=p.parse_args()
    try:
        with open(a.csv,encoding="utf-8-sig",newline="") as f:
            r=csv.DictReader(f)
            if set(r.fieldnames or [])!=FIELDS or len(r.fieldnames or [])!=len(FIELDS):raise ValueError
            print(json.dumps(review(r,parse(a.as_of),a.horizon),indent=2))
    except (OSError,UnicodeError,ValueError,OverflowError,csv.Error):
        print("Invalid pantry input: check headers, unique IDs and date/horizon.",file=sys.stderr);return 2
    return 0
if __name__=="__main__":
    sys.exit(main())

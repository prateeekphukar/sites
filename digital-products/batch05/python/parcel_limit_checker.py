#!/usr/bin/env python3
"""Flag measured package dimensions and weight against user-supplied numeric limits."""
import argparse
import csv
from decimal import Decimal
import json
import re
import sys

FIELDS={"package_id","length_cm","width_cm","height_cm","weight_kg","max_length_cm","max_width_cm","max_height_cm","max_weight_kg","orientation"}
NUMBER=re.compile(r"[0-9]{1,7}(?:\.[0-9]{1,4})?\Z")


def measurement(value):
    if not NUMBER.fullmatch(value) or Decimal(value)<=0:
        raise ValueError
    return Decimal(value)


def check(rows):
    seen=set()
    output=[]
    for row in rows:
        if None in row or any(v is None or not v.strip() for v in row.values()) or row["package_id"] in seen:
            raise ValueError
        seen.add(row["package_id"])
        actual=[measurement(row[key+"_cm"]) for key in ("length","width","height")]
        limits=[measurement(row["max_"+key+"_cm"]) for key in ("length","width","height")]
        weight,limit_weight=measurement(row["weight_kg"]),measurement(row["max_weight_kg"])
        mode=row["orientation"].strip().lower()
        if mode not in {"fixed","rotate"}:
            raise ValueError
        if mode=="rotate":
            actual.sort(reverse=True)
            limits.sort(reverse=True)
            axis_names=("longest_side","middle_side","shortest_side")
        else:
            axis_names=("length","width","height")
        excess={key+"_cm":str(a-b) for key,a,b in zip(axis_names,actual,limits) if a>b}
        if weight>limit_weight:
            excess["weight_kg"]=str(weight-limit_weight)
        output.append({"package_id":row["package_id"],"orientation":mode,"status":"EXCEPTION" if excess else "WITHIN_INPUT_LIMITS",
                       "excess":excess})
    return {"packages":output,"exception_count":sum(r["status"]=="EXCEPTION" for r in output),
            "scope":"numerical limits supplied by user only; no carrier, safety or transport certification"}


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("csv")
    args=p.parse_args()
    try:
        with open(args.csv,newline="",encoding="utf-8-sig") as f:
            reader=csv.DictReader(f)
            if set(reader.fieldnames or [])!=FIELDS or len(reader.fieldnames or [])!=len(FIELDS):
                raise ValueError
            print(json.dumps(check(reader),indent=2))
    except (OSError,UnicodeError,ValueError,csv.Error):
        print("Invalid parcel inputs: check positive cm/kg measurements, limits and fixed/rotate.",file=sys.stderr)
        return 2
    return 0


if __name__=="__main__":
    sys.exit(main())

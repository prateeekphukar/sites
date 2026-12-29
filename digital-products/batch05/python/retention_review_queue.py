#!/usr/bin/env python3
"""Review dates from owner-supplied document retention intervals; never delete or give legal advice."""
import argparse
import csv
from datetime import date, timedelta
import json
import sys

FIELDS={"record_id","category","reference_date","review_after_days","hold"}


def queue(rows, as_of, horizon=30):
    if not 0<=horizon<=365:
        raise ValueError("horizon must be 0–365")
    last=as_of+timedelta(days=horizon)
    seen=set()
    output=[]
    for row in rows:
        if None in row or any(v is None or not v.strip() for v in row.values()):
            raise ValueError
        identifier=row["record_id"]
        if identifier in seen:
            raise ValueError
        seen.add(identifier)
        ref=date.fromisoformat(row["reference_date"])
        interval=row["review_after_days"]
        if not interval.isascii() or not interval.isdigit() or len(interval)>5 or int(interval)>36500 or ref>as_of:
            raise ValueError
        hold=row["hold"].strip().lower()
        if hold not in {"yes","no","unknown"}:
            raise ValueError
        due=ref+timedelta(days=int(interval))
        status=("HOLD_REVIEW" if hold=="yes" else "VERIFY_HOLD" if hold=="unknown" else
                "REVIEW_DUE" if due<=as_of else "UPCOMING" if due<=last else "LATER")
        output.append({"record_id":identifier,"category":row["category"],"review_date":due.isoformat(),
                       "days_until_review":(due-as_of).days,"status":status})
    priorities={"HOLD_REVIEW":0,"VERIFY_HOLD":1,"REVIEW_DUE":2,"UPCOMING":3,"LATER":4}
    output.sort(key=lambda r:(priorities[r["status"]],r["review_date"],r["record_id"]))
    return {"as_of":as_of.isoformat(),"horizon_days":horizon,"records":output,
            "counts":{status:sum(x["status"]==status for x in output) for status in priorities}}


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("csv")
    p.add_argument("--as-of",required=True,help="YYYY-MM-DD")
    p.add_argument("--horizon",type=int,default=30)
    args=p.parse_args()
    try:
        as_of=date.fromisoformat(args.as_of)
        with open(args.csv,newline="",encoding="utf-8-sig") as f:
            reader=csv.DictReader(f)
            if set(reader.fieldnames or [])!=FIELDS or len(reader.fieldnames or [])!=len(FIELDS):
                raise ValueError
            print(json.dumps(queue(reader,as_of,args.horizon),indent=2))
    except (OSError, UnicodeError, ValueError, OverflowError, csv.Error):
        print("Invalid review inputs: check distinct IDs, ISO dates, positive intervals and hold status.",file=sys.stderr)
        return 2
    return 0


if __name__=="__main__":
    sys.exit(main())

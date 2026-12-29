#!/usr/bin/env python3
"""Report observed supplier delivery and acceptance quality; do not rank or guarantee future performance."""
import argparse
from collections import defaultdict
import csv
from datetime import date
from decimal import Decimal, ROUND_HALF_UP
import json
import sys

FIELDS = {"shipment_id","supplier_id","ordered_date","promised_date","actual_date","received_units","rejected_units"}


def integer(value):
    if not value or not value.isascii() or not value.isdigit() or len(value)>9:
        raise ValueError
    return int(value)


def percentage(numerator, denominator):
    if not denominator:
        return None
    return str((Decimal(numerator)*100/Decimal(denominator)).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))


def report(rows):
    supplier = defaultdict(lambda: {"observed_deliveries":0,"on_time_deliveries":0,"late_deliveries":0,
                                    "total_late_days":0,"total_lead_days":0,"received_units":0,"rejected_units":0})
    seen = set()
    for row in rows:
        if None in row or any(v is None or not v.strip() for v in row.values()) or row["shipment_id"] in seen:
            raise ValueError
        seen.add(row["shipment_id"])
        ordered, promised, actual = (date.fromisoformat(row[key]) for key in ("ordered_date","promised_date","actual_date"))
        received, rejected = integer(row["received_units"]), integer(row["rejected_units"])
        if promised < ordered or actual < ordered or received == 0 or rejected > received:
            raise ValueError
        v = supplier[row["supplier_id"]]
        delay = (actual-promised).days
        v["observed_deliveries"] += 1
        v["on_time_deliveries"] += int(delay<=0)
        v["late_deliveries"] += int(delay>0)
        v["total_late_days"] += max(delay,0)
        v["total_lead_days"] += (actual-ordered).days
        v["received_units"] += received
        v["rejected_units"] += rejected
    output = []
    for key, v in sorted(supplier.items()):
        n = v["observed_deliveries"]
        output.append({"supplier_id":key, **v, "on_time_pct":percentage(v["on_time_deliveries"],n),
                       "acceptance_pct":percentage(v["received_units"]-v["rejected_units"],v["received_units"]),
                       "mean_lead_days":str((Decimal(v["total_lead_days"])/n).quantize(Decimal("0.01"),rounding=ROUND_HALF_UP)),
                       "small_sample_warning": n<5})
    return {"suppliers":output,"scope":"observed shipment records only; no inferred supplier ranking"}


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("csv")
    args=p.parse_args()
    try:
        with open(args.csv,newline="",encoding="utf-8-sig") as f:
            reader=csv.DictReader(f)
            if set(reader.fieldnames or [])!=FIELDS or len(reader.fieldnames or [])!=len(FIELDS):
                raise ValueError
            print(json.dumps(report(reader),indent=2))
    except (OSError, UnicodeError, ValueError, csv.Error):
        print("Invalid supplier records: check distinct IDs, ISO dates and counts.",file=sys.stderr)
        return 2
    return 0


if __name__=="__main__":
    sys.exit(main())

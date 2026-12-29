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


TITLE = "Utility meter interval reading discrepancy review"
INPUTS = ["readings", "reports"]

def amount(value):
    n = Decimal(value)
    if not n.is_finite() or n < 0 or n > Decimal("1000000000000") or n.as_tuple().exponent < -9 or n.as_tuple().exponent > 12:
        raise ValueError("invalid amount")
    return n

def pretty(n):
    return format(n.normalize(),"f") if n else "0"

def run(readings, reports, now):
    observations = rows(readings,"reading_id meter_id unit observed_at value quality")
    intervals = rows(reports,"report_id meter_id unit period_start period_end reported_usage tolerance")
    bad_reading = duplicates(observations,"reading_id")
    bad_report = duplicates(intervals,"report_id")
    reading_map = defaultdict(list)
    uncertain_meters = set()
    for r in observations:
        try:
            require(r["meter_id"],r["unit"])
            time = stamp(r["observed_at"])
            reading_map[(r["meter_id"],r["unit"],time)].append(r)
        except ValueError:
            uncertain_meters.add((r["meter_id"],r["unit"]))
    report_keys = []
    for r in intervals:
        try: report_keys.append((r["meter_id"],r["unit"],stamp(r["period_start"]),stamp(r["period_end"])))
        except ValueError: continue
    key_counts = Counter(report_keys)
    results = {}
    for r in intervals:
        rid = r["report_id"]
        result = {"state":"hold_invalid_interval","observed_usage":None,"difference":None,"absolute_difference":None}
        if rid in bad_report:
            result["state"] = "hold_duplicate_or_blank_report"
        else:
            try:
                meter,unit = r["meter_id"],r["unit"]
                require(meter,unit)
                a,b = stamp(r["period_start"]),stamp(r["period_end"])
                if not a<b<=now: raise ValueError()
                usage,tolerance = amount(r["reported_usage"]),amount(r["tolerance"])
                key = (meter,unit,a,b)
                if key_counts[key]>1:
                    result["state"]="hold_duplicate_interval"
                elif (meter,unit) in uncertain_meters or (meter,"") in uncertain_meters or ("",unit) in uncertain_meters or ("","") in uncertain_meters:
                    result["state"]="hold_unassignable_reading"
                else:
                    before,after = reading_map[(meter,unit,a)],reading_map[(meter,unit,b)]
                    if len(before)!=1 or len(after)!=1:
                        result["state"]="hold_missing_or_ambiguous_boundary"
                    elif any(x["reading_id"] in bad_reading or x["quality"]!="actual" for x in (before[0],after[0])):
                        result["state"]="hold_nonactual_or_duplicate_reading"
                    else:
                        observed = amount(after[0]["value"])-amount(before[0]["value"])
                        if observed<0:
                            result["state"]="hold_reset_or_rollover"
                        else:
                            delta=observed-usage
                            result={"state":"discrepancy" if abs(delta)>tolerance else "within_tolerance",
                                    "observed_usage":pretty(observed),"difference":pretty(delta),"absolute_difference":pretty(abs(delta))}
            except (ValueError,InvalidOperation): pass
        results[rid]=result
    return {"reports":results,"unassignable_reading_groups":[list(k) for k in sorted(uncertain_meters)]}

if __name__ == "__main__":
    main()

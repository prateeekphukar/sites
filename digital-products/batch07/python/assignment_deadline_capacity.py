#!/usr/bin/env python3
"""Compare remaining estimated work with explicit, nonoverlapping pre-deadline usable slots."""
import argparse
import csv
from datetime import datetime,timedelta
import json
import sys

def read_csv(f,fields):
    r=csv.DictReader(f)
    if set(r.fieldnames or [])!=set(fields) or len(r.fieldnames or [])!=len(fields):raise ValueError
    for row in r:
        if None in row or any(v is None for v in row.values()):raise ValueError
        yield row

def instant(value):
    t=datetime.fromisoformat(value.replace("Z","+00:00"))
    if t.tzinfo is None or t.utcoffset() is None:raise ValueError
    return t

def minutes(value):
    if not value.isascii() or not value.isdigit() or len(value)>6:raise ValueError
    return int(value)

def check(assignments, slots, as_of):
    seen=set();valid=[];invalid_assignments=[]
    for row in assignments:
        key=row["assignment_id"]
        if not key.strip() or key in seen:raise ValueError
        seen.add(key)
        try:
            deadline=instant(row["deadline"]);required=minutes(row["remaining_minutes"])
            if deadline<as_of:raise ValueError
            valid.append((deadline,key,required))
        except (ValueError,OverflowError):
            invalid_assignments.append({"assignment_id":key,"status":"HOLD_INVALID_OR_PAST_DEADLINE"})
    seen=set();usable=[];invalid_slots=[]
    for i,row in enumerate(slots):
        if i>=200:raise ValueError("slot cap")
        key=row["slot_id"]
        if not key.strip() or key in seen:raise ValueError
        seen.add(key)
        try:
            start,end=instant(row["start"]),instant(row["end"]);count=minutes(row["usable_minutes"])
            if start<as_of or end<=start or count>(end-start)//timedelta(minutes=1):raise ValueError
            if count:
                usable.append((start,end,key,count))
        except (ValueError,OverflowError):
            invalid_slots.append({"slot_id":key,"status":"HOLD_INVALID_OR_PAST_SLOT"})
    overlap=set();pairs=[]
    usable.sort()
    for i,(start,end,key,_) in enumerate(usable):
        for start2,end2,key2,_ in usable[i+1:]:
            if start2>=end:break
            overlap.update((key,key2));pairs.append([key,key2])
    safe=[(end,key,count) for _,end,key,count in usable if key not in overlap]
    output=[];cumulative=0
    valid.sort()
    # Assignments sharing the same deadline receive the same cumulative figures.
    by_deadline={}
    for deadline,key,required in valid:
        by_deadline.setdefault(deadline,[]).append((key,required))
    for deadline,items in sorted(by_deadline.items()):
        cumulative+=sum(n for _,n in items)
        capacity=sum(count for end,key,count in safe if end<=deadline)
        gap=max(cumulative-capacity,0)
        for key,required in items:
            result=("CAPACITY_GAP" if gap else "ESTIMATE_FITS")
            if invalid_assignments:result="HOLD_OTHER_ASSIGNMENT_UNRESOLVED"
            output.append({"assignment_id":key,"deadline":deadline.isoformat(),"remaining_estimate_minutes":required,
                           "cumulative_estimate_minutes":cumulative,"usable_minutes_ending_by_deadline":capacity,
                           "gap_minutes":gap,"status":result})
    return {"as_of":as_of.isoformat(),"assignments":output,"held_assignments":invalid_assignments,
            "held_slots":invalid_slots+[{"slot_id":k,"status":"HOLD_OVERLAPPING_SLOT"} for k in sorted(overlap)],"overlapping_slot_ids":sorted(overlap),"overlap_pairs":pairs,
            "rule":"single shared capacity pool; only entire explicit slots ending by deadline count; overlapping slots excluded; no scheduling or completion guarantee"}

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("assignments");p.add_argument("slots");p.add_argument("--as-of",required=True)
    a=p.parse_args()
    try:
        with open(a.assignments,encoding="utf-8-sig",newline="") as af,open(a.slots,encoding="utf-8-sig",newline="") as sf:
            print(json.dumps(check(read_csv(af,("assignment_id","deadline","remaining_minutes")),
                                   read_csv(sf,("slot_id","start","end","usable_minutes")),instant(a.as_of)),indent=2))
    except (OSError,UnicodeError,ValueError,OverflowError,csv.Error):
        print("Invalid capacity input: check headers, distinct IDs, explicit offsets and slot limits.",file=sys.stderr);return 2
    return 0
if __name__=="__main__":
    sys.exit(main())

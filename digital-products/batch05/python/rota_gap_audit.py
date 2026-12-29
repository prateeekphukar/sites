#!/usr/bin/env python3
"""Audit confirmed shift coverage; exclude overlapping assignments from reliable headcount."""
import argparse
import csv
from collections import defaultdict
from datetime import datetime
import json
import sys


def instant(value):
    t=datetime.fromisoformat(value.replace("Z","+00:00"))
    if t.tzinfo is None or t.utcoffset() is None:
        raise ValueError
    return t


def read_csv(file, required):
    reader=csv.DictReader(file)
    if set(reader.fieldnames or [])!=set(required) or len(reader.fieldnames or [])!=len(required):
        raise ValueError
    for row in reader:
        if None in row or any(v is None or not v.strip() for v in row.values()):
            raise ValueError
        yield row


def audit(shifts, assignments):
    shift_index={}
    for row in shifts:
        sid=row["shift_id"]
        count=row["required_headcount"]
        start,end=instant(row["start"]),instant(row["end"])
        if sid in shift_index or end<=start or not count.isascii() or not count.isdigit() or len(count)>4 or int(count)==0:
            raise ValueError
        shift_index[sid]=(start,end,int(count))
    workers=defaultdict(list)
    nominal=defaultdict(set)
    seen=set()
    for i,row in enumerate(assignments):
        if i>=1000:
            raise ValueError("assignment limit exceeded")
        sid, worker, status=row["shift_id"], row["worker_id"],row["status"].lower()
        pair=(sid,worker)
        if pair in seen or sid not in shift_index or status not in {"confirmed","tentative","cancelled"}:
            raise ValueError
        seen.add(pair)
        if status=="confirmed":
            workers[worker].append(sid)
            nominal[sid].add(worker)
    conflicts=[]
    conflicting=defaultdict(set)
    for worker,sids in sorted(workers.items()):
        sids.sort(key=lambda sid:(shift_index[sid][0],sid))
        for i,a in enumerate(sids):
            start_a,end_a,_=shift_index[a]
            for b in sids[i+1:]:
                start_b,end_b,_=shift_index[b]
                if start_b>=end_a:
                    break
                # Half-open intervals [start,end); adjacent assignments are not conflicts.
                if start_a<end_b:
                    conflicting[a].add(worker)
                    conflicting[b].add(worker)
                    conflicts.append({"worker_id":worker,"shift_ids":[a,b]})
    output=[]
    for sid,(_,_,required) in sorted(shift_index.items()):
        usable=len(nominal[sid]-conflicting[sid])
        output.append({"shift_id":sid,"required_headcount":required,"confirmed_headcount":len(nominal[sid]),
                       "nonconflicting_confirmed":usable,"gap":max(required-usable,0),
                       "conflicted_assignments":len(conflicting[sid])})
    return {"shifts":output,"overlap_conflicts":conflicts,"total_gap_slots":sum(r["gap"] for r in output),
            "rule":"tentative/cancelled and overlapping confirmed assignments do not cover reliable headcount"}


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("shifts")
    p.add_argument("assignments")
    args=p.parse_args()
    try:
        with open(args.shifts,encoding="utf-8-sig",newline="") as a,open(args.assignments,encoding="utf-8-sig",newline="") as b:
            result=audit(read_csv(a,("shift_id","start","end","required_headcount")),
                         read_csv(b,("shift_id","worker_id","status")))
        print(json.dumps(result,indent=2))
    except (OSError,UnicodeError,ValueError,csv.Error):
        print("Invalid rota: check distinct IDs, valid assignments, UTC offsets and headcounts.",file=sys.stderr)
        return 2
    return 0


if __name__=="__main__":
    sys.exit(main())

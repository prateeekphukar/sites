#!/usr/bin/env python3
"""Summarize recorded client-review decisions using an explicit authority roster and artifact revision."""
import argparse
import csv
from collections import defaultdict
import json
import sys

DECISIONS={"approve","changes","reject"}

def read_csv(file, fields):
    reader=csv.DictReader(file)
    if set(reader.fieldnames or [])!=set(fields) or len(reader.fieldnames or [])!=len(fields):
        raise ValueError
    for row in reader:
        if None in row or any(v is None or not v.strip() for v in row.values()):
            raise ValueError
        yield row

def adjudicate(artifacts, authority, feedback):
    current={}
    for row in artifacts:
        key=row["artifact_id"]
        if key in current:
            raise ValueError
        current[key]=row["revision"]
    roster={}
    for row in authority:
        reviewer=row["reviewer_id"]
        rank=row["authority_rank"]
        if (row["artifact_id"],reviewer) in roster or not rank.isascii() or not rank.isdigit() or len(rank)>3 or int(rank)<1:
            raise ValueError
        scope=row["artifact_id"]
        if scope not in current:
            raise ValueError
        # Scope is per artifact and reviewer; same reviewer can be listed on multiple artifacts.
        roster[(scope,reviewer)]=int(rank)
    accepted=defaultdict(list)
    stale=defaultdict(int)
    unauthorized=defaultdict(int)
    unknown_artifact=0
    seen=set()
    for row in feedback:
        fid=row["feedback_id"]
        key=row["artifact_id"]
        reviewer=row["reviewer_id"]
        decision=row["decision"]
        if fid in seen or decision not in DECISIONS:
            raise ValueError
        seen.add(fid)
        if key not in current:
            unknown_artifact+=1
        elif (key,reviewer) not in roster:
            unauthorized[key]+=1
        elif row["revision"]!=current[key]:
            stale[key]+=1
        else:
            accepted[key].append((roster[(key,reviewer)],reviewer,decision))
    output=[]
    for key,version in sorted(current.items()):
        recorded=accepted[key]
        expected=min((r for (scope,_),r in roster.items() if scope==key),default=None)
        expected_reviewers={person for (scope,person),r in roster.items() if scope==key and r==expected}
        top={d for r,_,d in recorded if r==expected}
        actual_top_reviewers={person for r,person,_ in recorded if r==expected}
        lower={d for r,_,d in recorded if r!=expected}
        rank=min((r for r,_,_ in recorded),default=None)
        missing=len(expected_reviewers-actual_top_reviewers)
        status=("HOLD_EQUAL_AUTHORITY_CONFLICT" if len(top)>1 else
                "HOLD_NO_CURRENT_AUTHORIZED_DECISION" if not recorded else
                "HOLD_HIGHER_AUTHORITY_PENDING" if missing or not top else
                "RECORDED_"+next(iter(top)).upper())
        output.append({"artifact_id":key,"revision":version,"highest_recorded_authority_rank":rank,
                       "expected_top_rank":expected,"missing_top_reviewers":missing,"top_decisions":sorted(top),"lower_authority_disagreement":bool(top and (lower-top)),
                       "current_authorized_records":len(recorded),"stale_authorized_records":stale[key],
                       "unauthorized_records":unauthorized[key],"status":status})
    return {"artifacts":output,"unknown_artifact_feedback_count":unknown_artifact,
            "rule":"rank 1 highest; all highest-ranked roster reviewers must record the same current decision; status is evidence, not a binding client commitment; no rule infers approval"}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("artifacts")
    p.add_argument("authority")
    p.add_argument("feedback")
    a=p.parse_args()
    try:
        with open(a.artifacts,encoding="utf-8-sig",newline="") as f,open(a.authority,encoding="utf-8-sig",newline="") as r,open(a.feedback,encoding="utf-8-sig",newline="") as b:
            result=adjudicate(read_csv(f,("artifact_id","revision")),
                              read_csv(r,("artifact_id","reviewer_id","authority_rank")),
                              read_csv(b,("feedback_id","artifact_id","revision","reviewer_id","decision")))
        print(json.dumps(result,indent=2))
    except (OSError,UnicodeError,ValueError,csv.Error):
        print("Invalid feedback data: verify artifact IDs, roster, rank, revisions and decisions.",file=sys.stderr)
        return 2
    return 0

if __name__=="__main__":
    sys.exit(main())

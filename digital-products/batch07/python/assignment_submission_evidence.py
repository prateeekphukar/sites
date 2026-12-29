#!/usr/bin/env python3
"""Record completeness of current assignment rubric/attachment and receipt references; never answer or submit."""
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

def check(assignments,requirements,evidence,receipts):
    current={}
    for row in assignments:
        key=row["assignment_id"]
        if key in current:raise ValueError
        current[key]=row["current_version"]
    req=defaultdict(dict);unknown_requirements=0
    for row in requirements:
        aid,cid=row["assignment_id"],row["criterion_id"]
        if aid not in current:unknown_requirements+=1;continue
        if cid in req[aid] or row["attachment_required"] not in {"yes","no"}:raise ValueError
        req[aid][cid]=(bool(row["rubric_ref"].strip()),row["attachment_required"]=="yes")
    evidence_index=defaultdict(list);unknown_evidence=0
    for row in evidence:
        aid,cid=row["assignment_id"],row["criterion_id"]
        if aid not in current or cid not in req[aid]:unknown_evidence+=1;continue
        evidence_index[aid,cid].append((row["evidence_version"],bool(row["attachment_ref"].strip())))
    receipt_index=defaultdict(list);unknown_receipts=0
    for row in receipts:
        aid=row["assignment_id"]
        if aid not in current:unknown_receipts+=1;continue
        receipt_index[aid].append((row["submission_version"],row["receipt_ref"]))
    output=[]
    for aid,version in sorted(current.items()):
        results=[]
        for cid,(rubric,required) in sorted(req[aid].items()):
            records=evidence_index[aid,cid]
            current_refs=sum(v==version and present for v,present in records)
            stale=sum(v!=version for v,_ in records)
            status=("HOLD_MISSING_RUBRIC_REF" if not rubric else "HOLD_MISSING_CURRENT_ATTACHMENT_REF" if required and not current_refs
                    else "RECORDED_REFERENCE_PRESENT" if required else "NO_ATTACHMENT_REQUIRED_IN_INPUT")
            results.append({"criterion_id":cid,"rubric_reference_present":rubric,"attachment_required":required,"current_attachment_refs":current_refs,
                            "stale_evidence_records":stale,"status":status})
        rr=receipt_index[aid]
        current_receipts={ref for v,ref in rr if v==version and ref.strip()}
        receipt_status=("HOLD_POSSIBLE_MULTIPLE_CURRENT_RECEIPTS" if len(current_receipts)>1 else
                        "CURRENT_RECEIPT_REFERENCE_RECORDED" if current_receipts else "NO_CURRENT_RECEIPT_REFERENCE")
        status=("HOLD_NO_RUBRIC_CRITERIA" if not results else "HOLD_RUBRIC_OR_ATTACHMENT_GAP" if any(r["status"].startswith("HOLD") for r in results)
                else "HOLD_RECEIPT_CONFLICT" if receipt_status.startswith("HOLD") else
                "RECORDED_EVIDENCE_AND_RECEIPT_PRESENT" if current_receipts else "RECORDED_CRITERION_EVIDENCE_RECEIPT_MISSING")
        output.append({"assignment_id":aid,"current_version":version,"criteria":results,"receipt_status":receipt_status,
                       "stale_receipt_records":sum(v!=version for v,_ in rr),"status":status})
    return {"assignments":output,"unknown_requirement_rows":unknown_requirements,"unknown_evidence_rows":unknown_evidence,"unknown_receipt_rows":unknown_receipts,
            "rule":"reference presence only (no content read, solution drafting, grade, submission, or confirmation)"}

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("assignments");p.add_argument("requirements");p.add_argument("evidence");p.add_argument("receipts")
    a=p.parse_args()
    try:
        with open(a.assignments,encoding="utf-8-sig",newline="") as f,open(a.requirements,encoding="utf-8-sig",newline="") as r,open(a.evidence,encoding="utf-8-sig",newline="") as e,open(a.receipts,encoding="utf-8-sig",newline="") as s:
            result=check(read_csv(f,("assignment_id","current_version")),read_csv(r,("assignment_id","criterion_id","rubric_ref","attachment_required"),("rubric_ref",)),
                         read_csv(e,("assignment_id","criterion_id","evidence_version","attachment_ref"),("attachment_ref",)),
                         read_csv(s,("assignment_id","submission_version","receipt_ref"),("receipt_ref",)))
            print(json.dumps(result,indent=2))
    except (OSError,UnicodeError,ValueError,csv.Error):
        print("Invalid submission-evidence input: check headers, unique assignments/criteria and required states.",file=sys.stderr);return 2
    return 0
if __name__=="__main__":
    sys.exit(main())

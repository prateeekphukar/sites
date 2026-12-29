#!/usr/bin/env python3
"""Reconcile acceptance defects against current-build retests and keep failed or missing evidence open."""
import argparse
import csv
from collections import defaultdict
import json
import sys

def read_csv(file, fields, optional=()):
    reader=csv.DictReader(file)
    if set(reader.fieldnames or [])!=set(fields) or len(reader.fieldnames or [])!=len(fields):
        raise ValueError
    for row in reader:
        if None in row or any(v is None or (k not in optional and not v.strip()) for k,v in row.items()):
            raise ValueError
        yield row

def coverage(defects,retests,build):
    if not build.strip():
        raise ValueError
    index={}
    for d in defects:
        key=d["defect_id"]
        if key in index or d["fix_state"] not in {"open","fix_reported"}:
            raise ValueError
        index[key]=d["fix_state"]
    current=defaultdict(list)
    stale=defaultdict(int)
    unknown=[]
    seen=set()
    for r in retests:
        rid=r["retest_id"]
        key=r["defect_id"]
        if rid in seen or r["result"] not in {"pass","fail","not_run"} or (r["result"]=="not_run" and r["proof_ref"].strip()):
            raise ValueError
        seen.add(rid)
        if key not in index:
            unknown.append(rid)
        elif r["build"]!=build:
            stale[key]+=1
        else:
            current[key].append((r["result"],bool(r["proof_ref"].strip())))
    output=[]
    for key,state in sorted(index.items()):
        tests=current[key]
        recorded_results={r for r,_ in tests}
        proof_pass=sum(r=="pass" and proof for r,proof in tests)
        missing_proof=sum(r in {"pass","fail"} and not proof for r,proof in tests)
        status=("HOLD_CONFLICTING_RETESTS" if {"pass","fail"}<=recorded_results else
                "HOLD_FAILED_CURRENT_RETEST" if "fail" in recorded_results else
                "HOLD_FIX_STILL_OPEN" if state=="open" else
                "HOLD_MISSING_RETEST_PROOF" if missing_proof else
                "CURRENT_PASS_PROOF_RECORDED" if proof_pass else "HOLD_NO_CURRENT_PASS")
        output.append({"defect_id":key,"fix_state":state,"current_retests":len(tests),
                       "stale_retests":stale[key],"current_pass_with_proof":proof_pass,
                       "missing_current_proof":missing_proof,"status":status})
    return {"reviewed_build":build,"defects":output,"unknown_defect_retest_ids":sorted(unknown),
            "current_pass_proof_count":sum(r["status"]=="CURRENT_PASS_PROOF_RECORDED" for r in output),
            "hold_count":sum(r["status"].startswith("HOLD") for r in output),
            "rule":"proof presence recorded, not independently verified; no build deployment or acceptance approval"}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("defects")
    p.add_argument("retests")
    p.add_argument("--build",required=True)
    a=p.parse_args()
    try:
        with open(a.defects,encoding="utf-8-sig",newline="") as d,open(a.retests,encoding="utf-8-sig",newline="") as r:
            print(json.dumps(coverage(read_csv(d,("defect_id","fix_state")),
                                      read_csv(r,("retest_id","defect_id","build","result","proof_ref"),optional=("proof_ref",)),
                                      a.build),indent=2))
    except (OSError,UnicodeError,ValueError,csv.Error):
        print("Invalid defect/retest inputs: check distinct IDs, fix states, builds, result states and proof fields.",file=sys.stderr)
        return 2
    return 0

if __name__=="__main__":
    sys.exit(main())

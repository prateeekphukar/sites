#!/usr/bin/env python3
"""Associate handoff blockers with current artifact versions and explicitly recorded retest proof."""
import argparse
import csv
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

def review(artifacts, blockers):
    index={}
    for row in artifacts:
        key=row["artifact_id"]
        if key in index:
            raise ValueError
        index[key]={"artifact_id":key,"artifact_version":row["artifact_version"],"blockers":[]}
    seen=set()
    unknown=[]
    for row in blockers:
        bid=row["blocker_id"]
        if bid in seen or row["blocker_state"] not in {"open","remediated"} or row["retest_result"] not in {"pass","fail","not_run"}:
            raise ValueError
        seen.add(bid)
        if row["retest_result"]=="not_run":
            if row["retest_version"].strip() or row["proof_ref"].strip():
                raise ValueError("not-run retest must have blank version and proof")
        elif not row["retest_version"].strip():
            raise ValueError("executed retest requires version")
        item=index.get(row["artifact_id"])
        if item is None:
            unknown.append({"blocker_id":bid,"artifact_id":row["artifact_id"],"status":"HOLD_UNKNOWN_ARTIFACT"})
            continue
        if row["blocker_state"]=="open":
            status="HOLD_OPEN"
        elif row["retest_result"]=="not_run":
            status="HOLD_NOT_RETESTED"
        elif row["retest_version"]!=item["artifact_version"]:
            status="HOLD_STALE_RETEST"
        elif row["retest_result"]=="fail":
            status="HOLD_FAILED_RETEST"
        elif not row["proof_ref"].strip():
            status="HOLD_MISSING_PROOF"
        else:
            status="CURRENT_PASS_PROOF_RECORDED"
        item["blockers"].append({"blocker_id":bid,"observed_version":row["observed_version"],
                                 "retest_version":row["retest_version"] or None,"status":status,
                                 "proof_present":bool(row["proof_ref"].strip())})
    output=[]
    for key,item in sorted(index.items()):
        item["blockers"].sort(key=lambda x:x["blocker_id"])
        statuses=[x["status"] for x in item["blockers"]]
        item["status"]=("NO_RECORDED_BLOCKERS" if not statuses else "HOLD_RECORDED_BLOCKERS"
                        if any(s.startswith("HOLD") for s in statuses) else "ALL_RECORDED_BLOCKERS_HAVE_CURRENT_PASS_PROOF")
        output.append(item)
    return {"artifacts":output,"unmatched_blockers":sorted(unknown,key=lambda x:x["blocker_id"]),
            "rule":"proof reference presence only; no inspection, release approval or handoff guarantee"}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("artifacts")
    p.add_argument("blockers")
    a=p.parse_args()
    try:
        with open(a.artifacts,encoding="utf-8-sig",newline="") as f,open(a.blockers,encoding="utf-8-sig",newline="") as b:
            result=review(read_csv(f,("artifact_id","artifact_version")),
                          read_csv(b,("blocker_id","artifact_id","observed_version","blocker_state","retest_version","retest_result","proof_ref"),
                                   optional=("retest_version","proof_ref")))
        print(json.dumps(result,indent=2))
    except (OSError,UnicodeError,ValueError,csv.Error):
        print("Invalid artifact/blocker data; check versions, unique IDs, retest fields and enumerated states.",file=sys.stderr)
        return 2
    return 0

if __name__=="__main__":
    sys.exit(main())

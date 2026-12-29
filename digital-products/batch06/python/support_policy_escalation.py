#!/usr/bin/env python3
"""Propose support triage from explicit policy rules; hold contradictions and suppress ticket identifiers."""
import argparse
import csv
import json
import re
import sys

TOKEN=re.compile(r"[A-Za-z0-9_.-]{1,40}\Z")
PRIORITIES={"LOW","NORMAL","HIGH","URGENT"}
ACTIONS={"REVIEW","ESCALATE","HOLD"}

def read_csv(file, fields):
    reader=csv.DictReader(file)
    if set(reader.fieldnames or [])!=set(fields) or len(reader.fieldnames or [])!=len(fields):
        raise ValueError
    for row in reader:
        if None in row or any(v is None or not v.strip() for v in row.values()):
            raise ValueError
        yield row

def triage(rules, cases, version):
    if not TOKEN.fullmatch(version):
        raise ValueError
    index={}
    for r in rules:
        if (not TOKEN.fullmatch(r["rule_id"]) or r["policy_version"]!=version or r["rule_id"] in index
            or not (r["topic"]=="*" or TOKEN.fullmatch(r["topic"]))
            or r["priority"] not in PRIORITIES|{"*"} or r["action"] not in ACTIONS):
            raise ValueError
        index[r["rule_id"]]=r
    if not index:
        raise ValueError
    seen=set()
    output=[]
    for n,case in enumerate(cases,1):
        # Ticket refs can contain sensitive names; only an ordinal is ever returned.
        if case["ticket_ref"] in seen or case["priority"] not in PRIORITIES or not TOKEN.fullmatch(case["topic"]):
            raise ValueError
        seen.add(case["ticket_ref"])
        ids=[]
        if case["policy_version"]!=version:
            status="HOLD_VERSION_MISMATCH"
        else:
            matches=[r for r in index.values() if r["topic"] in {case["topic"],"*"} and r["priority"] in {case["priority"],"*"}]
            ids=sorted(r["rule_id"] for r in matches)
            actions={r["action"] for r in matches}
            status=("HOLD_NO_MATCH" if not actions else "HOLD_CONTRADICTION" if len(actions)>1
                    else "PROPOSE_"+next(iter(actions)))
        output.append({"case_alias":f"CASE-{n:04}","matched_rule_ids":ids,"status":status})
    return {"reviewed_policy_version":version,"cases":output,
            "rule":"all matching rules must agree; triage recommendations only. No ticket refs, text, or messages exported."}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("rules")
    p.add_argument("cases")
    p.add_argument("--version",required=True)
    a=p.parse_args()
    try:
        with open(a.rules,encoding="utf-8-sig",newline="") as r,open(a.cases,encoding="utf-8-sig",newline="") as c:
            result=triage(read_csv(r,("rule_id","policy_version","topic","priority","action")),
                          read_csv(c,("ticket_ref","policy_version","topic","priority")),a.version)
        print(json.dumps(result,indent=2))
    except (OSError,UnicodeError,ValueError,csv.Error):
        print("Invalid support input: policy version, rule IDs, categorical values and distinct ticket IDs required.",file=sys.stderr)
        return 2
    return 0

if __name__=="__main__":
    sys.exit(main())

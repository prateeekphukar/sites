"""Peedeefff original, standalone offline evidence review; no side effects."""
import argparse
import csv
import json
import re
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
    if d.tzinfo is None or d.utcoffset() is None: raise ValueError("explicit timezone required")
    return d.astimezone(timezone.utc)

def number(value, minimum=0, maximum=1000000000):
    if not value or not value.isascii() or not value.isdigit() or len(value)>10: raise ValueError("integer required")
    n=int(value)
    if not minimum<=n<=maximum: raise ValueError("out of bounds")
    return n

def require(*fields):
    if not all(fields): raise ValueError("blank identifier/evidence")

def group(records, key):
    out=defaultdict(list)
    for r in records: out[key(r)].append(r)
    return out

def duplicates(records,key):
    return {k for k,v in group(records,key).items() if not k or len(v)>1}

def summary(statuses, good):
    counts=dict(sorted(Counter(statuses).items()))
    return {"counts":counts,"all_aligned":bool(statuses) and all(s in good for s in statuses)}

def main():
    p=argparse.ArgumentParser(description=TITLE)
    for name in INPUTS: p.add_argument(name)
    p.add_argument("--as-of",required=True,help="Explicit timezone-aware snapshot cutoff")
    a=p.parse_args()
    try: result=run(*(getattr(a,n) for n in INPUTS), stamp(a.as_of))
    except (ValueError, OSError, OverflowError, csv.Error, InvalidOperation):
        p.exit(2,"Invalid input: check CSV headers, cutoff timezone and values.\n")
    print(json.dumps(result,indent=2,sort_keys=True))

TITLE = 'Membership dues recorded evidence allocation'
INPUTS = ['obligations', 'receipts', 'allocations']

def run(obligations,receipts,allocations,now):
    oo=rows(obligations,"obligation_id member_id period currency disposition due_minor evidence_ref")
    rr=rows(receipts,"receipt_id member_id period currency amount_minor received_at status evidence_ref")
    aa=rows(allocations,"allocation_id receipt_id obligation_id allocated_minor")
    og=group(oo,lambda r:r['obligation_id']); rg=group(rr,lambda r:r['receipt_id']); ag=group(aa,lambda r:r['obligation_id']); ra=group(aa,lambda r:r['receipt_id'])
    dups=duplicates(aa,lambda r:r['allocation_id']); dup_pairs={k for k,v in group(aa,lambda r:(r['receipt_id'],r['obligation_id'])).items() if len(v)>1}; refdups=duplicates(rr,lambda r:r['evidence_ref'])
    pair=group(oo,lambda r:(r['member_id'],r['period'],r['currency']))
    invalid_receipts=set(); unallocated_receipts=[]
    for rid in sorted(set(rg)|set(ra)):
        rs=rg[rid]; items=ra[rid]
        try:
            require(rid)
            if len(rs)!=1: raise ValueError()
            r=rs[0]; require(r['member_id'],r['period'],r['currency'],r['evidence_ref'])
            if r['evidence_ref'] in refdups or r['status']!='confirmed' or stamp(r['received_at'])>now: raise ValueError()
            if not re.fullmatch(r'[A-Z]{3}',r['currency']): raise ValueError()
            amount=number(r['amount_minor'],1)
            if not items: unallocated_receipts.append(rid)
            total=0
            for a in items:
                require(a['allocation_id'],a['obligation_id']); o=og[a['obligation_id']]
                if a['allocation_id'] in dups or (rid,a['obligation_id']) in dup_pairs or len(o)!=1: raise ValueError()
                if any(o[0][k]!=r[k] for k in ('member_id','period','currency')): raise ValueError()
                if o[0]['disposition']!='due': raise ValueError()
                total+=number(a['allocated_minor'],1)
            if total>amount: raise ValueError()
            if items and total<amount: unallocated_receipts.append(rid)
        except ValueError: invalid_receipts.add(rid)
    out={}
    for oid in sorted(set(og)|set(ag)):
        o,a=og[oid],ag[oid]; status='hold_invalid'; total=None; due=None
        try:
            require(oid)
            if len(o)!=1: raise ValueError()
            r=o[0]; require(r['member_id'],r['period'],r['currency'],r['evidence_ref'])
            if not re.fullmatch(r'[A-Z]{3}',r['currency']) or len(pair[(r['member_id'],r['period'],r['currency'])])!=1: raise ValueError()
            if r['disposition'] not in {'due','waived','exempt'}: raise ValueError()
            due=number(r['due_minor'])
            if any(x['receipt_id'] in invalid_receipts for x in a): status='hold_receipt_conflict'
            elif r['disposition']!='due':
                if due!=0 or a: raise ValueError()
                total=0; status=r['disposition']+'_recorded'
            elif due==0: raise ValueError()
            else:
                total=sum(number(x['allocated_minor'],1) for x in a)
                status='exact' if total==due else 'over' if total>due else 'partial' if total else 'missing_receipt_allocation'
        except ValueError: pass
        out[oid]={'status':status,'due_minor':due,'verified_allocated_minor':total}
    s=summary([x['status'] for x in out.values()],{'exact','waived_recorded','exempt_recorded'}); s['all_aligned'] &= not invalid_receipts and not unallocated_receipts
    return {'obligations':out,'held_receipt_ids':sorted(invalid_receipts),'unallocated_receipt_ids':sorted(unallocated_receipts),**s}

if __name__ == "__main__": main()

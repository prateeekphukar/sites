"""Peedeefff original, standalone offline evidence review; no side effects."""
import argparse
import csv
import json
import re
from collections import Counter, defaultdict
from datetime import datetime, timezone
from decimal import Decimal, InvalidOperation, getcontext, ROUND_HALF_EVEN
getcontext().prec=50
getcontext().rounding=ROUND_HALF_EVEN

def rows(path, fields):
    with open(path, encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f, strict=True)
        if not reader.fieldnames or len(set(reader.fieldnames)) != len(reader.fieldnames) or not set(fields.split()) <= set(reader.fieldnames):
            raise ValueError("missing or duplicate headers")
        data = list(reader)
        if any(None in r or any(v is None for v in r.values()) for r in data):
            raise ValueError("malformed CSV row")
        return [{k:v.strip() for k,v in r.items()} for r in data if any(v.strip() for v in r.values())]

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

def quantity(value, positive=False):
    # Decimal input up to six fractional digits, no float or scientific notation.
    if not re.fullmatch(r"[0-9]{1,10}(?:\.[0-9]{1,6})?",value): raise ValueError("decimal quantity required")
    n=Decimal(value)
    if not 0<=n<=Decimal(1000000000) or (positive and n==0): raise ValueError("quantity out of bounds")
    return n

def fmt(n):
    # Fixed six fractional digits, half-even; zero remains numeric-looking string.
    return format(n.quantize(Decimal("0.000001")), "f")

TITLE = 'Decorative Print Batch Piece Outcome Reconcile'
INPUTS = ['batches', 'required', 'observations']

def run(batches,required,observations,now):
    bb=rows(batches,"batch revision decorative_kind numeric_complete declared_attempted declared_accepted declared_rejected batch_admin evidence_from snapshot_at evidence")
    rr=rows(required,"batch revision piece_token piece_admin snapshot_at evidence")
    oo=rows(observations,"batch revision piece_token outcome observation_id observed_at evidence")
    key=lambda r:r['batch'];bg=group(bb,key);rg=group(rr,key);og=group(oo,key)
    refs=duplicates(bb+rr+oo,lambda r:r['evidence']);bids=duplicates(bb,lambda r:r['batch_admin']);rids=duplicates(rr,lambda r:r['piece_admin']);oids=duplicates(oo,lambda r:r['observation_id'])
    out=[]
    for k in sorted(set(bg)|set(rg)|set(og)):
        b,r,o=bg[k],rg[k],og[k];valid=False;declared=None;den=recorded=0;uncertain=False;items=[];outcomes=Counter()
        try:
            require(k)
            if len(b)!=1:raise ValueError()
            q=b[0];require(q['revision'],q['batch_admin'],q['evidence'])
            if q['batch_admin'] in bids or q['evidence'] in refs or q['decorative_kind'] not in {'ornament','display_tag'} or q['numeric_complete'] not in {'yes','no'} or stamp(q['snapshot_at'])!=now:raise ValueError()
            floor=stamp(q['evidence_from'])
            if floor>now:raise ValueError()
            if q['numeric_complete']=='yes':
                declared={x:number(q['declared_'+x]) for x in ['attempted','accepted','rejected']}
                if declared['attempted']!=declared['accepted']+declared['rejected']:raise ValueError()
            elif any(q['declared_'+x] for x in ['attempted','accepted','rejected']):raise ValueError()
            valid=True
        except (ValueError,OverflowError):pass
        a=group(r,lambda x:x['piece_token']);c=group(o,lambda x:x['piece_token'])
        for pk in sorted(set(a)|set(c)):
            x,y=a[pk],c[pk];status='hold_invalid';outcome=None
            if x:
                if k and pk:den+=1
                else:uncertain=True
            try:
                require(pk)
                if not valid:status='hold_batch'
                elif len(x)!=1 or len(y)>1:status='hold_missing_or_duplicate_definition'
                else:
                    z=x[0];require(z['piece_admin'],z['evidence'])
                    if z['piece_admin'] in rids or z['evidence'] in refs or z['revision']!=q['revision'] or stamp(z['snapshot_at'])!=now:raise ValueError()
                    if not y:status='missing_observation'
                    else:
                        v=y[0];require(v['observation_id'],v['evidence'])
                        if v['observation_id'] in oids or v['evidence'] in refs or v['revision']!=q['revision'] or not floor<=stamp(v['observed_at'])<=now:raise ValueError()
                        if v['outcome'] not in {'accepted','rejected','not_produced'}:status='hold_unknown_outcome'
                        else:
                            outcome=v['outcome'];recorded+=1;outcomes[outcome]+=1;status='recorded'
            except (ValueError,OverflowError):pass
            items.append({'piece_token':pk,'outcome':outcome,'status':status})
        complete=valid and den>0 and not uncertain and den==recorded and all(x['status']=='recorded' for x in items)
        known={x:outcomes[x] for x in ['accepted','rejected','not_produced']}
        counts={'attempted':known['accepted']+known['rejected'],'accepted':known['accepted'],'rejected':known['rejected']} if complete and declared is not None else None
        diff={x:counts[x]-declared[x] for x in counts} if counts is not None else None
        state='hold_incomplete' if not complete else 'documented_no_numeric_comparison' if declared is None else 'aligned' if not any(diff.values()) else 'variance'
        out.append({'batch':k,'required':den,'recorded':recorded,'coverage':fmt(Decimal(recorded)/den) if den and not uncertain else None,'recorded_outcomes':known,'declared_totals':declared,'calculated_totals':counts,'differences':diff,'pieces':items,'status':state})
    return {'batches':out,**summary([x['status'] for x in out],{'aligned','documented_no_numeric_comparison'})}

if __name__ == "__main__": main()

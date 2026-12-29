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

TITLE = 'Art Commission Stage Version Sequence Audit'
INPUTS = ['required', 'observations']

def run(required,observations,now):
    rr=rows(required,"commission item revision stage position required baseline_admin evidence_from snapshot_at evidence")
    oo=rows(observations,"commission item revision stage state observation_id observed_at evidence")
    scope=lambda r:(r['commission'],r['item']);rg=group(rr,scope);og=group(oo,scope)
    refs=duplicates(rr+oo,lambda r:r['evidence']);rids=duplicates(rr,lambda r:r['baseline_admin']);oids=duplicates(oo,lambda r:r['observation_id'])
    out=[]
    for k in sorted(set(rg)|set(og)):
        r,o=rg[k],og[k];a=group(r,lambda x:x['stage']);b=group(o,lambda x:x['stage'])
        versions={x['revision'] for x in r};den=accepted=0;uncertain=False;items=[];positions={};accepted_at={};required_keys=set();unknown_order=False
        # Position is a logical baseline fact; retain known positions even if admin evidence invalid.
        for sk,g in a.items():
            flags={x['required'] for x in g}
            if flags=={'yes'} and all(k) and sk:required_keys.add(sk);den+=1
            elif flags!={'no'} or not all(k) or not sk:uncertain=True;unknown_order=True
            try:
                require(*k,sk)
                if len(g)!=1:raise ValueError()
                positions[sk]=number(g[0]['position'],1)
            except (ValueError,OverflowError):unknown_order=True
        pos_count=Counter(positions.values())
        if any(n>1 for n in pos_count.values()):unknown_order=True
        for sk in sorted(set(a)|set(b)):
            x,y=a[sk],b[sk];req=True if sk in required_keys else False if x and {z['required'] for z in x}=={'no'} and sk and all(k) else None;status='hold_invalid';pos=positions.get(sk)
            try:
                require(*k,sk)
                if len(x)!=1 or len(y)>1:status='hold_missing_or_duplicate_definition'
                else:
                    q=x[0];require(q['revision'],q['baseline_admin'],q['evidence'])
                    if q['baseline_admin'] in rids or q['evidence'] in refs or req is None or len(versions)!=1 or pos is None or pos_count[pos]!=1 or stamp(q['snapshot_at'])!=now:raise ValueError()
                    floor=stamp(q['evidence_from'])
                    if floor>now:raise ValueError()
                    if not y:status='missing_required' if req else 'optional_not_recorded'
                    else:
                        v=y[0];require(v['observation_id'],v['evidence'])
                        if v['observation_id'] in oids or v['evidence'] in refs or v['revision']!=q['revision']:raise ValueError()
                        at=stamp(v['observed_at'])
                        if not floor<=at<=now:status='hold_stale_or_future_evidence'
                        elif v['state'] not in {'draft','submitted','accepted','rework'}:status='hold_unknown_state'
                        else:
                            status='recorded_'+v['state']
                            if v['state']=='accepted':accepted_at[sk]=at
            except (ValueError,OverflowError):pass
            items.append({'stage':sk,'position':pos,'required':req,'status':status})
        # Strict earlier accepted timestamp and all required predecessors themselves valid.
        prior_ok=set()
        for rec in sorted(items,key=lambda x:(x['position'] is None,x['position'] or 0,x['stage'])):
            sk=rec['stage']
            if rec['status']!='recorded_accepted':continue
            if unknown_order:rec['status']='hold_order_definition'
            else:
                predecessors=[pk for pk in required_keys if positions[pk]<positions[sk]]
                if any(pk not in prior_ok or accepted_at[pk]>=accepted_at[sk] for pk in predecessors):rec['status']='hold_predecessor'
                else:
                    prior_ok.add(sk);rec['status']='accepted_in_sequence'
                    if rec['required']:accepted+=1
        complete=den>0 and not uncertain and accepted==den and all(rec['status'] in {'accepted_in_sequence','optional_not_recorded','recorded_draft','recorded_submitted','recorded_rework'} and (not rec['required'] or rec['status']=='accepted_in_sequence') for rec in items)
        out.append({'commission':k[0],'item':k[1],'required_stages':den,'accepted_in_sequence':accepted,'coverage':fmt(Decimal(accepted)/den) if den and not uncertain else None,'stages':items,'status':'documented_sequence' if complete else 'hold_incomplete_or_order'})
    return {'commissions':out,**summary([r['status'] for r in out],{'documented_sequence'})}

if __name__ == "__main__": main()

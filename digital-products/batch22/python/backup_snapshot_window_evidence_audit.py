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

TITLE = 'Backup Snapshot Window Evidence Audit'
INPUTS = ['required', 'observations']

def run(required,observations,now):
    rr=rows(required,"dataset policy_revision window_id window_start window_end required baseline_admin snapshot_at evidence")
    oo=rows(observations,"dataset policy_revision window_id outcome snapshot_alias completed_at observation_id observed_at evidence")
    key=lambda r:(r['dataset'],r['window_id']);rg=group(rr,key);og=group(oo,key)
    versions={k:{r['policy_revision'] for r in g} for k,g in group(rr,lambda r:r['dataset']).items()}
    refs=duplicates(rr+oo,lambda r:r['evidence']);rids=duplicates(rr,lambda r:r['baseline_admin']);oids=duplicates(oo,lambda r:r['observation_id'])
    snaps=duplicates([r for r in oo if r['snapshot_alias']],lambda r:r['snapshot_alias'])
    # Compare declared windows even if an administrative alias is absent.
    scopes=defaultdict(list);pairs=set()
    for k,g in rg.items():
        if not all(k):continue
        for row in g:
            try:
                a,b=stamp(row['window_start']),stamp(row['window_end'])
                if a<b:scopes[k[0]].append((k,a,b))
            except (ValueError,OverflowError):pass
    for dataset,items in sorted(scopes.items()):
        items.sort()
        for i,(k,a,b) in enumerate(items):
            for j,c,d in items[i+1:]:
                if k!=j and max(a,c)<min(b,d):pairs.add((k,j))
    overlaps=sorted(pairs);blocked={k for pair in overlaps for k in pair}
    den=succeeded=recorded=0;uncertain=False;out=[]
    for k in sorted(set(rg)|set(og)):
        r,o=rg[k],og[k];req=None;status='hold_invalid'
        if r:
            flags={x['required'] for x in r}
            if flags=={'yes'} and all(k):req=True;den+=1
            elif flags=={'no'} and all(k):req=False
            else:uncertain=True
        try:
            require(*k)
            if len(r)!=1 or len(o)>1:status='hold_missing_or_duplicate_definition'
            elif k in blocked:status='hold_overlapping_window'
            else:
                q=r[0];require(q['policy_revision'],q['baseline_admin'],q['evidence'])
                if q['baseline_admin'] in rids or q['evidence'] in refs or req is None or len(versions[k[0]])!=1 or stamp(q['snapshot_at'])!=now:raise ValueError()
                lo,hi=stamp(q['window_start']),stamp(q['window_end'])
                if not lo<hi<=now:raise ValueError()
                if not o:status='missing_required' if req else 'optional_not_recorded'
                else:
                    x=o[0];require(x['observation_id'],x['evidence'])
                    if x['observation_id'] in oids or x['evidence'] in refs or x['policy_revision']!=q['policy_revision'] or (x['snapshot_alias'] and x['snapshot_alias'] in snaps):raise ValueError()
                    seen=stamp(x['observed_at'])
                    if seen>now:raise ValueError()
                    if x['outcome']=='not_run':
                        if x['snapshot_alias'] or x['completed_at'] or seen<hi:raise ValueError()
                        status='recorded_not_run'
                    elif x['outcome'] in {'succeeded','failed'}:
                        if x['outcome']=='succeeded':require(x['snapshot_alias'])
                        finished=stamp(x['completed_at'])
                        if not lo<=finished<hi:status='hold_outside_window'
                        elif finished>seen:status='hold_evidence_time'
                        else:status='recorded_'+x['outcome']
                    else:status='hold_unknown_outcome'
                    if req and status in {'recorded_succeeded','recorded_failed','recorded_not_run'}:
                        recorded+=1
                        if status=='recorded_succeeded':succeeded+=1
        except (ValueError,OverflowError):pass
        out.append({'dataset':k[0],'window_id':k[1],'required':req,'status':status})
    return {'windows':out,'overlap_pairs':[[list(a),list(b)] for a,b in overlaps],'required':den,'recorded':recorded,'succeeded':succeeded,'success_coverage':fmt(Decimal(succeeded)/den) if den and not uncertain else None,**summary([x['status'] for x in out]+(['hold_denominator'] if uncertain or not den else []),{'recorded_succeeded','optional_not_recorded'})}

if __name__ == "__main__": main()

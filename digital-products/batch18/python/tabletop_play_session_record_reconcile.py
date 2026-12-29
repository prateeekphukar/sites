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

TITLE = 'Tabletop Play Session Record Reconcile'
INPUTS = ['sessions', 'expected', 'observations', 'participants']

from datetime import date
def day(x):
    if not re.fullmatch(r'[0-9]{4}-[0-9]{2}-[0-9]{2}',x):raise ValueError()
    return date.fromisoformat(x)
def run(sessions,expected,observations,participants,now):
    ss=rows(sessions,"session game edition date expected_minutes expected_state session_admin snapshot_at evidence")
    ee=rows(expected,"session participant roster_admin snapshot_at evidence")
    oo=rows(observations,"session game edition date duration_minutes state observation_id observed_at evidence")
    pp=rows(participants,"session game edition participant presence participant_record observed_at evidence")
    key=lambda x:x['session'];sg=group(ss,key);eg=group(ee,key);og=group(oo,key);pg=group(pp,key)
    refs=duplicates(ss+ee+oo+pp,lambda r:r['evidence']);sids=duplicates(ss,lambda r:r['session_admin']);eids=duplicates(ee,lambda r:r['roster_admin']);oids=duplicates(oo,lambda r:r['observation_id']);pids=duplicates(pp,lambda r:r['participant_record'])
    out=[]
    for k in sorted(set(sg)|set(eg)|set(og)|set(pg)):
        s,e,o,p=sg[k],eg[k],og[k],pg[k];valid=False;duration=None;metadata='hold_session';den=present=0;uncertain=False;results=[]
        try:
            require(k)
            if len(s)!=1 or len(o)!=1:raise ValueError()
            q=s[0];z=o[0];require(q['game'],q['edition'],q['session_admin'],q['evidence'],z['observation_id'],z['evidence'])
            if q['session_admin'] in sids or z['observation_id'] in oids or q['evidence'] in refs or z['evidence'] in refs or stamp(q['snapshot_at'])!=now or stamp(z['observed_at'])>now:raise ValueError()
            if q['expected_state'] not in {'completed','cancelled','partial'} or z['state'] not in {'completed','cancelled','partial'} or day(q['date'])>now.date() or day(z['date'])>now.date():raise ValueError()
            expected_duration=number(q['expected_minutes']);duration=number(z['duration_minutes'])
            if any(q[f]!=z[f] for f in ['game','edition','date']) or q['expected_state']!=z['state'] or expected_duration!=duration:metadata='hold_metadata_mismatch'
            else:metadata='matched_metadata';valid=True
        except (ValueError,OverflowError):pass
        a=group(e,lambda r:r['participant']);b=group(p,lambda r:r['participant'])
        for who in sorted(set(a)|set(b)):
            x,y=a[who],b[who];status='hold_invalid'
            if x:
                if k and who:den+=1
                else:uncertain=True
            try:
                require(who)
                if not valid:status='hold_session'
                elif len(x)!=1 or len(y)>1:status='hold_missing_or_duplicate_definition'
                else:
                    r=x[0];require(r['roster_admin'],r['evidence'])
                    if r['roster_admin'] in eids or r['evidence'] in refs or stamp(r['snapshot_at'])!=now:raise ValueError()
                    if not y:status='missing_observation'
                    else:
                        v=y[0];require(v['participant_record'],v['evidence'])
                        if v['participant_record'] in pids or v['evidence'] in refs or v['game']!=q['game'] or v['edition']!=q['edition'] or stamp(v['observed_at'])>now:raise ValueError()
                        if v['presence']=='present':status='recorded_present';present+=1
                        elif v['presence']=='absent':status='recorded_absent'
                        else:raise ValueError()
            except (ValueError,OverflowError):pass
            results.append({'participant':who,'status':status})
        aligned=valid and den>0 and not uncertain and den==present and all(x['status']=='recorded_present' for x in results)
        out.append({'session':k,'metadata_status':metadata,'recorded_minutes':duration,'expected_participants':den,'recorded_present':present,'coverage':fmt(Decimal(present)/den) if den and not uncertain else None,'participants':results,'status':'aligned' if aligned else 'hold_reconcile'})
    return {'sessions':out,**summary([x['status'] for x in out],{'aligned'})}

if __name__ == "__main__": main()

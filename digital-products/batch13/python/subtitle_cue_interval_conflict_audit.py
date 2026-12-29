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

def quantity(value, positive=False):
    # Decimal input up to six fractional digits, no float or scientific notation.
    if not re.fullmatch(r"[0-9]{1,10}(?:\.[0-9]{1,6})?",value): raise ValueError("decimal quantity required")
    n=Decimal(value)
    if not 0<=n<=Decimal(1000000000) or (positive and n==0): raise ValueError("quantity out of bounds")
    return n

def fmt(n):
    # Fixed six fractional digits, half-even; zero remains numeric-looking string.
    return format(n.quantize(Decimal("0.000001")), "f")

TITLE = 'Subtitle cue interval conflict audit'
INPUTS = ['tracks', 'cues']

def run(tracks,cues,now):
    tt=rows(tracks,"track_id version media_duration_ms snapshot_at evidence_ref")
    cc=rows(cues,"cue_id track_id version start_ms end_ms evidence_ref")
    tg=group(tt,lambda r:r['track_id']);cg=group(cc,lambda r:r['track_id'])
    ids=duplicates(cc,lambda r:r['cue_id']);refs=duplicates(tt+cc,lambda r:r['evidence_ref']);out={}
    for tid in sorted(set(tg)|set(cg)):
        t,c=tg[tid],cg[tid];status='hold_invalid_track';cues_review=[];overlaps=[]
        try:
            require(tid)
            if len(t)!=1 or len(c)>1000: raise ValueError()
            q=t[0];require(q['version'],q['evidence_ref'])
            if q['evidence_ref'] in refs or stamp(q['snapshot_at'])!=now: raise ValueError()
            max_ms=number(q['media_duration_ms'],1);valid=[]
            for x in c:
                st='hold_invalid'
                try:
                    require(x['cue_id'],x['evidence_ref'])
                    if x['cue_id'] in ids or x['evidence_ref'] in refs: st='hold_duplicate_cue_or_evidence'
                    elif x['version']!=q['version']: st='hold_version_mismatch'
                    else:
                        a,b=number(x['start_ms']),number(x['end_ms'])
                        if not 0<=a<b<=max_ms: raise ValueError()
                        valid.append((a,b,x['cue_id']));st='valid_interval'
                except ValueError: pass
                cues_review.append({'cue_id':x['cue_id'],'status':st})
            # Sweep active intervals, retaining EVERY pair, including nested cues.
            active=[]
            for a,b,cid in sorted(valid):
                active=[item for item in active if item[1]>a]
                for aa,bb,other in active:
                    overlaps.append({'cue_a':other,'cue_b':cid,'overlap_start_ms':a,'overlap_end_ms':min(bb,b),'overlap_duration_ms':min(bb,b)-a})
                active.append((a,b,cid))
            cues_review.sort(key=lambda x:x['cue_id'])
            if not c: status='no_cue_records'
            elif len(valid)!=len(c): status='held_cues_present'
            elif overlaps: status='interval_conflicts'
            else: status='no_overlap_in_valid_records'
        except ValueError: pass
        out[tid]={'status':status,'cues':cues_review,'overlap_pairs':overlaps}
    return {'tracks':out,'counts':dict(sorted(Counter(x['status'] for x in out.values()).items()))}

if __name__ == "__main__": main()

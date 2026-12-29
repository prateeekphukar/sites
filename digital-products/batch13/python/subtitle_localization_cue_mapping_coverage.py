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

TITLE = 'Subtitle localization strict one-to-one cue coverage'
INPUTS = ['jobs', 'source', 'target', 'mappings']

def run(jobs,source,target,mappings,now):
    jj=rows(jobs,"job_id source_track source_version target_track target_version snapshot_at evidence_ref")
    ss=rows(source,"job_id track_id version cue_id required evidence_ref")
    tt=rows(target,"job_id track_id version cue_id evidence_ref")
    mm=rows(mappings,"mapping_id job_id source_version source_cue target_version target_cue mapped_at evidence_ref")
    jg=group(jj,lambda r:r['job_id']);sg=group(ss,lambda r:r['job_id']);tg=group(tt,lambda r:r['job_id']);mg=group(mm,lambda r:r['job_id'])
    ids=duplicates(mm,lambda r:r['mapping_id']);refs=duplicates(jj+ss+tt+mm,lambda r:r['evidence_ref']);out={}
    for jid in sorted(set(jg)|set(sg)|set(tg)|set(mg)):
        j,s,t,m=jg[jid],sg[jid],tg[jid],mg[jid];status='hold_invalid_inventory';details=[];orphans=[];unmatched=[];n=None;covered=None
        try:
            require(jid)
            if len(j)!=1: raise ValueError()
            q=j[0];require(q['source_track'],q['source_version'],q['target_track'],q['target_version'],q['evidence_ref'])
            if q['evidence_ref'] in refs or stamp(q['snapshot_at'])!=now: raise ValueError()
            source_ids={};target_ids=set()
            for x in s:
                require(x['cue_id'],x['evidence_ref'])
                if x['cue_id'] in source_ids or x['evidence_ref'] in refs or (x['track_id'],x['version'])!=(q['source_track'],q['source_version']) or x['required'] not in {'yes','no'}: raise ValueError()
                source_ids[x['cue_id']]=x['required']=='yes'
            for x in t:
                require(x['cue_id'],x['evidence_ref'])
                if x['cue_id'] in target_ids or x['evidence_ref'] in refs or (x['track_id'],x['version'])!=(q['target_track'],q['target_version']): raise ValueError()
                target_ids.add(x['cue_id'])
            n=sum(source_ids.values());covered=0
            by_source=group(m,lambda x:x['source_cue']);by_target=group(m,lambda x:x['target_cue']);valid_targets=set()
            for sid in sorted(set(source_ids)|set(by_source)):
                mm2=by_source[sid];st='hold_invalid_mapping';paired=None
                try:
                    require(sid)
                    if sid not in source_ids: st='unexpected_source_mapping'
                    elif len(mm2)>1: st='hold_source_split_or_duplicate'
                    elif not mm2: st='missing_required_mapping' if source_ids[sid] else 'optional_unmapped'
                    else:
                        x=mm2[0];require(x['mapping_id'],x['target_cue'],x['evidence_ref'])
                        target_id=x['target_cue']
                        if x['mapping_id'] in ids or x['evidence_ref'] in refs or stamp(x['mapped_at'])>now: raise ValueError()
                        if (x['source_version'],x['target_version'])!=(q['source_version'],q['target_version']): st='hold_mapping_version'
                        elif target_id not in target_ids: st='unknown_target_cue'
                        elif len(by_target[target_id])!=1: st='hold_target_merge_or_duplicate'
                        else:
                            st='mapped_recorded';paired=target_id;valid_targets.add(target_id)
                            if source_ids[sid]: covered+=1
                except ValueError: pass
                details.append({'source_cue':sid,'required':source_ids.get(sid),'target_cue':paired,'status':st})
            orphans=sorted(target_ids-valid_targets)
            unmatched=sorted(x['mapping_id'] for x in m if x['source_cue'] not in source_ids)
            status='aligned_recorded' if n and covered==n and not orphans and not unmatched and all(x['status'] in {'mapped_recorded','optional_unmapped'} for x in details) else 'review_incomplete'
        except ValueError: pass
        out[jid]={'status':status,'required_source_cues':n,'covered_required_cues':covered,'required_coverage':fmt(Decimal(covered)/n) if n else None,'source_cues':details,'target_without_valid_mapping':orphans,'unexpected_source_mapping_ids':unmatched}
    return {'jobs':out,**summary([x['status'] for x in out.values()],{'aligned_recorded'})}

if __name__ == "__main__": main()

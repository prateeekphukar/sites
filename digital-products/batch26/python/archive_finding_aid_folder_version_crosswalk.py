"""Peedeefff original standalone offline evidence review; no side effects."""
import argparse,csv,json,re
from collections import Counter,defaultdict
from datetime import datetime,timezone
from decimal import Decimal,InvalidOperation,getcontext,ROUND_HALF_EVEN
getcontext().prec=50
getcontext().rounding=ROUND_HALF_EVEN
def rows(path,fields):
    with open(path,encoding="utf-8-sig",newline="") as f:
        reader=csv.DictReader(f,strict=True)
        if not reader.fieldnames or len(set(reader.fieldnames))!=len(reader.fieldnames) or not set(fields.split())<=set(reader.fieldnames):raise ValueError("missing or duplicate headers")
        data=list(reader)
        if any(None in r or any(v is None for v in r.values()) for r in data):raise ValueError("malformed CSV row")
        return [{k:v.strip() for k,v in r.items()} for r in data if any(v.strip() for v in r.values())]
def stamp(value):
    d=datetime.fromisoformat(value.replace("Z","+00:00"))
    if d.tzinfo is None or d.utcoffset() is None:raise ValueError("explicit timezone required")
    return d.astimezone(timezone.utc)
def number(value,minimum=0,maximum=1000000000):
    if not value or not value.isascii() or not value.isdigit() or len(value)>10:raise ValueError("integer required")
    n=int(value)
    if not minimum<=n<=maximum:raise ValueError("out of bounds")
    return n
def require(*fields):
    if not all(fields):raise ValueError("blank identifier/evidence")
def group(records,key):
    out=defaultdict(list)
    for r in records:out[key(r)].append(r)
    return out
def duplicates(records,key):
    return {k for k,v in group(records,key).items() if not k or len(v)>1}
def summary(statuses,good):
    return {"counts":dict(sorted(Counter(statuses).items())),"all_aligned":bool(statuses) and all(s in good for s in statuses)}
def fmt(n):
    return format(n.quantize(Decimal("0.000001")),"f")
def main():
    p=argparse.ArgumentParser(description=TITLE)
    for name in INPUTS:p.add_argument(name)
    p.add_argument("--as-of",required=True,help="Explicit timezone-aware cutoff")
    a=p.parse_args()
    try:result=run(*(getattr(a,n) for n in INPUTS),stamp(a.as_of))
    except (ValueError,OSError,OverflowError,csv.Error,InvalidOperation):p.exit(2,"Invalid input: check CSV headers, cutoff timezone and values.\n")
    print(json.dumps(result,indent=2,sort_keys=True))
TITLE = 'Archive Finding Aid Folder Version Crosswalk'
INPUTS = ['folders', 'current', 'moves']

def loc(r,prefix):
    require(r[prefix+'series'],r[prefix+'box'])
    return (r[prefix+'series'],r[prefix+'box'],number(r[prefix+'slot'],1,50))
def loc_key(r,prefix,version):
    try:return (r['collection'],r[version],*loc(r,prefix))
    except ValueError:return None
def run(folders,current,moves,now):
    ff=rows(folders,"collection folder old_version new_version old_series old_box old_slot new_series new_box new_slot transition_state folder_admin evidence_from snapshot_at evidence")
    cc=rows(current,"collection folder version series box slot state observation_id observed_at evidence")
    mm=rows(moves,"collection folder move_id old_version old_series old_box old_slot new_version new_series new_box new_slot observed_at evidence")
    key=lambda r:(r['collection'],r['folder']);fg=group(ff,key);cg=group(cc,key);mg=group(mm,key)
    refs=duplicates(ff+cc+mm,lambda r:r['evidence']);fids=duplicates(ff,lambda r:r['folder_admin']);cids=duplicates(cc,lambda r:r['observation_id']);mids=duplicates(mm,lambda r:r['move_id'])
    expected_slots=duplicates([x for x in ff if loc_key(x,'new_','new_version') is not None],lambda r:loc_key(r,'new_','new_version'))
    observed_slots=duplicates([x for x in cc if loc_key(x,'','version') is not None],lambda r:loc_key(r,'','version'))
    den=moved=unchanged=0;uncertain=False;out=[]
    for k in sorted(set(fg)|set(cg)|set(mg)):
        f,c,m=fg[k],cg[k],mg[k];status='hold_invalid'
        if f:
            if all(k):den+=1
            else:uncertain=True
        try:
            require(*k)
            if len(f)!=1 or len(c)>1 or len(m)>1:status='hold_missing_or_duplicate_definition'
            else:
                q=f[0];require(q['old_version'],q['new_version'],q['folder_admin'],q['evidence'])
                if q['old_version']==q['new_version'] or q['folder_admin'] in fids or q['evidence'] in refs or stamp(q['snapshot_at'])!=now:raise ValueError()
                floor=stamp(q['evidence_from'])
                if floor>now:raise ValueError()
                a,b=loc(q,'old_'),loc(q,'new_')
                want='unchanged' if a==b else 'moved'
                if q['transition_state']!=want:status='hold_transition_conflict'
                elif loc_key(q,'new_','new_version') in expected_slots:status='hold_duplicate_expected_new_slot'
                elif not c:status='missing_current'
                else:
                    x=c[0];require(x['observation_id'],x['evidence'])
                    if x['observation_id'] in cids or x['evidence'] in refs or not floor<=stamp(x['observed_at'])<=now:raise ValueError()
                    if loc_key(x,'','version') in observed_slots:status='hold_duplicate_observed_slot'
                    elif x['version']!=q['new_version'] or loc(x,'')!=b or x['state']!=want:status='hold_current_mismatch'
                    elif want=='unchanged':
                        if m:status='hold_unexpected_move'
                        else:status='recorded_unchanged';unchanged+=1
                    elif not m:status='missing_move'
                    else:
                        z=m[0];require(z['move_id'],z['evidence'])
                        if z['move_id'] in mids or z['evidence'] in refs or not floor<=stamp(z['observed_at'])<=now:raise ValueError()
                        if z['old_version']!=q['old_version'] or loc(z,'old_')!=a or z['new_version']!=q['new_version'] or loc(z,'new_')!=b:status='hold_move_link_mismatch'
                        else:status='recorded_moved';moved+=1
        except (ValueError,OverflowError):pass
        out.append({'collection':k[0],'folder':k[1],'status':status})
    return {'folders':out,'required':den,'moved':moved,'unchanged':unchanged,'coverage':fmt(Decimal(moved+unchanged)/den) if den and not uncertain else None,'duplicate_expected_new_slots':[list(x) for x in sorted(expected_slots)],'duplicate_observed_slots':[list(x) for x in sorted(observed_slots)],**summary([r['status'] for r in out]+(['hold_denominator'] if uncertain or not den else []),{'recorded_moved','recorded_unchanged'})}

if __name__ == "__main__": main()

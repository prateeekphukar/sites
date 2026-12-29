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
TITLE = 'Digital Package Portable Path Collision Audit'
INPUTS = ['releases', 'records']

RESERVED={'CON','PRN','AUX','NUL'}|{f'COM{i}' for i in range(1,10)}|{f'LPT{i}' for i in range(1,10)}
def canonical(s):
    # This is a string-only conservative profile, never a filesystem path operation.
    parts=s.split('/')
    if not 1<=len(parts)<=4:raise ValueError()
    for p in parts:
        if not re.fullmatch(r'[A-Za-z0-9_.-]+',p) or p.startswith('.') or p.endswith('.') or p.split('.')[0].upper() in RESERVED:raise ValueError()
    return tuple(p.lower() for p in parts)
def run(releases,records,now):
    rr=rows(releases,"release version expected_records complete_inventory release_admin evidence_from snapshot_at evidence")
    ff=rows(records,"release version file_id relative_path record_admin observed_at evidence")
    rg=group(rr,lambda r:r['release']);fg=group(ff,lambda r:r['release'])
    refs=duplicates(rr+ff,lambda r:r['evidence']);rids=duplicates(rr,lambda r:r['release_admin']);aids=duplicates(ff,lambda r:r['record_admin']);fids=duplicates(ff,lambda r:(r['release'],r['file_id']))
    out=[]
    for k in sorted(set(rg)|set(fg)):
        r,f=rg[k],fg[k];valid=False;expected=None;items=[];paths={}
        try:
            require(k)
            if len(r)!=1:raise ValueError()
            q=r[0];expected=number(q['expected_records'],1,500)
            require(q['version'],q['release_admin'],q['evidence'])
            if q['release_admin'] in rids or q['evidence'] in refs or q['complete_inventory']!='yes' or stamp(q['snapshot_at'])!=now:raise ValueError()
            floor=stamp(q['evidence_from'])
            if floor>now or len(f)>500:raise ValueError()
            valid=True
        except (ValueError,OverflowError):pass
        for fid,g in sorted(group(f,lambda r:r['file_id']).items()):
            status='hold_invalid';canon=None
            try:
                require(fid)
                if not valid:status='hold_release'
                elif len(g)!=1 or (k,fid) in fids:status='hold_duplicate_record'
                else:
                    x=g[0];require(x['record_admin'],x['evidence'])
                    if x['record_admin'] in aids or x['evidence'] in refs or x['version']!=q['version'] or not floor<=stamp(x['observed_at'])<=now:raise ValueError()
                    try:canon=canonical(x['relative_path']);paths[fid]=canon;status='clear'
                    except ValueError:status='hold_invalid_path'
            except (ValueError,OverflowError):pass
            items.append({'file_id':fid,'canonical_path':'/'.join(canon) if canon is not None else None,'status':status,'collision_types':[]})
        grouped=group(list(paths.items()),lambda x:x[1]);same={k for k,v in grouped.items() if len(v)>1};prefix_pairs=[]
        for i,(fid,a) in enumerate(sorted(paths.items())):
            for gid,b in sorted(paths.items())[i+1:]:
                if (len(a)<len(b) and b[:len(a)]==a) or (len(b)<len(a) and a[:len(b)]==b):prefix_pairs.append([fid,gid])
        blocked_prefix={x for pair in prefix_pairs for x in pair}
        for record in items:
            fid=record['file_id']
            if fid not in paths:continue
            if paths[fid] in same:record['collision_types'].append('canonical_duplicate')
            if fid in blocked_prefix:record['collision_types'].append('file_directory_prefix')
            if record['collision_types']:record['status']='hold_collision'
        known=len({x['file_id'] for x in f if x['file_id']})
        complete=valid and expected==known==len(f) and all(x['status']=='clear' for x in items)
        out.append({'release':k,'expected_records':expected,'known_record_ids':known,'raw_record_rows':len(f),'canonical_destinations':len(grouped) if valid else None,'duplicate_destinations':len(same) if valid else None,'prefix_pairs':prefix_pairs,'records':items,'status':'clear_metadata' if complete else 'hold_inventory_or_collision'})
    return {'releases':out,**summary([r['status'] for r in out],{'clear_metadata'})}

if __name__ == "__main__": main()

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
TITLE = 'Digital Edition Logical Item Format Count Reconcile'
INPUTS = ['editions', 'items', 'formats', 'deliveries']

def run(editions,items,formats,deliveries,now):
    ee=rows(editions,"edition revision claimed_item_count complete_inventory edition_admin evidence_from snapshot_at evidence")
    ii=rows(items,"edition revision base_item required_format_count item_admin snapshot_at evidence")
    ff=rows(formats,"edition revision base_item format format_admin snapshot_at evidence")
    dd=rows(deliveries,"edition revision base_item format file_id observed_at evidence")
    key=lambda r:r['edition'];eg=group(ee,key);ig=group(ii,key);fg=group(ff,key);dg=group(dd,key)
    refs=duplicates(ee+ii+ff+dd,lambda r:r['evidence']);eids=duplicates(ee,lambda r:r['edition_admin']);iids=duplicates(ii,lambda r:r['item_admin']);fids=duplicates(ff,lambda r:r['format_admin']);dids=duplicates(dd,lambda r:r['file_id'])
    out=[]
    for k in sorted(set(eg)|set(ig)|set(fg)|set(dg)):
        e,i,f,d=eg[k],ig[k],fg[k],dg[k];valid=False;claim=None;complete_items=pair_den=exact=0;uncertain=False;reports=[]
        try:
            require(k)
            if len(e)!=1:raise ValueError()
            q=e[0];require(q['revision'],q['edition_admin'],q['evidence'])
            if q['edition_admin'] in eids or q['evidence'] in refs or q['complete_inventory']!='yes' or stamp(q['snapshot_at'])!=now:raise ValueError()
            claim=number(q['claimed_item_count'],0,500);floor=stamp(q['evidence_from'])
            if floor>now:raise ValueError()
            valid=True
        except (ValueError,OverflowError):pass
        a=group(i,lambda x:x['base_item']);b=group(f,lambda x:x['base_item']);c=group(d,lambda x:x['base_item'])
        declared_items=len({x for x in a if x})
        for base in sorted(set(a)|set(b)|set(c)):
            x,y,z=a[base],b[base],c[base];valid_item=False;required_count=None;known_pairs=0;item_exact=0;matrix=[]
            if x and not base:uncertain=True
            try:
                require(base)
                if not valid or len(x)!=1:raise ValueError()
                v=x[0];required_count=number(v['required_format_count'],1,50);require(v['item_admin'],v['evidence'])
                if v['item_admin'] in iids or v['evidence'] in refs or v['revision']!=q['revision'] or stamp(v['snapshot_at'])!=now:raise ValueError()
                valid_item=True
            except (ValueError,OverflowError):pass
            h=group(y,lambda r:r['format']);j=group(z,lambda r:r['format'])
            for fmt_alias in sorted(set(h)|set(j)):
                u,w=h[fmt_alias],j[fmt_alias];status='hold_invalid'
                if u:
                    if base and fmt_alias and k and x:pair_den+=1;known_pairs+=1
                    else:uncertain=True
                try:
                    require(fmt_alias)
                    if not valid_item:status='hold_item'
                    elif len(u)!=1:status='hold_missing_or_duplicate_format_definition'
                    else:
                        z0=u[0];require(z0['format_admin'],z0['evidence'])
                        if z0['format_admin'] in fids or z0['evidence'] in refs or z0['revision']!=q['revision'] or stamp(z0['snapshot_at'])!=now:raise ValueError()
                        if not w:status='missing_format'
                        elif len(w)!=1:status='hold_duplicate_delivered_format'
                        else:
                            p0=w[0];require(p0['file_id'],p0['evidence'])
                            if p0['file_id'] in dids or p0['evidence'] in refs or p0['revision']!=q['revision'] or not floor<=stamp(p0['observed_at'])<=now:raise ValueError()
                            status='exact_once';exact+=1;item_exact+=1
                except (ValueError,OverflowError):pass
                matrix.append({'format':fmt_alias,'delivered_rows':len(w),'status':status})
            complete=valid_item and known_pairs==required_count==item_exact and all(r['status']=='exact_once' for r in matrix)
            if complete:complete_items+=1
            reports.append({'base_item':base,'declared_format_count':required_count,'known_required_pairs':known_pairs,'exact_once_pairs':item_exact,'matrix':matrix,'status':'complete_item' if complete else 'hold_item'})
        claim_ok=claim==declared_items if valid else None
        complete=valid and not uncertain and declared_items>0 and claim_ok and complete_items==declared_items and all(r['status']=='complete_item' for r in reports)
        out.append({'edition':k,'claimed_items':claim,'declared_items':declared_items,'claim_matches_declared':claim_ok,'raw_delivered_file_rows':len(d),'distinct_observed_base_aliases':len({x['base_item'] for x in d if x['base_item']}),'required_pairs_known':pair_den,'exact_once_pairs':exact,'complete_logical_items':complete_items,'items':reports,'status':'documented_complete_matrix' if complete else 'hold_claim_or_matrix'})
    return {'editions':out,**summary([r['status'] for r in out],{'documented_complete_matrix'})}

if __name__ == "__main__": main()

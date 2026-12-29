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

TITLE = 'Print page trim and bleed margin reconciliation'
INPUTS = ['requirements', 'boxes']

def signed(value):
    if not re.fullmatch(r"-?[0-9]{1,10}(?:\.[0-9]{1,6})?",value): raise ValueError()
    n=Decimal(value)
    if abs(n)>Decimal(1000000000): raise ValueError()
    return n

def run(requirements,boxes,now):
    rr=rows(requirements,"page_id version unit trim_width trim_height trim_tolerance min_left min_right min_top min_bottom snapshot_at evidence_ref")
    bb=rows(boxes,"record_id page_id version unit trim_xmin trim_ymin trim_xmax trim_ymax bleed_xmin bleed_ymin bleed_xmax bleed_ymax recorded_at evidence_ref")
    rg=group(rr,lambda r:r['page_id']);bg=group(bb,lambda r:r['page_id']);ids=duplicates(bb,lambda r:r['record_id']);refs=duplicates(rr+bb,lambda r:r['evidence_ref']);out={}
    for pid in sorted(set(rg)|set(bg)):
        r,b=rg[pid],bg[pid];status='hold_invalid';metrics=None
        try:
            require(pid)
            if len(r)>1 or len(b)>1: status='hold_duplicate'
            elif not r: status='unexpected_page_boxes'
            else:
                q=r[0];require(q['version'],q['unit'],q['evidence_ref'])
                if q['unit'] not in {'mm','in','pt'} or q['evidence_ref'] in refs or stamp(q['snapshot_at'])!=now: raise ValueError()
                w,h=quantity(q['trim_width'],True),quantity(q['trim_height'],True);tol=quantity(q['trim_tolerance'])
                minima={side:quantity(q['min_'+side]) for side in ('left','right','top','bottom')}
                if not b: status='missing_page_boxes'
                else:
                    x=b[0];require(x['record_id'],x['evidence_ref'],x['version'],x['unit'])
                    if x['record_id'] in ids or x['evidence_ref'] in refs or stamp(x['recorded_at'])>now: raise ValueError()
                    if (x['version'],x['unit'])!=(q['version'],q['unit']): status='hold_version_or_unit'
                    else:
                        tx1,ty1,tx2,ty2,bx1,by1,bx2,by2=[signed(x[f]) for f in ('trim_xmin','trim_ymin','trim_xmax','trim_ymax','bleed_xmin','bleed_ymin','bleed_xmax','bleed_ymax')]
                        if not tx1<tx2 or not ty1<ty2 or not bx1<bx2 or not by1<by2: raise ValueError()
                        width,height=tx2-tx1,ty2-ty1
                        margins={'left':tx1-bx1,'right':bx2-tx2,'top':by2-ty2,'bottom':ty1-by1}
                        deficits={k:max(Decimal(0),minima[k]-v) for k,v in margins.items()}
                        dimension_match=abs(width-w)<=tol and abs(height-h)<=tol;contains=all(v>=0 for v in margins.values())
                        metrics={'unit':q['unit'],'observed_trim_width':fmt(width),'observed_trim_height':fmt(height),'trim_dimensions_within_tolerance':dimension_match,'bleed_contains_trim':contains,'signed_bleed_margins':{k:fmt(v) for k,v in margins.items()},'bleed_deficits':{k:fmt(v) for k,v in deficits.items()}}
                        status='meets_entered_requirements' if dimension_match and contains and not any(deficits.values()) else 'review_geometry_difference'
        except ValueError: pass
        out[pid]={'status':status,'metrics':metrics}
    return {'pages':out,**summary([x['status'] for x in out.values()],{'meets_entered_requirements'})}

if __name__ == "__main__": main()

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
TITLE = 'Conference Poster Board Session Assignment Audit'
INPUTS = ['required', 'observations']

def run(required,observations,now):
    rr=rows(required,"event layout_revision session board_slot poster_alias abstract_alias accepted_abstract_revision final_asset_revision capacity board_admin evidence_from snapshot_at evidence")
    oo=rows(observations,"event layout_revision session board_slot poster_alias state decision_event decision_abstract decision_revision decision_state decision_receipt asset_event asset_poster asset_revision asset_abstract asset_abstract_revision asset_evidence observation_id observed_at evidence")
    key=lambda r:(r['event'],r['session'],r['board_slot']);poster=lambda r:(r['event'],r['session'],r['poster_alias'])
    rg=group(rr,key);og=group(oo,key);refs=duplicates(rr+oo,lambda r:r['evidence'])
    rids=duplicates(rr,lambda r:r['board_admin']);oids=duplicates(oo,lambda r:r['observation_id'])
    revisions={k:{r['layout_revision'] for r in g} for k,g in group(rr,lambda r:r['event']).items()}
    expected_posters=duplicates(rr,poster);confirmed_posters=duplicates([r for r in oo if r['state']=='confirmed'],poster)
    # Identical independent references may be reused in separate sessions, but conflicting
    # claims for a receipt or final asset ID are never accepted as evidence.
    decision_fields=['decision_event','decision_abstract','decision_revision','decision_state']
    asset_fields=['asset_event','asset_poster','asset_revision','asset_abstract','asset_abstract_revision']
    decision_claims={k:{tuple(x[f] for f in decision_fields) for x in g} for k,g in group([r for r in oo if r['decision_receipt']],lambda r:r['decision_receipt']).items()}
    asset_claims={k:{tuple(x[f] for f in asset_fields) for x in g} for k,g in group([r for r in oo if r['asset_evidence']],lambda r:r['asset_evidence']).items()}
    evidence_roles={r['evidence'] for r in rr+oo}|{r['observation_id'] for r in oo}|{r['board_admin'] for r in rr}
    role_collisions=(set(decision_claims)&set(asset_claims))|((set(decision_claims)|set(asset_claims))&evidence_roles)
    # Same poster/abstract may be reused in another session only with the same current
    # revision facts within this event layout snapshot; no contradictory expected alias/version.
    expected_facts={k:{(r['abstract_alias'],r['accepted_abstract_revision'],r['final_asset_revision']) for r in g} for k,g in group(rr,lambda r:(r['event'],r['poster_alias'])).items()}
    expected_abstract_revisions={k:{r['accepted_abstract_revision'] for r in g} for k,g in group(rr,lambda r:(r['event'],r['abstract_alias'])).items()}
    den=recorded=matched=0;uncertain=False;out=[]
    for k in sorted(set(rg)|set(og)):
        r,o=rg[k],og[k];status='hold_invalid';state=None
        if r:
            if all(k):den+=1
            else:uncertain=True
        try:
            require(*k)
            if len(r)!=1 or len(o)>1:status='hold_missing_or_duplicate_definition'
            else:
                q=r[0];require(q['layout_revision'],q['poster_alias'],q['abstract_alias'],q['accepted_abstract_revision'],q['final_asset_revision'],q['board_admin'],q['evidence'])
                if q['board_admin'] in rids or q['evidence'] in refs or len(revisions[k[0]])!=1 or number(q['capacity'],1)!=1 or stamp(q['snapshot_at'])!=now:raise ValueError()
                floor=stamp(q['evidence_from'])
                if floor>now:raise ValueError()
                if poster(q) in expected_posters:status='hold_competing_expected_poster'
                elif len(expected_facts[(q['event'],q['poster_alias'])])!=1 or len(expected_abstract_revisions[(q['event'],q['abstract_alias'])])!=1:status='hold_conflicting_expected_revision'
                elif not o:status='missing_observation'
                else:
                    x=o[0];require(x['poster_alias'],x['observation_id'],x['evidence'])
                    if x['observation_id'] in oids or x['evidence'] in refs or x['layout_revision']!=q['layout_revision'] or not floor<=stamp(x['observed_at'])<=now:raise ValueError()
                    if x['state']=='confirmed' and poster(x) in confirmed_posters:status='hold_competing_observed_poster'
                    elif x['poster_alias']!=q['poster_alias']:status='hold_poster_mismatch'
                    elif x['state'] not in {'confirmed','withdrawn','unassigned'}:status='hold_unknown_state'
                    elif x['decision_state']!='accepted':status='hold_decision_not_accepted'
                    elif not x['decision_receipt']:status='hold_missing_decision_receipt'
                    elif (x['decision_event'],x['decision_abstract'],x['decision_revision'])!=(q['event'],q['abstract_alias'],q['accepted_abstract_revision']):status='hold_decision_revision'
                    elif not x['asset_evidence']:status='hold_missing_asset_evidence'
                    elif (x['asset_event'],x['asset_poster'],x['asset_revision'],x['asset_abstract'],x['asset_abstract_revision'])!=(q['event'],q['poster_alias'],q['final_asset_revision'],q['abstract_alias'],q['accepted_abstract_revision']):status='hold_asset_mismatch'
                    elif x['decision_receipt'] in role_collisions or x['asset_evidence'] in role_collisions or len(decision_claims[x['decision_receipt']])!=1 or len(asset_claims[x['asset_evidence']])!=1:status='hold_conflicting_independent_evidence'
                    else:
                        state=x['state'];recorded+=1;status='matched_confirmed' if state=='confirmed' else 'recorded_'+state
                        if state=='confirmed':matched+=1
        except (ValueError,OverflowError):pass
        out.append({'event':k[0],'session':k[1],'board_slot':k[2],'recorded_state':state,'status':status})
    return {'boards':out,'required':den,'recorded':recorded,'matched_confirmed':matched,'coverage':fmt(Decimal(matched)/den) if den and not uncertain else None,**summary([r['status'] for r in out]+(['hold_denominator'] if uncertain or not den else []),{'matched_confirmed'})}

if __name__ == "__main__": main()

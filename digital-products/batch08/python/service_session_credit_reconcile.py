import argparse,csv,json
from datetime import datetime,timedelta,timezone
from collections import Counter,defaultdict

def rows(path,fields):
    with open(path,encoding='utf-8-sig',newline='') as f:
        reader=csv.DictReader(f)
        if not reader.fieldnames or len(set(reader.fieldnames))!=len(reader.fieldnames) or not set(fields.split())<=set(reader.fieldnames):
            raise ValueError('missing or duplicate headers')
        data=list(reader)
        if any(None in r or any(v is None for v in r.values()) for r in data): raise ValueError('malformed CSV row')
        return [{k:v.strip() for k,v in r.items()} for r in data]

def stamp(s):
    d=datetime.fromisoformat(s.replace('Z','+00:00'))
    if d.tzinfo is None or d.utcoffset() is None: raise ValueError('timezone required')
    return d.astimezone(timezone.utc)

def integer(s):
    n=int(s)
    if not 0<=n<=1000000: raise ValueError('integer out of range')
    return n

def index(rs,key):
    c=Counter(r[key] for r in rs)
    return {r[key]:r for r in rs if r[key] and c[r[key]]==1},sorted(i for i,n in c.items() if n>1 or not i)


TITLE="Service session credit reconciliation"
INPUTS=["allowances","usage"]
def run(allowances,usage,now):
    aa,ad=index(rows(allowances,'plan_id allowance'),'plan_id')
    uu,ud=index(rows(usage,'session_id plan_id units state evidence_ref'),'session_id')
    results={};hold=list(ad)+list(ud); invalid_plans=set()
    # Duplicate usage means affected plan cannot have a trusted balance.
    for r in rows(usage,'session_id plan_id units state evidence_ref'):
        if r['session_id'] in ud:invalid_plans.add(r['plan_id'])
    totals=defaultdict(Counter)
    for id,r in sorted(uu.items()):
        try:
            if r['plan_id'] not in aa or r['state'] not in ('completed','pending','voided'):raise ValueError()
            n=integer(r['units'])
            if n==0 or not r['evidence_ref']:raise ValueError()
            totals[r['plan_id']][r['state']]+=n
        except ValueError:hold.append(id);invalid_plans.add(r['plan_id'])
    for id,r in sorted(aa.items()):
        try:
            allowance=integer(r['allowance']); t=totals[id]; remaining=allowance-t['completed']
            results[id]={'allowance':allowance,'completed':t['completed'],'pending':t['pending'],'voided':t['voided'],'remaining':remaining if remaining>=0 and id not in invalid_plans else None,'state':'hold' if remaining<0 or id in invalid_plans else 'review'}
        except ValueError:hold.append(id)
    return {'plans':results,'hold_ids':sorted(set(hold))}

def main():
    p=argparse.ArgumentParser(description=TITLE)
    for name in INPUTS:p.add_argument(name)
    p.add_argument('--as-of',required=True,help='ISO timestamp with explicit timezone')
    a=p.parse_args()
    try:
        result=run(*(getattr(a,n) for n in INPUTS),stamp(a.as_of))
    except (ValueError,OSError,OverflowError,csv.Error):
        p.exit(2,'Invalid input: check file, headers, dates or numeric bounds.\n')
    print(json.dumps(result,indent=2,sort_keys=True))
if __name__=='__main__':main()


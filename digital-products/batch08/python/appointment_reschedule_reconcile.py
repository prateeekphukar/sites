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


TITLE="Appointment reschedule state reconciliation"
INPUTS=["records"]
def run(records,now):
    data=rows(records,'appointment_id version previous_version slot_id state')
    groups=defaultdict(list)
    for r in data:groups[r['appointment_id']].append(r)
    ready={}; holds={}
    for id,rs in sorted(groups.items()):
        try:
            if not id:raise ValueError()
            byver={integer(r['version']):r for r in rs}
            if len(byver)!=len(rs) or sorted(byver)!=list(range(1,len(rs)+1)):raise ValueError()
            for v,r in sorted(byver.items()):
                if not r['slot_id'] or (r['previous_version']!='' if v==1 else integer(r['previous_version'])!=v-1):raise ValueError()
            if any(r['state']!='superseded' for v,r in byver.items() if v!=len(rs)):raise ValueError()
            latest=byver[len(rs)]
            if latest['state']!='active':raise ValueError()
            ready[id]={'version':len(rs),'slot_id':latest['slot_id']}
        except (ValueError,OverflowError):holds[id]='duplicate, stale, broken chain or pending/inactive state'
    return {'ready':ready,'hold':holds}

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


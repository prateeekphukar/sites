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


TITLE="Appointment confirmation evidence gate"
INPUTS=["appointments","evidence"]
def run(appointments,evidence,now):
    aa,dupes=index(rows(appointments,'appointment_id version slot_id state allowed_channel'),'appointment_id')
    ee,ed=index(rows(evidence,'evidence_id appointment_id version slot_id channel status reference'),'evidence_id')
    raw=rows(evidence,'evidence_id appointment_id version slot_id channel status reference')
    affected={r['appointment_id'] for r in raw if r['evidence_id'] in ed}
    ready=[]; hold={}
    for id,a in sorted(aa.items()):
        try:
            v=integer(a['version'])
            if v==0 or not a['slot_id'] or a['state']!='active' or not a['allowed_channel'] or id in affected:raise ValueError()
            current=[r for r in ee.values() if r['appointment_id']==id and integer(r['version'])==v]
            if not current or any(r['slot_id']!=a['slot_id'] or r['channel']!=a['allowed_channel'] or not r['reference'] or r['status']!='confirmed' for r in current):raise ValueError()
            ready.append(id)
        except ValueError:hold[id]='missing/conflicting current evidence or inactive'
    return {'evidence_ready':ready,'hold':hold,'duplicate_hold':dupes+ed,'orphan_evidence':sorted(r['evidence_id'] for r in ee.values() if r['appointment_id'] not in aa)}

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


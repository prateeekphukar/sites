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


TITLE="Appointment buffer conflict review"
INPUTS=["records"]
def run(records,now):
    rs,dupes=index(rows(records,'appointment_id provider resource start end setup_minutes cleanup_minutes state'),'appointment_id')
    intervals=[]; hold=[]
    for id,r in sorted(rs.items()):
        try:
            s,e=stamp(r['start']),stamp(r['end'])
            if s>=e or not r['provider'] or not r['resource']:raise ValueError()
            if r['state']=='canceled':continue
            if r['state']!='confirmed':raise ValueError()
            a=s-timedelta(minutes=integer(r['setup_minutes'])); b=e+timedelta(minutes=integer(r['cleanup_minutes']))
            if b>now:intervals.append((id,r['provider'],r['resource'],a,b))
        except (ValueError,OverflowError):hold.append(id)
    conflicts=[]
    for i,(aid,p,q,a,b) in enumerate(intervals):
        for bid,p2,q2,c,d in intervals[i+1:]:
            kinds=[k for k,x,y in [('provider',p,p2),('resource',q,q2)] if x==y]
            if kinds and max(a,c)<min(b,d):conflicts.append({'ids':[aid,bid],'shared':kinds,'overlap_minutes':(min(b,d)-max(a,c)).total_seconds()/60})
    return {'conflicts':conflicts,'checked':len(intervals),'duplicate_hold':dupes,'invalid_hold':hold}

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


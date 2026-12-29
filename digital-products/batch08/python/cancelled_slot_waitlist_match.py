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


TITLE="Cancelled slot waitlist match"
INPUTS=["slots","waitlist"]
def run(slots,waitlist,now):
    ss,sd=index(rows(slots,'slot_id service provider start end state'),'slot_id')
    ws,wd=index(rows(waitlist,'request_id service provider available_from available_until duration_minutes opt_in consent_until'),'request_id')
    matches={}; hold=[]
    for id,r in sorted(ss.items()):
        try:
            start,end=stamp(r['start']),stamp(r['end'])
            if not r['service'] or not r['provider'] or end<=start: raise ValueError()
            if r['state']!='canceled' or start<=now:continue
            matches[id]=[]
            for wid,w in sorted(ws.items()):
                try:
                    a,b,expiry=stamp(w['available_from']),stamp(w['available_until']),stamp(w['consent_until'])
                    duration=integer(w['duration_minutes'])
                    if a>=b or duration==0 or not w['provider'] or not w['service'] or w['opt_in'] not in ('yes','no'):raise ValueError()
                    if w['opt_in']=='yes' and expiry>=start and w['service']==r['service'] and w['provider']==r['provider'] and a<=start and start+timedelta(minutes=duration)<=min(end,b):
                        matches[id].append(wid)
                except (ValueError,OverflowError):hold.append(wid)
        except (ValueError,OverflowError):hold.append(id)
    counts=Counter(w for ids in matches.values() for w in ids)
    multi=sorted(w for w,n in counts.items() if n>1)
    for id in matches:matches[id]=[w for w in matches[id] if w not in multi]
    return {'cross_slot_hold':multi,'candidates':matches,'duplicate_hold':sd+wd,'invalid_hold':sorted(set(hold)),'note':'review only; no allocation'}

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


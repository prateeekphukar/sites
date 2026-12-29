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


TITLE="Appointment attendance outcome audit"
INPUTS=["records"]
def run(records,now):
    unique,duplicates=index(rows(records,'appointment_id start end outcome'),'appointment_id')
    counts=Counter(); minutes=Counter(); hold=[]
    for id,r in sorted(unique.items()):
        try:
            start,end=stamp(r['start']),stamp(r['end'])
            if end<=start: raise ValueError()
            if end>now: counts['future_or_in_progress']+=1; continue
            outcome=r['outcome']
            if outcome not in ('completed','no_show','canceled'): outcome='unknown'
            counts[outcome]+=1
            if outcome in ('completed','no_show'):minutes[outcome]+=(end-start).total_seconds()/60
        except (ValueError,OverflowError):hold.append(id)
    denominator=counts['completed']+counts['no_show']
    return {'outcomes':dict(counts),'attendance_denominator':denominator,'completion_rate_pct':round(100*counts['completed']/denominator,2) if denominator else None,'no_show_rate_pct':round(100*counts['no_show']/denominator,2) if denominator else None,'scheduled_minutes':dict(minutes),'duplicate_hold':duplicates,'invalid_hold':hold}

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


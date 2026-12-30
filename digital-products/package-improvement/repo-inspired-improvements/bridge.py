"""Original offline preview/export for synthetic review records; no credentials,
network, plug-ins, native import, or live writes. Emits to stdout only."""
from csv import DictReader, DictWriter, Error
from io import StringIO
from pathlib import Path
import argparse, re

FIELDS=('id','title','category','status','checks')
MAX_ROWS=500
MAX_BYTES=256_000
ID=re.compile(r'[A-Z0-9][A-Z0-9-]{0,39}')
CATEGORIES=('Notion','Sheets','Obsidian','Automation','Bundle')
STATES=('qa-ready','browser-pending','held','queued')

def parse(text):
    if not isinstance(text,str) or len(text.encode('utf-8'))>MAX_BYTES: raise ValueError('CSV exceeds 256 kB')
    try:
        r=DictReader(StringIO(text.removeprefix('\ufeff')),strict=True)
        if r.fieldnames!=list(FIELDS): raise ValueError('exact columns required in order: '+','.join(FIELDS))
        rows=[];seen=set()
        for a in r:
            if len(rows)>=MAX_ROWS:raise ValueError('maximum 500 rows')
            if None in a or any(a.get(k) is None for k in FIELDS):raise ValueError('malformed row')
            k,t,category,st,c=[a[z] for z in FIELDS]
            if not ID.fullmatch(k) or k in seen:raise ValueError('invalid or duplicate review ID')
            # Strict safe-label grammar; intentionally rejects arbitrary Markdown, links, formula prefixes and controls.
            if not 1<=len(t)<=80 or not t[0].isalnum() or t!=t.strip() or not all(x.isalnum() or x in ' .,_-&()' for x in t):raise ValueError('unsafe or overlong title')
            if category not in CATEGORIES or st not in STATES:raise ValueError('unknown category or state')
            if c and not re.fullmatch(r'0|[1-9][0-9]{0,5}',c):raise ValueError('count must be explicit bounded nonnegative integer or blank')
            if st=='qa-ready' and not c:raise ValueError('QA-ready record requires a known check count')
            seen.add(k);rows.append((k,t,category,st,int(c) if c else None))
        if not rows:raise ValueError('at least one review row required')
        return rows
    except Error as e:raise ValueError('invalid CSV quoting') from e

def markdown(rows):
    status_counts={s:sum(r[3]==s for r in rows) for s in STATES}
    unknown=sum(r[4] is None for r in rows)
    esc=lambda t:t.replace('&','&amp;')
    lines=['---','cssclasses:','  - peedeefff-review','---','','# Product review preview','','> [!info] Recorded QA status']
    lines += ['> '+' • '.join(f'{s}: {n}' for s,n in status_counts.items()),f'> Unknown check counts: {unknown}. QA-ready is a draft gate, not publication or sales.','','| ID | Title | Category | Review status | Recorded checks |','|---|---|---|---|---:|']
    lines += ['| '+' | '.join([k,esc(t),category,st,str(c) if c is not None else 'UNKNOWN'])+' |' for k,t,category,st,c in rows]
    return '\n'.join(lines)+'\n'

def notion_csv(rows):
    # Title is restricted and starts with alphanumeric; ID/status/category allowlisted; counts digits/blank.
    out=StringIO(newline='');w=DictWriter(out,fieldnames=FIELDS,lineterminator='\n');w.writeheader()
    for k,t,category,st,c in rows:w.writerow(dict(id=k,title=t,category=category,status=st,checks='' if c is None else c))
    return out.getvalue()

def render(text,mode='markdown'):
    rows=parse(text)
    if mode=='markdown':return markdown(rows)
    if mode=='notion':return notion_csv(rows)
    raise ValueError('unknown output format')

if __name__=='__main__':
    arg=argparse.ArgumentParser(description='Offline reviewed-record export to stdout; no sync.')
    arg.add_argument('csv',type=Path);arg.add_argument('--format',choices=['markdown','notion'],default='markdown')
    a=arg.parse_args()
    try:
        if a.csv.stat().st_size>MAX_BYTES:raise ValueError('CSV exceeds 256 kB')
        print(render(a.csv.read_text(encoding='utf-8-sig'),a.format),end='')
    except (OSError,UnicodeError,ValueError) as e:arg.error(str(e))

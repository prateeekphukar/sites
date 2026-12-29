"""Independent Python arithmetic/status check of the exact fictional example caches."""
from pathlib import Path
from math import prod
import openpyxl as x,json
P=Path(__file__).resolve().parents[1];E=P/'buyer/02-worked-examples'
def v(s,r,c):return s[f'{c}{r}'].value
def vs(s,r,cols):return [v(s,r,c) for c in cols]
def scope(s,r,cols):return vs(s,r,['B','C','D','F'])!=vs(s,r,cols)
def axisgrid(s,r):
    if not v(s,r,'A'):return 'Held missing record ID',None
    a=vs(s,r,['G','H','I']);k=v(s,r,'J')
    if not all(1<=x<=10000 for x in a) or not 1<=k<=1000:return 'Held invalid dimensions/claims',None
    if scope(s,r,['N','O','P','Q']):return 'Held observed scope/version/unit mismatch',None
    q=[((x+k-1)//k)*k for x in a];raw=prod(a);grid=prod(q);d=grid-raw
    return ('Volume claims matched' if [raw,grid,d]==vs(s,r,['K','L','M']) else 'Held volume claim mismatch',q+[raw,grid,d])
def girth(s,r):
    if not v(s,r,'A'):return 'Held missing record ID',None
    a=vs(s,r,['G','H','I'])
    if not all(1<=x<=10000 for x in a):return 'Held invalid axes/claims',None
    if scope(s,r,['M','N','O','P']):return 'Held observed scope/version/unit mismatch',None
    l=max(a);g=2*(sum(a)-l);out=[l,g,l+g]
    return ('Axis claims matched' if out==vs(s,r,['J','K','L']) else 'Held axis claim mismatch',out)
def interval(s,r):
    if not v(s,r,'A'):return 'Held missing record ID',None
    lo=vs(s,r,['G','I','K']);hi=vs(s,r,['H','J','L']);t=v(s,r,'M')
    if any(a>b for a,b in zip(lo,hi)) or not all(1<=x<=10000 for x in lo+hi):return 'Held invalid bounds/claims',None
    if scope(s,r,['Q','R','S','T']):return 'Held observed scope/version/unit mismatch',None
    mn=prod(lo);mx=prod(hi);c='BELOW' if mx<t else 'AT_OR_ABOVE' if mn>=t else 'STRADDLES'
    return ('Interval claims matched' if [mn,mx,c]==vs(s,r,['N','O','P']) else 'Held threshold claim mismatch',[mn,mx,t,c])
def snapshots(s,r):
    if not v(s,r,'A'):return 'Held missing record ID',None
    if v(s,r,'G')==v(s,r,'L'):return 'Held duplicate snapshot alias',None
    if len(set(vs(s,r,['K','P','AA'])))!=3:return 'Held repeated snapshot evidence',None
    if scope(s,r,['W','X','Y','Z']):return 'Held observed scope/version/unit mismatch',None
    a=sorted(vs(s,r,['H','I','J']));b=sorted(vs(s,r,['M','N','O']));d=[abs(x-y) for x,y in zip(a,b)];md=max(d);flag=int(md<=v(s,r,'Q'))
    claims=d+[md,'YES' if flag else 'NO']
    status='Held snapshot claim mismatch' if claims!=vs(s,r,['R','S','T','U','V']) else 'Snapshot claims matched' if flag else 'Held tolerance exceedance'
    return status,a+b+d+[md,flag]
specs=[
('parcel-outer-axis-grid-volume-claim-audit.xlsx',axisgrid,'S',['U','V','W','X','Y','Z'],7),
('parcel-sorted-axis-length-girth-audit.xlsx',girth,'R',['T','U','V'],7),
('parcel-volume-interval-threshold-audit.xlsx',interval,'V',['X','Y','Z','AA'],8),
('parcel-sorted-snapshot-axis-delta-audit.xlsx',snapshots,'AB',['AD','AE','AF','AG','AH','AI','AJ','AK','AL','AM','AN'],8)]
proof=[];comparable=0;cells=0
for name,fn,st,cols,n in specs:
    s=x.load_workbook(E/name,data_only=True)['Tracker']
    for r in range(6,6+n):
        status,nums=fn(s,r);assert v(s,r,st)==status,(name,r,status,v(s,r,st))
        assert vs(s,r,cols)==(nums if nums is not None else [None]*len(cols)),(name,r,nums,vs(s,r,cols))
        comparable+=nums is not None;cells+=len(cols);proof.append({'file':name,'row':r,'status':status,'independent_expected':nums if nums is not None else 'all blank'})
report={'test':'Independent Python integer arithmetic and status checks against exact original synthetic cache rows; no new spreadsheet runtime claim','sample_rows':len(proof),'comparable_rows':comparable,'held_blank_rows':len(proof)-comparable,'numeric_text_or_blank_cells':cells,'rows':proof}
(P/'qa/EXAMPLE-ARITHMETIC-VERIFICATION.json').write_text(json.dumps(report,indent=2)+'\n')
print({k:v for k,v in report.items() if k!='rows'})

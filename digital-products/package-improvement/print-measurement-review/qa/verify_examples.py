from pathlib import Path
from collections import Counter
from decimal import Decimal as D,ROUND_HALF_UP
import openpyxl as x,json,math,zipfile
from xml.etree import ElementTree as ET
P=Path(__file__).resolve().parents[1];B=P/'buyer/02-worked-examples'
def num(v,lo,hi,whole=False):return isinstance(v,(int,float)) and not isinstance(v,bool) and lo<=v<=hi and (not whole or int(v)==v)
def dec(v):return D(str(v))
def rd(v):return v.quantize(D('.000001'),rounding=ROUND_HALF_UP)
def blank(v):return v is None or not str(v).strip()
def equal(a,b):return (a in (None,'') and b in (None,'')) or (isinstance(a,(float,int,D)) and isinstance(b,(float,int,D)) and math.isclose(float(a),float(b),abs_tol=1e-7,rel_tol=1e-9)) or a==b
def check(a,b):assert equal(a,b),(a,b)
def density(r,ids,evs):
 a,b,c,d,e,f,g,h,i,j,k,l=r[:12];v=None
 if blank(a):s='Held missing record ID'
 elif ids[str(a).casefold()]>1:s='Held duplicate placement ID'
 elif any(blank(v) for v in (b,c,d,l)):s='Held missing measurement evidence'
 elif c!=d:s='Held version mismatch'
 elif i not in ('in','mm'):s='Held unsupported placed unit'
 elif not all(num(z,1,1000000,True) for z in (e,f)):s='Held invalid pixel size'
 elif not all(num(z,0.000001,100000) for z in (g,h)):s='Held invalid placed size'
 elif not all(num(z,0.000001,100000) for z in (j,k)):s='Held invalid threshold'
 elif evs[str(l).casefold()]>1:s='Held duplicate measurement evidence'
 else:
  mul=D('25.4') if i=='mm' else D(1);u,w=rd(dec(e)*mul/dec(g)),rd(dec(f)*mul/dec(h));v=[u,w,min(u,w)];s='Below threshold' if u<rd(dec(j)) or w<rd(dec(k)) else 'Density threshold met'
 return (v or [None]*3)+[s]
def bleed(r,ids,evs,pages):
 a,b,c,d,e,f,g,h,i,j,k,l,m,n,o,p,q,rr,s,t,u,v=r[:22];val=None
 if blank(a):status='Held missing record ID'
 elif ids[str(a).casefold()]>1:status='Held duplicate row ID'
 elif any(blank(z) for z in (b,c,d,v)):status='Held missing page evidence'
 elif pages[(str(b).casefold(),str(c).casefold())]>1:status='Held duplicate page'
 elif c!=d:status='Held version mismatch'
 elif e not in ('mm','in') or f not in ('mm','in') or e!=f:status='Held unit mismatch'
 elif not all(num(z,.000001,100000) for z in (g,h)) or not all(num(z,0,100000) for z in (i,j,k,l,m)):status='Held invalid requirements'
 elif not all(num(z,-1000000,1000000) for z in (n,o,p,q,rr,s,t,u)):status='Held missing/invalid bounds'
 elif n>=p or o>=q or rr>=t or s>=u:status='Held reversed bounds'
 elif rr>n or s>o or t<p or u<q:status='Held bleed containment'
 elif evs[str(v).casefold()]>1:status='Held duplicate box evidence'
 else:
  n,o,p,q,rr,s,t,u=map(dec,(n,o,p,q,rr,s,t,u));w,h2=rd(p-n),rd(q-o);marg=list(map(rd,(n-rr,t-p,o-s,u-q)));defs=[rd(max(D(0),dec(z)-v)) for z,v in zip((j,k,l,m),marg)];trim=rd(abs(w-dec(g)))>rd(dec(i)) or rd(abs(h2-dec(h)))>rd(dec(i));bad=any(v>0 for v in defs);val=[w,h2]+marg+defs;status='Trim mismatch and bleed deficit' if trim and bad else 'Trim mismatch' if trim else 'Bleed deficit' if bad else 'Trim and bleed matched'
 return (val or [None]*10)+[status]
report=[]
for f in sorted(B.glob('*.xlsx')):
 w=x.load_workbook(f,data_only=True);t=w['Tracker'];d=w['Dashboard'];rows=list(t.iter_rows(min_row=6,max_row=16,values_only=True));is_d='density' in f.name;start=12 if is_d else 22
 ids=Counter(str(r[0]).casefold() for r in rows);evs=Counter(str(r[start-1]).casefold() for r in rows);pages=Counter((str(r[1]).casefold(),str(r[2]).casefold()) for r in rows)
 vals=[density(r,ids,evs) if is_d else bleed(r,ids,evs,pages) for r in rows];n=0
 for r,cal in zip(rows,vals):
  for got,want in zip(r[start:],cal):check(got,want);n+=1
 comp=[v for v in vals if v[0] is not None];good=sum(v[-1] in ('Density threshold met','Trim and bleed matched') for v in vals);kpi=[len(rows),len(comp),good,len(comp)-good,len(rows)-len(comp)]
 for row,v in enumerate(kpi,6):check(d.cell(row,3).value,v);n+=1
 points=[]
 if is_d:
  for i,g in enumerate(('in','mm'),12):
   selected=[v for r,v in zip(rows,vals) if r[8]==g and v[0] is not None];points.append([sum(v[j] for v in selected)/len(selected) for j in (0,1)])
 else:points=[[sum(v[j]>0 for v in comp)] for j in range(6,10)]
 for i,pt in enumerate(points,12):
  for j,v in enumerate(pt,3):check(d.cell(i,j).value,v);n+=1
 with zipfile.ZipFile(f) as z:
  root=ET.fromstring(z.read('xl/charts/chart1.xml'));ns={'c':'http://schemas.openxmlformats.org/drawingml/2006/chart'}
  for j,ser in enumerate(root.findall('.//c:ser',ns)):
   actual=[float(p.text) for p in ser.findall('.//c:val/c:numRef/c:numCache/c:pt/c:v',ns)]
   for v,pt in zip(actual,points):check(v,pt[j]);n+=1
 report.append({'file':f.name,'rows':len(rows),'comparisons':n,'kpi':kpi,'chart':points,'independent_values':vals,'statuses':dict(Counter(v[-1] for v in vals))})
# low/zero difference hold examples by independent arithmetic only
assert density(['a','b','v','v',100,100,1,1,'in',100,100,'e'],{'a':1},{'e':1})==[100,100,100,'Density threshold met']
assert density(['a','b','v','v',100,100,0,1,'in',100,100,'e'],{'a':1},{'e':1})==[None,None,None,'Held invalid placed size']
assert bleed(['a','b','v','v','mm','mm',100,200,0,0,0,0,0,0,0,100,200,0,0,100,200,'e'],{'a':1},{'e':1},{('b','v'):1})==[100,200,0,0,0,0,0,0,0,0,'Trim and bleed matched']
out={'reports':report,'total_demo_rows':sum(r['rows'] for r in report),'total_comparisons':sum(r['comparisons'] for r in report),'additional_analytical_boundary_checks':3,'method':'Decimal independent arithmetic; status gate precedence, cache, KPI and chart comparisons; not new native tests'}
(P/'qa/EXAMPLE-ARITHMETIC-VERIFICATION.json').write_text(json.dumps(out,indent=2,default=str)+'\n');print(out['total_demo_rows'],out['total_comparisons'])

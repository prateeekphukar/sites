from pathlib import Path
from collections import Counter
from fractions import Fraction
import openpyxl as x,json,zipfile
from xml.etree import ElementTree as ET
P=Path(__file__).resolve().parents[1];B=P/'buyer/02-worked-examples'
def blank(v):return v is None or not str(v).strip()
def intv(v,lo,hi):return isinstance(v,(int,float)) and not isinstance(v,bool) and lo<=v<=hi and int(v)==v
def norm(v):return str(v).casefold()
def eq(a,b):assert (blank(a) and blank(b)) or a==b,(a,b)
def strip_arith(W,H,a,b,g):
 cn=(W+g)//(a+g);cr=(W+g)//(b+g)
 nc=min(6,(H+g)//(b+g));rc=min(6,(H+g)//(a+g));yn=nc*cn;yr=rc*cr
 # Independently enumerate all 49 combinations, exact feasibility and objective.
 feasible=[]
 for i in range(7):
  for j in range(7):
   if (cn==0 and i>0) or (cr==0 and j>0):continue
   if i*(b+g)+j*(a+g)<=H+g:feasible.append((i*cn+j*cr,i,j))
 # objective maximum total; lowest i, then largest j only when same i (if cr=0, j forced zero).
 total,i,j=max(feasible,key=lambda v:(v[0],-v[1],v[2]))
 js=[max(0,min(6,(H+g-k*(b+g))//(a+g))) if cr else 0 for k in range(7)]
 scores=[(k*cn+js[k]*cr)*10+6-k if k<=nc and (cn>0 or k==0) else None for k in range(7)]
 assert i==6-max(v for v in scores if v is not None)%10 and j==js[i]
 return [cn,cr,yn,yr,*js,*scores,i,j,total]
def scale_arith(tx,mx,ty,my,t):
 xfactor=Fraction(mx,tx);yfactor=Fraction(my,ty)
 xb=int(xfactor*10000);yb=int(yfactor*10000)
 cross=abs(mx*ty-my*tx);den=tx*ty;within=abs(xfactor-yfactor)<=Fraction(t,10000)
 assert within==(cross*10000<=t*den)
 return [xb,yb,cross,den,int(within)]
def derive(rows,strip):
 ids=Counter(norm(r[0]) for r in rows);key=lambda r:tuple(norm(r[i]) for i in (1,2,3));keys=Counter(key(r) for r in rows);seen=set();evs=Counter(norm(r[i]) for r in rows for i in (9,13,24)) if not strip else None;obs_evs=Counter(norm(r[20 if strip else 24]) for r in rows);out=[]
 for r in rows:
  a,b,c,d,e,f=r[:6];marker=None
  if e=='Required' and all(not blank(v) for v in (b,c,d)):marker=int(key(r) not in seen);seen.add(key(r))
  if blank(a):s='Held missing record ID'
  elif ids[norm(a)]>1:s='Held duplicate record ID'
  elif any(blank(v) for v in (b,c,d)):s='Held missing grid key' if strip else 'Held missing key'
  elif e not in ('Required','Optional'):s='Held unclassified role'
  elif keys[key(r)]>1:s='Held duplicate grid key' if strip else 'Held duplicate logical key'
  else:
   if strip:
    W,H,aa,bb,g,*claims=r[6:16]
    if not all(intv(v,1,10000) for v in (W,H,aa,bb)) or not intv(g,0,1000) or not all(intv(v,0,z) for v,z in zip(claims,(60000,60000,6,6,120000))):s='Held invalid geometry/claims'
    elif any(blank(z) for z in r[16:21]):s='Held missing observation evidence'
    elif f!='mm' or tuple(r[16:20])!=(b,c,d,f):s='Held observed scope/version/unit mismatch'
    elif obs_evs[norm(r[20])]>1:s='Held repeated observation evidence'
    else:
     vals=strip_arith(W,H,aa,bb,g);claim_check=vals[2:4]+vals[-3:];st='Strip claims matched' if list(claims)==claim_check else 'Held strip claim mismatch';out.append(['Input valid',marker,*vals,st]);continue
   else:
    G,tx,mx,J,K,ty,my,N,t,*claims=r[6:20]
    if any(blank(z) for z in (G,J,K,N)) or not all(intv(v,1,10000) for v in (tx,mx,ty,my)) or not intv(t,0,10000) or not all(intv(v,0,100000000) for v in claims[:4]) or claims[4] not in ('YES','NO'):s='Held invalid scale facts'
    elif norm(G)==norm(K):s='Held duplicate reference alias'
    elif evs[norm(J)]>1 or evs[norm(N)]>1:s='Held repeated reference evidence'
    elif any(blank(z) for z in r[20:25]):s='Held missing observation evidence'
    elif f!='mm' or tuple(r[20:24])!=(b,c,d,f):s='Held observed scope/version/unit mismatch'
    elif obs_evs[norm(r[24])]>1:s='Held repeated observation evidence'
    else:
     vals=scale_arith(tx,mx,ty,my,t);claim_check=vals[:4]+['YES' if vals[4] else 'NO']
     s='Held scale claim mismatch' if list(claims)!=claim_check else ('Scale claims matched' if vals[4] else 'Held tolerance exceedance')
     out.append([s,marker,*vals]);continue
  out.append([s,marker,*([None]*21),s] if strip else [s,marker,*([None]*5)])
 return out
reports=[]
for f in sorted(B.glob('*.xlsx')):
 w=x.load_workbook(f,data_only=True);t=w['Tracker'];d=w['Dashboard'];strip='orientation' in f.name;start=21 if strip else 25;rows=list(t.iter_rows(min_row=6,max_row=12 if strip else 13,values_only=True));vals=derive(rows,strip);n=0
 for row,v in zip(rows,vals):
  for a,b in zip(row[start:],v):eq(a,b);n+=1
 if strip:
  kpi=[sum(v[1] or 0 for v in vals),sum(v[-1]=='Strip claims matched' for v in vals),sum(v[-1].startswith('Held') for v in vals)]
  chart=[[sum(v[i] for r,v in zip(rows,vals) if r[1]==g and v[0]=='Input valid') if any(r[1]==g and v[0]=='Input valid' for r,v in zip(rows,vals)) else None for i in (4,5,22)] for g in ('Group A','Group B','Group C')];first=12
 else:
  known=sum(v[1] or 0 for v in vals);states=('Scale claims matched','Held scale claim mismatch','Held tolerance exceedance')
  matched=[sum(v[1]==1 and v[0]==s for v in vals) for s in states];kpi=[known,*matched,known-sum(matched),sum(v[0].startswith('Held') for v in vals)]
  chart=[[sum(r[i] for r,v in zip(rows,vals) if r[1]==g and v[0] in states) if any(r[1]==g and v[0] in states for r,v in zip(rows,vals)) else None for i in (7,8,11,12)] for g in ('Group A','Group B','Group C')];first=13
 for i,v in enumerate(kpi,6):eq(d.cell(i,3).value,v);n+=1
 for i,r in enumerate(chart,first):
  for j,v in enumerate(r,3):eq(d.cell(i,j).value,v);n+=1
 with zipfile.ZipFile(f) as z:
  ns={'c':'http://schemas.openxmlformats.org/drawingml/2006/chart'};root=ET.fromstring(z.read('xl/charts/chart1.xml'))
  for j,ser in enumerate(root.findall('.//c:ser',ns)):
   pts={int(p.attrib['idx']):float(p.find('c:v',ns).text) for p in ser.findall('.//c:val/c:numRef/c:numCache/c:pt',ns)}
   for i,r in enumerate(chart):eq(pts.get(i),r[j]);n+=1
 reports.append({'file':f.name,'rows':len(rows),'comparisons':n,'kpi':kpi,'chart':chart,'independent_values':vals})
 if strip:
  mut=[list(r) for r in rows];mut[1][0]='r1';assert derive(mut,True)[0][0]==derive(mut,True)[1][0]=='Held duplicate record ID'
  mut=[list(r) for r in rows];mut[1][20]='el1';assert derive(mut,True)[0][0]==derive(mut,True)[1][0]=='Held repeated observation evidence'
  mut=[list(r) for r in rows];mut[0][0]=None;assert derive(mut,True)[0][1]==1 and derive(mut,True)[0][2] is None
 else:
  mut=[list(r) for r in rows];mut[0][10]='s1x';v=derive(mut,False)[0];assert v[0]=='Held duplicate reference alias' and v[2:]==[None]*5
  mut=[list(r) for r in rows];mut[0][10]='s1y';assert derive(mut,False)[0][0]=='Scale claims matched'
  mut=[list(r) for r in rows];mut[1][24]='es1';assert derive(mut,False)[0][0]==derive(mut,False)[1][0]=='Held repeated observation evidence'
  mut=[list(r) for r in rows];mut[0][13]='exs1';assert derive(mut,False)[0][0]=='Held repeated reference evidence'
assert strip_arith(100,100,60,35,0)[-3:]==[1,1,3]
assert strip_arith(100,100,50,50,0)[-3:]==[0,2,4]
assert strip_arith(10,10,20,30,0)[-3:]==[0,0,0]
assert strip_arith(10000,10000,1,1,0)[-3:]==[6,6,120000]
assert scale_arith(3,1,7,2,476)==[3333,2857,1,21,0]
assert scale_arith(3,1,7,2,477)==[3333,2857,1,21,1]
assert scale_arith(3,1,6,2,0)==[3333,3333,0,18,1]
out={'reports':reports,'total_demo_rows':sum(v['rows'] for v in reports),'total_comparisons':sum(v['comparisons'] for v in reports),'additional_analytical_boundary_checks':14,'method':'Independent brute-force 49 combinations, exact rational cross-product and typed/gate/marker/KPI/chart checks; extra analytical predictions including corrected mixed-case duplicate, not native tests.'}
(P/'qa/EXAMPLE-ARITHMETIC-VERIFICATION.json').write_text(json.dumps(out,indent=2)+'\n');print(out['total_demo_rows'],out['total_comparisons'])

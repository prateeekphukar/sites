from pathlib import Path
from collections import Counter
import openpyxl as x,json,zipfile
from xml.etree import ElementTree as ET
P=Path(__file__).resolve().parents[1];B=P/'buyer/02-worked-examples'
def blank(v):return v is None or str(v).strip()==''
def integer(v,lo=0,hi=1000000):return isinstance(v,(int,float)) and not isinstance(v,bool) and lo<=v<=hi and int(v)==v
def eq(a,b):assert (blank(a) and blank(b)) or a==b,(a,b)
def norm(v):return str(v).casefold()
def pad(p,s):
 q,r=divmod(p,s);n=q+bool(r);m=q*s+4*((r+3)//4);f=n*s
 return [q,r,n,m,m-p,m//4,f,f-p,f//4]
def pos(l,n,k,obs):
 z=[l+n-1-2*(k-1),l+2*(k-1),l+2*(k-1)+1,l+n-2-2*(k-1)]
 m=sum(a!=b for a,b in zip(z,obs))
 return z+[m,4-m]
def derive(rows,padding):
 # Literal gates, scopes and key semantics independent of the workbook formula builders.
 ids=[0,6,9,12] if padding else [0,6,10,14,17,20,23,26]
 evs=[7,10,13,27] if padding else [7,11,15,18,21,24,27,32]
 obs=23 if padding else 28
 lits=set([0,1,2,3,5]+ids+evs+list(range(obs,obs+4)))
 idcounts=Counter(norm(r[i]) for r in rows for i in ids if not blank(r[i]));evcounts=Counter(norm(r[i]) for r in rows for i in evs if not blank(r[i]))
 key=lambda r:tuple(norm(r[i]) for i in (1,2,3));keycounts=Counter(key(r) for r in rows);seen=set();out=[]
 for r in rows:
  ig='IDs clear';eg='Evidence clear'
  if any(blank(r[i]) for i in ids):ig='Held missing record ID'
  elif any(not isinstance(r[i],str) for i in lits):ig='Held nontext identifier'
  elif any(any(c in str(r[i]) for c in '*?~') for i in lits):ig='Held wildcard identifier'
  elif any(idcounts[norm(r[i])]>1 for i in ids):ig='Held repeated record identity'
  if any(blank(r[i]) for i in evs):eg='Held missing record evidence'
  elif any(any(c in str(r[i]) for c in '*?~') for i in evs):eg='Held wildcard evidence'
  elif any(evcounts[norm(r[i])]>1 for i in evs):eg='Held repeated record evidence'
  marker=None
  if r[4]=='Required' and not any(blank(r[i]) for i in (1,2,3)):
   marker=int(key(r) not in seen);seen.add(key(r))
  n=9 if padding else 6;vals=[None]*n
  if blank(r[0]):s='Held missing record ID'
  elif sum(norm(z[0])==norm(r[0]) for z in rows)>1:s='Held duplicate record ID'
  elif any(blank(r[i]) for i in (1,2,3)):s='Held missing key'
  elif r[4] not in ('Required','Optional'):s='Held unclassified role'
  elif keycounts[key(r)]>1:s='Held duplicate logical key'
  elif ig!='IDs clear':s=ig
  elif eg!='Evidence clear':s=eg
  else:
   if padding:typed=integer(r[8],1) and integer(r[11],4,64) and all(integer(z) for z in r[14:23])
   else:typed=integer(r[8],1) and integer(r[9],4,64) and integer(r[12],1,16) and r[13]=='LTR' and all(integer(r[i],1) for i in (16,19,22,25))
   if not typed:s='Held invalid typed input'
   elif any(blank(r[i]) for i in range(obs,obs+5)):s='Held missing observation scope'
   elif r[5]!=('page' if padding else 'ordinal') or tuple(r[1:4])+(r[5],)!=tuple(r[obs:obs+4]):s='Held observed scope/version/unit mismatch'
   elif padding:
    p,s0=r[8],r[11]
    if s0%4:s='Held invalid structure'
    else:vals=pad(p,s0);s='Padding claim matched' if list(r[14:23])==vals else 'Held padding claim mismatch'
   else:
    l,n0,k=r[8],r[9],r[12];observed=[r[i] for i in (16,19,22,25)]
    if n0%4 or k>n0//4 or len(set(observed))!=4:s='Held invalid structure'
    else:vals=pos(l,n0,k,observed);s='Four-position claim matched' if vals[-2]==0 else 'Held position mismatch'
  out.append([s,marker]+vals+[ig,eg])
 return out
reports=[]
for f in sorted(B.glob('*.xlsx')):
 w=x.load_workbook(f,data_only=True);t=w['Tracker'];d=w['Dashboard'];padding='padding' in f.name;start=28 if padding else 33;rows=list(t.iter_rows(min_row=6,max_row=12,values_only=True))
 vals=derive(rows,padding);n=0
 for r,v in zip(rows,vals):
  for a,b in zip(r[start:],v):eq(a,b);n+=1
 count=sum(v[1] or 0 for v in vals);match=sum(v[1]==1 and v[0].endswith('matched') for v in vals);mis=sum(v[1]==1 and v[0] in ('Held padding claim mismatch','Held position mismatch') for v in vals);kpi=[count,match,mis,count-match-mis,sum(v[0].startswith('Held') for v in vals)]
 for i,v in enumerate(kpi,6):eq(d.cell(i,3).value,v);n+=1
 cols=(6,9) if padding else (7,6);chart=[]
 for g in ('Group A','Group B','Group C'):
  rec=[v for r,v in zip(rows,vals) if r[1]==g and v[2] is not None]
  chart.append([sum(v[j] for v in rec) if rec else None for j in cols])
 for i,r in enumerate(chart,12):
  for j,v in enumerate(r,3):eq(d.cell(i,j).value,v);n+=1
 with zipfile.ZipFile(f) as z:
  ns={'c':'http://schemas.openxmlformats.org/drawingml/2006/chart'};root=ET.fromstring(z.read('xl/charts/chart1.xml'))
  for j,ser in enumerate(root.findall('.//c:ser',ns)):
   pts={int(p.attrib['idx']):float(p.find('c:v',ns).text) for p in ser.findall('.//c:val/c:numRef/c:numCache/c:pt',ns)}
   for i,r in enumerate(chart):eq(pts.get(i),r[j]);n+=1
 reports.append({'file':f.name,'rows':len(rows),'comparisons':n,'kpi':kpi,'chart':chart,'independent_values':vals})
 # Actual-input mutations, independent predictions not runtime.
 mutated=[list(r) for r in rows];mutated[0][6]=str(mutated[0][9 if padding else 10]).lower();assert derive(mutated,padding)[0][0]=='Held repeated record identity'
 mutated=[list(r) for r in rows];mutated[0][7]=str(mutated[1][7]).lower();assert derive(mutated,padding)[0][0]=='Held repeated record evidence' and derive(mutated,padding)[1][0]=='Held repeated record evidence'
 mutated=[list(r) for r in rows];mutated[0][6]=3;assert derive(mutated,padding)[0][0]=='Held nontext identifier'
assert pad(32,16)==[2,0,2,32,0,8,32,0,8]
assert pad(1,64)==[0,1,1,4,3,1,64,63,16]
assert pos(17,12,1,[28,17,18,27])==[28,17,18,27,0,4]
assert pos(17,12,3,[24,21,22,23])==[24,21,22,23,0,4]
out={'reports':reports,'total_demo_rows':sum(v['rows'] for v in reports),'total_comparisons':sum(v['comparisons'] for v in reports),'additional_analytical_boundary_checks':10,'method':'Independent integer arithmetic, literal identity/evidence, known-key markers, typed and scope gates, KPI and chart caches. Additional case-fold/duplicate/nontext and numerical bounds are analytical predictions only.'}
(P/'qa/EXAMPLE-ARITHMETIC-VERIFICATION.json').write_text(json.dumps(out,indent=2)+'\n');print(out['total_demo_rows'],out['total_comparisons'])

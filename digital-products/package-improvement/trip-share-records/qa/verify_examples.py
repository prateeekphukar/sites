from pathlib import Path
from collections import Counter
from datetime import datetime
import openpyxl as x,math,json,zipfile
from xml.etree import ElementTree as ET
P=Path(__file__).resolve().parents[1];B=P/'buyer/02-worked-examples'
def blank(v):return v is None or str(v).strip()==''
def num(v,lo,hi):return isinstance(v,(int,float)) and not isinstance(v,bool) and lo<=v<=hi and int(v)==v
def eq(a,b):assert (a in (None,'') and b in (None,'')) or a==b,(a,b)
def count(rows,j):return Counter(str(r[j]).casefold() for r in rows)
def share(r,ids,exps,evs):
 a,b,c,d,e,f,g,h,i,j,k,l,m=r[:13]
 if blank(a):s='Held missing record ID'
 elif ids[str(a).casefold()]>1:s='Held duplicate row ID'
 elif any(blank(z) for z in (b,c,d,m)):s='Held incomplete expense'
 elif exps[str(b).casefold()]>1:s='Held duplicate expense'
 elif evs[str(m).casefold()]>1:s='Held repeated evidence'
 elif e not in ('USD','EUR','INR'):s='Held currency'
 elif not num(f,1,100000000):s='Held invalid paid amount'
 elif blank(g) or not num(h,0,100000000) or any((not num(v,0,100000000)) if not blank(z) else not blank(v) for z,v in ((i,j),(k,l))):s='Held invalid share'
 elif len({z.upper() for z in (g,i,k) if not blank(z)})!=sum(not blank(z) for z in (g,i,k)):s='Held duplicate participant'
 elif d.upper() not in [z.upper() for z in (g,i,k) if not blank(z)]:s='Held payer not in shares'
 elif sum(v for z,v in ((g,h),(i,j),(k,l)) if not blank(z))!=f:s='Held share total mismatch'
 else:
  vals=[(f if z.upper()==d.upper() else 0)-v if not blank(z) else None for z,v in ((g,h),(i,j),(k,l))];assert sum(v for v in vals if v is not None)==0;return ['Shares matched']+vals
 return [s,None,None,None]
def settle(rows,cut):
 ids=count(rows,0);evs=count(rows,9);currency=rows[0][2];opens=Counter(str(r[3]).casefold() for r in rows if r[1]=='Opening');states=[]
 for a,b,c,d,e,f,g,h,i,j,*_ in rows:
  if blank(a):s='Held missing record ID'
  elif ids[str(a).casefold()]>1:s='Held duplicate row ID'
  elif b not in ('Opening','Transfer'):s='Held record type'
  elif blank(j) or blank(c):s='Held missing evidence'
  elif c!=currency:s='Held currency mismatch'
  elif c not in ('USD','INR','EUR'):s='Held invalid currency'
  elif evs[str(j).casefold()]>1:s='Held repeated evidence'
  elif b=='Opening':
   s='Held invalid opening' if blank(d) or not num(e,-100000000,100000000) or any(v is not None for v in (f,g,h,i)) or opens[str(d).casefold()]>1 else 'Opening valid'
  elif any(v is not None for v in (d,e)) or blank(f) or blank(g) or not num(h,1,100000000):s='Held invalid transfer'
  elif f.upper()==g.upper():s='Held self transfer'
  elif not isinstance(i,datetime) or not isinstance(cut,datetime) or i>cut or not datetime(2000,1,1)<=i<datetime(2101,1,1) or not datetime(2000,1,1)<=cut<datetime(2101,1,1):s='Held timestamp'
  else:s='Transfer valid'
  states.append(s)
 opening=[r for r,s in zip(rows,states) if s=='Opening valid'];good=bool(opening) and len(opening)==sum(r[1]=='Opening' for r in rows) and sum(r[4] for r in opening)==0
 roster={r[3].casefold():r[4] for r in opening} if good else {};net=dict(roster);out=[]
 for r,s in zip(rows,states):
  if r[1]=='Opening':t='Opening accepted' if good else 'Held opening roster'
  elif s=='Transfer valid' and good and r[5].casefold() in roster and r[6].casefold() in roster:
   t='Transfer recorded';net[r[5].casefold()]+=r[7];net[r[6].casefold()]-=r[7]
  else:t='Held transfer or roster'
  out.append([s,t])
 assert not good or sum(net.values())==0
 return out,roster,net,good
reports=[]
for f in sorted(B.glob('*.xlsx')):
 w=x.load_workbook(f,data_only=True);tr=w['Tracker'];dash=w['Dashboard'];shares='expense' in f.name;rows=list(tr.iter_rows(min_row=6,max_row=16 if shares else 17,values_only=True))
 if shares:
  vals=[share(r,count(rows,0),count(rows,1),count(rows,12)) for r in rows];start=13;kpi=[len(rows),sum(v[0]=='Shares matched' for v in vals),sum(v[0]!='Shares matched' for v in vals)];chart=[[sum(r[4]==g and z[0]=='Shares matched' for r,z in zip(rows,vals)),sum(r[4]==g and z[0].startswith('Held') for r,z in zip(rows,vals))] for g in ('USD','EUR','INR')]
 else:
  vals,roster,net,good=settle(rows,dash['C3'].value);start=10;kpi=[len(rows),sum(v[1]=='Opening accepted' for v in vals),sum(v[1]=='Transfer recorded' for v in vals),sum(v[1].startswith('Held') for v in vals),sum(net.values()) if good else None];chart=[[roster.get(g),net.get(g)] for g in ('p1','p2','p3','p4')]
 n=0
 for r,v in zip(rows,vals):
  for a,b in zip(r[start:],v):eq(a,b);n+=1
 for j,v in enumerate(kpi,6):eq(dash.cell(j,3).value,v);n+=1
 for i,valsrow in enumerate(chart,12):
  for j,v in enumerate(valsrow,3):eq(dash.cell(i,j).value,v);n+=1
 with zipfile.ZipFile(f) as z:
  ns={'c':'http://schemas.openxmlformats.org/drawingml/2006/chart'};root=ET.fromstring(z.read('xl/charts/chart1.xml'))
  for j,ser in enumerate(root.findall('.//c:ser',ns)):
   pts={int(p.attrib['idx']):float(p.find('c:v',ns).text) for p in ser.findall('.//c:val/c:numRef/c:numCache/c:pt',ns)}
   for i,v in enumerate(chart):eq(pts.get(i),v[j]);n+=1
 reports.append({'file':f.name,'rows':len(rows),'comparisons':n,'kpi':kpi,'chart':chart,'independent_values':vals})
# Additional arithmetic predictions, including 4 case normalization predictions, not engine tests
assert share(('a','b','v','p','USD',100,'p',100,'q',0,None,None,'e'),{'a':1},{'b':1},{'e':1})==['Shares matched',0,0,None]
assert share(('a','b','v','p','USD',100,'p',100,'q',None,None,None,'e'),{'a':1},{'b':1},{'e':1})==['Held invalid share',None,None,None]
r=[('a','Opening','USD','p',0,None,None,None,None,'e'),('b','Opening','USD','q',0,None,None,None,None,'f')]
assert settle(r,datetime(2027,1,15))[2]=={'p':0,'q':0}
r[0]=('a','Opening','USD','p',1,None,None,None,None,'e')
assert settle(r,datetime(2027,1,15))[3] is False
assert share(('a','b','v','p','USD',100,'P',40,'p',60,None,None,'e'),{'a':1},{'b':1},{'e':1})==['Held duplicate participant',None,None,None]
assert share(('a','b','v','p','USD',100,'P',40,'Q',60,'R',0,'e'),{'a':1},{'b':1},{'e':1})==['Shares matched',60,-60,0]
r=[('a','Opening','USD','P',-5,None,None,None,None,'e'),('b','Opening','USD','Q',5,None,None,None,None,'f'),('c','Transfer','USD',None,None,'P','p',1,datetime(2027,1,10),'g')]
assert settle(r,datetime(2027,1,15))[0][2]==['Held self transfer','Held transfer or roster']
r[2]=('c','Transfer','USD',None,None,'p','Q',1,datetime(2027,1,10),'g')
assert settle(r,datetime(2027,1,15))[2]=={'p':-4,'q':4}
out={'reports':reports,'total_demo_rows':sum(v['rows'] for v in reports),'total_comparisons':sum(v['comparisons'] for v in reports),'additional_analytical_boundary_checks':8,'method':'Independent integer minor-unit arithmetic, status gate precedence, KPI and chart cache, including 4 case normalization predictions, not engine tests'}
(P/'qa/EXAMPLE-ARITHMETIC-VERIFICATION.json').write_text(json.dumps(out,indent=2)+'\n');print(out['total_demo_rows'],out['total_comparisons'])

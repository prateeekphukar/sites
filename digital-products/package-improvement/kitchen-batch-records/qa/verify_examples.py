from pathlib import Path
from collections import Counter
from decimal import Decimal as D,ROUND_HALF_UP
from datetime import datetime
import openpyxl as x,math,json,zipfile
from xml.etree import ElementTree as ET
P=Path(__file__).resolve().parents[1];B=P/'buyer/02-worked-examples'
def blank(v):return v is None or not str(v).strip()
def num(v,lo,hi):return isinstance(v,(float,int)) and not isinstance(v,bool) and lo<=v<=hi
def dec(v):return D(str(v))
def rd(v):return v.quantize(D('.000001'),rounding=ROUND_HALF_UP)
def norm(v):return str(v).casefold()
def eq(a,b):assert (blank(a) and blank(b)) or (isinstance(a,(int,float,D)) and isinstance(b,(int,float,D)) and math.isclose(float(a),float(b),rel_tol=1e-10,abs_tol=1e-8)) or a==b,(a,b)
def counts(rows,col):return Counter(norm(r[col]) for r in rows)
def scale(rows):
 out=[];ids=counts(rows,0);groups=Counter((norm(r[1]),norm(r[2])) for r in rows);lines=Counter((norm(r[1]),norm(r[2]),norm(r[9])) for r in rows)
 facts=lambda r:tuple(norm(r[i]) for i in (1,2))+tuple(r[i] for i in (3,4))+tuple(norm(r[i]) for i in (5,6,7,8))
 fc=Counter(facts(r) for r in rows)
 for r in rows:
  a,b,c,d,e,f,g,h,i,j,k,l,m=r[:13]
  if blank(a):s='Held missing record ID'
  elif ids[norm(a)]>1:s='Held duplicate row ID'
  elif any(blank(z) for z in (b,c,h,i,j,m)):s='Held missing source evidence'
  elif lines[(norm(b),norm(c),norm(j))]>1:s='Held duplicate ingredient line'
  elif groups[(norm(b),norm(c))]!=fc[facts(r)]:s='Held conflicting scale facts'
  elif not num(d,.000001,100000) or not num(e,.000001,100000):s='Held invalid yield'
  elif f not in ('piece','portion','ml','g') or g not in ('piece','portion','ml','g') or f!=g or h!=i:s='Held yield basis mismatch'
  elif l not in ('g','ml','piece','other-defined') or not num(k,0,100000000):s='Held invalid ingredient quantity'
  else:
   fac=dec(e)/dec(d);out.append([fac,rd(dec(k)*fac),'Scale recorded']);continue
  out.append([None,None,s])
 return out
def ts(v):return isinstance(v,datetime) and datetime(2000,1,1)<=v<datetime(2101,1,1)
def yield_rows(rows,cut):
 ids=counts(rows,0);evs=counts(rows,11);out=[]
 for r in rows:
  a,b,c,d,e,f,g,h,i,j,k,l=r[:12]
  if blank(a):s='Held missing record ID'
  elif ids[norm(a)]>1:s='Held duplicate batch ID'
  elif any(blank(z) for z in (b,c,d,g)):s='Held missing plan evidence'
  elif not ts(d) or not ts(cut) or d>cut:s='Held chronology'
  elif not num(e,.000001,100000000):s='Held invalid planned yield'
  elif any(blank(z) for z in (h,i,j,k,l)):s='Held missing actual observation'
  elif c!=h:s='Held revision mismatch'
  elif f not in ('piece','portion','ml','g') or k not in ('piece','portion','ml','g') or f!=k:s='Held unit mismatch'
  elif not ts(i) or i<d:s='Held chronology'
  elif not num(j,0,100000000):s='Held invalid actual yield'
  elif evs[norm(l)]>1:s='Held duplicate observation evidence'
  elif i>cut:s='Future observation'
  else:out.append([rd(dec(j)-dec(e)),dec(j)/dec(e),'Yield compared']);continue
  out.append([None,None,s])
 return out
reports=[]
for f in sorted(B.glob('*.xlsx')):
 w=x.load_workbook(f,data_only=True);t=w['Tracker'];d=w['Dashboard'];is_scale='recipe' in f.name;start=13 if is_scale else 12;rows=list(t.iter_rows(min_row=6,max_row=16,values_only=True));vals=scale(rows) if is_scale else yield_rows(rows,d['C3'].value);n=0
 for r,v in zip(rows,vals):
  for a,b in zip(r[start:],v):eq(a,b);n+=1
 good=sum(v[-1] in ('Scale recorded','Yield compared') for v in vals);held=sum(v[-1].startswith('Held') for v in vals)
 if is_scale:
  kpi=[len(rows),good,held,sum(v[-1]=='Scale recorded' and v[1]==0 for v in vals)]
  chart=[[sum(r[11]==g and v[-1]=='Scale recorded' for r,v in zip(rows,vals)),sum(r[11]==g and v[-1].startswith('Held') for r,v in zip(rows,vals))] for g in ('g','ml','piece','other-defined')]
 else:
  kpi=[len(rows),good,held,sum(v[-1]=='Future observation' for v in vals),sum(r[9]==0 and v[-1]=='Yield compared' for r,v in zip(rows,vals))]
  chart=[]
  for g in ('piece','portion','ml','g'):
   comp=[r for r,v in zip(rows,vals) if r[5]==g and v[-1]=='Yield compared'];chart.append([sum(dec(r[9]) for r in comp)/sum(dec(r[4]) for r in comp) if comp else None])
 for i,v in enumerate(kpi,6):eq(d.cell(i,3).value,v);n+=1
 for i,r in enumerate(chart,12):
  for j,v in enumerate(r,3):eq(d.cell(i,j).value,v);n+=1
 with zipfile.ZipFile(f) as z:
  ns={'c':'http://schemas.openxmlformats.org/drawingml/2006/chart'};root=ET.fromstring(z.read('xl/charts/chart1.xml'))
  for j,ser in enumerate(root.findall('.//c:ser',ns)):
   pts={int(p.attrib['idx']):float(p.find('c:v',ns).text) for p in ser.findall('.//c:val/c:numRef/c:numCache/c:pt',ns)}
   for i,r in enumerate(chart):eq(pts.get(i),r[j]);n+=1
 reports.append({'file':f.name,'rows':len(rows),'comparisons':n,'kpi':kpi,'chart':chart,'independent_values':vals})
 # Actual input mutations for independent analytical predictions.
 mutate=lambda: [list(r) for r in rows]
 if is_scale:
  r=mutate();r[1][10]=None;assert scale(r)[1][-1]=='Held invalid ingredient quantity'
  r=mutate();r[1][0]='r1';assert scale(r)[0][-1]==scale(r)[1][-1]=='Held duplicate row ID'
  r=mutate();r[1][7]='p1';assert scale(r)[1][-1]=='Held yield basis mismatch'
  r=mutate();r[1][7]=r[1][8]='p1';assert scale(r)[0][-1]==scale(r)[1][-1]=='Scale recorded'
  r=mutate();r[1][7]=r[1][8]='P2';assert scale(r)[0][-1]==scale(r)[1][-1]=='Held conflicting scale facts'
  r=mutate();r[2][10]=0.0000001;assert scale(r)[2][1]==0 and r[2][10]>0
 else:
  r=mutate();r[1][9]=None;assert yield_rows(r,d['C3'].value)[1][-1]=='Held missing actual observation'
  r=mutate();r[1][0]='b1';assert yield_rows(r,d['C3'].value)[0][-1]==yield_rows(r,d['C3'].value)[1][-1]=='Held duplicate batch ID'
  r=mutate();r[1][11]='ev1';assert yield_rows(r,d['C3'].value)[0][-1]==yield_rows(r,d['C3'].value)[1][-1]=='Held duplicate observation evidence'
  r=mutate();r[0][11]=r[0][6];assert yield_rows(r,d['C3'].value)[0][-1]=='Yield compared' # same document alias may cover distinct fields
  assert yield_rows(rows,datetime(2027,1,10,12))[1][-1]=='Future observation'
  r=mutate();r[1][8]=d['C3'].value;assert yield_rows(r,d['C3'].value)[1][-1]=='Yield compared'
out={'reports':reports,'total_demo_rows':sum(v['rows'] for v in reports),'total_comparisons':sum(v['comparisons'] for v in reports),'additional_analytical_boundary_checks':12,'method':'Independent Decimal proportional and signed-variance arithmetic, gate precedence, KPI and chart values/cache. 12 separate analytical mutation predictions; not fresh workbook engine tests.'}
(P/'qa/EXAMPLE-ARITHMETIC-VERIFICATION.json').write_text(json.dumps(out,indent=2,default=str)+'\n');print(out['total_demo_rows'],out['total_comparisons'])

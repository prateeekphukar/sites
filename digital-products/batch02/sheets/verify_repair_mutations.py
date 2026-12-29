#!/usr/bin/env python3
"""Independent synthetic expectations. No source workbook writes; no engine invocation.
Prepare disposable XLSX copies, recalculate them in an authorized spreadsheet engine,
then validate the engine-saved copies with --converted-dir. Without args, prints expected cases.
"""
import argparse,json,math
from pathlib import Path
from openpyxl import load_workbook
ROOT=Path(__file__).resolve().parent
# status column, required numeric cell, revised baseline KPIs (incl. held), held row 6
# expected KPIs, verified chart cells after hold, explicit zero expected KPIs/chart.
CASES={
'inventory-value-restock-planner':('K','C6',[146,2,16,0],[76,1,9,1],{'C12':9},[76,2,30,0],{'C12':30}),
'order-fulfilment-backlog':('I','F6',[13,5,4,0],[10,2,3,1],{'C12':7},[20,12,4,0],{'C12':17}),
'break-even-units-scenario-lab':('I','E6',[4,3,10,0],[3,2,10,1],{'C12':None},[4,3,0,0],{'C12':0}),
'payment-fee-scenario-estimator':('I','E6',[1550,52.5,1497.5,0],[750,22.5,727.5,1],{'C12':0},[1550,28.5,1521.5,0],{'C12':6}),
'stocktake-variance-register':('I','D6',[-20,40,3,0],[-14,34,2,1],{'C12':0},[-74,94,3,0],{'C12':-60}),
'purchase-order-receiving-reconciliation':('J','E6',[22,7,164,1],[20,5,110,2],{'C12':20,'D12':5},[22,5,164,1],{'C12':22,'D12':5}),
'campaign-utm-performance-log':('L','H6',[270/3700,20/270,4.5,0],[170/2700,10/170,250/90,1],{'C12':0,'D12':0},[270/3700,20/270,5,0],{'C12':200,'D12':0}),
}
MODES=['missing-alias','missing-logical','missing-number','invalid-number','unknown-category','duplicate-alias','explicit-zero','partial-empty']
def expected(slug,mode):
 col,number,baseline,held,heldchart,zero,zerochart=CASES[slug]
 status={'missing-alias':'Held missing alias','missing-logical':'Held missing logical field','missing-number':'Held invalid/missing input','invalid-number':'Held invalid/missing input','unknown-category':'Held unknown category','duplicate-alias':'Held duplicate alias','explicit-zero':'Eligible','partial-empty':'Eligible'}[mode]
 kpi=zero.copy() if mode=='explicit-zero' else baseline.copy() if mode=='partial-empty' else held.copy()
 if mode in ('duplicate-alias','partial-empty'):kpi[3]+=1
 chart=zerochart if mode=='explicit-zero' else {} if mode=='partial-empty' else heldchart
 statuses={col+'6':status,col+'205':None}
 if mode=='duplicate-alias':statuses[col+'204']='Held duplicate alias'
 if mode=='partial-empty':statuses[col+'204']='Held missing alias'
 if slug=='order-fulfilment-backlog' and status.startswith('Held'):statuses.update(G6=None,H6=status)
 if slug=='purchase-order-receiving-reconciliation' and status.startswith('Held'):statuses.update(G6=None,H6=None,I6=status)
 if slug=='payment-fee-scenario-estimator' and status.startswith('Held'):statuses.update(G6=None,H6=None)
 return dict(kpi=kpi,chart=chart,statuses=statuses)
def mutate(slug,mode,destination):
 w=load_workbook(ROOT/(slug+'.xlsx'));t=w['Tracker'];col,number,*_=CASES[slug]
 if mode=='missing-alias':t['A6']=None
 elif mode=='missing-logical':t['C6' if slug=='campaign-utm-performance-log' else 'B6']=None
 elif mode=='missing-number':t[number]=None
 elif mode=='invalid-number':t[number]=-1
 elif mode=='unknown-category':t['B6']='Unknown category'
 elif mode=='duplicate-alias':
  for c in range(1,next(c.column for c in t[6] if c.data_type=='f')):t.cell(204,c,t.cell(6,c).value)
 elif mode=='explicit-zero':t[number]=0
 elif mode=='partial-empty':t['B204']='Other'
 w.save(destination)
def equal(a,b):
 return a in (None,'') if b is None else isinstance(a,(int,float)) and math.isclose(a,b,abs_tol=1e-9) if isinstance(b,(int,float)) else a==b
def validate(slug,mode,path):
 w=load_workbook(path,data_only=True);t=w['Tracker'];d=w['Dashboard'];exp=expected(slug,mode)
 actual=[d[f'C{r}'].value for r in (6,7,8,9)]
 assert all(equal(a,b) for a,b in zip(actual,exp['kpi'])),(slug,mode,actual,exp['kpi'])
 for coord,v in exp['chart'].items():assert equal(d[coord].value,v),(slug,mode,coord,d[coord].value,v)
 for coord,v in exp['statuses'].items():assert equal(t[coord].value,v),(slug,mode,coord,t[coord].value,v)
 assert all(c.data_type!='e' for sheet in (t,d) for row in sheet.iter_rows() for c in row)
 print('PASS',slug,mode,actual)
def main():
 p=argparse.ArgumentParser();p.add_argument('--slug',choices=CASES);p.add_argument('--mode',choices=MODES);g=p.add_mutually_exclusive_group();g.add_argument('--prepare-dir',type=Path);g.add_argument('--converted-dir',type=Path);args=p.parse_args()
 for slug in ([args.slug] if args.slug else CASES):
  for mode in ([args.mode] if args.mode else MODES):
   f=slug+'--'+mode+'.xlsx'
   if args.prepare_dir:
    args.prepare_dir.mkdir(parents=True,exist_ok=True);mutate(slug,mode,args.prepare_dir/f)
   elif args.converted_dir:validate(slug,mode,args.converted_dir/f)
   else:print(json.dumps(dict(slug=slug,mode=mode,**expected(slug,mode))))
if __name__=='__main__':main()

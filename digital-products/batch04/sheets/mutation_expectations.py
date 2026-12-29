#!/usr/bin/env python3
"""Offline mutation fixtures and independent expected results. No calculation engine launched.
Usage: python mutation_expectations.py /tmp/b04-engine-input
Then recalculate copies using a native engine and compare with expected.json.
"""
from pathlib import Path
from openpyxl import load_workbook
import json,sys
ROOT=Path(__file__).resolve().parent
E='event-expense-forecast-variance'
D='equipment-downtime-impact-estimator'
A='accessibility-qa-severity-closure-metrics'
F='lead-to-sale-funnel-conversion'
R='subscription-cohort-retention'
S='recurring-service-sla-performance'
C='content-publication-cycle-time-analysis'
# Expected values independently arithmetic from fictional records; not calculated results.
def case(name,slug,changes,metrics,cells):
    return {'name':name,'slug':slug,'changes':changes,'expected':{**{f'Dashboard!C{i}':v for i,v in enumerate(metrics,6)},**cells}}
cases=[
case('expense_missing_alias',E,{'Tracker!A6':None},[650,630,50,0,1],{'Tracker!H6':'Unlinked','Tracker!F6':None,'Tracker!G6':None,'Dashboard!C12':None,'Dashboard!D12':None}),
case('expense_unknown_remaining',E,{'Tracker!E6':None},[650,630,50,1,0],{'Tracker!H6':'Held','Tracker!F6':None,'Dashboard!C12':None,'Dashboard!D12':None}),
case('expense_zero_remaining',E,{'Tracker!E6':0},[1150,1030,50,0,0],{'Tracker!F6':400,'Tracker!G6':100,'Dashboard!C12':500,'Dashboard!D12':400}),
case('expense_duplicate_alias',E,{'Tracker!A7':'Demo hall'},[350,370,50,2,0],{'Tracker!H6':'Held','Tracker!H7':'Held','Dashboard!C12':None,'Dashboard!D13':None}),
case('expense_negative_paste',E,{'Tracker!D6':-1},[650,630,50,1,0],{'Tracker!H6':'Held'}),
case('expense_unknown_category',E,{'Tracker!B6':'Not a category'},[650,630,50,1,0],{'Tracker!H6':'Held'}),
case('downtime_missing_alias',D,{'Tracker!A6':None},[3,6,480,0,1],{'Tracker!I6':'Unlinked','Tracker!G6':None,'Tracker!H6':None,'Dashboard!C12':None,'Dashboard!D12':None}),
case('downtime_unknown_rate',D,{'Tracker!E6':None},[3,6,480,1,0],{'Tracker!I6':'Held','Dashboard!C12':None,'Dashboard!D12':None}),
case('downtime_zero_rate',D,{'Tracker!E6':0},[4,8,510,0,0],{'Tracker!G6':0,'Tracker!H6':30,'Dashboard!C12':0,'Dashboard!D12':30}),
case('downtime_missing_date',D,{'Tracker!C6':None},[3,6,480,1,0],{'Tracker!I6':'Held'}),
case('access_unknown_severity',A,{'Tracker!B6':None},[4,.75,0,1,0],{'Tracker!H6':'Held','Tracker!G6':None,'Dashboard!C12':0}),
case('access_missing_date',A,{'Tracker!D6':None},[4,.75,0,1,0],{'Tracker!H6':'Held','Tracker!G6':None}),
case('access_unknown_status',A,{'Tracker!E6':'unknown'},[4,.75,0,1,0],{'Tracker!H6':'Held'}),
case('access_missing_cutoff',A,{'Dashboard!C3':None},[0,None,None,5,0],{'Tracker!H6':'Held','Tracker!G6':None,'Dashboard!C12':0}),
case('access_missing_alias',A,{'Tracker!A6':None},[4,.75,0,0,1],{'Tracker!H6':'Unlinked'}),
case('funnel_negative_count',F,{'Tracker!F6':-1},[110,9,9/110,1,0],{'Tracker!H6':'Held','Tracker!G6':None}),
case('funnel_missing_key',F,{'Tracker!A6':None},[110,9,9/110,0,1],{'Tracker!H6':'Unlinked'}),
case('retention_negative_count',R,{'Tracker!F6':-1},[125,.8,77/125,1,0],{'Tracker!J6':'Held','Tracker!I6':None}),
case('retention_missing_month',R,{'Tracker!A6':None},[125,.8,77/125,0,1],{'Tracker!J6':'Unlinked'}),
case('sla_negative_minutes',S,{'Tracker!E6':-1},[4,.5,20,1,0],{'Tracker!F6':'Held','Tracker!G6':None}),
case('sla_missing_alias',S,{'Tracker!A7':None},[4,.75,5,0,1],{'Tracker!F7':'Unlinked'}),
case('cycle_missing_start',C,{'Tracker!C6':None},[3,6,8/3,1,0],{'Tracker!I6':'Held','Tracker!H6':None}),
case('cycle_missing_alias',C,{'Tracker!A6':None},[3,6,8/3,0,1],{'Tracker!I6':'Unlinked'}),
]
# Test all rows empty, then one explicit all-zero cohort. Clear only inputs.
for slug,last,n,status in [(E,'E',4,'H'),(D,'F',4,'I'),(A,'F',5,'H'),(F,'F',4,'H'),(R,'F',4,'J'),(S,'E',5,'F'),(C,'E',5,'I')]:
    changes={f'Tracker!{c}{r}':None for c in 'ABCDEF'[:ord(last)-64] for r in range(6,n+6)}
    metrics=[0,None,None,0,0] if slug in [A,S,C,D] else [None,None,None,0,0]
    cases.append(case(slug+'_all_blank',slug,changes,metrics,{f'Tracker!{status}6':None}))
for slug,status in [(F,'H'),(R,'J')]:
    cols={f'Tracker!{c}{r}':None for c in 'ABCDEF' for r in range(7,10)}
    cols.update({f'Tracker!{c}6':0 for c in 'CDEF'})
    cases.append(case(slug+'_zero_denominator',slug,cols,[0,0,None,0,0] if slug==F else [0,None,None,0,0],{f'Tracker!{status}6':'OK','Tracker!G6':None}))
if __name__=='__main__':
    out=Path(sys.argv[1]);out.mkdir(parents=True,exist_ok=True)
    for t in cases:
        wb=load_workbook(ROOT/(t['slug']+'.xlsx'))
        for coord,val in t['changes'].items():
            sheet,cell=coord.split('!');wb[sheet][cell]=val
        wb.save(out/(t['name']+'.xlsx'))
    (out/'expected.json').write_text(json.dumps(cases,indent=2)+'\n')
    print(f'{len(cases)} independent candidate mutations generated; no recalculation performed.')

#!/usr/bin/env python3
"""Inspect workbook integrity, formula structure, validation and cached sample results."""
from pathlib import Path
import json,math,zipfile
from openpyxl import load_workbook
ROOT=Path(__file__).resolve().parent
expected={
  'inventory-value-restock-planner':([146,2,16],{'I6':70,'J6':7,'J7':0,'J8':9,'J9':0}),
  'order-fulfilment-backlog':([13,5,4],{'G6':3,'H6':'Overdue','H7':'Complete','G8':7,'H8':'Open','H9':'Overdue','G10':1}),
  'break-even-units-scenario-lab':([4,3,10],{'F6':12,'G6':10,'H6':200,'G7':14,'H7':350,'F8':0,'G8':None,'H8':None,'G9':10,'H9':400}),
  'payment-fee-scenario-estimator':([1550,52.5,1497.5],{'G6':30,'H6':770,'G7':17,'H7':283,'G8':0,'H8':200,'G9':5.5,'H9':244.5}),
  'stocktake-variance-register':([-20,40,3],{'F6':-2,'G6':-6,'F7':2,'G7':10,'G8':0,'F9':-3,'H9':24}),
  'purchase-order-receiving-reconciliation':([22,7,224],{'G6':2,'H6':54,'I6':'Inspect rejection','I7':'Complete','G8':20,'H8':30,'I9':'Review received excess'}),
  'campaign-utm-performance-log':([270/3700,20/270,4.5],{'I6':.1,'J6':.1,'K6':20,'I7':.05,'J7':.04,'K7':2,'K8':3,'K9':None})
}
def equal(a,b):
    if isinstance(b,(float,int)):return isinstance(a,(float,int)) and math.isclose(a,b,abs_tol=1e-8)
    if b is None:return a in ('',None)
    return a==b
results=[]
for entry in json.loads((ROOT/'manifest.json').read_text()):
    file=ROOT/entry['file']
    with zipfile.ZipFile(file) as z:
        assert z.testzip() is None and 'xl/charts/chart1.xml' in z.namelist()
    w=load_workbook(file);c=load_workbook(file,data_only=True)
    assert w.sheetnames==['Start Here','Tracker','Dashboard']
    t=w['Tracker'];d=w['Dashboard'];cached=c['Dashboard'];tc=c['Tracker']
    assert len(d._charts)==1 and len(t.data_validations.dataValidation)>0
    formula=[cell for row in t.iter_rows(min_row=6,max_row=205) for cell in row if cell.data_type=='f']
    assert len(formula)==entry['formula_columns']*200
    assert all(tc[cell.coordinate].value in ('',None) for cell in formula if cell.row>entry['sample_rows']+5)
    for row in tc.iter_rows():
        assert all(cell.data_type!='e' for cell in row),entry['slug']
    observed=[cached.cell(row,3).value for row in (6,7,8)]
    metrics, cells=expected[entry['slug']]
    assert all(equal(a,b) for a,b in zip(observed,metrics)),(entry['slug'],observed,metrics)
    assert all(d.cell(row,3).data_type=='f' for row in (6,7,8))
    for coord, value in cells.items():
        assert t[coord].data_type=='f' and equal(tc[coord].value,value),(entry['slug'],coord,tc[coord].value,value)
    results.append({'file':entry['file'],'formulas':len(formula),'validation_rules':len(t.data_validations.dataValidation),'charts':len(d._charts),'verified_demo_formula_cells':len(cells),'metrics':observed,'native_import_or_engine_recalc_verified':False})
    print('PASS',entry['file'],observed,len(cells),'demo row metrics')
(ROOT/'verification.json').write_text(json.dumps(results,indent=2)+'\n')
print('Verified',len(results),'workbooks,',sum(x['verified_demo_formula_cells'] for x in results),'demo formula cells and 21 KPI metrics')

#!/usr/bin/env python3
"""Inspect workbook integrity, formula structure, validation and cached sample results."""
from pathlib import Path
import json,math,zipfile
from openpyxl import load_workbook
ROOT=Path(__file__).resolve().parent
from datetime import datetime
expected={
  'wholesale-quantity-tier-landed-cost':([4,2215/300,440],{'G6':440,'H6':8.8,'G7':810,'H7':8.1,'G8':1495,'H8':7.475,'G9':2215,'H9':2215/300}),
  'returns-refunds-reconciliation':([105,80,30],{'F6':0,'G6':'Matched','F7':30,'G7':'Partial','F8':-5,'G8':'Review excess','F9':0,'G9':'Matched'}),
  'event-session-capacity-check-in':([120,1,27],{'H6':32,'I6':31,'J6':9,'H7':25,'I7':22,'J7':3,'H8':45,'I8':45,'J8':15,'I9':22,'J9':-2}),
  'recurring-maintenance-interval-register':([1,2,3],{'E6':datetime(2027,1,31),'F6':0,'G6':'Due within 7 days','E7':datetime(2027,1,20),'F7':-11,'G7':'Overdue','E8':datetime(2027,2,19),'F8':19,'G8':'Later','E9':datetime(2027,2,6),'F9':6,'G9':'Due within 7 days'}),
  'volunteer-shift-coverage-planner':([15,12,4],{'G6':2,'H6':'Short','G7':0,'H7':'Covered','G8':0,'H8':'Extra coverage','G9':2,'H9':'Short'}),
  'digital-product-bundle-discount-scenarios':([4,180,.28],{'G6':.25,'H6':8,'I6':160,'G7':.28,'H7':15,'I7':180,'G8':.20,'I8':140,'G9':-.2,'I9':60}),
  'monthly-project-resource-capacity-forecast':([738,745,50],{'H6':192,'I6':12,'J6':'Spare','H7':270,'I7':-30,'J7':'Short','H8':96,'I8':31,'H9':180,'I9':-20,'J9':'Short'})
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

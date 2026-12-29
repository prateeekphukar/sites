#!/usr/bin/env python3
"""Inspect workbook integrity, formula structure, validation and cached sample results."""
from pathlib import Path
import json,math,zipfile
from openpyxl import load_workbook
ROOT=Path(__file__).resolve().parent
from datetime import datetime
from datetime import datetime
expected={
 'supplier-on-time-quality-scorecard':([24/28,464/490,26],{'G6':.9,'H6':.95,'I6':'OK','G7':.75,'H7':140/150,'G8':1,'H8':89/90,'G9':.75,'H9':.9}),
 'purchase-request-threshold-review':([570,3,1],{'H6':50,'I6':'Within threshold','J6':'Manual review','H7':200,'I7':'Above threshold','J7':'Evidence recorded','H8':240,'J8':'Review evidence','H9':80,'I9':'Above threshold','J9':'Rejected'}),
 'sop-competency-signoff-evidence-matrix':([5,2,.4],{'I6':1,'J6':'Evidence-backed sign-off','I7':.75,'J7':'Partial demonstration','I8':1,'J8':'Review sign-off/evidence','J9':'Evidence-backed sign-off','I10':0,'J10':'Partial demonstration'}),
 'packaging-fit-unit-cost-comparison':([4,3,1],{'K6':'Fits dimensionally','L6':.6,'M6':1,'K7':'Fits dimensionally','L7':.192,'M7':1.6,'K8':'Review fit','L8':None,'M8':None,'K9':'Fits dimensionally','L9':1,'M9':1.1}),
 'stock-ageing-inactive-inventory-review':([218,110,60],{'G6':91,'H6':42,'I6':50,'J6':'90+ days','K6':'Recent movement','G7':214,'H7':122,'I7':60,'K7':'Review inactive stock','G8':16,'H8':16,'J8':'0–29 days','G9':61,'J9':'60–89 days','I10':0,'K10':'No stock'}),
 'recurring-contract-renewal-decision-dashboard':([4,2000,300],{'H6':datetime(2027,1,21),'I6':-10,'J6':300,'K6':'Review overdue notice','H7':datetime(2027,3,2),'I7':30,'J7':50,'K7':'Notice due ≤30 days','H8':datetime(2027,2,14),'I8':14,'J8':-50,'K8':'Notice due ≤30 days','H9':datetime(2027,2,13),'I9':13,'K9':'Notice due ≤30 days','H10':datetime(2027,6,1),'I10':121,'K10':'Later'})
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
    assert len(d._charts)==1 and d._charts[0].title is not None and len(t.data_validations.dataValidation)>0
    assert len(t.conditional_formatting)>0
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
print('Verified',len(results),'workbooks,',sum(x['verified_demo_formula_cells'] for x in results),'demo formula cells and', 3*len(results), 'KPI metrics')

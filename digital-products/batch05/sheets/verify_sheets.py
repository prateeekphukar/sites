#!/usr/bin/env python3
"""Verify corrective source workbooks against independently calculated BASELINE caches.
Does not evaluate XLSX formulas or assert native import or rendered visuals."""
from pathlib import Path
from datetime import datetime
import json,math,zipfile
from openpyxl import load_workbook
from openpyxl.formula import Tokenizer
ROOT=Path(__file__).resolve().parent
# Expected values hand-calculated from authored fictional input rows, not read back from formula caches.
expected={
 'supplier-on-time-quality-scorecard':([24/28,464/490,26,0,0],{'G6':.9,'H6':.95,'I6':'OK','G7':.75,'H7':140/150,'G8':1,'H8':89/90,'G9':.75,'H9':.9},[[15/16,279/290],[6/8,140/150],[3/4,45/50],[None,None]]),
 'purchase-request-threshold-review':([570,3,2,0,0],{'H6':50,'I6':'Within threshold','J6':'Manual review','K6':'Measured','H7':200,'I7':'Above threshold','J7':'Evidence recorded','K7':'Measured','H8':240,'J8':'Review evidence','H9':80,'I9':'Above threshold','J9':'Rejected'},[[130],[200],[240],[None]]),
 'sop-competency-signoff-evidence-matrix':([5,2,.4,1,0],{'I6':1,'J6':'Evidence-backed sign-off','K6':'Operator','I7':.75,'J7':'Partial demonstration','I8':1,'J8':'Review sign-off/evidence','K8':'Admin','J9':'Evidence-backed sign-off','I10':0,'J10':'Partial demonstration'},[[1,1],[0,1],[1,1],[0,0],[0,0]]),
 'packaging-fit-unit-cost-comparison':([4,3,1,0,0],{'K6':'Fits dimensionally','L6':.6,'M6':1,'N6':'Eligible cost','K7':'Fits dimensionally','L7':.192,'M7':1.6,'K8':'Does not fit','L8':None,'M8':None,'N8':'Not a fit','K9':'Fits dimensionally','L9':1,'M9':1.1},[[1],[1.6],[None],[1.1],[None]]),
 'stock-ageing-inactive-inventory-review':([218,110,60,0,0],{'G6':91,'H6':42,'I6':50,'J6':'90+ days','K6':'Recent movement','M6':'Assessed','G7':214,'H7':122,'I7':60,'K7':'Review inactive stock','G8':16,'H8':16,'J8':'0–29 days','G9':61,'J9':'60–89 days','I10':0,'K10':'No stock','M10':'Assessed'},[[60],[None],[48],[110]]),
 'recurring-contract-renewal-decision-dashboard':([4,2000,300,0,0],{'H6':datetime(2027,1,21),'I6':-10,'J6':300,'K6':'Review overdue notice','L6':'Assessed','H7':datetime(2027,3,2),'I7':30,'J7':50,'K7':'Notice due ≤30 days','H8':datetime(2027,2,14),'I8':14,'J8':-50,'K8':'Notice due ≤30 days','H9':datetime(2027,2,13),'I9':13,'K9':'Notice due ≤30 days','H10':datetime(2027,6,1),'I10':121,'K10':'Later'},[[1700,1950],[600,650],[1000,1000],[None,None]])
}
def equal(a,b):
    if isinstance(b,(float,int)):return isinstance(a,(float,int)) and not isinstance(a,bool) and math.isclose(a,b,abs_tol=1e-8)
    if b is None:return a in ('',None)
    return a==b
results=[]
for entry in json.loads((ROOT/'manifest.json').read_text()):
    file=ROOT/entry['file'];slug=entry['slug']
    with zipfile.ZipFile(file) as z:assert z.testzip() is None and 'xl/charts/chart1.xml' in z.namelist()
    w=load_workbook(file);c=load_workbook(file,data_only=True)
    assert w.sheetnames==['Start Here','Tracker','Dashboard']
    t=w['Tracker'];d=w['Dashboard'];cached=c['Dashboard'];tc=c['Tracker']
    assert len(d._charts)==1 and d._charts[0].title is not None and len(t.data_validations.dataValidation)>0
    assert len(t.conditional_formatting)>0
    formula=[cell for row in t.iter_rows(min_row=6,max_row=205) for cell in row if cell.data_type=='f']
    assert len(formula)==entry['formula_columns']*200
    assert all(tc[cell.coordinate].value in ('',None) for cell in formula if cell.row>entry['sample_rows']+5)
    dash_formulas=[cell for row in d.iter_rows() for cell in row if cell.data_type=='f']
    for cell in formula+dash_formulas:Tokenizer(cell.value)
    for row in tc.iter_rows():assert all(cell.data_type!='e' for cell in row),slug
    metrics,cells,chart=expected[slug]
    observed=[cached.cell(row,3).value for row in range(6,11)]
    assert list(entry['metrics'].values())==metrics or all(equal(a,b) for a,b in zip(entry['metrics'].values(),metrics))
    assert all(equal(a,b) for a,b in zip(observed,metrics)),(slug,observed,metrics)
    assert all(d.cell(row,3).data_type=='f' for row in range(6,11))
    for coord, value in cells.items():assert t[coord].data_type=='f' and equal(tc[coord].value,value),(slug,coord,tc[coord].value,value)
    for row_index,values in enumerate(chart,12):
        for col_index,value in enumerate(values,3):
            assert d.cell(row_index,col_index).data_type=='f' and equal(cached.cell(row_index,col_index).value,value),(slug,row_index,col_index)
    results.append({'file':entry['file'],'formulas':len(formula),'dashboard_formulas':len(dash_formulas),'validation_rules':len(t.data_validations.dataValidation),'charts':len(d._charts),'verified_demo_formula_cells':len(cells),'metrics':observed,'verified_chart_data_cells':sum(map(len,chart)),'native_import_or_engine_recalc_verified':False})
    print('PASS',entry['file'],observed,len(cells),'demo row metrics',sum(map(len,chart)),'chart data cells')
(ROOT/'verification.json').write_text(json.dumps(results,indent=2)+'\n')
print('Verified',len(results),'workbooks;',sum(x['verified_demo_formula_cells'] for x in results),'sample formula cells;',30,'KPI metrics;',sum(x['verified_chart_data_cells'] for x in results),'chart cells; formula syntax tokenization:',sum(x['formulas']+x['dashboard_formulas'] for x in results))

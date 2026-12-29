#!/usr/bin/env python3
"""Inspect workbook integrity, formula structure, validation and cached sample results."""
from pathlib import Path
import json,math,zipfile
from openpyxl import load_workbook
from openpyxl.formula import Tokenizer
from xml.etree import ElementTree as ET
ROOT=Path(__file__).resolve().parent
expected={
  'inventory-value-restock-planner':([146,2,16,0],{'I6':70,'J6':7,'J7':0,'J8':9,'J9':0}),
  'order-fulfilment-backlog':([13,5,4,0],{'G6':3,'H6':'Overdue','H7':'Complete','G8':7,'H8':'Open','H9':'Overdue','G10':1}),
  'break-even-units-scenario-lab':([4,3,10,0],{'F6':12,'G6':10,'H6':200,'G7':14,'H7':350,'F8':0,'G8':None,'H8':None,'G9':10,'H9':400}),
  'payment-fee-scenario-estimator':([1550,52.5,1497.5,0],{'G6':30,'H6':770,'G7':17,'H7':283,'G8':0,'H8':200,'G9':5.5,'H9':244.5}),
  'stocktake-variance-register':([-20,40,3,0],{'F6':-2,'G6':-6,'F7':2,'G7':10,'G8':0,'F9':-3,'H9':24}),
  'purchase-order-receiving-reconciliation':([22,7,164,1],{'G6':2,'H6':54,'I6':'Inspect rejection','I7':'Complete','G8':20,'H8':30,'I9':'Held received excess','G9':None,'H9':None}),
  'campaign-utm-performance-log':([270/3700,20/270,4.5,0],{'I6':.1,'J6':.1,'K6':20,'I7':.05,'J7':.04,'K7':2,'K8':3,'K9':None})
}
chart_expected={
 'inventory-value-restock-planner':[[16,0,0,0]],
 'order-fulfilment-backlog':[[10,1,2,0]],
 'break-even-units-scenario-lab':[[10,14,None,10]],
 'payment-fee-scenario-estimator':[[30,17,0,5.5,0]],
 'stocktake-variance-register':[[-6,-14,0,0]],
 'purchase-order-receiving-reconciliation':[[22,0,0,0],[7,0,0,0]],
 'campaign-utm-performance-log':[[200,80,150,20,0],[10,40,50,0,0]]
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
    assert len(t.conditional_formatting)>0
    for cell in formula+[x for row in d.iter_rows() for x in row if x.data_type=='f']:
        stack=[]
        for token in Tokenizer(cell.value).items:
            if token.type in ('FUNC','PAREN','ARRAY') and token.subtype=='OPEN':stack.append(token.type)
            elif token.type in ('FUNC','PAREN','ARRAY') and token.subtype=='CLOSE':assert stack and stack.pop()==token.type,(entry['slug'],cell.coordinate)
        assert not stack,(entry['slug'],cell.coordinate)
    status_col=t.max_column
    for r in range(6,6+entry['sample_rows']):
        assert tc.cell(r,status_col).value==('Held received excess' if entry['slug']=='purchase-order-receiving-reconciliation' and r==9 else 'Eligible')
    chart=chart_expected[entry['slug']]
    for j,series in enumerate(chart):
        for i,value in enumerate(series):
            assert equal(cached.cell(12+i,3+j).value,value),(entry['slug'],i,j)
    with zipfile.ZipFile(file) as z:
        ns={'c':'http://schemas.openxmlformats.org/drawingml/2006/chart'}
        caches=ET.fromstring(z.read('xl/charts/chart1.xml')).findall('.//c:val/c:numRef/c:numCache',ns)
        assert len(caches)==len(chart)
        for cache,series in zip(caches,chart):
            points={int(x.attrib['idx']):float(x.find('c:v',ns).text) for x in cache.findall('c:pt',ns)}
            assert all(equal(points.get(i),v) for i,v in enumerate(series))
    assert all(tc[cell.coordinate].value in ('',None) for cell in formula if cell.row>entry['sample_rows']+5)
    for row in tc.iter_rows():
        assert all(cell.data_type!='e' for cell in row),entry['slug']
    observed=[cached.cell(row,3).value for row in (6,7,8,9)]
    metrics, cells=expected[entry['slug']]
    assert all(equal(a,b) for a,b in zip(observed,metrics)),(entry['slug'],observed,metrics)
    assert all(d.cell(row,3).data_type=='f' for row in (6,7,8,9))
    for coord, value in cells.items():
        assert t[coord].data_type=='f' and equal(tc[coord].value,value),(entry['slug'],coord,tc[coord].value,value)
    results.append({'file':entry['file'],'formulas':len(formula),'validation_rules':len(t.data_validations.dataValidation),'charts':len(d._charts),'verified_demo_formula_cells':len(cells),'metrics':observed,'chart_points_checked':sum(map(len,chart)),'eligibility_sample_rows':entry['sample_rows'],'native_import_or_engine_recalc_verified':False})
    print('PASS',entry['file'],observed,len(cells),'demo row metrics')
(ROOT/'verification.json').write_text(json.dumps(results,indent=2)+'\n')
print('Verified',len(results),'workbooks,',sum(x['verified_demo_formula_cells'] for x in results),'demo formula cells and 28 KPI metrics')

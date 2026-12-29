#!/usr/bin/env python3
"""Inspect workbook integrity, formula structure, validation and cached sample results."""
from pathlib import Path
import json,math,zipfile
from openpyxl import load_workbook
ROOT=Path(__file__).resolve().parent
from datetime import datetime
expected={
 'lead-to-sale-funnel-conversion':([210,14,14/210],{'G6':.05,'H6':'OK','G7':.3,'H7':'OK','G8':.0125,'G9':.2}),
 'event-expense-forecast-variance':([1150,1150,70],{'F6':520,'G6':-20,'F7':260,'G7':40,'F8':300,'G8':-50,'F9':70,'G9':30,'H6':'OK','H7':'OK','H8':'OK','H9':'OK'}),
 'subscription-cohort-retention':([225,.8,137/225],{'G6':.8,'H6':.7,'I6':.6,'J6':'OK','G7':50/60,'I7':.7,'G8':.75,'I8':.5,'G9':.8,'I9':.6}),
 'recurring-service-sla-performance':([5,.6,20],{'F6':'Met','G6':0,'F7':'Breached','G7':15,'F8':'Met','G8':0,'F9':'Breached','G9':5,'F10':'Met','G10':0}),
 'equipment-downtime-impact-estimator':([4,8,710],{'G6':200,'H6':230,'G7':120,'H7':120,'G8':200,'H8':300,'G9':40,'H9':60,'I6':'OK','I7':'OK','I8':'OK','I9':'OK'}),
 'accessibility-qa-severity-closure-metrics':([5,.6,1],{'G6':26,'H6':'Open','G7':3,'H7':'Verified closed','G8':11,'H8':'Open','G9':10,'H9':'Verified closed','G10':3,'H10':'Verified closed'}),
 'content-publication-cycle-time-analysis':([4,5.5,2.5],{'F6':2,'G6':2,'H6':4,'I6':'Published','F7':3,'G7':1,'H8':5,'G8':3,'F9':5,'G9':4,'H9':9,'F10':None,'G10':None,'H10':None,'I10':'Queued'})
}
def equal(a,b):
    if isinstance(b,(float,int)):return isinstance(a,(float,int)) and math.isclose(a,b,abs_tol=1e-8)
    if b is None:return a in ('',None)
    return a==b
# Independent sample chart expectations by configured category order.
chart_expected={
'lead-to-sale-funnel-conversion':[[40,20,5],[15,10,6],[20,10,1],[7,5,2],[None,None,None]],
'event-expense-forecast-variance':[[500,520],[300,260],[250,300],[100,70],[None,None]],
'subscription-cohort-retention':[[.8,86/125,.6],[50/60,.75,.7],[.75,.625,.5],[None,None,None]],
'recurring-service-sla-performance':[[2,0],[1,1],[0,1],[0,0]],
'equipment-downtime-impact-estimator':[[200,30],[160,20],[200,100],[None,None]],
'accessibility-qa-severity-closure-metrics':[[1,0],[0,2],[1,0],[0,1]],
'content-publication-cycle-time-analysis':[[3.5,3],[3,1],[2,3],[None,None],[None,None]]}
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
    observed=[cached.cell(row,3).value for row in (6,7,8,9,10)]
    metrics, cells=expected[entry['slug']]
    metrics=metrics+[0,0]
    assert len(observed)==len(metrics)==5
    assert all(equal(a,b) for a,b in zip(observed,metrics)),(entry['slug'],observed,metrics)
    assert all(d.cell(row,3).data_type=='f' for row in (6,7,8,9,10))
    for rr, vals in enumerate(chart_expected[entry['slug']],12):
        for cc, val in enumerate(vals,3):
            assert d.cell(rr,cc).data_type=='f' and equal(cached.cell(rr,cc).value,val),(entry['slug'],rr,cc,cached.cell(rr,cc).value,val)
    for coord, value in cells.items():
        assert t[coord].data_type=='f' and equal(tc[coord].value,value),(entry['slug'],coord,tc[coord].value,value)
    results.append({'file':entry['file'],'formulas':len(formula),'validation_rules':len(t.data_validations.dataValidation),'charts':len(d._charts),'verified_demo_formula_cells':len(cells),'metrics':observed,'verified_chart_cells':sum(map(len,chart_expected[entry['slug']])),'native_import_or_engine_recalc_verified':False})
    print('PASS',entry['file'],observed,len(cells),'demo row metrics')
(ROOT/'verification.json').write_text(json.dumps(results,indent=2)+'\n')
print('Verified',len(results),'workbooks,',sum(x['verified_demo_formula_cells'] for x in results),'demo formula cells and 35 KPI metrics')

#!/usr/bin/env python3
"""Inspect workbook integrity, formula structure, validation and cached sample results."""
from pathlib import Path
import json,math,zipfile
from openpyxl import load_workbook
from openpyxl.formula import Tokenizer
ROOT=Path(__file__).resolve().parent
from datetime import datetime
from datetime import datetime
expected={
 'warranty-evidence-readiness':([7,1,6],{'J6':'Evidence ready for review','J7':'Review receipt item mismatch','J8':'Review missing evidence','J9':'Review issue outside supplied dates','J10':'Review supplied dates ended','J11':'Review missing evidence','J12':'Review invalid dates'}),
 'pantry-use-first-label-date-review':([1,1,3],{'G6':2,'H6':'Recorded date ≤7 days','G7':-2,'H7':'Recorded date passed','G8':None,'H8':'Review missing label or amount','G9':None,'H9':'Review invalid label or amount','G10':None,'H10':'Review missing label or amount','G11':4,'H11':'No stock recorded','G12':20,'H12':'Later recorded date'}),
 'assignment-deadline-capacity-check':([8,2,5],{'K6':6,'L6':0,'M6':'Input ready','N6':'Enough entered hours','K7':5,'L7':3,'M7':'Input ready','N7':'Shortfall','K8':None,'L8':None,'M8':'Review slot outside deadline window','N8':'Held for review','K9':None,'M9':'Review incomplete slot','N9':'Held for review','K10':None,'M10':'Review duplicate slot dates','N10':'Held for review','K11':0,'L11':3,'M11':'Input ready','N11':'Shortfall','K12':None,'M12':'Review dated deadline','N12':'Held for review','K13':None,'M13':'Review invalid slot or effort','N13':'Held for review'}),
 'assignment-submission-evidence-check':([6,1,5],{'N6':'Evidence checklist ready','N7':'Review artifact version','N8':'Review rubric evidence','N9':'Review required attachments','N10':'Review receipt version','N11':'Review submission receipt'}),
 'asset-usage-scope-review':([7,1,6],{'O6':'Scope match recorded for review','O7':'Review permission revision','O8':'Review asset ID/version','O9':'Review outside supplied dates','O10':'Review channel mismatch','O11':'Review missing permission facts','O12':'Review permission conflict'}),
 'asset-attribution-completeness':([7,1,6],{'M6':'Completeness recorded for review','M7':'Review missing supplied facts','M8':'Review credit mismatch','M9':'Review credit format revision','M10':'Review conflicting evidence','M11':'Review credit format check','M12':'Review missing credit fields'})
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
    for cell in formula + [x for row in d.iter_rows() for x in row if x.data_type=='f']:
        tokens=Tokenizer(cell.value).items; stack=[]
        for token in tokens:
            if token.type in ('FUNC','PAREN','ARRAY') and token.subtype=='OPEN': stack.append(token.type)
            elif token.type in ('FUNC','PAREN','ARRAY') and token.subtype=='CLOSE':
                assert stack and stack.pop()==token.type,(entry['slug'],cell.coordinate,cell.value)
        assert not stack,(entry['slug'],cell.coordinate,cell.value)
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

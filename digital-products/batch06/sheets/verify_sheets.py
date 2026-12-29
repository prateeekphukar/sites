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
 'scope-baseline-delta-review':([38,2,15],{'K6':4,'L6':4,'M6':0,'N6':'Approval recorded','K7':4,'L7':0,'M7':4,'N7':'Held','K8':-2,'L8':-2,'M8':0,'N8':'Approval recorded','K9':5,'L9':0,'M9':5,'N9':'Review missing approval','K10':4,'L10':0,'M10':0,'N10':'Rejected','K11':4,'L11':0,'M11':4,'N11':'Review approval version','K12':2,'L12':0,'M12':2,'N12':'Review version pin'}),
 'handoff-exception-remediation-gate':([5,4,2],{'I6':'Cleared evidence recorded','I7':'Review version/evidence','I8':'Blocked: retest failed','I9':'Ready for retest','I10':'Blocked: remediation pending'}),
 'support-policy-evidence-escalation-review':([5,4,1],{'I6':'Grounding recorded','I7':'Escalate outdated version','I8':'Escalate contradiction','I9':'Escalate exception','I10':'Review source evidence'}),
 'client-feedback-conflict-resolution-log':([6,1,5],{'L6':'Decision evidence recorded','L7':'Review stale feedback','L8':'Held pending resolution','L9':'Review authority/evidence','L10':'Review authority/evidence','L11':'Review decision version'}),
 'change-impact-dependency-review-matrix':([7,1,4],{'M6':'Readiness evidence recorded','M7':'Review dependency owner','M8':'Review impact assessment','M9':'Review mitigation evidence','M10':'Held for decision','M11':'Review assessment version','M12':'Review decision version'}),
 'acceptance-defect-retest-coverage':([6,2/6,5],{'H6':'Current evidence','I6':'Passed evidence recorded','H7':'Current evidence','I7':'Failed retest','H8':'Missing current evidence','I8':'Awaiting retest','H9':'Missing current evidence','I9':'Review version/evidence','H10':'Missing current evidence','I10':'Defect open','H11':'Missing current evidence','I11':'Not run'})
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

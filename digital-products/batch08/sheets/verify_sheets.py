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
 'appointment-attendance-outcome-audit':([3,1/3,1,150,5],{'G6':'Completed recorded','H6':60,'G7':'No-show recorded','H7':0,'G8':'Cancelled recorded','H8':0,'G9':'Held duplicate booking ID','G10':'Held duplicate booking ID','G11':'Held not past date','G12':'Held unknown outcome','G13':'Excluded period','G14':'Held missing evidence','G15':'Completed recorded','H15':90}),
 'cancelled-slot-waitlist-match':([11,1,10],{'T6':'Matched for human review','T7':'Held opt-in evidence','T8':'Held service/provider mismatch','T9':'Held duration mismatch','T10':'Held availability mismatch','T11':'Held cancellation evidence','T12':'Held slot not future date','T13':'Held service/provider mismatch','T14':'Held candidate requirement evidence','T15':'Held conflicting slot facts','T16':'Held conflicting slot facts'}),
 'appointment-buffer-conflict-check':([3,2,3],{'J6':585,'K6':670,'L6':'Input ready','M6':2,'N6':'Overlap detected','M7':1,'N7':'Overlap detected','J8':655,'K8':685,'M8':1,'N8':'Overlap detected','M9':0,'N9':'No overlap in valid rows','J10':None,'L10':'Held duplicate slot ID','N10':'Held invalid interval','L11':'Held duplicate slot ID','M11':None,'L12':'Held cross-midnight buffer','N12':'Held invalid interval','M13':0,'N13':'No overlap in valid rows'}),
 'appointment-reschedule-state-reconcile':([7,1,6],{'N6':'Reschedule evidence reconciled','N7':'Held two active records','N8':'Held stale linkage ID/version','N9':'Held no confirmed single active','N10':'Held missing linkage evidence','N11':'Held duplicate or linked chain','N12':'Held duplicate or linked chain'}),
 'service-session-credit-reconcile':([3,5,7,8],{'N6':'Input ready','O6':2,'P6':3,'Q6':'Allowance reconciled','O7':3,'P7':0,'Q7':'Allowance reconciled','O8':3,'P8':None,'Q8':'Held overage','N9':'Held duplicate session ID','O9':None,'P9':None,'Q9':'Held input facts','N10':'Held incomplete session line','N11':'Input ready','O11':0,'P11':4,'Q11':'Allowance reconciled','N12':'Held missing owner allowance','P12':None,'Q12':'Held input facts','N13':'Held duplicate session ID','O13':None,'N14':'Held duplicate session ID','N15':'Held duplicate allowance ID','N16':'Held duplicate allowance ID'}),
 'appointment-confirmation-evidence-gate':([8,1,7],{'O6':'Confirmation evidence recorded','O7':'Held status not confirmed','O8':'Held stale slot ID/version','O9':'Held channel mismatch','O10':'Held missing confirmation evidence','O11':'Held missing channel permission','O12':'Held confirmation/slot date','O13':'Held stale slot ID/version'})
}
# These direct gates must assess every populated row, never hide an erased ID.
missing_id_gate={
 'appointment-attendance-outcome-audit':('F','G','Held missing booking ID',{'H':'G'}),
 'appointment-buffer-conflict-check':('I','L','Held missing slot ID',{'J':'L','K':'L','M':'L','N':'L'}),
 'appointment-confirmation-evidence-gate':('N','O','Held missing review alias',{}),
 'appointment-reschedule-state-reconcile':('M','N','Held missing review alias',{}),
 'cancelled-slot-waitlist-match':('S','T','Held missing comparison alias',{}),
 'service-session-credit-reconcile':('M','N','Held missing allowance ID',{'O':'N','P':'Q','Q':'N'})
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
    last,status,label,downstream=missing_id_gate[entry['slug']]
    for r in range(6,206):
        direct=t[f'{status}{r}'].value
        assert direct.startswith(f'=IF(COUNTA(A{r}:{last}{r})=0,"",IF(LEN(TRIM(A{r}&""))=0,"{label}",'),(entry['slug'],r,direct)
        for col,previous in downstream.items():
            frm=t[f'{col}{r}'].value
            assert frm.startswith(f'=IF({previous}{r}='),(entry['slug'],r,col,frm)
            assert not frm.startswith(f'=IF(A{r}=')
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
    metrics, cells=expected[entry['slug']]
    metric_rows=range(6,6+len(metrics))
    observed=[cached.cell(row,3).value for row in metric_rows]
    if entry['slug']=='appointment-attendance-outcome-audit':
        from build_sheets import eligible_no_show_rate
        assert eligible_no_show_rate(['Cancelled recorded','Held unknown outcome','Held duplicate booking ID','Excluded period'])==(0,'')
        assert eligible_no_show_rate(['Completed recorded'])==(1,0)
        assert eligible_no_show_rate(['Completed recorded','Completed recorded','No-show recorded','Cancelled recorded'])==(3,1/3)
        rng_g='Tracker!$G$6:$G$205'
        denom=f'COUNTIF({rng_g},"Completed recorded")+COUNTIF({rng_g},"No-show recorded")'
        expected_formula=f'=IF(({denom})=0,"",COUNTIF({rng_g},"No-show recorded")/({denom}))'
        assert d['C7'].value==expected_formula,(d['C7'].value,expected_formula)
        print('PASS attendance zero-eligible denominator: blank/undefined rate policy fixture + exact C7 formula; nonzero true-zero case preserved')
    assert all(equal(a,b) for a,b in zip(observed,metrics)),(entry['slug'],observed,metrics)
    assert all(d.cell(row,3).data_type=='f' for row in metric_rows)
    for coord, value in cells.items():
        assert t[coord].data_type=='f' and equal(tc[coord].value,value),(entry['slug'],coord,tc[coord].value,value)
    results.append({'file':entry['file'],'formulas':len(formula),'validation_rules':len(t.data_validations.dataValidation),'charts':len(d._charts),'verified_demo_formula_cells':len(cells),'metrics':observed,'missing_id_direct_gate_rows_verified':200,'upstream_dependent_guard_rows_verified':200*len(downstream),'native_import_or_engine_recalc_verified':False})
    print('PASS',entry['file'],observed,len(cells),'demo row metrics')
(ROOT/'verification.json').write_text(json.dumps(results,indent=2)+'\n')
print('Verified',len(results),'workbooks,',sum(x['verified_demo_formula_cells'] for x in results),'demo formula cells and', sum(len(x['metrics']) for x in results), 'KPI metrics')

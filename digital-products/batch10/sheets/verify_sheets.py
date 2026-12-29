#!/usr/bin/env python3
"""Independent structural and known-result validation; optional engine recalc of dues workbook."""
from pathlib import Path
from openpyxl import load_workbook
from openpyxl.formula import Tokenizer
import argparse, json, math, zipfile
ROOT=Path(__file__).resolve().parent
# Authored expected outcomes independent of builder and formula cache.
expected={
 'report-source-freshness-cutoff-gate':([9,2,7,2/9,1],{'J':['Fresh recorded','Stale recorded','Held latest attempt state','Held future or inconsistent refresh','Fresh recorded','Held missing evidence','Held duplicate source','Held duplicate source','Fresh recorded','Held missing evidence'],'I':[24,24+1/60,'','',4,'','','',0,'']}),
 'report-required-partition-coverage':([7,1,6,1/7,1,1],{'N':['Covered recorded','Missing recorded','Held duplicate partition','Held duplicate partition','Held received period/key mismatch','Unexpected receipt','Held missing receipt evidence','Held repeated receipt reference','Covered recorded','Held repeated receipt reference','Held invalid inventory period'],'O':[1,1,1,0,1,'',1,1,'',1,'']}),
 'controlled-document-distribution-acknowledgement':([9,2,7,2/9],{'L':['Acknowledged recorded','Held acknowledged revision mismatch','Held missing acknowledgement evidence','Held chronology','Held duplicate recipient assignment','Held duplicate recipient assignment','Held conflicting authoritative issue','Held conflicting authoritative issue','Acknowledged recorded']}),
 'superseded-document-copy-retrieval-audit':([10,2,8,2/10],{'K':['Retrieval recorded','Retrieval recorded','Held replacement revision mismatch','Held unresolved retrieval','Held old/current revision identical','Held chronology','Held duplicate copy ID','Held duplicate copy ID','Held repeated withdrawal evidence','Held repeated withdrawal evidence']}),
 'membership-dues-evidence-allocation':([12,1,3,1,7],{'U':['Exact allocation','Partial allocation','Overallocated','Exempt recorded','Held allocation member/period/currency','Held allocation member/period/currency','Held unconfirmed receipt','Held duplicate receipt alias','Held duplicate receipt alias','Partial allocation','Held allocation against exempt','Held obligation evidence'],'T':[1000,10,25,'','','','','','',0,'','']}),
 'membership-roster-effective-status-reconcile':([12,4,2,6,2],{'P':['Status matched','Status mismatch','Status matched','Status matched','Status matched','Held unsupported transition','Held event chronology','Status mismatch','Held incomplete event','Held duplicate member alias','Held duplicate member alias','Held snapshot evidence'],'N':['Active','Paused','Active','Active','Left','','','Not yet joined','','','',''],'O':[0,0,0,1,0,'','',1,'','','','']})
}
def eq(a,b):
    if a is None:a=''
    if b is None:b=''
    return math.isclose(a,b,abs_tol=1e-7,rel_tol=1e-8) if isinstance(a,(int,float)) and isinstance(b,(int,float)) else a==b
def compare_engine(source,engine):
    actual=load_workbook(engine,data_only=True); cache=load_workbook(source,data_only=True); formula=load_workbook(source)
    n=0
    for name in ('Tracker','Dashboard'):
        for row in formula[name].iter_rows():
            for c in row:
                if c.data_type=='f':
                    a=actual[name][c.coordinate].value;b=cache[name][c.coordinate].value
                    assert eq(a,b),(name,c.coordinate,a,b);n+=1
    return n
def main():
    a=argparse.ArgumentParser();a.add_argument('--recalculated-dues');args=a.parse_args()
    out=[]
    for e in json.loads((ROOT/'manifest.json').read_text()):
        p=ROOT/e['file']; m,cols=expected[e['slug']]
        with zipfile.ZipFile(p) as z:
            assert z.testzip() is None and 'xl/charts/chart1.xml' in z.namelist()
        w=load_workbook(p);c=load_workbook(p,data_only=True);tr=w['Tracker'];dash=w['Dashboard']
        assert w.sheetnames==['Start Here','Tracker','Dashboard']
        assert len(dash._charts)==1 and dash._charts[0].title is not None
        assert len(tr.data_validations.dataValidation)>0 and len(tr.conditional_formatting)>0
        formulas=[x for row in tr.iter_rows(min_row=6,max_row=205) for x in row if x.data_type=='f']
        assert len(formulas)==200*e['formula_columns']
        for col,vals in cols.items():
            assert len(vals)==e['sample_rows']
            for idx,v in enumerate(vals,6):
                assert tr[f'{col}{idx}'].data_type=='f' and eq(c['Tracker'][f'{col}{idx}'].value,v),(e['slug'],col,idx,c['Tracker'][f'{col}{idx}'].value,v)
            for idx in range(6+len(vals),206):
                assert c['Tracker'][f'{col}{idx}'].value in ('',None)
        for i,v in enumerate(m,6):
            assert dash[f'C{i}'].data_type=='f' and eq(c['Dashboard'][f'C{i}'].value,v)
        for f in formulas+[x for row in dash.iter_rows() for x in row if x.data_type=='f']:
            assert len(f.value)<=8192,(p,f.coordinate,len(f.value))
            stack=[]
            for tok in Tokenizer(f.value).items:
                if tok.type in ('FUNC','PAREN','ARRAY') and tok.subtype=='OPEN':stack.append(tok.type)
                elif tok.type in ('FUNC','PAREN','ARRAY') and tok.subtype=='CLOSE':assert stack and stack.pop()==tok.type
            assert not stack
        assert not any(x.data_type=='e' for sheet in c for row in sheet.iter_rows() for x in row)
        n=compare_engine(p,Path(args.recalculated_dues)) if args.recalculated_dues and e['slug']=='membership-dues-evidence-allocation' else 0
        out.append({'file':e['file'],'formulas':len(formulas),'validation_rules':len(tr.data_validations.dataValidation),'charts':1,'verified_demo_formula_cells':sum(map(len,cols.values())),'metrics':m,'native_google_sheets_import_tested_here':False,'independent_recalculated_formula_cells':n})
        print('PASS',e['file'],m,sum(map(len,cols.values())),'demo cells',n,'engine formulas')
    (ROOT/'verification.json').write_text(json.dumps(out,indent=2)+'\n')
    print('Verified',len(out),'workbooks,',sum(x['verified_demo_formula_cells'] for x in out),'demo cells and',sum(len(x['metrics']) for x in out),'KPIs')
if __name__=='__main__':main()

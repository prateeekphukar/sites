#!/usr/bin/env python3
"""Independent structural and known-result validation; optional engine recalc of allocation workbook."""
from pathlib import Path
from openpyxl import load_workbook
from openpyxl.formula import Tokenizer
import argparse, json, math, zipfile, xml.etree.ElementTree as ET
ROOT=Path(__file__).resolve().parent
# Authored expected outcomes independent of builder and formula cache.
expected={
 'seed-batch-emergence-observation':([3,17,35,17/35,8,1],{'J':[.6,0,'','','','','','','','',1],'K':['Observation recorded','Observation recorded','Not observed','Future observation','Held zero sown denominator','Held emerged exceeds sown','Held unknown sown count','Held duplicate batch ID','Held duplicate batch ID','Held chronology','Observation recorded']}),
 'seedling-stage-quantity-reconcile':([10,2,1,7],{'Q':[13,10,'','','','','','',0,''],'R':['Quantity matched','Quantity mismatch','Held split or merge','Held loss evidence','Held quantity reconciliation','Held chronology','Held duplicate cohort','Held duplicate cohort','Quantity matched','Held incomplete snapshot']}),
 'pet-sitter-routine-task-evidence':([11,3,1,6,1,.75],{'L':['Done recorded','Skipped recorded','Held unknown task evidence','Held outside task window','Held duplicate occurrence','Held duplicate occurrence','Held missing agreed evidence','Held missing recorded evidence','Future task window','Done recorded','Done recorded']}),
 'pet-sitter-supply-handoff-readiness':([11,2,9,1,8],{'Q':[0,1,'','','','','','','','',0],'R':['Requirement matched','Shortage recorded','Held unit mismatch','Held uncertain availability','Held availability expires early','Held duplicate item-period','Held duplicate item-period','Held missing handoff evidence','Held observation after cutoff','Held invalid quantity','Requirement matched']}),
 'workshop-consumable-kit-allocation':([11,3,2,6],{'Q':['Input valid','Input valid','Input valid','Held BOM version mismatch','Held unit mismatch','Input valid','Input valid','Held duplicate plan key','Held duplicate plan key','Input valid','Input valid'],'R':[14,12,13,'','',4,4,'','',1,1],'S':[26,26,13,'','','','','','',1,1],'T':[27,27,12,'','','','','','',1,0],'U':['Allocation sufficient','Allocation sufficient','Shortage recorded','Held pool or input','Held pool or input','Held pool or input','Held pool or input','Held pool or input','Held pool or input','Allocation sufficient','Shortage recorded']}),
 'workshop-kit-component-completeness':([8,1,7,2,1/8],{'O':['Component matched','Component matched','Quantity mismatch','Missing component record','Held BOM mismatch','Held duplicate kit component','Held duplicate kit component','Unexpected component record','Held invalid required quantity','Held unit mismatch','Held repeated pack evidence','Held repeated pack evidence'],'P':['Kit evidence complete','Kit evidence complete']+['Held kit review']*10,'Q':[1,0,1,0,1,1,0,1,1,1,1,0]})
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
    a=argparse.ArgumentParser();a.add_argument('--recalculated-allocation');args=a.parse_args()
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
        stage_chart_cache_checks=0
        if e['slug']=='seedling-stage-quantity-reconcile':
            # Actual cache cells and embedded chart cache distinguish no comparison
            # from a known zero. Chart has no point at Tray and zero points at Other.
            chart_expected=[('Tray',None,None),('Pot',13,13),('Bed',10,8),('Other',0,0)]
            for row,ex in enumerate(chart_expected,12):
                got=tuple(c['Dashboard'].cell(row,j).value for j in (2,3,4))
                assert got==ex,(row,got,ex)
                assert dash[f'C{row}'].data_type=='f' and dash[f'D{row}'].data_type=='f'
                stage_chart_cache_checks+=2
            with zipfile.ZipFile(p) as z:
                chart=ET.fromstring(z.read('xl/charts/chart1.xml'))
            ns={'c':'http://schemas.openxmlformats.org/drawingml/2006/chart','a':'http://schemas.openxmlformats.org/drawingml/2006/main'}
            label=''.join(x.text or '' for x in chart.findall('.//c:title//a:t',ns))
            assert 'blank = no comparable rows' in label
            series=chart.findall('.//c:ser',ns)
            assert len(series)==2
            for se,expected_points in zip(series,({1:13,2:10,3:0},{1:13,2:8,3:0})):
                points={int(x.attrib['idx']):float(x.find('c:v',ns).text) for x in se.findall('.//c:val/c:numRef/c:numCache/c:pt',ns)}
                assert points==expected_points,(points,expected_points)
                stage_chart_cache_checks+=4 # no point at Tray, valid Pot/Bed and numeric zero Other
            stage_chart_cache_checks+=1
            print('PASS stage chart: no comparable Tray cells/cache points, real Other zero points, correct label')
        n=compare_engine(p,Path(args.recalculated_allocation)) if args.recalculated_allocation and e['slug']=='workshop-consumable-kit-allocation' else 0
        out.append({'file':e['file'],'formulas':len(formulas),'validation_rules':len(tr.data_validations.dataValidation),'charts':1,'verified_demo_formula_cells':sum(map(len,cols.values())),'metrics':m,'native_google_sheets_import_tested_here':False,'independent_recalculated_formula_cells':n, 'stage_chart_cache_checks':stage_chart_cache_checks})
        print('PASS',e['file'],m,sum(map(len,cols.values())),'demo cells',n,'engine formulas')
    (ROOT/'verification.json').write_text(json.dumps(out,indent=2)+'\n')
    print('Verified',len(out),'workbooks,',sum(x['verified_demo_formula_cells'] for x in out),'demo cells and',sum(len(x['metrics']) for x in out),'KPIs')
if __name__=='__main__':main()

#!/usr/bin/env python3
"""Independent structural and known-result validation; optional engine recalc of knitting progress workbook."""
from pathlib import Path
from openpyxl import load_workbook
from openpyxl.formula import Tokenizer
import argparse, json, math, zipfile, xml.etree.ElementTree as ET
ROOT=Path(__file__).resolve().parent
# Authored expected outcomes independent of builder and formula cache.
expected={
 'recipe-yield-proportion-scale':([11,3,8,1],{'N':[1.5,1.5,.5,'','','','','','','',''],'O':[300,0,2,'','','','','','','',''],'P':['Scale recorded','Scale recorded','Scale recorded','Held invalid yield','Held yield basis mismatch','Held yield basis mismatch','Held invalid ingredient quantity','Held duplicate ingredient line','Held duplicate ingredient line','Held conflicting scale facts','Held conflicting scale facts']}),
 'kitchen-batch-observed-yield-variance':([11,3,7,1,1],{'M':[2,-10,-1,'','','','','','','',''],'N':[1.2,0,.8,'','','','','','','',''],'O':['Yield compared','Yield compared','Yield compared','Held invalid planned yield','Held missing actual observation','Held revision mismatch','Held unit mismatch','Future observation','Held duplicate batch ID','Held duplicate batch ID','Held chronology']}),
 'language-scenario-intent-evidence':([8,2,6,.25,1],{'N':['Intent verified','Attempted recorded','Not-yet recorded','Held missing evidence','Held version or attempt mismatch','Held duplicate intent key','Held duplicate intent key','Intent verified','Intent verified','Held incomplete inventory','Held observation timestamp'],'O':[1,1,1,1,1,1,0,'',1,'',1]}),
 'language-correction-recurrence-check':([11,1,1,9,.5],{'R':['Corrected recorded','Recurrence recorded','Unassessed recorded','Held replayed context','Held chronology','Held baseline evidence','Held correction key mismatch','Held duplicate attempt key','Held duplicate attempt key','Held missing later evidence','Held chronology']}),
 'knitting-swatch-gauge-comparison':([10,3,7,1],{'P':[20,20,0,'','','','','','',''],'Q':[30,24,0,'','','','','','',''],'R':[-2,0,-10,'','','','','','',''],'S':[2,0,-12,'','','','','','',''],'T':['Gauge compared','Gauge compared','Gauge compared','Held invalid span','Held version mismatch','Held unit mismatch','Held invalid measured count','Held duplicate swatch ID','Held duplicate swatch ID','Held invalid target count'],'U':[20/22,1,0,'','','','','','',''],'V':[30/28,1,0,'','','','','','','']}),
 'knitting-section-row-progress-reconcile':([11,1,2,8],{'U':[10,6,0,'','','','','','','',''],'V':[0,4,10,'','','','','','','',''],'W':['Section complete','Incomplete section (gaps/remaining)','Incomplete section (gaps/remaining)','Held unknown progress','Held overlapping ranges','Held version mismatch','Held range outside section','Held duplicate evidence','Held duplicate section key','Held duplicate section key','Held invalid required interval']})
}
# Independent chart values include real zero and absence. Counts are eligible row
# counts (zero meaningful); ratio/quantity blank when no eligible evidence.
charts={
 'recipe-yield-proportion-scale':(['g','ml','piece','other-defined'],[[1,1,1,0],[7,1,0,0]]),
 'kitchen-batch-observed-yield-variance':(['piece','portion','ml','g'],[[.6,.8,None,None]]),
 'language-scenario-intent-evidence':(['Directions','Cafe','Shopping','Other'],[[.25,0,0,1]]),
 'language-correction-recurrence-check':(['Word choice','Structure','Clarification','Other'],[[0,1,0,0],[1,0,0,0],[1,3,1,3]]),
 'knitting-swatch-gauge-comparison':(['cm','in'],[[10/22,1],[15/28,1]]),
 'knitting-section-row-progress-reconcile':(['Panel','Sleeve','Border','Other'],[[10,6,0,None],[0,4,10,None]])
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
    a=argparse.ArgumentParser();a.add_argument('--recalculated-progress');args=a.parse_args()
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
        chart_checks=0
        labels,values=charts[e['slug']]
        gr=max(11,6+len(m))
        for j,lab in enumerate(labels,gr+1):
            assert c['Dashboard'].cell(j,2).value==lab
            for k,series_expected in enumerate(values,3):
                assert eq(c['Dashboard'].cell(j,k).value,series_expected[j-gr-1]),(e['slug'],j,k,c['Dashboard'].cell(j,k).value,series_expected[j-gr-1])
                assert dash.cell(j,k).data_type=='f'
                chart_checks+=1
        with zipfile.ZipFile(p) as z: chart=ET.fromstring(z.read('xl/charts/chart1.xml'))
        ns={'c':'http://schemas.openxmlformats.org/drawingml/2006/chart'}
        series=chart.findall('.//c:ser',ns);assert len(series)==len(values)
        for se,expected_series in zip(series,values):
            points={int(x.attrib['idx']):float(x.find('c:v',ns).text) for x in se.findall('.//c:val/c:numRef/c:numCache/c:pt',ns)}
            want={idx:v for idx,v in enumerate(expected_series) if v is not None}
            assert points.keys()==want.keys(),(e['slug'],points,want)
            assert all(eq(points[idx],v) for idx,v in want.items()),(e['slug'],points,want)
            chart_checks+=len(expected_series)
        n=compare_engine(p,Path(args.recalculated_progress)) if args.recalculated_progress and e['slug']=='knitting-section-row-progress-reconcile' else 0
        out.append({'file':e['file'],'formulas':len(formulas),'validation_rules':len(tr.data_validations.dataValidation),'charts':1,'verified_demo_formula_cells':sum(map(len,cols.values())),'metrics':m,'native_google_sheets_import_tested_here':False,'independent_recalculated_formula_cells':n, 'chart_value_and_embedded_cache_checks':chart_checks})
        print('PASS',e['file'],m,sum(map(len,cols.values())),'demo cells',n,'engine formulas')
    (ROOT/'verification.json').write_text(json.dumps(out,indent=2)+'\n')
    print('Verified',len(out),'workbooks,',sum(x['verified_demo_formula_cells'] for x in out),'demo cells and',sum(len(x['metrics']) for x in out),'KPIs')
if __name__=='__main__':main()

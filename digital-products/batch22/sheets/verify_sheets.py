#!/usr/bin/env python3
"""Independent structural and known-result validation; optional engine recalc of pottery tile workbook."""
from pathlib import Path
from openpyxl import load_workbook
from openpyxl.formula import Tokenizer
import argparse, json, math, zipfile, hashlib, xml.etree.ElementTree as ET
ROOT=Path(__file__).resolve().parent
# Authored expected outcomes independent of builder and formula cache.
expected={
 'decorative-print-spool-usage-balance-reconcile':([11,4,2,5,5],{'V':['Usage balance matched','Usage balance matched','Balance mismatch','Held log affirmation','Held missing record ID','Held event time or outcome','Balance mismatch','Held observed key mismatch','Usage balance matched','Held usage exceeds opening','Usage balance matched'],'W':[1]*11,'X':[70,100,70,'','', '',10,'',0,'',10],'Y':[0,0,5,'','','',10,'',0,'',0]}),
 'decorative-print-batch-piece-outcome-reconcile':([9,1,1,1,6,7],{'O':['Valid outcome']*4+['Held missing record ID','Held observed key mismatch','Held duplicate logical key','Held duplicate logical key','Valid outcome','Held unknown outcome'],'P':['Accepted recorded','Rejected recorded','Not produced recorded','Held batch totals not reconciled','Held missing record ID','Held observed key mismatch','Held duplicate logical key','Held duplicate logical key','Held batch totals not reconciled','Held unknown outcome'],'Q':[1]*7+[0,1,1]}),
 'pottery-studio-piece-pickup-evidence':([9,1,1,1,6,7],{'O':['Collected recorded','Waiting recorded','Missing recorded','Held observed key mismatch','Held observed key mismatch','Held missing record ID','Held unknown pickup','Held missing observation evidence','Held duplicate logical key','Held duplicate logical key','Collected recorded'],'P':[1]*9+[0,'']}),
 'pottery-test-tile-record-identity-reconcile':([9,1,1,1,6,7],{'R':['Matched recorded','Mismatch recorded','Not recorded explicit','Held observed identity mismatch','Held observed identity mismatch','Held missing record ID','Held unknown outcome','Held duplicate logical key','Held duplicate logical key','Held missing observed appearance','Matched recorded'],'S':[1]*8+[0,1,'']}),
 'backup-snapshot-window-evidence-audit':([9,1,1,1,6,6],{'O':['Succeeded recorded','Failed recorded','Not run recorded','Held outside window','Held observed key mismatch','Held missing record ID','Held overlapping window','Held overlapping window','Held unknown outcome','Succeeded recorded'],'P':[1]*9+['']}),
 'backup-restore-sample-verification-coverage':([9,2,2,1,4,5],{'R':['Retrieved match','Retrieved match','Mismatch recorded','Not retrieved recorded','Held missing or invalid observed bytes','Held observed key mismatch','Held missing record ID','Held duplicate logical key','Held duplicate logical key','Mismatch recorded','Retrieved match'],'S':[1]*8+[0,1,'']})
}
charts={
 'decorative-print-spool-usage-balance-reconcile':(['Spool A','Spool B','Spool C'],[[1,2,1],[1,0,1],[2,2,1]]),
 'decorative-print-batch-piece-outcome-reconcile':(['Batch A','Batch B','Batch C','Batch D'],[[1,0,0,0],[1,0,0,0],[1,0,0,0],[0,2,2,2]]),
 'pottery-studio-piece-pickup-evidence':(['Studio A','Studio B','Studio C'],[[1,0,0],[1,0,0],[1,0,0],[0,3,3]]),
 'pottery-test-tile-record-identity-reconcile':(['Studio A','Studio B','Studio C'],[[1,0,0],[1,0,0],[1,0,0],[0,3,3]]),
 'backup-snapshot-window-evidence-audit':(['Data A','Data B','Data C'],[[1,0,0],[1,0,0],[1,0,0],[0,3,3]]),
 'backup-restore-sample-verification-coverage':(['Run A','Run B','Run C'],[[2,0,0],[1,0,1],[1,0,0],[0,3,1]])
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
    a=argparse.ArgumentParser();a.add_argument('--recalculated-tile');args=a.parse_args()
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
        series=chart.findall('.//c:ser',ns)
        plotted=values
        assert len(series)==len(plotted)
        assert chart.find('.//c:valAx/c:scaling/c:min',ns).attrib['val']=='0'
        with zipfile.ZipFile(p) as z: drawing=ET.fromstring(z.read('xl/drawings/drawing1.xml'))
        dn={'xdr':'http://schemas.openxmlformats.org/drawingml/2006/spreadsheetDrawing'}
        assert int(drawing.find('.//xdr:from/xdr:col',dn).text)>=2+len(values)
        assert int(drawing.find('.//xdr:to/xdr:col',dn).text)<=11
        assert chart.find('.//c:valAx/c:scaling/c:min',ns).attrib['val']=='0'
        for se,expected_series in zip(series,plotted):
            points={int(x.attrib['idx']):float(x.find('c:v',ns).text) for x in se.findall('.//c:val/c:numRef/c:numCache/c:pt',ns)}
            want={idx:v for idx,v in enumerate(expected_series) if v is not None}
            assert points.keys()==want.keys(),(e['slug'],points,want)
            assert all(eq(points[idx],v) for idx,v in want.items()),(e['slug'],points,want)
            chart_checks+=len(expected_series)
        n=compare_engine(p,Path(args.recalculated_tile)) if args.recalculated_tile and e['slug']=='pottery-test-tile-record-identity-reconcile' else 0
        out.append({'file':e['file'],'formulas':len(formulas),'validation_rules':len(tr.data_validations.dataValidation),'charts':1,'verified_demo_formula_cells':sum(map(len,cols.values())),'metrics':m,'native_google_sheets_import_tested_here':False,'independent_recalculated_formula_cells':n, 'chart_value_and_embedded_cache_checks':chart_checks})
        print('PASS',e['file'],m,sum(map(len,cols.values())),'demo cells',n,'engine formulas')
    (ROOT/'verification.json').write_text(json.dumps(out,indent=2)+'\n')
    print('Verified',len(out),'workbooks,',sum(x['verified_demo_formula_cells'] for x in out),'demo cells and',sum(len(x['metrics']) for x in out),'KPIs')
if __name__=='__main__':main()

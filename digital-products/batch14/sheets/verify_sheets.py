#!/usr/bin/env python3
"""Independent structural and known-result validation; optional engine recalc of settlement workbook."""
from pathlib import Path
from openpyxl import load_workbook
from openpyxl.formula import Tokenizer
import argparse, json, math, zipfile, xml.etree.ElementTree as ET
ROOT=Path(__file__).resolve().parent
# Authored expected outcomes independent of builder and formula cache.
expected={
 'trip-expense-explicit-share-reconcile':([11,2,9],{'N':['Shares matched','Shares matched','Held share total mismatch','Held duplicate participant','Held duplicate expense','Held duplicate expense','Held payer not in shares','Held invalid share','Held invalid paid amount','Held missing record ID','Held incomplete expense'],'O':[600,-200]+['']*9,'P':[-600,200]+['']*9,'Q':[0]+['']*10}),
 'trip-settlement-record-balance-reconcile':([12,3,2,7,0],{'K':['Opening valid']*3+['Transfer valid']*2+['Held self transfer','Held currency mismatch','Transfer valid','Held timestamp','Held repeated evidence','Held repeated evidence','Held missing record ID'],'L':['Opening accepted']*3+['Transfer recorded']*2+['Held transfer or roster']*7}),
 'book-edition-copy-identity-reconcile':([15,2,1,12],{'J':['9781234567890','9781234567890']+['']*9+['9781111111111','9781111111111','',''],'K':['Identity matched','Identity matched','Wishlist recorded','Held duplicate copy','Held duplicate copy','Held conflicting edition','Held conflicting edition','Held invalid ISBN format','Held unknown ownership','Held missing record ID','Held missing copy','Held conflicting edition','Held missing record ID','Held repeated evidence','Held repeated evidence']}),
 'book-series-volume-ownership-coverage':([8,1,7,.125,6],{'L':['Volume covered','Volume covered','Not owned recorded','Not owned recorded','Held edition/volume mismatch','Held reused copy','Held reused copy','Volume covered','Held unknown ownership','Held missing record ID','Held missing inventory key'],'M':[1,0,1,1,1,1,1,'',1,1,''],'N':['Covered key','Covered key','Uncovered key','Uncovered key','Uncovered key','Uncovered key','Uncovered key','','Uncovered key','Uncovered key','']}),
 'scan-page-order-completeness-reconcile':([7,1,1,5,5],{'J':['Page matched','Page matched','Order mismatch','Order mismatch','Page matched','Held duplicate source/position','Held duplicate source/position','Held wrong revision','Held invalid expected count','Held missing record ID'],'K':['Document order matched']*2+['Order mismatch document']*2+['Held document coverage']*6,'L':[1,0,1,0,1,1,0,1,1,1]}),
 'scan-index-field-evidence-comparison':([8,2,6,.25,7],{'L':['Field matched','Field matched','Field mismatch','Field matched','Held wrong revision','Held unknown capture state','Held duplicate field key','Held duplicate field key','Field mismatch','Held invalid baseline state','Held missing record ID','Held missing baseline key'],'M':[1,1,1,'',1,1,1,0,1,'',1,'']})
}
charts={
 'trip-expense-explicit-share-reconcile':(['USD','EUR','INR'],[[1,0,1],[5,3,1]]),
 'trip-settlement-record-balance-reconcile':(['P1','P2','P3','P4'],[[-600,400,200,None],[-300,200,100,None]]),
 'book-edition-copy-identity-reconcile':(['Hardback','Paperback','Digital','Other'],[[2,0,0,0],[0,1,0,0],[3,4,4,1]]),
 'book-series-volume-ownership-coverage':(['Series A','Series B','Series C','Series D'],[[.25,0,0,None]]),
 'scan-page-order-completeness-reconcile':(['Doc A','Doc B','Doc C','Doc D','Doc E','Doc F','Doc G'],[[2,0,1,0,0,0,0],[0,2,0,0,0,0,0],[0,0,0,2,1,1,1]]),
 'scan-index-field-evidence-comparison':(['Doc A','Doc B','Doc C','Doc D'],[[.5,0,0,None]])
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
    a=argparse.ArgumentParser();a.add_argument('--recalculated-settlement');args=a.parse_args()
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
        if e['slug']=='trip-expense-explicit-share-reconcile':
            for row in (6,7):
                assert sum(c['Tracker'].cell(row,j).value or 0 for j in (15,16,17))==0
            # Numeric zero is a real entered participant net; unused participant is blank.
            assert c['Tracker']['Q6'].value==0 and c['Tracker']['Q7'].value in ('',None)
        if e['slug']=='trip-settlement-record-balance-reconcile':
            assert sum(values[0][:3])==sum(values[1][:3])==0
        n=compare_engine(p,Path(args.recalculated_settlement)) if args.recalculated_settlement and e['slug']=='trip-settlement-record-balance-reconcile' else 0
        out.append({'file':e['file'],'formulas':len(formulas),'validation_rules':len(tr.data_validations.dataValidation),'charts':1,'verified_demo_formula_cells':sum(map(len,cols.values())),'metrics':m,'native_google_sheets_import_tested_here':False,'independent_recalculated_formula_cells':n, 'chart_value_and_embedded_cache_checks':chart_checks})
        print('PASS',e['file'],m,sum(map(len,cols.values())),'demo cells',n,'engine formulas')
    (ROOT/'verification.json').write_text(json.dumps(out,indent=2)+'\n')
    print('Verified',len(out),'workbooks,',sum(x['verified_demo_formula_cells'] for x in out),'demo cells and',sum(len(x['metrics']) for x in out),'KPIs')
if __name__=='__main__':main()

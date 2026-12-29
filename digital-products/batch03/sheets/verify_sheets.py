#!/usr/bin/env python3
"""Independent structural and known-result validation; optional engine recalc of a named workbook."""
from pathlib import Path
from openpyxl import load_workbook
from openpyxl.formula import Tokenizer
import argparse, json, math, zipfile, xml.etree.ElementTree as ET
from datetime import datetime
ROOT=Path(__file__).resolve().parent
# Authored expected outcomes independent of builder and formula cache.
expected={
 'wholesale-quantity-tier-landed-cost':([4,2215/300,440,0],{'G':[440,810,1495,2215],'H':[8.8,8.1,7.475,2215/300],'I':['Eligible']*4}),
 'returns-refunds-reconciliation':([105,80,30,0,5,0,0],{'F':[0,30,-5,0],'G':['Matched','Partial','Review excess','Matched'],'H':['Eligible']*4,'I':['']*4}),
 'event-session-capacity-check-in':([120,1,27,0,0],{'H':[32,25,45,18],'I':[31,22,45,22],'J':[9,3,15,-2],'K':['Eligible']*4,'L':['']*4,'M':['Within listed capacity']*3+['Over capacity']}),
 'recurring-maintenance-interval-register':([1,2,3,0,0],{'E':[datetime(2027,1,31),datetime(2027,1,20),datetime(2027,2,19),datetime(2027,2,6)],'F':[0,-11,19,6],'G':['Due within 7 days','Overdue','Later','Due within 7 days'],'H':['Eligible']*4,'I':['']*4}),
 'volunteer-shift-coverage-planner':([15,12,4,0,0],{'G':[2,0,0,2],'H':['Short','Covered','Extra coverage','Short'],'I':['Eligible']*4,'J':['']*4}),
 'digital-product-bundle-discount-scenarios':([4,180,.28,0],{'G':[.25,.28,.2,-.2],'H':[8,15,28,10],'I':[160,180,140,60],'J':['Eligible']*4}),
 'monthly-project-resource-capacity-forecast':([738,745,50,0,0],{'H':[192,270,96,180],'I':[12,-30,31,-20],'J':['Spare','Short','Spare','Short'],'K':['Eligible']*4,'L':['']*4})
}
charts={
 'wholesale-quantity-tier-landed-cost':(['Tier A','Tier B','Tier C','Tier D'],[[8.8,8.1,7.475,2215/300]]),
 'returns-refunds-reconciliation':(['Website','Marketplace','Direct','Other'],[[55,50,0,0],[60,20,0,0]]),
 'event-session-capacity-check-in':(['Workshop','Meetup','Talk','Other'],[[100,25,20,0],[76,22,22,0]]),
 'recurring-maintenance-interval-register':(['Overdue','Due within 7 days','Later','Held'],[[1,2,1,0]]),
 'volunteer-shift-coverage-planner':(['Welcome','Support','Setup','Other'],[[10,3,2,0],[9,3,0,0]]),
 'digital-product-bundle-discount-scenarios':(['Starter','Pro','Complete','Premium'],[[160,180,140,60]]),
 'monthly-project-resource-capacity-forecast':(['Design','Development','QA','Operations','Other'],[[192,450,96,0,0],[180,500,65,0,0]])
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
    a=argparse.ArgumentParser();a.add_argument('--recalculated-dir',help='Optional folder containing exact recalculated XLSX files');args=a.parse_args()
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
        n=compare_engine(p,Path(args.recalculated_dir)/p.name) if args.recalculated_dir and (Path(args.recalculated_dir)/p.name).exists() else 0
        out.append({'file':e['file'],'formulas':len(formulas),'validation_rules':len(tr.data_validations.dataValidation),'charts':1,'verified_demo_formula_cells':sum(map(len,cols.values())),'metrics':m,'native_google_sheets_import_tested_here':False,'independent_recalculated_formula_cells':n, 'chart_value_and_embedded_cache_checks':chart_checks})
        print('PASS',e['file'],m,sum(map(len,cols.values())),'demo cells',n,'engine formulas')
    (ROOT/'verification.json').write_text(json.dumps(out,indent=2)+'\n')
    print('Verified',len(out),'workbooks,',sum(x['verified_demo_formula_cells'] for x in out),'demo cells and',sum(len(x['metrics']) for x in out),'KPIs')
if __name__=='__main__':main()

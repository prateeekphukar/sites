#!/usr/bin/env python3
"""Independent structural and known-result validation; optional engine recalc of full-fill fuel workbook."""
from pathlib import Path
from openpyxl import load_workbook
from openpyxl.formula import Tokenizer
import argparse, json, math, zipfile, xml.etree.ElementTree as ET
ROOT=Path(__file__).resolve().parent
# Authored expected outcomes independent of builder and formula cache.
expected={
 'consignment-item-custody-state-reconcile':([12,4,1,7],{'W':['Custody evidenced']*4+['Held invalid transition','Held event chronology','Held duplicate item','Held duplicate item','Held missing record ID','Custody state mismatch','Held event chronology','Held stale authority revision'],'X':['Venue A','Venue B','Sold','O4','','','','','','Venue A','','']}),
 'consignment-sale-statement-line-coverage':([8,2,6,.25,7],{'V':['Sale line matched','Sale line matched','Amount mismatch','Held missing statement line','Held statement tuple mismatch','Held statement tuple mismatch','Held duplicate expected sale key','Held duplicate expected sale key','Held missing record ID','Held missing expected key'],'W':[0,0,-100]+['']*7,'X':[1,1,1,1,1,1,1,0,1,'']}),
 'sewing-fabric-piece-reservation-check':([11,2,2,2,6],{'W':['Reservation covered','Width exceeds available','Length exceeds available','Length and width exceed available','Reservation covered','Held reservation tuple mismatch','Held repeated reservation/evidence','Held repeated reservation/evidence','Held missing record ID','Held unknown reservations','Held reservation revision mismatch'],'X':[900,300,110,110,0]+['']*6,'Y':[100,200,-10,-10,100]+['']*6,'Z':[500,300,40,40,0]+['']*6}),
 'sewing-pattern-piece-cut-count-reconcile':([7,2,5,2/7,6,1],{'O':['Cut count matched','Count mismatch','Held missing cut record','Held pattern/view mismatch','Held duplicate piece key','Held duplicate piece key','Unexpected cut record','Held missing record ID','Cut count matched','Held missing piece key'],'P':[1,1,1,1,1,0,'',1,1,''],'Q':[0,-2,'','','','','','',0,'']}),
 'vehicle-trip-odometer-coverage-audit':([11,1,3,2,1,6],{'W':['Input valid']*6+['Held reversed/outside trip','Held reversed/outside trip','Held duplicate trip/evidence','Held duplicate trip/evidence','Held missing record ID','Held missing period key'],'X':[50,50,50,50,20,0]+['']*6,'Y':[50,45,50,30,0,0]+['']*6,'Z':[0,5,0,20,20,0]+['']*6,'AA':[0,0,5,5,0,0]+['']*6,'AB':['Coverage matched','Gap recorded','Overlap recorded','Gap and overlap recorded','Gap recorded','Zero distance recorded','Held reversed/outside trip','Held reversed/outside trip','Held duplicate trip/evidence','Held duplicate trip/evidence','Held missing record ID','Held missing period key'],'AC':[1]*11+['']}),
 'vehicle-full-fill-interval-fuel-evidence':([13,2,11,12],{'AG':['Interval evidenced','Interval evidenced','Held invalid/zero anchor distance','Held non-full anchors','Held fuel unit mismatch','Held partial outside anchors','Held invalid partial volume','Held unknown partial inventory','Held missing record ID','Held missing interval key','Held repeated fill/evidence','Held repeated fill/evidence','Held competing vehicle interval','Held competing vehicle interval'],'AH':[200,100]+['']*12,'AI':[20,4]+['']*12,'AJ':[10,4]+['']*12,'AK':[1]*9+['']+[1]*4})
}
charts={
 'consignment-item-custody-state-reconcile':(['Venue A','Venue B','Venue C','Venue D'],[[2,2,0,0],[1,0,0,0],[2,1,4,0]]),
 'consignment-sale-statement-line-coverage':(['USD','EUR','INR'],[[.5,0,0]]),
 'sewing-fabric-piece-reservation-check':(['mm','cm'],[[1500,300],[1200,220]]),
 'sewing-pattern-piece-cut-count-reconcile':(['View A','View B','View C','View D'],[[.25,0,1,None]]),
 'vehicle-trip-odometer-coverage-audit':(['km','mi'],[[25,20],[10,0]]),
 'vehicle-full-fill-interval-fuel-evidence':(['km / L','mi / gal','km / gal','mi / L'],[[10,4,None,None]])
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
    a=argparse.ArgumentParser();a.add_argument('--recalculated-fuel');args=a.parse_args()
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
        n=compare_engine(p,Path(args.recalculated_fuel)) if args.recalculated_fuel and e['slug']=='vehicle-full-fill-interval-fuel-evidence' else 0
        out.append({'file':e['file'],'formulas':len(formulas),'validation_rules':len(tr.data_validations.dataValidation),'charts':1,'verified_demo_formula_cells':sum(map(len,cols.values())),'metrics':m,'native_google_sheets_import_tested_here':False,'independent_recalculated_formula_cells':n, 'chart_value_and_embedded_cache_checks':chart_checks})
        print('PASS',e['file'],m,sum(map(len,cols.values())),'demo cells',n,'engine formulas')
    (ROOT/'verification.json').write_text(json.dumps(out,indent=2)+'\n')
    print('Verified',len(out),'workbooks,',sum(x['verified_demo_formula_cells'] for x in out),'demo cells and',sum(len(x['metrics']) for x in out),'KPIs')
if __name__=='__main__':main()

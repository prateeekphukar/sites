#!/usr/bin/env python3
"""Independent structural and known-result validation; optional engine recalc of allocation and entitlement workbooks."""
from pathlib import Path
from openpyxl import load_workbook
from openpyxl.formula import Tokenizer
import argparse, json, math, zipfile, xml.etree.ElementTree as ET
ROOT=Path(__file__).resolve().parent
# Authored expected outcomes independent of builder and formula cache.
expected={
 'event-seating-pair-constraint-audit':([11,2,2,7],{'N':['Constraint satisfied','Constraint satisfied','Constraint violated','Constraint violated','Held attendance unresolved','Held wrong roster revision','Held repeated pair','Held repeated pair','Held self pair','Held missing record ID','Held missing pair facts']}),
 'event-confirmed-meal-count-reconcile':([3,4,4,0,4],{'I':['Guest confirmed']*3+['Declined recorded','Held unknown meal choice','Held duplicate guest','Held duplicate guest','Held wrong revision','Order valid','Order valid','Held missing record ID','Held invalid order quantity'],'J':['']*8+['Held unresolved guest roster','Held unresolved guest roster','Held order evidence','Held order evidence'],'K':['']*8+[1,1,1,1]}),
 'peer-review-pair-allocation-coverage':([3,3,7,2,1,1,1,1],{'L':['Roster valid']*3+['Roster excluded','Held missing record ID']+['Pair input valid']*3+['Held self pair']+['Pair input valid']*3+['Held wrong revision','Held duplicate ordered pair','Held missing record ID'],'M':['Roster accepted']*3+['Roster excluded','Held roster']+['Pair accepted']*3+['Held pair']*7,'N':[2,1,0]+['']*12,'O':[1,1,1]+['']*12,'P':['Quota matched','Quota matched','Quota under/over']+['']*12,'Q':[0,0,1]+['']*12,'R':[0,0,1]+['']*12,'S':[0,0,0]+['']*12,'T':[0,0,0]+['']*12}),
 'peer-review-assignment-submission-reconcile':([7,1,6,1/7,1,7],{'M':['Review received','Missing receipt','Held wrong pair/revision','Held after cutoff','Held duplicate required pair','Held duplicate required pair','Review received','Held unverified receipt','Held missing record ID','Held incomplete pair key'],'N':[1,1,1,1,1,0,'',1,1,'']}),
 'software-named-seat-entitlement-audit':([4,4,5,1,2],{'K':['Plan valid','Plan valid','Plan valid','Held missing record ID','Plan valid','Seat valid','Seat valid','Seat valid','Held pending/unknown state','Held duplicate active user','Held duplicate active user','Seat valid','Seat valid','Seat valid','Seat valid'],'L':['Plan over allowance','Held unresolved seat records','Plan balanced','Held plan evidence','Plan under allowance','Active accepted','Active accepted','Active accepted','Held seat','Held seat','Held seat','Inactive accepted','Held seat','Active accepted','Held seat'],'M':[2,1,0,'',1]+['']*10,'N':[-1,'',0,'',2]+['']*10}),
 'software-seat-release-evidence-reconcile':([8,1,7,.125,9],{'O':['Release evidenced','Held pending release','Held contrary active record','Held release key mismatch','Held outside release window','Held outside release window','Held duplicate release requirement','Held duplicate release requirement','Held missing record ID','Held incomplete requirement'],'P':[1,1,1,1,1,1,1,0,1,'']})
}
charts={
 'event-seating-pair-constraint-audit':(['Together','Apart'],[[1,1],[1,1],[4,3]]),
 'event-confirmed-meal-count-reconcile':(['Option A','Option B','Option C','Option D'],[[2,1,0,0],[2,0,None,None]]),
 'peer-review-pair-allocation-coverage':(['P1','P2','P3','P4','P5'],[[2,1,0,None,None],[1,1,1,None,None]]),
 'peer-review-assignment-submission-reconcile':(['Round A','Round B','Round C','Round D'],[[.25,0,0,None]]),
 'software-named-seat-entitlement-audit':(['Plan A','Plan B','Plan C','Plan D','Plan E','Plan F'],[[1,3,0,None,3,None],[2,1,0,None,1,None]]),
 'software-seat-release-evidence-reconcile':(['Plan A','Plan B','Plan C','Plan D'],[[.25,0,0,None]])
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
    a=argparse.ArgumentParser();a.add_argument('--recalculated-allocation');a.add_argument('--recalculated-seats');args=a.parse_args()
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
        n=0
        if args.recalculated_allocation and e['slug']=='peer-review-pair-allocation-coverage':
            n=compare_engine(p,Path(args.recalculated_allocation))
        if args.recalculated_seats and e['slug']=='software-named-seat-entitlement-audit':
            n=compare_engine(p,Path(args.recalculated_seats))
        out.append({'file':e['file'],'formulas':len(formulas),'validation_rules':len(tr.data_validations.dataValidation),'charts':1,'verified_demo_formula_cells':sum(map(len,cols.values())),'metrics':m,'native_google_sheets_import_tested_here':False,'independent_recalculated_formula_cells':n, 'chart_value_and_embedded_cache_checks':chart_checks})
        print('PASS',e['file'],m,sum(map(len,cols.values())),'demo cells',n,'engine formulas')
    (ROOT/'verification.json').write_text(json.dumps(out,indent=2)+'\n')
    print('Verified',len(out),'workbooks,',sum(x['verified_demo_formula_cells'] for x in out),'demo cells and',sum(len(x['metrics']) for x in out),'KPIs')
if __name__=='__main__':main()

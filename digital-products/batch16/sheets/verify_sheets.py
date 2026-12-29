#!/usr/bin/env python3
"""Independent structural and known-result validation; optional engine recalc of offer/receipt workbook."""
from pathlib import Path
from openpyxl import load_workbook
from openpyxl.formula import Tokenizer
import argparse, json, math, zipfile, xml.etree.ElementTree as ET
ROOT=Path(__file__).resolve().parent
# Authored expected outcomes independent of builder and formula cache.
expected={
 'household-part-reference-evidence-match':([10,2,8],{'L':['Reference matched','Reference matched','Held model/reference mismatch','Held model/reference mismatch','Held part alias mismatch','Held duplicate reference key','Held duplicate reference key','Held missing reference evidence','Held missing record ID','Held missing proposed record']}),
 'household-service-visit-task-record-reconcile':([7,1,6,1/7,7],{'O':['Task evidenced','Held unknown completion','Held observed key mismatch','Held after cutoff','Held duplicate task key','Held duplicate task key','Task evidenced','Not completed recorded','Held missing record ID','Held missing task key'],'P':[1,1,1,1,1,0,'',1,1,'']}),
 'in-kind-offer-receipt-quantity-reconcile':([10,1,2,7],{'Z':['Receipt matched','Partial receipt','Held receipt overage','Held receipt tuple mismatch','Held unconfirmed receipt','Held repeated receipt/evidence','Held repeated receipt/evidence','Held receipt timestamp','Held missing record ID','No receipt recorded'],'AA':[10,3]+['']*7+[0],'AB':[0,7]+['']*7+[5]}),
 'in-kind-purpose-disposition-evidence-reconcile':([10,1,2,7],{'AG':['Purpose closed','Purpose outstanding','Purpose outstanding','Held destination not permitted','Held disposition tuple mismatch','Held disposition overdraw','Held unknown disposition','Held missing record ID','Held repeated event/evidence','Held repeated event/evidence'],'AH':[10,3,0]+['']*7,'AI':[0,5,5]+['']*7}),
 'utility-bill-period-coverage-audit':([10,1,3,2,6,48,10],{'W':['Input valid']*5+['Held bill tuple mismatch','Held invalid bill interval','Held duplicate bill/evidence','Held duplicate bill/evidence','Held missing record ID','Held missing boundary key'],'X':[31]*5+['']*6,'Y':[31,26,31,19,0]+['']*6,'Z':[0,5,0,12,31]+['']*6,'AA':[0,0,5,5,0]+['']*6,'AB':['Period complete','Gap recorded','Overlap recorded','Gap and overlap recorded','Gap recorded','Held bill tuple mismatch','Held invalid bill interval','Held duplicate bill/evidence','Held duplicate bill/evidence','Held missing record ID','Held missing boundary key'],'AC':[1]*10+['']}),
 'utility-bill-line-total-evidence-reconcile':([6,2,1,3,9,4,1,0],{'R':['Header valid','Line valid','Line valid','Header valid','Line valid','Line valid','Header valid','Line valid','Held missing record ID','Held missing record ID','Line valid','Header valid','Line valid','Header valid','Held duplicate component key','Held duplicate component key','Held record type'],'S':['Statement reconciled','Line matched','Line matched','Statement total mismatch','Line matched','Line matched','Held incomplete line set','Line matched','Held line','Held statement header','Held line','Statement reconciled','Line matched','Held incomplete line set','Held line','Held line','Held unclassified row'],'T':[0,'','',-100,'','','','','','','',0,'','','','',''],'U':[1,'','',1,'','',1,'','',1,'',1,'',1,'','',''],'V':['',1,1,'',1,1,'',1,1,'',1,'',1,'',1,0,'']})
}
charts={
 'household-part-reference-evidence-match':(['Desk accessories','Label holders','Storage inserts','Other'],[[1,1,0,0],[2,2,3,1]]),
 'household-service-visit-task-record-reconcile':(['Visit A','Visit B','Visit C','Visit D'],[[.25,0,0,None]]),
 'in-kind-offer-receipt-quantity-reconcile':(['book','piece','box'],[[10,10,5],[10,3,0]]),
 'in-kind-purpose-disposition-evidence-reconcile':(['book','piece','box','set'],[[10,8,5,None],[10,3,0,None]]),
 'utility-bill-period-coverage-audit':(['Unit A','Unit B','Unit C','Unit D'],[[5,12,31,None],[0,10,0,None]]),
 'utility-bill-line-total-evidence-reconcile':(['USD','EUR','INR','Other'],[[1,0,1,0],[0,1,0,0],[2,0,1,0]])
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
    a=argparse.ArgumentParser();a.add_argument('--recalculated-offer');args=a.parse_args()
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
        n=compare_engine(p,Path(args.recalculated_offer)) if args.recalculated_offer and e['slug']=='in-kind-offer-receipt-quantity-reconcile' else 0
        out.append({'file':e['file'],'formulas':len(formulas),'validation_rules':len(tr.data_validations.dataValidation),'charts':1,'verified_demo_formula_cells':sum(map(len,cols.values())),'metrics':m,'native_google_sheets_import_tested_here':False,'independent_recalculated_formula_cells':n, 'chart_value_and_embedded_cache_checks':chart_checks})
        print('PASS',e['file'],m,sum(map(len,cols.values())),'demo cells',n,'engine formulas')
    (ROOT/'verification.json').write_text(json.dumps(out,indent=2)+'\n')
    print('Verified',len(out),'workbooks,',sum(x['verified_demo_formula_cells'] for x in out),'demo cells and',sum(len(x['metrics']) for x in out),'KPIs')
if __name__=='__main__':main()

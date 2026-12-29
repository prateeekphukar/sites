#!/usr/bin/env python3
"""Independent structural and known-result validation; optional engine recalc of linen state workbook."""
from pathlib import Path
from openpyxl import load_workbook
from openpyxl.formula import Tokenizer
import argparse, json, math, zipfile, hashlib, xml.etree.ElementTree as ET
ROOT=Path(__file__).resolve().parent
# Authored expected outcomes independent of builder and formula cache.
expected={
 'catalog-channel-variant-key-crosswalk':([9,3,6,9,1,1],{'S':['Mapping matched','Mapping matched','Mapping matched','Held competing external variant','Held competing external variant','Held observed key/revision mismatch','Held stale/after-cutoff evidence','Held missing observation','Held missing record ID','Held unexpected channel key','Held unclassified role','Held missing expected key'],'T':[1]*9+['','','']}),
 'catalog-channel-price-snapshot-reconcile':([8,2,1,5,7],{'V':['Price matched','Price matched','Amount mismatch','Held stale/after-cutoff snapshot','Held observed key/basis mismatch','Held observed key/basis mismatch','Held duplicate expected price key','Held duplicate expected price key','Held missing record ID','Held missing expected key'],'W':[0,0,-100]+['']*7,'X':[1,1,1,1,1,1,1,0,1,'']}),
 'rental-turnover-window-task-time-evidence':([9,3,6,6,1,7,2],{'R':['Input valid']*4+['Held invalid/outside interval','Held observed key mismatch','Held missing record ID','Input valid','Held missing observation','Held missing task key'],'S':['Task evidenced','Task evidenced','Held shared-resource overlap','Held shared-resource overlap','Held invalid/outside interval','Held observed key mismatch','Held missing record ID','Task evidenced','Held missing observation','Held missing task key'],'T':['Complete task evidence']*2+['Held incomplete turnover']*8,'U':[1]*9+[''],'V':[1,0,1,0,1,1,1,1,0,0]}),
 'rental-linen-state-count-reconcile':([8,2,1,5,7],{'V':['Count matched','Count mismatch','Count matched','Held missing bucket evidence','Held duplicate snapshot key','Held duplicate snapshot key','Held observed snapshot mismatch','Held missing record ID','Held repeated bucket evidence','Held missing snapshot key'],'W':[10,7,0]+['']*7,'X':[0,-1,0]+['']*7,'Y':[1,1,1,1,1,0,1,1,1,'']}),
 'newsletter-issue-block-order-evidence':([7,2,5,2,8,1],{'P':['Block matched','Block matched','Held observed role/order mismatch','Optional absent recorded','Held observed key/revision mismatch','Held duplicate expected block','Held duplicate expected block','Excluded absent recorded','Held missing record ID','Held unknown block evidence','Held unexpected block','Held unclassified role'],'Q':[1,1,1,'',1,1,0,'',1,1,'','']}),
 'newsletter-link-slot-destination-reconcile':([7,2,5,2/7,2,8,1],{'P':['Link matched','Held target/purpose mismatch','No-link state matched','Held observed key/revision mismatch','Held duplicate slot key','Held duplicate slot key','Optional link absent','Held missing record ID','Held unknown link evidence','Link matched','Held unexpected link slot','Held unclassified role'],'Q':[1,1,'',1,1,0,'',1,1,1,'','']})
}
charts={
 'catalog-channel-variant-key-crosswalk':(['Channel A','Channel B','Channel C','Channel D'],[[2,1,0,0],[2,2,2,0]]),
 'catalog-channel-price-snapshot-reconcile':(['USD','EUR','INR','Other'],[[2,0,0,0],[0,1,0,0],[2,1,2,0]]),
 'rental-turnover-window-task-time-evidence':(['Turn A','Turn B','Turn C','Turn D','Turn E','Turn F'],[[2,0,0,0,0,1],[0,2,1,1,1,1]]),
 'rental-linen-state-count-reconcile':(['piece','set','bundle'],[[6,0,None],[5,0,None],[5,0,None],[1,0,None]]),
 'newsletter-issue-block-order-evidence':(['Issue A','Issue B','Issue C','Issue D'],[[2,0,0,0],[1,2,2,0]]),
 'newsletter-link-slot-destination-reconcile':(['Issue A','Issue B','Issue C','Issue D'],[[.5,0,1/3,None]])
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
    a=argparse.ArgumentParser();a.add_argument('--recalculated-linen');a.add_argument('--prior-linen-source',help='Prior source only for chart-layout correction; proves calculation/cache XML identical before reusing earlier engine output.');args=a.parse_args()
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
        assert chart.find('.//c:valAx/c:scaling/c:min',ns).attrib['val']=='0'
        for se,expected_series in zip(series,values):
            points={int(x.attrib['idx']):float(x.find('c:v',ns).text) for x in se.findall('.//c:val/c:numRef/c:numCache/c:pt',ns)}
            want={idx:v for idx,v in enumerate(expected_series) if v is not None}
            assert points.keys()==want.keys(),(e['slug'],points,want)
            assert all(eq(points[idx],v) for idx,v in want.items()),(e['slug'],points,want)
            chart_checks+=len(expected_series)
        prior_proof=None
        if e['slug']=='rental-linen-state-count-reconcile':
            drawing_ns={'xdr':'http://schemas.openxmlformats.org/drawingml/2006/spreadsheetDrawing'}
            with zipfile.ZipFile(p) as final:
                drawing=ET.fromstring(final.read('xl/drawings/drawing1.xml'))
            assert drawing.find('.//xdr:from/xdr:col',drawing_ns).text=='6'
            assert int(drawing.find('.//xdr:to/xdr:col',drawing_ns).text)<=11
            if args.prior_linen_source:
                assert args.recalculated_linen
                previous=Path(args.prior_linen_source)
                with zipfile.ZipFile(previous) as a,zipfile.ZipFile(p) as b:
                    assert a.namelist()==b.namelist()
                    changed=[name for name in a.namelist() if a.read(name)!=b.read(name)]
                    assert set(changed)<= {'xl/drawings/drawing1.xml','docProps/core.xml'} and 'xl/drawings/drawing1.xml' in changed
                prior_proof={'prior_source_sha256':hashlib.sha256(previous.read_bytes()).hexdigest(),
                             'current_source_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),
                             'changed_archive_members':changed,
                             'recalculated_formula_cells_basis':'Earlier exact-source engine result; calculation and chart/cache XML byte-identical after anchor-only layout change'}
        n=compare_engine(p,Path(args.recalculated_linen)) if args.recalculated_linen and e['slug']=='rental-linen-state-count-reconcile' else 0
        out.append({'file':e['file'],'formulas':len(formulas),'validation_rules':len(tr.data_validations.dataValidation),'charts':1,'verified_demo_formula_cells':sum(map(len,cols.values())),'metrics':m,'native_google_sheets_import_tested_here':False,'independent_recalculated_formula_cells':n, 'chart_value_and_embedded_cache_checks':chart_checks})
        if prior_proof:out[-1]['unchanged_formula_engine_proof_after_chart_layout_correction']=prior_proof
        print('PASS',e['file'],m,sum(map(len,cols.values())),'demo cells',n,'engine formulas')
    (ROOT/'verification.json').write_text(json.dumps(out,indent=2)+'\n')
    print('Verified',len(out),'workbooks,',sum(x['verified_demo_formula_cells'] for x in out),'demo cells and',sum(len(x['metrics']) for x in out),'KPIs')
if __name__=='__main__':main()

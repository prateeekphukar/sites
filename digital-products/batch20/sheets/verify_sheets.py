#!/usr/bin/env python3
"""Independent structural and known-result validation; optional engine recalc of linen state workbook."""
from pathlib import Path
from openpyxl import load_workbook
from openpyxl.formula import Tokenizer
import argparse, json, math, zipfile, hashlib, xml.etree.ElementTree as ET
ROOT=Path(__file__).resolve().parent
# Authored expected outcomes independent of builder and formula cache.
expected={
 'workout-planned-set-record-coverage':([8,2,1,5,8,1],{'Q':['Set evidenced','Set evidenced','Skipped evidenced','Held missing/unknown set','Held observed key/revision mismatch','Held duplicate expected set key','Held duplicate expected set key','Set evidenced','Held missing record ID','Held contradictory skipped reps','Held unexpected set','Held unclassified set role'],'R':[1,1,1,1,1,1,0,'',1,1,'','']}),
 'workout-external-load-volume-reconcile':([6,2,1,3,9,4,1,0],{'U':['Total valid','Set valid','Set valid','Total valid','Set valid','Set valid','Total valid','Set valid','Held missing record ID','Held missing record ID','Set valid','Total valid','Set valid','Total valid','Held duplicate set key','Held duplicate set key','Held record type'],'V':['Total matched','Set matched','Set matched','Volume mismatch','Set matched','Set matched','Held incomplete set inventory','Set matched','Held set','Held total header','Held set','Total matched','Set matched','Held incomplete set inventory','Held set','Held set','Held unclassified row'],'W':[50,'','',35,'','','','','','','',0,'','','','',''],'X':[0,'','',-5,'','','','','','','',0,'','','','',''],'Y':[1,'','',1,'','',1,'','',1,'',1,'',1,'','',''],'Z':['',1,1,'',1,1,'',1,1,'',1,'',1,'',1,0,''],'AA':['',50,0,'',35,0,'',20,'','',10,'',0,'','','','']}),
 'travel-booking-revision-field-reconcile':([9,3,6,8,1],{'AB':[854784000,854791200,'',854791200,854791200,854791200,854791200,854791200,854791200,'',''],'AC':[854791200,854798400,'',854798400,854798400,854798400,854798400,854798400,854798400,'',''],'AD':[854784000,854791200,'',854791200,854791200,854789400,854791200,854791200,'','',''],'AE':[854791200,854798400,'',854798400,854798400,854798400,854798400,854798400,'','',''],'AF':['Booking matched','Booking matched','Booking matched','Held observed status/metadata mismatch','Held observed key/revision mismatch','Held normalized instant mismatch','Held stale/after-cutoff observation','Held missing record ID','Held missing booking key','Held duplicate booking key','Held duplicate booking key'],'AG':[1,1,1,1,1,1,1,1,'',1,0]}),
 'travel-accommodation-night-coverage-audit':([10,1,2,1,1,7],{'AA':['Input valid']*5+['Held unconfirmed lodging','Held reversed/outside lodging','Held missing record ID','Held missing lodging key','Held duplicate lodging evidence','Held duplicate lodging evidence'],'AB':[5,5,5,5,0]+['']*6,'AC':[5,4,5,0,0]+['']*6,'AD':[0,1,0,5,0]+['']*6,'AE':[0,0,1,0,0]+['']*6,'AF':['Coverage matched','Gap recorded','Held overlapping lodging evidence','Gap recorded','Zero-night period recorded','Held unconfirmed lodging','Held reversed/outside lodging','Held missing record ID','Held missing lodging key','Held duplicate lodging evidence','Held duplicate lodging evidence'],'AG':[1]*8+['',1,1]}),
 'wardrobe-outfit-item-availability-audit':([9,1,3,5,7,1],{'Q':['Available recorded','Laundry recorded','Repair recorded','Held observation date mismatch','Held observed key/revision mismatch','Held duplicate required item key','Held duplicate required item key','Available recorded','Held missing record ID','Unavailable recorded','Held unclassified role','Held unknown availability'],'R':[1,1,1,1,1,1,0,'',1,1,'',1]}),
 'wardrobe-item-wear-day-count-reconcile':([10,2,1,7,8],{'Z':['Wear count matched','Wear count matched','Wear count mismatch','Held duplicate wear day','Held observed item/revision mismatch','Held event outside date range','Held unknown completeness','Held missing record ID','Held repeated event/evidence','Held repeated event/evidence','Held missing item key'],'AA':[2,0,1]+['']*8,'AB':[7,0,9]+['']*8,'AC':[0,0,-1]+['']*8,'AD':[1]*10+['']})
}
charts={
 'workout-planned-set-record-coverage':(['Category A','Category B','Category C','Category D'],[[2,0,0,0],[1,0,0,0],[0,3,2,0]]),
 'workout-external-load-volume-reconcile':(['kg','lb','Other'],[[2,0,0],[0,1,0],[2,1,0]]),
 'travel-booking-revision-field-reconcile':(['Transport','Lodging','Other','Untimed'],[[1,1,0,1],[3,1,1,1]]),
 'travel-accommodation-night-coverage-audit':(['Trip A','Trip B','Trip C','Trip D','Trip E','Trip F','Trip G'],[[0,1,0,5,0,None,None],[0,0,1,0,0,None,None]]),
 'wardrobe-outfit-item-availability-audit':(['Clothing A','Clothing B','Accessory','Other'],[[1,0,0,0],[0,2,1,0],[2,1,1,1]]),
 'wardrobe-item-wear-day-count-reconcile':(['Clothing A','Clothing B','Accessory','Other'],[[5,8,None,None],[7,9,None,None],[7,10,None,None]])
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
    a=argparse.ArgumentParser();a.add_argument('--recalculated-load');args=a.parse_args()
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
        with zipfile.ZipFile(p) as z: drawing=ET.fromstring(z.read('xl/drawings/drawing1.xml'))
        dn={'xdr':'http://schemas.openxmlformats.org/drawingml/2006/spreadsheetDrawing'}
        assert int(drawing.find('.//xdr:from/xdr:col',dn).text)>=2+len(values)
        assert int(drawing.find('.//xdr:to/xdr:col',dn).text)<=11
        assert chart.find('.//c:valAx/c:scaling/c:min',ns).attrib['val']=='0'
        for se,expected_series in zip(series,values):
            points={int(x.attrib['idx']):float(x.find('c:v',ns).text) for x in se.findall('.//c:val/c:numRef/c:numCache/c:pt',ns)}
            want={idx:v for idx,v in enumerate(expected_series) if v is not None}
            assert points.keys()==want.keys(),(e['slug'],points,want)
            assert all(eq(points[idx],v) for idx,v in want.items()),(e['slug'],points,want)
            chart_checks+=len(expected_series)
        n=compare_engine(p,Path(args.recalculated_load)) if args.recalculated_load and e['slug']=='workout-external-load-volume-reconcile' else 0
        out.append({'file':e['file'],'formulas':len(formulas),'validation_rules':len(tr.data_validations.dataValidation),'charts':1,'verified_demo_formula_cells':sum(map(len,cols.values())),'metrics':m,'native_google_sheets_import_tested_here':False,'independent_recalculated_formula_cells':n, 'chart_value_and_embedded_cache_checks':chart_checks})
        print('PASS',e['file'],m,sum(map(len,cols.values())),'demo cells',n,'engine formulas')
    (ROOT/'verification.json').write_text(json.dumps(out,indent=2)+'\n')
    print('Verified',len(out),'workbooks,',sum(x['verified_demo_formula_cells'] for x in out),'demo cells and',sum(len(x['metrics']) for x in out),'KPIs')
if __name__=='__main__':main()

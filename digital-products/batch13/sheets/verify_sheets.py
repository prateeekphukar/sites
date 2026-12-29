#!/usr/bin/env python3
"""Independent structural and known-result validation; optional engine recalc of trim/bleed workbook."""
from pathlib import Path
from openpyxl import load_workbook
from openpyxl.formula import Tokenizer
import argparse, json, math, zipfile, xml.etree.ElementTree as ET
ROOT=Path(__file__).resolve().parent
# Authored expected outcomes independent of builder and formula cache.
expected={
 'product-photo-shot-variant-coverage':([9,2,7,2/9,1],{'Q':['Capture matched','Missing capture','Held capture version or key mismatch','Held duplicate shot key','Held duplicate shot key','Held reused asset alias','Held reused asset alias','Capture matched','Held unknown capture state','Capture matched','Held incomplete shot inventory','Held missing record ID'],'R':[1,1,1,1,0,1,1,'',1,1,'',1]}),
 'photo-selected-export-variant-reconcile':([10,2,8,.2,1],{'R':['Export matched','Missing export','Held source/version or key mismatch','Dimension mismatch','Format mismatch','Held duplicate rendition key','Held duplicate rendition key','Unexpected export','Export matched','Held reused export ID','Held reused export ID','Held missing record ID'],'S':[1,1,1,1,1,1,0,'',1,1,1,1]}),
 'subtitle-cue-interval-conflict-audit':([14,6,3,2,9,2],{'I':['Interval valid']*6+['Held invalid interval','Held out of bounds','Held invalid interval','Held duplicate cue key','Held duplicate cue key','Held inconsistent media max','Held inconsistent media max','Held missing record ID'],'J':[5000,1000,1000,1000,5000,1000,'','','','','','','',''],'K':[2,1,1,0,0,0,'','','','','','','',''],'L':['Overlap recorded','Overlap recorded','Overlap recorded','No overlap recorded','No overlap recorded','Held track incomplete','Held invalid interval','Held out of bounds','Held invalid interval','Held duplicate cue key','Held duplicate cue key','Held inconsistent media max','Held inconsistent media max','Held missing record ID']}),
 'subtitle-localization-cue-mapping-coverage':([9,2,7,2/9,1],{'O':['Mapping matched','Missing mapping','Held wrong mapping version or key','Held target cue reused','Held target cue reused','Held duplicate source cue','Held duplicate source cue','Orphan target cue','Mapping matched','Mapping matched','Held missing human mapping evidence','Held missing record ID'],'P':[1,1,1,1,1,1,0,'','',1,1,1]}),
 'print-raster-effective-density-check':([11,4,2,2,7],{'M':[300,250,300,300,'','','','','','',''],'N':[300,250,300,150,'','','','','','',''],'O':[300,250,300,150,'','','','','','',''],'P':['Density threshold met','Below threshold','Density threshold met','Below threshold','Held invalid placed size','Held version mismatch','Held invalid pixel size','Held unsupported placed unit','Held invalid threshold','Held duplicate placement ID','Held duplicate placement ID']}),
 'print-page-trim-bleed-margin-reconcile':([11,4,2,2,7],{
 'W':[100,100,4.005,99]+['']*7,'X':[200,200,6,200]+['']*7,
 'Y':[3,2,.125,3]+['']*7,'Z':[3,3,.125,3]+['']*7,'AA':[3,3,.125,3]+['']*7,'AB':[3,4,.125,3]+['']*7,
 'AC':[0,1,0,0]+['']*7,'AD':[0,1,0,0]+['']*7,'AE':[0,0,0,0]+['']*7,'AF':[0,1,0,0]+['']*7,
 'AG':['Trim and bleed matched','Bleed deficit','Trim and bleed matched','Trim mismatch','Held bleed containment','Held reversed bounds','Held version mismatch','Held unit mismatch','Held duplicate page','Held duplicate page','Held missing/invalid bounds']})
}
charts={
 'product-photo-shot-variant-coverage':(['Front','Back','Detail','Other'],[[1/4,0,1/3,None]]),
 'photo-selected-export-variant-reconcile':(['JPEG','PNG','WEBP','TIFF'],[[1/6,0,0,1]]),
 'subtitle-cue-interval-conflict-audit':(['Track A','Track B','Track C','Track D'],[[2,0,0,0],[3,0,0,0],[0,2,4,3]]),
 'subtitle-localization-cue-mapping-coverage':(['Track A','Track B','Track C','Track D'],[[1/3,0,0,1/3]]),
 'print-raster-effective-density-check':(['in','mm'],[[850/3,300],[700/3,300]]),
 'print-page-trim-bleed-margin-reconcile':(['Left','Right','Top','Bottom'],[[1,1,0,1]])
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
    a=argparse.ArgumentParser();a.add_argument('--recalculated-bleed');args=a.parse_args()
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
        n=compare_engine(p,Path(args.recalculated_bleed)) if args.recalculated_bleed and e['slug']=='print-page-trim-bleed-margin-reconcile' else 0
        out.append({'file':e['file'],'formulas':len(formulas),'validation_rules':len(tr.data_validations.dataValidation),'charts':1,'verified_demo_formula_cells':sum(map(len,cols.values())),'metrics':m,'native_google_sheets_import_tested_here':False,'independent_recalculated_formula_cells':n, 'chart_value_and_embedded_cache_checks':chart_checks})
        print('PASS',e['file'],m,sum(map(len,cols.values())),'demo cells',n,'engine formulas')
    (ROOT/'verification.json').write_text(json.dumps(out,indent=2)+'\n')
    print('Verified',len(out),'workbooks,',sum(x['verified_demo_formula_cells'] for x in out),'demo cells and',sum(len(x['metrics']) for x in out),'KPIs')
if __name__=='__main__':main()

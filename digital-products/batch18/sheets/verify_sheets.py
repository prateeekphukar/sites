#!/usr/bin/env python3
"""Independent structural and known-result validation; optional engine recalc of running-order workbook."""
from pathlib import Path
from openpyxl import load_workbook
from openpyxl.formula import Tokenizer
import argparse, json, math, zipfile, hashlib, xml.etree.ElementTree as ET
ROOT=Path(__file__).resolve().parent
# Authored expected outcomes independent of builder and formula cache.
expected={
 'music-practice-tempo-condition-evidence':([10,2,2,6],{'R':['Target met','Target not met','Target not met','Target met','Held observed tuple mismatch','Held observed tuple mismatch','Held invalid tempo/quality/minutes','Held invalid tempo/quality/minutes','Held missing record ID','Held repeated attempt evidence'],'S':[5,-5,5,0]+['']*6}),
 'music-recital-running-order-duration-audit':([7,3,1,4,4,1],{'R':['Input valid','Input valid','Input valid','Held missing observed slot','Held duplicate slot key','Held duplicate slot key','Held missing record ID','Input valid'],'S':['Slot matched','Slot duration difference','Slot matched','Held missing observed slot','Held duplicate slot key','Held duplicate slot key','Held missing record ID','Slot matched'],'T':['Comparable complete']*2+['Held incomplete order']*6,'U':[1,1,1,1,1,0,1,1],'V':[1,0,1,0,1,0,1,0],'W':[-70]+['']*7}),
 'podcast-chapter-marker-version-audit':([10,4,6,7,1,7],{'Q':['Input valid']*6+['Held observed key/revision mismatch','Held invalid start marker','Held missing record ID','Held duplicate expected ordinal','Held missing chapter key'],'R':['Marker matched','Marker matched','Marker matched','Held minimum spacing','Marker matched','Held non-increasing marker','Held observed key/revision mismatch','Held invalid start marker','Held missing record ID','Held duplicate expected ordinal','Held missing chapter key'],'S':['Episode marker set complete']*2+['Held episode marker set']*9,'T':[1]*10+[''],'U':[1,0,1,0,1,0,1,1,1,1,0]}),
 'podcast-platform-release-field-reconcile':([8,3,5,.375,7,1,1],{'U':['Platform matched','Platform matched','Metadata mismatch','Held observed key/revision mismatch','Held missing platform observation','Held duplicate platform key','Held duplicate platform key','Held missing record ID','Platform matched','Unexpected platform record','Held unclassified role','Held missing expected key'],'V':[1,1,1,1,1,1,0,1,1,'','','']}),
 'tabletop-play-session-record-reconcile':([9,2,7,2,5],{'V':['Session matched','Session matched','Participation mismatch','Participation mismatch','Held duplicate participant','Held observed session tuple mismatch','Held invalid recorded duration/date','Held missing record ID','Held missing session key','Session metadata mismatch'],'W':[3,2,2,2,'','','','','',1],'X':[3,2,1,1,'','','','','',1],'Y':[1]*8+['',1]}),
 'tabletop-round-score-total-evidence':([6,2,1,3,9,4,1,0],{'R':['Total valid','Round valid','Round valid','Total valid','Round valid','Round valid','Total valid','Round valid','Held missing record ID','Held missing record ID','Round valid','Total valid','Round valid','Total valid','Held duplicate round key','Held duplicate round key','Held record type'],'S':['Total matched','Round matched','Round matched','Total mismatch','Round matched','Round matched','Held incomplete round set','Round matched','Held round','Held total header','Held round','Total matched','Round matched','Held incomplete round set','Held round','Held round','Held unclassified row'],'T':[0,'','',-1,'','','','','','','',0,'','','','',''],'U':[1,'','',1,'','',1,'','',1,'',1,'',1,'','',''],'V':['',1,1,'',1,1,'',1,1,'',1,'',1,'',1,0,'']})
}
charts={
 'music-practice-tempo-condition-evidence':(['Context A','Context B','Context C','Context D'],[[1,1,0,0],[1,1,0,0],[1,1,4,0]]),
 'music-recital-running-order-duration-audit':(['Order A','Order B','Order C','Order D'],[[520,None,None,None],[530,None,None,None],[600,None,None,None]]),
 'podcast-chapter-marker-version-audit':(['Episode A','Episode B','Episode C','Episode D','Episode E','Episode F','Episode G'],[[2,1,1,0,0,0,0],[0,1,1,1,1,1,1]]),
 'podcast-platform-release-field-reconcile':(['Platform A','Platform B','Platform C','Platform D'],[[1/3,1/3,1/2,None]]),
 'tabletop-play-session-record-reconcile':(['Edition A','Edition B','Edition C','Edition D'],[[6,4,None,None],[6,2,None,None]]),
 'tabletop-round-score-total-evidence':(['Session A','Session B','Session C','Session D','Session E'],[[1,0,0,1,0],[1,0,0,0,0],[0,1,1,1,0]])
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
    a=argparse.ArgumentParser();a.add_argument('--recalculated-recital');a.add_argument('--prior-recital-source',help='Prior source only for documented chart-only correction; proves formula and cache XML identical before reusing earlier engine output.');args=a.parse_args()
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
        if e['slug']=='music-recital-running-order-duration-audit':
            assert chart.find('.//c:valAx/c:scaling/c:min',ns).attrib['val']=='0'
        for se,expected_series in zip(series,values):
            points={int(x.attrib['idx']):float(x.find('c:v',ns).text) for x in se.findall('.//c:val/c:numRef/c:numCache/c:pt',ns)}
            want={idx:v for idx,v in enumerate(expected_series) if v is not None}
            assert points.keys()==want.keys(),(e['slug'],points,want)
            assert all(eq(points[idx],v) for idx,v in want.items()),(e['slug'],points,want)
            chart_checks+=len(expected_series)
        prior_proof=None
        if args.prior_recital_source and e['slug']=='music-recital-running-order-duration-audit':
            assert args.recalculated_recital
            previous=Path(args.prior_recital_source)
            with zipfile.ZipFile(previous) as a,zipfile.ZipFile(p) as b:
                assert a.namelist()==b.namelist()
                changed=[name for name in a.namelist() if a.read(name)!=b.read(name)]
                assert set(changed)<= {'xl/charts/chart1.xml','docProps/core.xml'} and 'xl/charts/chart1.xml' in changed
            prior_proof={'prior_source_sha256':hashlib.sha256(previous.read_bytes()).hexdigest(),
                         'current_source_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),
                         'changed_archive_members':changed,
                         'recalculated_formula_cells_basis':'Earlier exact-source engine result; all non-chart calculation and cache XML byte-identical'}
        n=compare_engine(p,Path(args.recalculated_recital)) if args.recalculated_recital and e['slug']=='music-recital-running-order-duration-audit' else 0
        out.append({'file':e['file'],'formulas':len(formulas),'validation_rules':len(tr.data_validations.dataValidation),'charts':1,'verified_demo_formula_cells':sum(map(len,cols.values())),'metrics':m,'native_google_sheets_import_tested_here':False,'independent_recalculated_formula_cells':n, 'chart_value_and_embedded_cache_checks':chart_checks})
        if prior_proof:out[-1]['unchanged_formula_engine_proof_after_chart_axis_correction']=prior_proof
        print('PASS',e['file'],m,sum(map(len,cols.values())),'demo cells',n,'engine formulas')
    (ROOT/'verification.json').write_text(json.dumps(out,indent=2)+'\n')
    print('Verified',len(out),'workbooks,',sum(x['verified_demo_formula_cells'] for x in out),'demo cells and',sum(len(x['metrics']) for x in out),'KPIs')
if __name__=='__main__':main()

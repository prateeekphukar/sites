#!/usr/bin/env python3
"""Independent structural and known-result validation; optional engine recalc of linen state workbook."""
from pathlib import Path
from openpyxl import load_workbook
from openpyxl.formula import Tokenizer
import argparse, json, math, zipfile, hashlib, xml.etree.ElementTree as ET
ROOT=Path(__file__).resolve().parent
# Authored expected outcomes independent of builder and formula cache.
expected={
 'garden-harvest-container-net-weight-reconcile':([6,2,1,3,9,4,1,0],{'S':['Batch valid','Container valid','Container valid','Batch valid','Container valid','Container valid','Batch valid','Container valid','Held missing record ID','Held missing record ID','Container valid','Batch valid','Container valid','Batch valid','Held duplicate container key','Held duplicate container key','Held record type'],'T':['Net matched','Container matched','Container matched','Net mismatch','Container matched','Container matched','Held incomplete container set','Container matched','Held container','Held batch header','Held container','Net matched','Container matched','Held incomplete container set','Held container','Held container','Held unclassified row'],'U':[8,'','',450,'','','','','','','',0,'','','','',''],'V':[0,'','',-50,'','','','','','','',0,'','','','',''],'W':[1,'','',1,'','',1,'','',1,'',1,'',1,'','',''],'X':['',1,1,'',1,1,'',1,1,'',1,'',1,'',1,0,''],'Y':['',5,3,'',0,450,'',3,'','',1,'',0,'','','','']}),
 'garden-harvest-disposition-quantity-reconcile':([10,2,2,1,7],{'Y':['Allocation matched','Unexplained quantity','Allocation matched','Unexplained quantity','Held over-allocation','Held disposition tuple mismatch','Held repeated event/evidence','Held repeated event/evidence','Held missing record ID','Held unknown completeness','Held missing batch key'],'Z':[10,50,0,0,6]+['']*6,'AA':[0,450,0,5,-1]+['']*6,'AB':[1]*10+['']}),
 'translation-word-count-category-total-reconcile':([3,1,1,1,15,1,1,0],{'T':['Report valid']+['Category valid']*5+['Report valid']+['Category valid']*5+['Report valid']+['Category valid']*4+['Held missing record ID','Held record type'],'U':['Word total matched']+['Category matched']*5+['Word total mismatch']+['Category matched']*5+['Held incomplete category set']+['Category matched']*4+['Held category','Held unclassified row'],'V':[100]+['']*5+[90]+['']*12,'W':[0]+['']*5+[-10]+['']*12,'X':([1]+['']*5)*3+[''],'Y':(['']+[1]*5)*3+['']}),
 'translation-glossary-required-term-review-coverage':([8,1,1,1,5,7,1],{'Q':['Approved match recorded','Mismatch recorded','Not reviewed recorded','Held observed revision/key mismatch','Held duplicate required term key','Held duplicate required term key','Approved match recorded','Held missing record ID','Held unknown review','Held observation date','Held unclassified role'],'R':[1,1,1,1,1,0,'',1,1,1,'']}),
 'art-commission-stage-version-sequence-audit':([10,4,1,5,6,1],{'R':[852883200,852886800,852890400,852890400,852894000,852894000,852890400,852897600,852890400,'',852890400,852890400],'S':['Input valid']*8+['Held missing record ID','Held missing stage observation','Input valid','Held unclassified role'],'T':['Accepted chronological']*3+['Not accepted recorded','Held predecessor not accepted','Accepted chronological','Held predecessor timestamp','Accepted chronological','Held missing record ID','Held missing stage observation','Optional state recorded','Held unclassified role'],'U':['Stage accepted evidenced']*3+['Not accepted recorded','Held predecessor not accepted','Stage accepted evidenced','Held predecessor timestamp','Held preceding stage chain','Held missing record ID','Held missing stage observation','Optional state recorded','Held unclassified role'],'V':[1]*10+['','']}),
 'art-edition-number-delivery-audit':([7,2,5,1,8,1],{'O':['Edition state matched','Edition state matched','Recorded state mismatch','Held unknown issue evidence','Held observed edition/revision mismatch','Held repeated expected number','Held repeated expected number','Held missing record ID','Held number outside edition','Held unexpected edition record','Held unclassified role'],'P':[1,1,1,1,1,1,0,1,'','','']})
}
charts={
 'garden-harvest-container-net-weight-reconcile':(['kg','g','lb'],[[1,0,1],[0,1,0],[2,0,1]]),
 'garden-harvest-disposition-quantity-reconcile':(['kg','g','lb','count'],[[10,500,None,5],[10,50,None,0],[1,.1,None,0]]),
 'translation-word-count-category-total-reconcile':(['Pair A','Pair B','Pair C','Pair D'],[[1,0,0,0],[0,1,0,0],[0,0,1,0]]),
 'translation-glossary-required-term-review-coverage':(['Pair A','Pair B','Pair C','Pair D'],[[1/3,0,0,None]]),
 'art-commission-stage-version-sequence-audit':(['Commission A','Commission B','Commission C','Commission D','Commission E'],[[3,0,1,0,0],[0,1,0,0,0],[0,1,2,1,1]]),
 'art-edition-number-delivery-audit':(['Edition A','Edition B','Edition C','Edition D'],[[2,0,0,0],[1,2,2,0]])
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
    a=argparse.ArgumentParser();a.add_argument('--recalculated-stage');args=a.parse_args()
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
        plotted=[values[2]] if e['slug']=='garden-harvest-disposition-quantity-reconcile' else values
        assert len(series)==len(plotted)
        if e['slug']=='garden-harvest-disposition-quantity-reconcile':
            assert chart.find('.//c:valAx/c:scaling/c:max',ns).attrib['val']=='1'
            assert series[0].find('c:val/c:numRef/c:f',ns).text=='Dashboard!$E$12:$E$15'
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
        n=compare_engine(p,Path(args.recalculated_stage)) if args.recalculated_stage and e['slug']=='art-commission-stage-version-sequence-audit' else 0
        out.append({'file':e['file'],'formulas':len(formulas),'validation_rules':len(tr.data_validations.dataValidation),'charts':1,'verified_demo_formula_cells':sum(map(len,cols.values())),'metrics':m,'native_google_sheets_import_tested_here':False,'independent_recalculated_formula_cells':n, 'chart_value_and_embedded_cache_checks':chart_checks})
        print('PASS',e['file'],m,sum(map(len,cols.values())),'demo cells',n,'engine formulas')
    (ROOT/'verification.json').write_text(json.dumps(out,indent=2)+'\n')
    print('Verified',len(out),'workbooks,',sum(x['verified_demo_formula_cells'] for x in out),'demo cells and',sum(len(x['metrics']) for x in out),'KPIs')
if __name__=='__main__':main()

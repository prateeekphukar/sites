#!/usr/bin/env python3
"""Independent expected fixtures and structural/cached formula QC, optionally engine-recalculated gear workbook."""
from pathlib import Path
import argparse,json,math,zipfile
from openpyxl import load_workbook
from openpyxl.formula import Tokenizer
ROOT=Path(__file__).resolve().parent
def col(column,values):return {f'{column}{i+6}':v for i,v in enumerate(values)}
expected={
'move-box-arrival-manifest-reconcile':([10,2,8,1,2],col('H',['Arrival matched','Missing recorded','Wrong destination','Unexpected arrival','Held duplicate box ID','Held duplicate box ID','Held unknown arrival','Held dispatch evidence','Held arrival evidence','Arrival matched'])),
'move-item-condition-evidence-pair':([3,1,8,3/11],col('I',['Condition unchanged recorded','Condition change recorded','Held incomplete evidence','Held invalid dates','Held reused evidence','Held duplicate item ID','Held duplicate item ID','Held unknown condition','Condition unchanged recorded','Held reused evidence','Held reused evidence'])),
'shared-home-essentials-assignment-conflict':([1,9,2,1],col('J',['Assignment recorded','Held overlapping commitment','Held overlapping commitment','Held missing owner','Personal only','Personal only','Held quantity mismatch','Held conflicting shared facts','Held conflicting shared facts','Held duplicate commitment ID','Held duplicate commitment ID','Excluded cancelled','Held missing commitment evidence'])),
'shared-gear-loan-capacity-check':([7,2,6,2/7],{**col('N',[3,6,2,1,3,2,None,None,None,None,None,None,None,1]),**col('O',['Within capacity at start','Over capacity at start','Within capacity at start','Within capacity at start','Within capacity at start','Within capacity at start','Held pool input incomplete','Held pool input incomplete','Held loan input','Held loan input','Held pool input incomplete','Excluded cancelled','Held loan input','Over capacity at start']), 'K14':'Held duplicate loan ID','K15':'Held duplicate loan ID','K18':'Held invalid interval'}),
'gear-return-inspection-clearance':([13,2,11,12],{**col('J',['Return evidence complete','Held returned condition','Held component count mismatch','Held component count mismatch','Held inspection evidence','Held duplicate return evidence','Held duplicate return evidence','Held duplicate loan/component','Held duplicate loan/component','Return evidence complete','Held missing return evidence','Held duplicate inspection evidence','Held duplicate inspection evidence']),**col('K',['Held loan review']*9+['All entered components documented']+['Held loan review']*3)}),
'utility-meter-reading-discrepancy':([5,1,10,1/5],{**col('U',['Usage matched within tolerance','Usage discrepancy','Held rollover/reset','Held missing actual readings','Held reported interval mismatch','Held reported meter/unit mismatch','Held duplicate interval','Held duplicate interval','Usage matched within tolerance','Held repeated evidence','Held invalid numeric facts','Usage matched within tolerance','Usage matched within tolerance','Held conflicting reading evidence','Held conflicting reading evidence']),**col('S',[60,5,None,None,None,None,None,None,0,None,None,0.3,30,None,None]),**col('T',[1,2,None,None,None,None,None,None,0,None,None,0.2,0,None,None])})
}
def equal(a,b):
    if isinstance(b,(float,int)):return isinstance(a,(float,int)) and math.isclose(a,b,rel_tol=1e-9,abs_tol=1e-8)
    if b is None:return a in ('',None)
    return a==b
def verify_balanced(cell):
    tokens=Tokenizer(cell.value).items;stack=[]
    for token in tokens:
        if token.type in ('FUNC','PAREN','ARRAY') and token.subtype=='OPEN':stack.append(token.type)
        elif token.type in ('FUNC','PAREN','ARRAY') and token.subtype=='CLOSE':
            assert stack and stack.pop()==token.type,(cell.coordinate,cell.value)
    assert not stack,(cell.coordinate,cell.value)
def compare_engine(engine_path, source_path):
    s=load_workbook(source_path,data_only=True)
    e=load_workbook(engine_path,data_only=True)
    f=load_workbook(source_path,data_only=False)
    count=0
    for sn in ('Tracker','Dashboard'):
        for row in f[sn].iter_rows():
            for c in row:
                if c.data_type=='f':
                    assert equal(e[sn][c.coordinate].value,s[sn][c.coordinate].value),(sn,c.coordinate,e[sn][c.coordinate].value,s[sn][c.coordinate].value)
                    count+=1
    print('PASS gear independent spreadsheet engine recalculation',count,'formula cells, including held pool blanks and zero usable stock')
    return count
def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--recalculated-gear',type=Path,help='Optional separately recalculated gear workbook, never overwrite original.')
    args=ap.parse_args()
    results=[]
    for entry in json.loads((ROOT/'manifest.json').read_text()):
        file=ROOT/entry['file']
        with zipfile.ZipFile(file) as z:
            assert z.testzip() is None and 'xl/charts/chart1.xml' in z.namelist()
        w=load_workbook(file);c=load_workbook(file,data_only=True)
        assert w.sheetnames==['Start Here','Tracker','Dashboard']
        t=w['Tracker'];d=w['Dashboard'];cached=c['Dashboard'];tc=c['Tracker']
        assert len(d._charts)==1 and d._charts[0].title is not None and len(t.data_validations.dataValidation)>0
        assert len(t.conditional_formatting)>0
        formula=[cell for row in t.iter_rows(min_row=6,max_row=205) for cell in row if cell.data_type=='f']
        assert len(formula)==entry['formula_columns']*200
        for cell in formula+[x for row in d.iter_rows() for x in row if x.data_type=='f']:verify_balanced(cell)
        assert all(tc[cell.coordinate].value in ('',None) for cell in formula if cell.row>entry['sample_rows']+5)
        for ws in c:
            assert all(cell.data_type!='e' for row in ws.iter_rows() for cell in row),entry['slug']
        metrics,cells=expected[entry['slug']]
        metric_rows=range(6,6+len(metrics))
        observed=[cached.cell(row,3).value for row in metric_rows]
        assert all(equal(a,b) for a,b in zip(observed,metrics)),(entry['slug'],observed,metrics)
        assert all(d.cell(row,3).data_type=='f' for row in metric_rows)
        for coord,value in cells.items():
            assert t[coord].data_type=='f' and equal(tc[coord].value,value),(entry['slug'],coord,tc[coord].value,value)
        # Missing eligible denominators must be blank, not 0% or #DIV/0.
        if entry['slug'] in ('shared-gear-loan-capacity-check','utility-meter-reading-discrepancy'):
            assert d['C9'].value.startswith('=IF(COUNT(') and '=0,"",' in d['C9'].value
        if entry['slug']=='move-item-condition-evidence-pair':
            assert d['C9'].value.startswith('=IF(COUNTIF(') and '=0,"",' in d['C9'].value
        engine_count=0
        if entry['slug']=='shared-gear-loan-capacity-check':
            for r,a,b in ((12,6,5),(13,3,3),(14,None,None),(15,None,None),(16,1,0)):
                assert equal(cached[f'C{r}'].value,a) and equal(cached[f'D{r}'].value,b)
                assert d[f'C{r}'].data_type=='f' and d[f'D{r}'].data_type=='f'
            if args.recalculated_gear:engine_count=compare_engine(args.recalculated_gear,file)
        results.append({'file':entry['file'],'formulas':len(formula),'validation_rules':len(t.data_validations.dataValidation),'charts':len(d._charts),'verified_demo_formula_cells':len(cells),'metrics':observed,'native_google_sheets_import_tested_here':False,'native_import_or_engine_recalc_verified':bool(engine_count),'independent_recalculated_formula_cells':engine_count})
        print('PASS',entry['file'],observed,len(cells),'demo formula cells')
    (ROOT/'verification.json').write_text(json.dumps(results,indent=2)+'\n')
    print('Verified',len(results),'workbooks,',sum(x['verified_demo_formula_cells'] for x in results),'demo formula cells and',sum(len(x['metrics']) for x in results),'KPI metrics')
if __name__=='__main__':main()

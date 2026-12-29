#!/usr/bin/env python3
"""Independent cached-output, structural and chart regression; optional baseline engine export.
Mutation oracle is deliberately separate from actual native or LibreOffice execution.
"""
import argparse,json,math,zipfile
from pathlib import Path
from xml.etree import ElementTree as ET
from openpyxl import load_workbook
from openpyxl.utils import get_column_letter
ROOT=Path(__file__).resolve().parent
parser=argparse.ArgumentParser();parser.add_argument('--recalculated',type=Path);args=parser.parse_args()
# Independently specified sample outputs, not calculated from builder.
expected={
 '2027-resolution-milestones':dict(status='G',data='E',rows=[[.25],[1/3],[.15],[1],[.5]],metrics=[5,1,(.25+1/3+.15+1+.5)/5,0,5],chart=[[.25,1/3,.15,1,.5]]),
 'weekly-habit-scorecard':dict(status='F',data='D',rows=[[.8],[1],[5/7],[1],[1/3],[1]],metrics=[6,3,(.8+1+5/7+1+1/3+1)/6,0,6],chart=[[.9,2/3,6/7,None,None]]),
 'weekly-time-budget-audit':dict(status='F',data='D',rows=[[-2],[2],[-2],[1],[2]],metrics=[38,39,1,0,5],chart=[[22,4,5,7,0],[22,6,3,8,0]]),
 'cash-movement-ledger':dict(status='G',data='E',rows=[[1200],[-45],[-35],[480],[-92]],metrics=[1680,172,1508,0,5],chart=[[1200,480,0,0,0,0],[0,0,45,92,35,0]]),
 'invoice-follow-up-desk':dict(status='I',data='F',rows=[[0,'Paid'],[450,'Overdue'],[600,'Open'],[300,'Overdue']],metrics=[2150,1350,750,0,4],chart=[[0,600,750]]),
 'subscription-renewal-cost-planner':dict(status='H',data='E',rows=[[18,216],[8,96],[10,120],[14/12,14]],metrics=[4,18+8+10+14/12,446,0,4],chart=[[18,8+14/12,10,0,0]]),
 'freelance-project-profitability':dict(status='J',data='G',rows=[[280,.56],[70,.4375],[140,.4],[-40,-.4]],metrics=[1110,450,450/1110,0,4],chart=[[500,160,350,100,0],[280,70,140,-40,0]]),
}
def same(a,b):
    if b is None:return a in (None,'')
    if isinstance(b,(int,float)):return isinstance(a,(int,float)) and math.isclose(a,b,rel_tol=1e-10,abs_tol=1e-8)
    return a==b
def matches(actual,want,context):
    assert len(actual)==len(want) and all(same(a,b) for a,b in zip(actual,want)),(context,actual,want)
ns={'c':'http://schemas.openxmlformats.org/drawingml/2006/chart'}
results=[]
for m in json.loads((ROOT/'manifest.json').read_text()):
    file=ROOT/m['file'];e=expected[m['slug']]
    with zipfile.ZipFile(file) as z:
        assert z.testzip() is None and 'xl/charts/chart1.xml' in z.namelist()
        assert not any('vbaProject' in n or 'externalLink' in n for n in z.namelist())
        chart=ET.fromstring(z.read('xl/charts/chart1.xml'))
    w=load_workbook(file);c=load_workbook(file,data_only=True)
    assert w.sheetnames==['Start Here','Tracker','Dashboard']
    t=w['Tracker'];d=w['Dashboard'];cached=c['Dashboard'];ct=c['Tracker']
    assert len(d._charts)==1 and len(t.data_validations.dataValidation)>0
    formulas=[cell for row in t.iter_rows(min_row=6,max_row=205) for cell in row if cell.data_type=='f']
    assert len(formulas)==m['formula_columns']*200
    for row in range(6,206):
        f=t[f'{e["status"]}{row}'].value
        assert f.startswith(f'=IF(COUNTA(A{row}:{e["data"]}{row})=0,"",IFERROR(')
        assert '"Held' in f and '"Valid"' in f
        for col in range(t[f'{e["data"]}{row}'].column+1,t[f'{e["status"]}{row}'].column):
            cell=t.cell(row,col)
            assert cell.value.startswith(f'=IF({e["status"]}{row}="Valid",'),(file.name,cell.coordinate)
    for i,values in enumerate(e['rows'],6):
        actual=[ct.cell(i,t[f'{e["data"]}{i}'].column+j+1).value for j in range(len(values))]
        matches(actual,values,(file.name,i));assert ct[f'{e["status"]}{i}'].value=='Valid'
    assert all(ct[cell.coordinate].value in ('',None) for cell in formulas if cell.row>m['sample_rows']+5)
    observed=[cached.cell(row,3).value for row in range(6,11)]
    matches(observed,e['metrics'],file.name)
    assert all(d.cell(row,3).data_type=='f' for row in range(6,11))
    assert d['C9'].value==f'=COUNTIF(Tracker!${e["status"]}$6:${e["status"]}$205,"Held*")'
    assert d['C10'].value==f'=COUNTIF(Tracker!${e["status"]}$6:${e["status"]}$205,"Valid")'
    raw_primary={'cash-movement-ledger':[6,7],'weekly-time-budget-audit':[6,7],'invoice-follow-up-desk':[6],'freelance-project-profitability':[6,8]}
    for r in raw_primary.get(m['slug'],[]):
        assert f'Tracker!${e["status"]}$6:${e["status"]}$205' in d[f'C{r}'].value
    series=chart.findall('.//c:ser',ns);assert len(series)==len(e['chart'])
    chart_checks=0
    for j,(sr,want) in enumerate(zip(series,e['chart'])):
        vals=[cached.cell(12+i,3+j).value for i in range(len(want))]
        matches(vals,want,(file.name,'chart cells',j));chart_checks+=len(want)
        cache=sr.find('c:val/c:numRef/c:numCache',ns)
        assert int(cache.find('c:ptCount',ns).get('val'))==len(want)
        pts={int(x.get('idx')):float(x.find('c:v',ns).text) for x in cache.findall('c:pt',ns)}
        matches([pts.get(i) for i in range(len(want))],want,(file.name,'chart XML',j));chart_checks+=len(want)
        assert all(i not in pts for i,a in enumerate(want) if a is None)
        if m['slug'] in {'cash-movement-ledger','weekly-time-budget-audit','freelance-project-profitability'}:
            assert all(f'Tracker!${e["status"]}$6:${e["status"]}$205' in d.cell(12+i,3+j).value for i in range(len(want)))
    if args.recalculated:
        rec=load_workbook(args.recalculated/m['file'],data_only=True)
        matches([rec['Dashboard'].cell(row,3).value for row in range(6,11)],e['metrics'],(file.name,'engine'))
        for i,values in enumerate(e['rows'],6):
            matches([rec['Tracker'].cell(i,t[f'{e["data"]}{i}'].column+j+1).value for j in range(len(values))],values,(file.name,'engine',i))
            assert rec['Tracker'][f'{e["status"]}{i}'].value=='Valid'
        assert rec['Tracker'][f'{e["status"]}205'].value in ('',None)
    results.append({'file':m['file'],'tracker_formulas':len(formulas),'validations':len(t.data_validations.dataValidation),'charts':len(d._charts),'metrics':observed,'sample_output_and_status_checks':sum(len(x)+1 for x in e['rows']),'chart_cell_and_cache_checks':chart_checks,'independent_engine_baseline_recalc':bool(args.recalculated),'mutation_execution':'Not performed by this verifier; see separate native/engine evidence if available'})
    print('PASS',m['file'],observed)
(ROOT/'verification.json').write_text(json.dumps(results,indent=2)+'\n')
print('Verified',len(results),'workbooks; independent baseline engine recalc:',bool(args.recalculated))

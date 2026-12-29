#!/usr/bin/env python3
"""Verify workbook packaging, formula count, validations, charts and cached demo metrics.
Requires openpyxl. Optional: --recalculated DIRECTORY checks independent office-engine recalculation.
"""
import argparse,json,math,zipfile
from pathlib import Path
from openpyxl import load_workbook
ROOT=Path(__file__).resolve().parent
parser=argparse.ArgumentParser();parser.add_argument('--recalculated',type=Path);args=parser.parse_args()
expected={
  '2027-resolution-milestones':[5,1,0.44666666666666666],
  'weekly-habit-scorecard':[6,3,0.807936507936508],
  'weekly-time-budget-audit':[38,39,1],
  'cash-movement-ledger':[1680,172,1508],
  'invoice-follow-up-desk':[2150,1350,750],
  'subscription-renewal-cost-planner':[4,37.166666666666664,446],
  'freelance-project-profitability':[1110,365,365/1110],
}
# Expected values calculated independently below; explicit totals reflect demo data.
# goals = (1/4+1/3+0.15+1+0.5)/5 = 0.4466666666666667
# habits = (4/5+1+5/7+1+1/3+1)/6 = 0.8079365079365078
# project contributions = 280 +70 +140 -40 = 450.
expected['freelance-project-profitability']=[1110,450,450/1110]
results=[]
for m in json.loads((ROOT/'manifest.json').read_text()):
    file=ROOT/m['file']
    with zipfile.ZipFile(file) as z:
        assert z.testzip() is None and 'xl/charts/chart1.xml' in z.namelist()
    w=load_workbook(file);c=load_workbook(file,data_only=True)
    assert w.sheetnames==['Start Here','Tracker','Dashboard']
    t=w['Tracker'];d=w['Dashboard'];cached=c['Dashboard']
    assert len(d._charts)==1 and len(t.data_validations.dataValidation)>0
    formulas=[cell for row in t.iter_rows(min_row=6,max_row=205) for cell in row if cell.data_type=='f']
    assert len(formulas)==m['formula_columns']*200
    assert all(c['Tracker'][cell.coordinate].value in ('',None) for cell in formulas if cell.row>m['sample_rows']+5)
    observed=[cached.cell(row,3).value for row in (6,7,8)]
    independent=expected[m['slug']]
    assert all(math.isclose(a,b,abs_tol=1e-8) for a,b in zip(observed,independent)),(m['slug'],observed,independent)
    assert all(d.cell(row,3).data_type=='f' for row in (6,7,8))
    if args.recalculated:
        recalculated=load_workbook(args.recalculated/m['file'],data_only=True)['Dashboard']
        actual=[recalculated.cell(row,3).value for row in (6,7,8)]
        assert all(isinstance(a,(int,float)) and math.isclose(a,b,abs_tol=1e-8) for a,b in zip(actual,independent)),(m['slug'],actual,independent)
    results.append({'file':m['file'],'formulas':len(formulas),'validations':len(t.data_validations.dataValidation),'charts':len(d._charts),'metrics':observed,'independent_engine_recalc':bool(args.recalculated)})
    print('PASS',m['file'],observed)
(ROOT/'verification.json').write_text(json.dumps(results,indent=2)+'\n')
print('Verified',len(results),'workbooks; independent office engine recalc:',bool(args.recalculated))

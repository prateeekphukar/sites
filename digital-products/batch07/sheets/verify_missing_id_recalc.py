#!/usr/bin/env python3
"""Regression for missing administrative IDs; mutates temporary synthetic copies only.

Run with no arguments to generate temporary mutated files and recalculate sequentially
with LibreOffice Calc. Use --converted-dir for precomputed temporary engine copies
made by the same mutation procedure. Requires openpyxl and 'soffice'.
"""
import argparse, subprocess, tempfile
from pathlib import Path
from openpyxl import load_workbook
ROOT=Path(__file__).resolve().parent
CASES={
 "asset-attribution-completeness":("M","Review missing asset alias",[8,0,8]),
 "asset-usage-scope-review":("O","Review missing usage record alias",[8,0,8]),
 "assignment-deadline-capacity-check":("M","Review missing assignment alias",[9,2,7]),
 "assignment-submission-evidence-check":("N","Review missing assignment alias",[7,0,7]),
 "pantry-use-first-label-date-review":("H","Review missing item alias",[1,0,5]),
 "warranty-evidence-readiness":("J","Review missing record alias",[8,0,8]),
}
def mutate(source,destination):
    w=load_workbook(source);t=w['Tracker']
    assert t["A6"].value and t["B6"].value
    t["A6"]=None
    assert t["A204"].value is None and t["B204"].value is None
    t["B204"]="Other"
    w.save(destination)
def validate(path,slug):
    col,status,expected=CASES[slug]
    w=load_workbook(path,data_only=True);t=w['Tracker'];d=w['Dashboard']
    for row in (6,204):assert t[f'{col}{row}'].value==status,(slug,row,t[f'{col}{row}'].value)
    assert t[f'{col}205'].value in (None,''),(slug,t[f'{col}205'].value)
    if slug=="assignment-deadline-capacity-check":
        for row in (6,204):
            assert t[f'N{row}'].value=="Held for review",(slug,row,t[f'N{row}'].value)
            assert t[f'K{row}'].value in (None,'') and t[f'L{row}'].value in (None,'')
        assert all(t[f'{c}205'].value in (None,'') for c in "KLN")
    if slug=="pantry-use-first-label-date-review":
        assert all(t[f'G{row}'].value in (None,'') for row in (6,204,205))
    measured=[d[f'C{r}'].value for r in (6,7,8)]
    assert measured==expected,(slug,measured,expected)
    assert all(cell.data_type!='e' for sheet in (t,d) for cells in sheet.iter_rows() for cell in cells)
    print("PASS",slug,"A6 cleared, B204 partial, row205 empty; KPI",measured,flush=True)
def main():
    parser=argparse.ArgumentParser();parser.add_argument('--converted-dir',type=Path);args=parser.parse_args()
    if args.converted_dir is not None:
        for slug in CASES:validate(args.converted_dir/(slug+'.xlsx'),slug)
    else:
        with tempfile.TemporaryDirectory(prefix='batch07-missing-id-') as td:
            td=Path(td);inputs=td/'input';outputs=td/'output';inputs.mkdir();outputs.mkdir()
            for slug in CASES:
                file=slug+'.xlsx';mutate(ROOT/file,inputs/file)
                subprocess.run(['soffice','-env:UserInstallation='+str((td/'profile').as_uri()),'--headless','--convert-to','xlsx','--outdir',str(outputs),str(inputs/file)],check=True,timeout=120)
                validate(outputs/file,slug)
    print('Verified all six workbooks via actual engine-recalculated synthetic copies.')
if __name__=='__main__':main()

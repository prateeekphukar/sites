#!/usr/bin/env python3
"""Exact synthetic mutation regression; source files never modified. Requires openpyxl and soffice."""
import argparse, math, subprocess, tempfile
from pathlib import Path
from openpyxl import load_workbook
ROOT=Path(__file__).resolve().parent
CASES={
 'acceptance-defect-retest-coverage':('I',[7,1/7,7]),
 'change-impact-dependency-review-matrix':('M',[8,0,5]),
 'client-feedback-conflict-resolution-log':('L',[7,0,7]),
 'handoff-exception-remediation-gate':('I',[6,6,3]),
 'scope-baseline-delta-review':('N',[38,-2,19]),
 'support-policy-evidence-escalation-review':('I',[6,6,1]),
}
def mutate(source,dest):
    w=load_workbook(source);t=w['Tracker']
    assert t['A6'].value is not None and t['B6'].value is not None
    assert t['A204'].value is None and t['B204'].value is None
    t['A6']=None;t['B204']='Other';w.save(dest)
def validate(path,slug):
    col,expected=CASES[slug];w=load_workbook(path,data_only=True);t=w['Tracker'];d=w['Dashboard']
    for row in (6,204):
        assert t[f'{col}{row}'].value=='Review missing row ID',(slug,row,t[f'{col}{row}'].value)
    assert t[f'{col}205'].value in ('',None)
    if slug=='acceptance-defect-retest-coverage':
        for r in (6,204):assert t[f'H{r}'].value=='Missing current evidence'
        assert t['H205'].value in ('',None)
    if slug=='scope-baseline-delta-review':
        assert [t[f'{c}6'].value for c in 'KLM']==[4,0,4]
        for r in (204,205):
            assert all(t[f'{c}{r}'].value in ('',None) for c in 'KLM')
    actual=[d[f'C{i}'].value for i in (6,7,8)]
    assert all(isinstance(a,(int,float)) and math.isclose(a,b,abs_tol=1e-10) for a,b in zip(actual,expected)),(slug,actual,expected)
    assert all(c.data_type!='e' for sheet in (t,d) for row in sheet.iter_rows() for c in row)
    print('PASS',slug,'A6 cleared; B204 populated, row205 empty; KPI',actual,flush=True)
def main():
    p=argparse.ArgumentParser();p.add_argument('--slug',choices=CASES);p.add_argument('--converted-dir',type=Path);args=p.parse_args();slugs=[args.slug] if args.slug else list(CASES)
    if args.converted_dir:
        for slug in slugs:validate(args.converted_dir/(slug+'.xlsx'),slug)
    else:
        with tempfile.TemporaryDirectory(prefix='batch06-recalc-') as name:
            td=Path(name);inputs=td/'inputs';outputs=td/'outputs';inputs.mkdir();outputs.mkdir()
            for slug in slugs:
                f=slug+'.xlsx';mutate(ROOT/f,inputs/f)
                subprocess.run(['soffice','-env:UserInstallation='+str((td/'profile').as_uri()),'--headless','--convert-to','xlsx','--outdir',str(outputs),str(inputs/f)],check=True,timeout=150)
                validate(outputs/f,slug)
if __name__=='__main__':main()

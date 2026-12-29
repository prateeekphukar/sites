#!/usr/bin/env python3
"""Actual independent LibreOffice Calc stress on temporary source copies, never final workbooks."""
from pathlib import Path
from tempfile import TemporaryDirectory
from openpyxl import load_workbook
from openpyxl.utils import column_index_from_string
import argparse,hashlib,json,math,re,shutil,subprocess,zipfile
ROOT=Path(__file__).resolve().parent
CASES={
 'cash-movement-ledger':('G','E',6,[1680,172,1508,0,5],[480,172,308,1,4],{'G6':'Held missing date','F6':None},{'C12':0,'D12':0}),
 'freelance-project-profitability':('J','G',6,[1110,450,450/1110,0,4],[610,170,170/610,1,3],{'J6':'Held missing project','H6':None,'I6':None},{'C12':0,'D12':0}),
 'invoice-follow-up-desk':('I','F',7,[2150,1350,750,0,4],[1350,900,300,1,3],{'I7':'Held missing invoice reference','G7':None,'H7':None},{'C14':300}),
 'weekly-time-budget-audit':('F','D',6,[38,39,1,0,5],[26,29,3,1,4],{'F6':'Held missing date','E6':None},{'C12':10,'D12':12}),
 '2027-resolution-milestones':('G','E',6,[5,1,(.25+1/3+.15+1+.5)/5,0,5],[4,1,(1/3+.15+1+.5)/4,1,4],{'G6':'Held missing resolution','F6':None},{'C12':None}),
 'weekly-habit-scorecard':('F','D',6,[6,3,(.8+1+5/7+1+1/3+1)/6,0,6],[5,3,(1+5/7+1+1/3+1)/5,1,5],{'F6':'Held missing date','E6':None},{'C12':1,'C15':None}),
 'subscription-renewal-cost-planner':('H','E',6,[4,37+1/6,446,0,4],[3,19+1/6,230,1,3],{'H6':'Held missing subscription','F6':None,'G6':None},{'C12':0}),
}
# Independent additional mutations; optional --extended, not implicitly claimed.
EXTENDED={
 'cash-movement-ledger':[
 ('missing_amount',{'E6':None},[480,172,308,1,4],{'G6':'Held invalid amount','F6':None},{}),
 ('zero_amount',{'E6':0},[480,172,308,0,5],{'G6':'Valid','F6':0},{}),
 ('negative_amount',{'E6':-1},[480,172,308,1,4],{'G6':'Held invalid amount','F6':None},{})],
 'freelance-project-profitability':[
 ('missing_actual',{'F6':None},[610,170,170/610,1,3],{'J6':'Held invalid actual hours','H6':None,'I6':None},{}),
 ('zero_revenue',{'C6':0,'C7':0,'C8':0,'C9':0},[0,-660,None,0,4],{'J6':'Valid','H6':-220,'I6':None},{}),
 ('optional_estimate',{'E6':None},[1110,450,450/1110,0,4],{'J6':'Valid','H6':280,'I6':.56},{})],
 'invoice-follow-up-desk':[
 ('missing_due',{'D7':None},[1350,900,300,1,3],{'I7':'Held invalid due date','G7':None,'H7':None},{}),
 ('excess_receipt',{'F7':801},[1350,900,300,1,3],{'I7':'Held excess receipt','G7':None,'H7':None},{})],
 'weekly-time-budget-audit':[
 ('missing_actual',{'D6':None},[26,29,3,1,4],{'F6':'Held invalid actual hours','E6':None},{}),
 ('zero_actual',{'D6':0},[38,29,-9,0,5],{'F6':'Valid','E6':-12},{})],
 '2027-resolution-milestones':[
 ('zero_target',{'C6':0},[4,1,(1/3+.15+1+.5)/4,1,4],{'G6':'Held nonpositive target','F6':None},{}),
 ('zero_progress',{'D6':0},[5,1,(1/3+.15+1+.5)/5,0,5],{'G6':'Valid','F6':0},{})],
 'weekly-habit-scorecard':[
 ('invalid_count',{'D6':1.5},[5,3,(1+5/7+1+1/3+1)/5,1,5],{'F6':'Held invalid completed days','E6':None},{})],
 'subscription-renewal-cost-planner':[
 ('zero_charge',{'D6':0},[4,19+1/6,230,0,4],{'H6':'Valid','F6':0,'G6':0},{})],
}
def equal(a,b):
    if b is None:return a in (None,'')
    if isinstance(b,(float,int)):return isinstance(a,(float,int)) and math.isclose(a,b,rel_tol=1e-10,abs_tol=1e-8)
    return a==b
def copy_with_inputs(source,destination,changes):
    with zipfile.ZipFile(source) as zin,zipfile.ZipFile(destination,'w') as zout:
        for part in zin.infolist():
            data=zin.read(part.filename)
            if part.filename=='xl/worksheets/sheet2.xml':
                for cell,value in changes.items():
                    def patch(m):
                        opening=re.sub(rb' t="[^"]+"',b'',m.group(1))
                        if value is None:return opening+b'/>'
                        return opening+b'><v>'+str(value).encode()+b'</v></c>'
                    # Only modify supplied existing input cell.
                    data,n=re.subn(rb'(<c r="'+cell.encode()+rb'"[^>]*?)>.*?</c>',patch,data,count=1)
                    assert n==1,cell
            if part.filename.startswith('xl/worksheets/sheet') and part.filename.endswith('.xml'):
                # Force all formula values to be newly computed in temporary files.
                def uncache(m):
                    opening=re.sub(rb' t="[^"]+"',b'',m.group(1))
                    return opening+m.group(2)+b'<v></v></c>'
                data=re.sub(rb'(<c [^>]*?>)(<f(?: [^>]*)?>.*?</f>)(?:<v>.*?</v>|<v/>)</c>',uncache,data)
            zout.writestr(part,data)
    # Inspect inputs and original formula identity, not cached results.
    w=load_workbook(destination,read_only=True);orig=load_workbook(source,read_only=True)
    try:
        assert all(equal(w['Tracker'][c].value,v) for c,v in changes.items())
        for i,(a,b) in enumerate(zip(orig['Tracker'].iter_rows(min_row=6,max_row=205),w['Tracker'].iter_rows(min_row=6,max_row=205))):
            assert len(a)==len(b)
            for x,y in zip(a,b):
                if x.data_type=='f':assert x.value==y.value
        for a,b in zip(orig['Dashboard'].iter_rows(),w['Dashboard'].iter_rows()):
            for x,y in zip(a,b):
                if x.data_type=='f':assert x.value==y.value
    finally:w.close();orig.close()
def readback(path,metrics,cells,chart,first_calc,status,sample_rows):
    w=load_workbook(path,read_only=True,data_only=True)
    try:
        t=w['Tracker'];d=w['Dashboard'];observed=[d.cell(i,3).value for i in range(6,11)]
        assert all(equal(a,b) for a,b in zip(observed,metrics)),(path.name,observed,metrics)
        tested={k:t[k].value for k in cells};testedchart={k:d[k].value for k in chart}
        assert all(equal(tested[k],v) for k,v in cells.items()),(path.name,tested,cells)
        assert all(equal(testedchart[k],v) for k,v in chart.items()),(path.name,testedchart,chart)
        blanks=[sample_rows+6,205]
        for rn in blanks:
            for i in range(first_calc,column_index_from_string(status)+1):
                assert equal(t.cell(rn,i).value,None),(path.name,rn,i,t.cell(rn,i).value)
        return {'dashboard':observed,'tracker':tested,'chart_cells':testedchart,'blank_rows':blanks}
    finally:w.close()
def main():
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--slug',action='append',choices=CASES)
    parser.add_argument('--extended',action='store_true');args=parser.parse_args()
    selected=args.slug or list(CASES); calc=shutil.which('soffice') or shutil.which('libreoffice')
    if not calc:raise SystemExit('LibreOffice required')
    version=subprocess.check_output([calc,'--version'],text=True).strip()
    manifest={e['slug']:e for e in json.loads((ROOT/'manifest.json').read_text())}
    out=ROOT/'review-recalc.json'
    old=json.loads(out.read_text()) if out.exists() else {}
    result={x['file']:x for x in old.get('results',[]) if (ROOT/x['file']).exists() and hashlib.sha256((ROOT/x['file']).read_bytes()).hexdigest()==x.get('source_sha256') and old.get('engine')==version}
    failures=[]
    with TemporaryDirectory(prefix='batch01-review-calc-') as temp:
        p=Path(temp)
        for idx,slug in enumerate(selected):
            status,last,target,b,mut,mc,mchart=CASES[slug]
            original=ROOT/(slug+'.xlsx');n=manifest[slug]['sample_rows']
            src=p/f'src-{idx}';dst=p/f'dst-{idx}';src.mkdir();dst.mkdir()
            jobs=[('baseline',{},b,{f'{status}{i}':'Valid' for i in range(6,6+n)},{}),('clear_A'+str(target),{f'A{target}':None},mut,mc,mchart)]
            if args.extended:jobs+=EXTENDED[slug]
            r=result.get(original.name,{'file':original.name,'source_sha256':hashlib.sha256(original.read_bytes()).hexdigest(),'cases':{}})
            pending=[]
            for name,changes,metrics,cells,chart in jobs:
                if name in r['cases']:continue
                f=src/(name+'--'+original.name);copy_with_inputs(original,f,changes)
                pending.append((name,changes,metrics,cells,chart,f))
            if not pending:continue
            profile=p/f'profile-{idx}';(profile/'user').mkdir(parents=True)
            (profile/'user'/'registrymodifications.xcu').write_text('<?xml version="1.0" encoding="UTF-8"?><oor:items xmlns:oor="http://openoffice.org/2001/registry"><item oor:path="/org.openoffice.Office.Calc/Formula/Load"><prop oor:name="OOXMLRecalcMode" oor:op="fuse"><value>0</value></prop></item></oor:items>')
            cmd=[calc,'-env:UserInstallation='+profile.as_uri(),'--headless','--convert-to','xlsx','--outdir',str(dst)]+[str(j[-1]) for j in pending]
            try:
                run=subprocess.run(cmd,capture_output=True,text=True,timeout=150)
                print(slug,'exit',run.returncode,run.stdout,run.stderr,flush=True)
                if run.returncode!=0:raise RuntimeError('engine nonzero '+str(run.returncode))
                for name,changes,metrics,cells,chart,f in pending:
                    try:
                        v=readback(dst/f.name,metrics,cells,chart,column_index_from_string(last)+1,status,n)
                    except (AssertionError,OSError) as exc:
                        failures.append(slug+':'+name);print('FAIL',slug,name,str(exc),flush=True)
                    else:
                        r['cases'][name]={'mutated_input':changes,**v};print('PASS',slug,name,v,flush=True)
            except (subprocess.TimeoutExpired,RuntimeError,OSError) as exc:
                failures.append(slug+' engine: '+str(exc));print('FAIL',slug,str(exc),flush=True)
            result[original.name]=r
            out.write_text(json.dumps({'engine':version,'method':'temporary original-formula copies with explicit mutations and stale formula caches removed; Calc forced OOXML recalc; exact final workbook never modified','results':[result[k] for k in sorted(result)],'failures_this_run':failures},indent=2)+'\n')
            if any('engine' in x for x in failures):break
    if failures:raise SystemExit(1)
if __name__=='__main__':main()

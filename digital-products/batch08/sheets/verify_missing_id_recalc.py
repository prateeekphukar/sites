#!/usr/bin/env python3
"""Actual LibreOffice Calc recalculation of isolated synthetic baseline and cleared-ID temp copies."""
from pathlib import Path
from tempfile import TemporaryDirectory
from openpyxl import load_workbook
import argparse,hashlib,json,math,re,shutil,subprocess,zipfile
ROOT=Path(__file__).resolve().parent
CASES={
 'appointment-attendance-outcome-audit':('F','G',[3,1/3,1,150,5],[2,.5,1,90,6],{'G6':'Held missing booking ID','H6':0}),
 'appointment-buffer-conflict-check':('I','L',[3,2,3],[0,4,4],{'L6':'Held missing slot ID','N6':'Held invalid interval','J6':None,'K6':None,'M6':None,'M7':0,'M8':0}),
 'appointment-confirmation-evidence-gate':('N','O',[8,1,7],[8,0,8],{'O6':'Held missing review alias'}),
 'appointment-reschedule-state-reconcile':('M','N',[7,1,6],[7,0,7],{'N6':'Held missing review alias'}),
 'cancelled-slot-waitlist-match':('S','T',[11,1,10],[11,0,11],{'T6':'Held missing comparison alias'}),
 'service-session-credit-reconcile':('M','N',[3,5,7,8],[2,3,4,9],{'N6':'Held missing allowance ID','Q6':'Held input facts','O6':None,'P6':None}),
}
def equal(a,b):
    if b is None:return a in (None,'')
    if isinstance(b,(float,int)):return isinstance(a,(float,int)) and math.isclose(a,b,abs_tol=1e-8)
    return a==b

def cleared_a6(source,destination):
    # Change exactly one input cell and discard formula caches in a TEMPORARY copy.
    # Never alter formulas or another input; no final workbook rewritten.
    with zipfile.ZipFile(source) as zin,zipfile.ZipFile(destination,'w') as zout:
        for part in zin.infolist():
            data=zin.read(part.filename)
            if part.filename=='xl/worksheets/sheet2.xml':
                def clear(m):
                    opening=m.group(1).replace(b' t="s"',b'').replace(b' t="inlineStr"',b'')
                    return opening+b'/>'
                data,n=re.subn(rb'(<c r="A6"[^>]*?)>.*?</c>',clear,data,count=1)
                assert n==1
            if part.filename.startswith('xl/worksheets/sheet') and part.filename.endswith('.xml'):
                # A raw input XML edit cannot invalidate externally cached results.
                # Strip stale formula result type/value in temp copies to require engine math.
                def uncache(m):
                    opening=re.sub(rb' t="[^"]+"',b'',m.group(1))
                    return opening+m.group(2)+b'<v></v></c>'
                data=re.sub(rb'(<c [^>]*?>)(<f(?: [^>]*)?>.*?</f>)(?:<v>.*?</v>|<v/>)</c>',uncache,data)
            zout.writestr(part,data)
    w=load_workbook(destination,read_only=True)
    try:assert w['Tracker']['A6'].value is None and w['Tracker']['B6'].value
    finally:w.close()

def readback(path,metrics,cells,sample_rows):
    w=load_workbook(path,read_only=True,data_only=True)
    try:
        d=w['Dashboard'];t=w['Tracker']; actual=[d.cell(i,3).value for i in range(6,6+len(metrics))]
        assert all(equal(a,b) for a,b in zip(actual,metrics)),(path.name,actual,metrics)
        tested={}
        for addr,value in cells.items():
            observed=t[addr].value
            assert equal(observed,value),(path.name,addr,observed,value)
            tested[addr]=observed
        # Verify all intended computed columns in wholly empty first trailing and last row.
        f=load_workbook(ROOT/path.name.split('--',1)[-1],read_only=True)
        try:
            fx=f['Tracker'];blank_rows=[sample_rows+6,205]
            for rn in blank_rows:
                blank_formulas=[c.coordinate for c in fx[rn] if c.data_type=='f']
                assert blank_formulas
                for address in blank_formulas:
                    actual_value=t[address].value
                    assert equal(actual_value,None),(path.name,address,actual_value)
        finally:f.close()
        return actual,tested,blank_rows
    finally:w.close()

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--slug', action='append', choices=CASES, help='Repeat to run selected workbooks only; default all six')
    args=parser.parse_args(); selected=args.slug or list(CASES)
    calc=shutil.which('soffice') or shutil.which('libreoffice')
    if not calc:raise SystemExit('LibreOffice Calc required')
    version=subprocess.check_output([calc,'--version'],text=True).strip()
    manifest={e['slug']:e for e in json.loads((ROOT/'manifest.json').read_text())}
    result_file=ROOT/'missing-id-recalc.json'
    results={}
    if result_file.exists():
        existing=json.loads(result_file.read_text())
        if existing['engine']==version:
            for result in existing['results']:
                file=ROOT/result['file']
                if file.exists() and hashlib.sha256(file.read_bytes()).hexdigest()==result.get('final_source_sha256'):
                    results[result['file']]=result
    failures=[]
    with TemporaryDirectory(prefix='batch08-missing-id-recalc-') as temp:
        p=Path(temp);src=p/'source';dest=p/'calculated';src.mkdir();dest.mkdir()
        # Convert one synthetic mutant per independent Calc process; do not keep
        # multiple large formula-bearing workbooks loaded in one engine.
        for idx,slug in enumerate(selected):
            last,col,base,changed,cells=CASES[slug]
            original=ROOT/(slug+'.xlsx');n=manifest[slug]['sample_rows'];mutated=src/('cleared--'+original.name)
            cleared_a6(original,mutated);result=dest/mutated.name
            # Baseline checked against independently specified XlsxWriter caches.
            b,_,blanks=readback(original,base,{},n)
            profile=p/f'profile-{idx}'; (profile/'user').mkdir(parents=True)
            (profile/'user'/'registrymodifications.xcu').write_text('<?xml version="1.0" encoding="UTF-8"?><oor:items xmlns:oor="http://openoffice.org/2001/registry"><item oor:path="/org.openoffice.Office.Calc/Formula/Load"><prop oor:name="OOXMLRecalcMode" oor:op="fuse"><value>0</value></prop></item></oor:items>')
            command=[calc,'-env:UserInstallation='+str(profile.as_uri()),'--headless','--convert-to','xlsx','--outdir',str(dest),str(mutated)]
            try:
                run=subprocess.run(command,capture_output=True,text=True,timeout=90)
                print(slug,'engine exit',run.returncode,run.stdout,run.stderr,flush=True)
                assert run.returncode==0 and result.exists(),(slug,run.returncode,run.stderr)
                m,observed,mutblank=readback(result,changed,cells,n)
            except (AssertionError,subprocess.TimeoutExpired,OSError) as error:
                failures.append(slug);results.pop(original.name,None)
                print('FAIL (not verified)',slug,str(error),flush=True)
            else:
                print('PASS',slug,b,'->',m,observed,'blank rows',mutblank,flush=True)
                results[original.name]={'file':original.name,'final_source_sha256':hashlib.sha256(original.read_bytes()).hexdigest(),'baseline_cached_dashboard':b,'cleared_A6_dashboard_actual_calc':m,'cleared_A6_and_dependents':observed,'wholly_empty_rows_verified':mutblank}
            result_file.write_text(json.dumps({'engine':version,'scenario':'independently specified baseline caches compared with actual Calc recalculation of temporary copies with only input A6 cleared, stale formula caches discarded, and OOXML hard-recalc profile; no final output produced by Calc','results':[results[k] for k in sorted(results)],'attempted_not_verified_this_run':failures},indent=2)+'\n')
    if failures:raise SystemExit(1)
if __name__=='__main__':main()

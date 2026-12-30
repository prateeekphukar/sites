"""Independent exact-integer arithmetic, record gates and source-cache checks.
No actual media, audio, music, timecode file or content."""
from pathlib import Path
from collections import Counter
import openpyxl as x,json
P=Path(__file__).resolve().parents[1];E=P/'buyer/02-worked-examples'
def v(s,r,c):return s[f'{c}{r}'].value
def vs(s,r,cs):return [v(s,r,c) for c in cs]
def whole(a,lo,hi):return isinstance(a,int) and not isinstance(a,bool) and lo<=a<=hi
def present(a):return a is not None and str(a).strip()!=''
def norm(a):return str(a).casefold()
def df(h,m,s,f):
    assert all(whole(a,0,b) for a,b in zip([h,m,s,f],[23,59,59,29]))
    if s==0 and m%10!=0 and f<2:return None
    n=(3600*h+60*m+s)*30+f;t=60*h+m;skip=2*(t-t//10)
    return [n,skip,n-skip]
def rounded(n,d):
    q,r=divmod(n,d);return q+int(2*r>=d)
def segcounts(sn,sd,tn,td,counts):
    den=sn*td;vals=[rounded(c*sd*tn,den) for c in counts];total=sum(vals);aggregate=rounded(sum(counts)*sd*tn,den)
    return vals+[total,aggregate,total-aggregate]
specs=[
dict(file='timecode-2997-drop-label-index-audit.xlsx',ids=['A','G','M','S'],ev=['H','N','T','AB'],obs=['X','Y','Z','AA'],status='AC',marker='AD',outs=['AE','AF','AG'],gates=['AH','AI'],claims=['U','V','W'],good='Drop label index matched',bad='Held label index claim mismatch',kind='drop'),
dict(file='timecode-three-segment-rational-rounding-drift-audit.xlsx',ids=['A','G','K','O','R','U','X'],ev=['H','L','P','S','V','Y','AJ'],obs=['AF','AG','AH','AI'],status='AK',marker='AL',outs=['AM','AN','AO','AP','AQ','AR'],gates=['AS','AT'],claims=['Z','AA','AB','AC','AD','AE'],good='Rounding drift claim matched',bad='Held rounding drift mismatch',kind='seg')]
proof=[];cells=0;summary=[]
for s in specs:
    w=x.load_workbook(E/s['file'],data_only=True);t=w['Tracker'];d=w['Dashboard'];rows=list(range(6,14))
    idcount=Counter(norm(v(t,r,c)) for r in rows for c in s['ids'] if present(v(t,r,c)));evcount=Counter(norm(v(t,r,c)) for r in rows for c in s['ev'] if present(v(t,r,c)))
    final=[];allout=[]
    for r in rows:
        ids=vs(t,r,s['ids']);ev=vs(t,r,s['ev']);literals=vs(t,r,['A','B','C','D','F']+s['ids']+s['ev']+s['obs'])
        if not all(present(a) for a in ids):ig='Held missing record ID'
        elif not all(isinstance(a,str) for a in literals):ig='Held nontext identifier'
        elif any(any(c in a for c in '*?~') for a in literals):ig='Held wildcard identifier'
        elif any(idcount[norm(a)]>1 for a in ids):ig='Held repeated record identity'
        else:ig='IDs clear'
        if not all(present(a) for a in ev):eg='Held missing record evidence'
        elif any(any(c in a for c in '*?~') for a in ev):eg='Held wildcard evidence'
        elif any(evcount[norm(a)]>1 for a in ev):eg='Held repeated record evidence'
        else:eg='Evidence clear'
        result=None
        if ig!='IDs clear':st=ig
        elif eg!='Evidence clear':st=eg
        elif s['kind']=='drop':
            h,m,sec,f=vs(t,r,['I','J','K','L']);rate=vs(t,r,['O','P','Q','R']);claims=vs(t,r,s['claims'])
            if not all(whole(a,0,b) for a,b in zip([h,m,sec,f],[23,59,59,29])) or rate!=[30,30000,1001,'DF'] or not all(whole(a,0,b) for a,b in zip(claims,[3000000,3000,3000000])):st='Held invalid typed input'
            elif vs(t,r,['B','C','D','F'])!=vs(t,r,s['obs']):st='Held observed scope/version/unit mismatch'
            else:
                result=df(h,m,sec,f)
                st='Held invalid structure' if result is None else s['good'] if result==claims else s['bad']
        else:
            sn,sd,tn,td=vs(t,r,['I','J','M','N']);counts=vs(t,r,['Q','T','W']);claims=vs(t,r,s['claims'])
            if not all(whole(a,1,b) for a,b in zip([sn,sd,tn,td],[60000,1001,60000,1001])) or not all(whole(a,0,1000000) for a in counts) or not all(whole(a,0,61000000000000) for a in claims[:3]) or not all(whole(a,0,183000000000000) for a in claims[3:5]) or not whole(claims[5],-3,3):st='Held invalid typed input'
            elif vs(t,r,['B','C','D','F'])!=vs(t,r,s['obs']):st='Held observed scope/version/unit mismatch'
            else:
                result=segcounts(sn,sd,tn,td,counts);st=s['good'] if result==claims else s['bad']
        expected=[st,1,*([None]*len(s['outs']) if result is None else result),ig,eg]
        actual=vs(t,r,[s['status'],s['marker']]+s['outs']+s['gates']);assert actual==expected,(s['file'],r,actual,expected)
        proof.append({'file':s['file'],'row':r,'expected_status_marker_outputs_identity_evidence':expected});cells+=len(expected);final.append(st);allout.append(result)
    kpis=[8,final.count(s['good']),final.count(s['bad']),8-final.count(s['good'])-final.count(s['bad']),sum(st.startswith('Held') for st in final)]
    assert [v(d,r,'C') for r in range(6,11)]==kpis;cells+=5
    for r in range(12,15):
        g=v(d,r,'B');out=[a for rr,a in zip(rows,allout) if v(t,rr,'B')==g and a is not None]
        idx=[0,2] if s['kind']=='drop' else [3,4]
        expected=[sum(a[j] for a in out) for j in idx] if out else [None,None]
        assert vs(d,r,['C','D'])==expected;cells+=2
    summary.append({'file':s['file'],'expected_kpis':kpis,'comparable':sum(a is not None for a in allout),'held_blank':sum(a is None for a in allout)})
# Additional exact Python boundaries, not a new spreadsheet-engine run.
bounds=[
 {'label':'00:00:00;00','result':df(0,0,0,0)},
 {'label':'00:01:00;00 invalid','result':df(0,1,0,0)},
 {'label':'00:01:00;01 invalid','result':df(0,1,0,1)},
 {'label':'00:01:00;02','result':df(0,1,0,2)},
 {'label':'23:59:59;29','result':df(23,59,59,29)},
 {'label':'24/1→26/1, [2,2,2]','result':segcounts(24,1,26,1,[2,2,2])},
 {'label':'24/1→30/1, [0,0,0]','result':segcounts(24,1,30,1,[0,0,0])}]
assert [z['result'] for z in bounds]==[[0,0,0],None,None,[1802,2,1800],[2591999,2592,2589407],[2,2,2,6,7,-1],[0,0,0,0,0,0]]
report={'test':'Independent exact Python integer data/gate checks compared against original source caches. Additional boundary predictions are not new spreadsheet runtime tests.','rows':len(proof),'formula_status_or_cache_compares':cells,'summary':summary,'row_proof':proof,'independent_boundary_cases':bounds}
(P/'qa/EXAMPLE-ARITHMETIC-VERIFICATION.json').write_text(json.dumps(report,indent=2)+'\n');print({k:v for k,v in report.items() if k!='row_proof'})

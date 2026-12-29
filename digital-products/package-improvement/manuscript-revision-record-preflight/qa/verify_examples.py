"""Independent checking of exact fictional B25 source row arithmetic, gate states and counts."""
from pathlib import Path
from collections import Counter
import openpyxl as x,json
P=Path(__file__).resolve().parents[1];E=P/'buyer/02-worked-examples'
def v(s,r,c):return s[f'{c}{r}'].value
def vs(s,r,cols):return [v(s,r,c) for c in cols]
def norm(vals):return tuple(str(a).casefold() for a in vals)
def count(a,lo=0,hi=1000000000):return isinstance(a,int) and not isinstance(a,bool) and lo<=a<=hi
def present(*vals):return all(a is not None and str(a).strip() for a in vals)
proof=[];checks=0
f='manuscript-chapter-revision-word-count-reconcile.xlsx';w=x.load_workbook(E/f,data_only=True);t=w['Tracker'];d=w['Dashboard'];rows=list(range(6,17))
logical=Counter(norm(vs(t,r,'BCD')) for r in rows);sequences=Counter(norm(vs(t,r,'BCE')) for r in rows);evidence=Counter(norm([v(t,r,'O')]) for r in rows);admin=Counter(norm([v(t,r,'A')]) for r in rows if v(t,r,'A'))
def status(r):
    A,B,C,D,E,F,G,H,I,J,K,L,M,N,O=vs(t,r,'ABCDEFGHIJKLMNO')
    if not present(A):return 'Held missing record ID'
    if admin[norm([A])]>1:return 'Held duplicate record ID'
    if not present(B,C,D):return 'Held missing key'
    if F not in ['Required','Optional']:return 'Held unclassified role'
    if logical[norm([B,C,D])]>1:return 'Held duplicate logical key'
    if not(count(E,1,200) and count(G,1,200) and count(H) and present(I)):return 'Held invalid planned facts'
    if sequences[norm([B,C,E])]>1:return 'Held duplicate sequence'
    if not present(J,K,L,M,O):return 'Held missing observation evidence'
    if [B,C,D,E]!=[J,K,L,M] or not count(M,1,200):return 'Held observed key mismatch'
    if not count(N):return 'Held missing or invalid actual words'
    if evidence[norm([O])]>1:return 'Held duplicate evidence'
    return 'Comparable words'
states={r:status(r) for r in rows};seen=set();markers={}
for r in rows:
    key=norm(vs(t,r,'BCD'));role=v(t,r,'F')
    markers[r]=None if role!='Required' else int(key not in seen)
    if role=='Required':seen.add(key)
for r in rows:
    st=states[r];m=markers[r];gap=v(t,r,'N')-v(t,r,'H') if st=='Comparable words' else None
    group=[s for s in rows if vs(t,s,'BC')==vs(t,r,'BC')];req=[s for s in group if v(t,s,'F')=='Required']
    declared=v(t,r,'G')
    complete=r==req[0] and len(req)==declared and all(states[s]=='Comparable words' and v(t,s,'G')==declared for s in req) and all(v(t,s,'F') in ['Required','Optional'] for s in group)
    total=[sum(v(t,s,'N') for s in req),sum(v(t,s,'H') for s in req)] if complete else [None,None]
    total.append(total[0]-total[1] if complete else None);expected=[st,m,gap,*total]
    assert vs(t,r,'PQRSTU')==expected,(r,vs(t,r,'PQRSTU'),expected)
    proof.append({'file':f,'row':r,'expected_P_to_U':expected});checks+=6
known=sum(m or 0 for m in markers.values());matched=sum(markers[r]==1 and states[r]=='Comparable words' for r in rows);held=sum(s.startswith('Held') for s in states.values())
kpis=[known,matched,known-matched,held];assert vs(d,6,'C')==[kpis[0]]
assert [v(d,r,'C') for r in range(6,10)]==kpis;checks+=4
# Dashboard group chart follows known keys, not word totals.
for r in range(12,16):
    g=v(d,r,'B');parts=[i for i in rows if v(t,i,'B')==g and markers[i]==1];ok=sum(states[i]=='Comparable words' for i in parts)
    actual=vs(d,r,'CD');assert actual==[ok,len(parts)-ok],(r,actual,[ok,len(parts)-ok]);checks+=2
chap={'kpis':kpis,'complete_group_A':[110,100,10],'complete_group_B':'blank despite comparable chapter -20'}
f='manuscript-cross-reference-target-coverage-audit.xlsx';w=x.load_workbook(E/f,data_only=True);t=w['Tracker'];d=w['Dashboard'];rows=list(range(6,21))
targets=Counter(norm(vs(t,r,'BCE')) for r in rows if v(t,r,'D')=='Target')
occ=Counter(norm(vs(t,r,'BCG')) for r in rows if v(t,r,'D')=='Occurrence')
evidence=Counter(norm([v(t,r,'O')]) for r in rows if v(t,r,'O'))
admin=Counter(norm([v(t,r,'A')]) for r in rows if v(t,r,'A'))
def gate(r):
    A,B,C,D,E,F,G,H,I,J,K,L,M,N,O=vs(t,r,'ABCDEFGHIJKLMNO')
    if not present(A):return 'Held missing record ID'
    if admin[norm([A])]>1:return 'Held duplicate record ID'
    if D not in ['Target','Occurrence']:return 'Held unclassified record type'
    if not present(B,C,E,F,I):return 'Held missing key or inventory evidence'
    if F not in ['Figure','Table','Section']:return 'Held invalid target type'
    if D=='Target':
        if targets[norm([B,C,E])]>1:return 'Held duplicate target ID'
        if present(G) or present(H) or any(present(z) for z in [J,K,L,M,N,O]):return 'Held unexpected target fields'
        return 'Target valid'
    if not present(G):return 'Held missing occurrence key'
    if H not in ['Required','Optional']:return 'Held unclassified role'
    if occ[norm([B,C,G])]>1:return 'Held duplicate occurrence'
    if not present(J,K,L,M,N,O):return 'Held missing resolution evidence'
    if [B,C,G,E,F]!=[J,K,L,M,N]:return 'Held observed resolution mismatch'
    if evidence[norm([O])]>1:return 'Held duplicate resolution evidence'
    return 'Occurrence valid'
gates={r:gate(r) for r in rows};final={};markers={};seen=set()
for r in rows:
    kind=v(t,r,'D');g=gates[r]
    if kind=='Target':s='Target inventoried' if g=='Target valid' else 'Held target inventory'
    elif g!='Occurrence valid':s=g
    else:
        match=sum(gates[i]=='Target valid' and vs(t,i,'BCEF')==vs(t,r,'BCEF') for i in rows)
        s='Resolved match' if match==1 else 'Held target missing or ambiguous'
    key=norm(vs(t,r,'BCG'));req=kind=='Occurrence' and v(t,r,'H')=='Required'
    marker=int(key not in seen) if req else None
    if req:seen.add(key)
    expected=[g,s,marker];assert vs(t,r,'PQR')==expected,(r,vs(t,r,'PQR'),expected)
    final[r]=s;markers[r]=marker;checks+=3;proof.append({'file':f,'row':r,'expected_P_to_R':expected})
known=sum(m or 0 for m in markers.values());matched=sum(markers[r]==1 and final[r]=='Resolved match' for r in rows)
kpis=[known,matched,known-matched,sum(z=='Held target inventory' for z in final.values()),sum(z.startswith('Held') for z in final.values()),sum(z=='Held unclassified record type' for z in final.values())]
assert [v(d,r,'C') for r in range(6,12)]==kpis;checks+=6
for r in range(13,16):
    g=v(d,r,'B');parts=[i for i in rows if v(t,i,'B')==g and markers[i]==1];ok=sum(final[i]=='Resolved match' for i in parts)
    assert vs(d,r,'CD')==[ok,len(parts)-ok];checks+=2
report={'test':'Independent Python row status, complete cohort arithmetic, marker/denominator, final target matching and dashboard cache comparisons on exact synthetic sources, not a new spreadsheet engine test.','rows':len(proof),'formula_status_or_cache_comparisons':checks,'chapter':chap,'cross_reference_kpis':kpis,'row_proof':proof}
(P/'qa/EXAMPLE-ARITHMETIC-VERIFICATION.json').write_text(json.dumps(report,indent=2)+'\n');print({k:v for k,v in report.items() if k!='row_proof'})

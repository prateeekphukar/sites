"""Independent Python checks of exact fictional example inputs and cached source outputs.
No spreadsheet engine, physical custody or stock action."""
from pathlib import Path
import openpyxl as x,json
P=Path(__file__).resolve().parents[1];E=P/'buyer/02-worked-examples'
def v(s,r,c):return s[f'{c}{r}'].value if isinstance(c,str) else s.cell(r,c).value
def vs(s,r,cols):return [v(s,r,c) for c in cols]
def valid_count(a):return isinstance(a,int) and not isinstance(a,bool) and 0<=a<=1000000
def accessories(s,r):
    if not v(s,r,'A'):return 'Held missing record ID',None
    slots=[[v(s,r,7+11*j+k) for k in range(11)] for j in range(3)]
    if any(any(ch in str(t[k]) for ch in '*?~') for t in slots for k in (0,1,3,4,6,7,10)):return 'Held wildcard identifier',None
    if len({t[0] for t in slots})!=3:return 'Held duplicate accessory alias',None
    if any((t[8]=='NONE' and t[9]!=0) or (t[8]=='DOCUMENTED' and t[9]==0) for t in slots):return 'Held invalid retained state/count',None
    o=[max(0,t[2]-t[5]-t[9]) for t in slots];e=[max(0,t[5]+t[9]-t[2]) for t in slots]
    return ('Held per-accessory excess' if any(e) else 'Custody partition recorded',o+e+[sum(o),sum(e)])
def receipts(s,r):
    if not v(s,r,'A'):return 'Held missing record ID',None
    order,cancel=vs(s,r,['G','J']);rec=[[v(s,r,13+9*j+k) for k in range(9)] for j in range(2)]
    if any(t[1]!=sum(t[k] for k in (2,3,4)) for t in rec):return 'Held receipt partition mismatch',None
    if any(t[7]>t[3] for t in rec):return 'Held release exceeds own hold',None
    gross=sum(t[1] for t in rec)
    if gross+cancel>order:return 'Held order over-recorded',None
    remain=[t[3]-t[7] for t in rec]
    return 'Receipt closure recorded',[gross,order-gross-cancel,sum(t[2]+t[7] for t in rec),sum(remain),sum(t[4] for t in rec),*remain]
def tickets(s,r):
    if not v(s,r,'A'):return 'Held missing record ID',None
    opening=v(s,r,'G');rec=[[v(s,r,10+8*j+k) for k in range(8)] for j in range(2)]
    if not all(valid_count(t[k]) for t in rec for k in (1,4,7)):return 'Held invalid reservation counts',None
    if sum(t[1] for t in rec)>opening:return 'Held reserve sum exceeds opening',None
    held=[t[1]-t[4]-t[7] for t in rec]
    if min(held)<0:return 'Held issue/release exceeds own reserve',None
    onhand=opening-sum(t[4] for t in rec)
    return 'Reservation closure recorded',[onhand,*held,sum(held),onhand-sum(held)]
def lineage(s,r):
    if not v(s,r,'A'):return 'Held missing record ID',None
    a,b,c=vs(s,r,['G','H','I'])
    if len({a,b,c})!=3:return 'Held reused declared alias',None
    if vs(s,r,['B','C','D','F'])!=vs(s,r,['U','V','W','X']):return 'Held observed scope/version/unit mismatch',None
    f=int(vs(s,r,['K','L'])==[a,b]);g=int(vs(s,r,['O','P'])==[b,c]);t=int(v(s,r,'S')==c)
    return ('Held lineage link mismatch' if not(f and g) else 'Held terminal mismatch' if not t else 'Lineage matched',[f,g,t,f+g])
specs=[
('repair-accessory-custody-partition-audit.xlsx',accessories,'AS',['AU','AV','AW','AX','AY','AZ','BA','BB']),
('repair-two-receipt-hold-release-closure.xlsx',receipts,'AJ',['AL','AM','AN','AO','AP','AQ','AR']),
('repair-two-ticket-reservation-release-closure.xlsx',tickets,'AG',['AI','AJ','AK','AL','AM']),
('repair-replacement-serial-alias-lineage-audit.xlsx',lineage,'Z',['AB','AC','AD','AE'])]
proof=[];comparable=0;cells=0
for name,fn,st,cols in specs:
    s=x.load_workbook(E/name,data_only=True)['Tracker']
    for r in range(6,13):
        status,nums=fn(s,r);assert v(s,r,st)==status,(name,r,status,v(s,r,st))
        actual=vs(s,r,cols);assert actual==(nums if nums is not None else [None]*len(cols)),(name,r,nums,actual)
        comparable+=nums is not None;cells+=len(cols)
        proof.append({'file':name,'row':r,'status':status,'independent_expected':nums if nums is not None else 'all blank'})
report={'test':'Independent Python record arithmetic and status checks against exact original synthetic cached rows; no new engine claim','sample_rows':len(proof),'comparable_rows':comparable,'held_blank_rows':len(proof)-comparable,'numeric_or_blank_cells':cells,'rows':proof}
(P/'qa/EXAMPLE-ARITHMETIC-VERIFICATION.json').write_text(json.dumps(report,indent=2)+'\n')
print({k:v for k,v in report.items() if k!='rows'})
s=x.load_workbook(E/'repair-accessory-custody-partition-audit.xlsx',data_only=True)['Tracker']
i=vs(s,7,['I','T','AE']);r=vs(s,7,['L','W','AH']);t=vs(s,7,['P','AA','AL'])
assert r[1]==0;r[1]=1;o=[max(0,a-b-c) for a,b,c in zip(i,r,t)];e=[max(0,b+c-a) for a,b,c in zip(i,r,t)];assert sum(i)-sum(r)-sum(t)==0 and o==[0,1,0] and e==[1,0,0]
report['counterfactual']={'source':'accessory example row7 W7 0→1 in independent Python only','pooled_net':0,'outstanding':o,'excess':e,'expected_state':'Held per-accessory excess','not_a_native_test':True}
(P/'qa/EXAMPLE-ARITHMETIC-VERIFICATION.json').write_text(json.dumps(report,indent=2)+'\n')

"""Independent integer arithmetic on exact original synthetic example rows; checks cached results only."""
from pathlib import Path
import openpyxl as x,json
P=Path(__file__).resolve().parents[1];E=P/'buyer/02-worked-examples'
def vals(s,r,cols):
    return [s[f'{c}{r}'].value for c in cols]
def discount(s,r):
    d=s[f'F{r}'].value;g=vals(s,r,['I','N','S']);p=vals(s,r,['J','O','T']);claim=vals(s,r,['K','P','U'])
    total=sum(g);f=[d*y//total for y in g];rem=[d*y%total for y in g];left=d-sum(f);rank=sorted(range(3),key=lambda j:(-rem[j],p[j]));a=[f[j]+int(j in rank[:left]) for j in range(3)]
    return ('Allocation matched' if a==claim else 'Held claimed allocation mismatch',[total,*f,*rem,left,*a,*[g[j]-a[j] for j in range(3)]])
def cumulative(s,r):
    n,q,q1,q2,c1,c2=vals(s,r,['F','G','K','P','L','Q']);first=n*q1//q;cum=n*(q1+q2)//q;second=cum-first
    return ('Allocation matched' if (first,second)==(c1,c2) else 'Held claimed allocation mismatch',[first,cum,second,cum,n-cum,q-q1-q2])
def tender(s,r):
    a,b,c,d,e,f=vals(s,r,['G','H','I','L','M','N']);remA=a-b;remB=d-e;overA=max(0,c-remA);overB=max(0,f-remB)
    return ('Origin caps matched' if not(overA or overB) else 'Held origin cap excess',[remA,remB,overA,overB,remA+remB,c+f,int(c+f<=remA+remB),int(not(overA or overB))])
def cash(s,r):
    a,b,c,d,e,claim,adj=vals(s,r,['H','I','J','K','L','N','O']);gross=a+b+c;cost=gross-d;impact=cost-e
    return ('Recovery arithmetic matched' if (cost,impact)==(claim,adj) else 'Held cash/adjusted claim mismatch',[gross,d,e,cost,impact])
specs=[
('return-order-discount-largest-remainder-audit.xlsx',discount,'W',['Y','Z','AA','AB','AC','AD','AE','AF','AG','AH','AI','AJ','AK','AL'],['Held missing record ID','Held duplicate priority','Held invalid gross/discount','Held invalid gross/discount']),
('return-partial-quantity-cumulative-minor-unit-allocation.xlsx',cumulative,'S',['U','V','W','X','Y','Z'],['Held missing record ID','Held invalid quantity/chronology','Held invalid quantity/chronology']),
('return-split-tender-origin-cap-audit.xlsx',tender,'Q',['S','T','U','V','W','X','Y','Z'],['Held missing record ID','Held invalid tender facts','Held invalid tender facts']),
('return-cash-versus-noncash-recovery-reconcile.xlsx',cash,'Q',['S','T','U','V','W'],['Held missing record ID','Held unit mismatch','Held invalid recovery facts'])]
proof=[]
for name,fn,st,cols,held in specs:
    s=x.load_workbook(E/name,data_only=True)['Tracker']
    for r in range(6,10):
        expected,nums=fn(s,r);assert s[f'{st}{r}'].value==expected
        assert nums==vals(s,r,cols),(name,r,nums,vals(s,r,cols))
        proof.append({'file':name,'row':r,'status':expected,'independent_numeric_expected':nums})
    for r,expected in enumerate(held,10):
        assert s[f'{st}{r}'].value==expected
        assert all(v is None for v in vals(s,r,cols))
        proof.append({'file':name,'row':r,'status':expected,'expected_outputs':'all blank'})
report={'test':'independent Python integer arithmetic compared to exact synthetic workbook caches; no new spreadsheet engine claim','sample_rows':len(proof),'valid_or_mismatch_rows':16,'malformed_rows':len(proof)-16,'numeric_or_blank_cells':sum(len(cols) * (4+len(held)) for _,_,_,cols,held in specs),'rows':proof}
(P/'qa/EXAMPLE-ARITHMETIC-VERIFICATION.json').write_text(json.dumps(report,indent=2)+'\n')
print({k:v for k,v in report.items() if k!='rows'})

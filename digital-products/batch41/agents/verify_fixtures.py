from pathlib import Path
import json,re,xml.etree.ElementTree as ET
from itertools import groupby
from jsonschema import Draft202012Validator
base=Path(__file__).resolve().parent
slugs=["study-planned-vs-actual-anchor-review-drift-audit","study-deadline-backward-spacing-slack-audit","study-three-item-indivisible-capacity-mask-audit","study-two-day-fifo-review-backlog-cohort-audit","study-week-mask-eligible-day-offset-audit","study-six-position-topic-run-transition-audit"]
items=[["planned_anchor","actual_review"],[],["item1","item2","item3"],["opening","day1","day2"],[],["pos1","pos2","pos3","pos4","pos5","pos6"]]
def calc(x,i):
    ids=[x['source_id'],x['observed_id']]+[x[a+'_id'] for a in items[i]]
    ev=[x['evidence'],x['source_evidence'],x['observed_evidence']]+[x[a+'_evidence'] for a in items[i]]
    if len(set(ids))!=len(ids) or len(set(ev))!=len(ev) or any(x[a+'_'+k]!=x[k] for a in ('source','observed') for k in ('scope_alias','revision','unit')):return None
    if i==0:
        D,j,k,C=[x[a] for a in ('D','i1','i2','C')]
        if C<D:return None
        return dict(F=D+j,N=D+j+k,R=C+k,drift=C-D-j)
    if i==1:
        E,b,g1,g2,S=[x[a] for a in ('E','b','g1','g2','S')]
        r1=E-b-g2-g1;return dict(r1=r1,r2=E-b-g2,r3=E-b,slack=r1-S,feasible=r1>=S)
    if i==2:
        options=[]
        for mask in range(8):
            selected=[j+1 for j in range(3) if mask&(1<<j)]
            minutes=sum(x['m'+str(j)] for j in selected);priority=sum(x['p'+str(j)] for j in selected)
            if minutes<=x['cap']:options.append((priority,len(selected),-minutes,-mask))
        p,c,m,k=max(options);return dict(mask=-k,priority=p,count=c,minutes=-m)
    if i==3:
        # Count queue records explicitly, not via claimed balances.
        q=[0]*x['B']+[1]*x['A1']; served=min(x['C1'],len(q));unused1=x['C1']-served;q=q[served:];end1=len(q);q += [2]*x['A2'];served=min(x['C2'],len(q));unused2=x['C2']-served;q=q[served:]
        return dict(oldRem=q.count(0),A1Rem=q.count(1),A2Rem=q.count(2),endDay1=end1,endDay2=len(q),unused1=unused1,unused2=unused2)
    if i==4:
        flags=[x['f'+str(j)] for j in range(7)];m=sum(flags)
        if not m:return None
        elapsed=0;remaining=x['K']
        while remaining:
            elapsed+=1;remaining-=flags[(x['D']+elapsed)%7]
        q,r=divmod(x['K']-1,m);return dict(m=m,q=q,r=r+1,elapsed=elapsed,due=x['D']+elapsed)
    a,b=x['role_a'],x['role_b'];seq=[x['topic'+str(j)] for j in range(1,7)]
    if a==b or any(t not in (a,b) for t in seq):return None
    runs=[len(list(g)) for _,g in groupby(seq)];longest=max(runs)
    return dict(countA=seq.count(a),countB=seq.count(b),transitions=len(runs)-1,longest=longest,within=longest<=x['bound'])
n=0
for i,s in enumerate(slugs):
    d=base/s;fx=json.loads((d/'fixtures.json').read_text());ins=Draft202012Validator(json.loads((d/'input.schema.json').read_text()));outs=Draft202012Validator(json.loads((d/'output.schema.json').read_text()))
    for c in [fx['valid_example']]+fx['additional_valid_examples']:
        x,y=c['input'],c['expected_output'];ins.validate(x);outs.validate(y);z=calc(x,i)
        if z is None:assert all(y[k] is None for k in x['claims']) and y['status']=='blocked' and not y['claims_match']
        else:
            assert all(y[k]==v for k,v in z.items()),(s,z,y)
            match=z==x['claims'];assert y['claims_match']==match and y['status']==('ready' if match and z.get('within',True) and z.get('feasible',True) else 'needs_information')
        n+=1
    for c in fx['invalid_input_examples']:assert not ins.is_valid(c['input'])
    for c in fx['invalid_output_examples']:assert not outs.is_valid(c['output'])
for s in base.parent.rglob('*.svg'):ET.parse(s)
for room in (base.parent/'obsidian-vaults').glob('*-room'):
    for note in room.rglob('*.md'):
        for link in re.findall(r'\[\[([^\]|]+)',note.read_text()):
            p=room/link
            assert (p if p.suffix else p.with_suffix('.md')).exists(),(note,link)
print(f'{n} semantic fixtures, schema, SVG and links checked; no native/model execution')

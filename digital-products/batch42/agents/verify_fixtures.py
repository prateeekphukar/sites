from pathlib import Path
import json,re,xml.etree.ElementTree as ET
from jsonschema import Draft202012Validator
base=Path(__file__).resolve().parent
slugs=["repair-accessory-custody-partition-audit","repair-revised-estimate-line-decision-crosswalk","repair-two-receipt-hold-release-closure","repair-two-ticket-reservation-release-closure","repair-replacement-serial-alias-lineage-audit","repair-two-wait-reason-exclusive-clock-audit"]
items=[["accessory1","accessory2","accessory3","retained1","retained2","retained3"],["current1","current2","current3","prior1","prior2","prior3"],["receipt1","receipt2","release1","release2","order","cancellation"],["ticket1","ticket2","reserve1","reserve2","issue1","issue2","release1","release2","opening"],["link1","link2","item1","item2","item3"],["approval_wait","parts_wait"]]
def calc(x,i):
    ids=[x['admin_id'],x['source_id'],x['observed_id']]+[x[a+'_id'] for a in items[i]]
    ev=[x['evidence'],x['source_evidence'],x['observed_evidence']]+[x[a+'_evidence'] for a in items[i]]
    if len(set(ids))!=len(ids) or len(set(ev))!=len(ev) or any(x[a+'_'+k]!=x[k] for a in ('source','observed') for k in ('scope_alias','revision','unit')):return None
    if any('*' in v or '?' in v or '[' in v or ']' in v for v in list(ids)+ev+[v for k,v in x.items() if isinstance(v,str)]):return None
    if i==0:
        b=[x['i'+str(j)]-sum(x[k+str(j)] for k in ('r','t','o')) for j in (1,2,3)]
        return {**{'balance'+str(j+1):v for j,v in enumerate(b)},**{'excess'+str(j+1):max(0,-v) for j,v in enumerate(b)},'within':all(v==0 for v in b)}
    if i==1:
        if x['prior_version']==x['revision'] or x['prior_recorded_version']!=x['prior_version'] or x['current_line_version']!=x['revision']:return None
        current=[x['c'+str(j)] for j in (1,2,3)]; prior=[x['p'+str(j)] for j in (1,2,3)]
        if len(set(current))!=3 or len(set(prior))!=3:return None
        lookup={a:(x['pf'+str(j+1)],x['decision'+str(j+1)]) for j,a in enumerate(prior)}
        classes=[]
        for j,a in enumerate(current):
            if a not in lookup:c='unmatched'
            elif lookup[a][0]!=x['cf'+str(j+1)]:c='changed'
            elif lookup[a][1]=='accepted':c='unchanged_accepted'
            else:c='nonaccepted'
            classes.append(c)
        return {**{'class'+str(j+1):c for j,c in enumerate(classes)},'unchanged':classes.count('unchanged_accepted'),**{c:classes.count(c) for c in ('changed','unmatched','nonaccepted')}}
    if i==2:
        gross=accepted=held=rejected=0
        for j in ('1','2'):
            g,a,h,r,l=[x[k+j] for k in ('g','a','h','r','l')]
            if g!=a+h+r or l>h:return None
            gross+=g;accepted+=a+l;held+=h-l;rejected+=r
        if gross+x['cancel']>x['order']:return None
        return dict(outstanding=x['order']-gross-x['cancel'],accepted=accepted,held=held,rejected=rejected,received=gross)
    if i==3:
        if x['res1']+x['res2']>x['opening']:return None
        on=x['opening'];held=0
        for j in ('1','2'):
            r,a,b=[x[k+j] for k in ('res','iss','rel')]
            if a+b>r:return None
            on-=a;held+=r-a-b
        return dict(onhand=on,held=held,unreserved=on-held)
    if i==4:
        A,B,C=[x[k] for k in ('A','B','C')]
        if len({A,B,C})!=3 or {(x['pred1'],x['succ1']),(x['pred2'],x['succ2'])}!={(A,B),(B,C)}:return None
        return dict(links=2,terminal=C,chain_ok=True)
    H,a,b,c,d=[x[k] for k in ('H','a0','a1','p0','p1')]
    if not(0<=a<=b<=H and 0<=c<=d<=H):return None
    A=set(range(a,b));B=set(range(c,d));u=len(A|B)
    return dict(approval_only=len(A-B),parts_only=len(B-A),both=len(A&B),neither=H-u,union=u,partition=H)
n=0
for i,s in enumerate(slugs):
    d=base/s; fx=json.loads((d/'fixtures.json').read_text());ins=Draft202012Validator(json.loads((d/'input.schema.json').read_text()));outs=Draft202012Validator(json.loads((d/'output.schema.json').read_text()))
    for c in [fx['valid_example']]+fx['additional_valid_examples']:
        x,y=c['input'],c['expected_output'];ins.validate(x);outs.validate(y);z=calc(x,i)
        if z is None:assert all(y[k] is None for k in x['claims']) and y['status']=='blocked' and not y['claims_match']
        else:
            assert all(y[k]==v for k,v in z.items()),(s,z,y)
            match=z==x['claims'];assert y['claims_match']==match and y['status']==('ready' if match and z.get('within',True) and (i!=1 or z['unchanged']==3) else 'needs_information')
        n+=1
    for c in fx['invalid_input_examples']:assert not ins.is_valid(c['input'])
    for c in fx['invalid_output_examples']:assert not outs.is_valid(c['output'])
for s in base.parent.rglob('*.svg'):ET.parse(s)
for room in (base.parent/'obsidian-vaults').glob('*-room'):
    for note in room.rglob('*.md'):
        for link in re.findall(r'\[\[([^\]|]+)',note.read_text()):
            p=room/link
            assert (p if p.suffix else p.with_suffix('.md')).exists(),(note,link)
print(f'{n} semantic fixtures validated; no native/model execution')

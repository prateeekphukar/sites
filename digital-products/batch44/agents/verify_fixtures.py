from pathlib import Path
import json,re,xml.etree.ElementTree as ET
from itertools import permutations
from jsonschema import Draft202012Validator
base=Path(__file__).resolve().parent
slugs=["salon-three-phase-staff-vs-station-occupancy-audit","salon-two-resource-grid-slot-intersection-audit","salon-three-request-distinct-station-matching-audit","salon-three-service-precedence-parallel-span-audit","salon-duration-snapshot-override-precedence-audit","salon-three-addon-included-minute-closure-audit"]
items=[["active","gap_release","finish","closure","staff","station"],["staff_window","station_window","grid","origin","duration"],["request1","request2","request3","station1","station2","station3","cell_AX","cell_AY","cell_AZ","cell_BX","cell_BY","cell_BZ","cell_CX","cell_CY","cell_CZ","claim_a","claim_b","claim_c"],["serviceA","serviceB","serviceC","resourceAB","resourceC","observed_Bstart"],["default","provider_override","appointment_override","historical_snapshot","historical_version"],["base","addon1","addon2","addon3"]]
def calc(x,i):
    ids=[x['admin_id'],x['source_id'],x['observed_id']]+[x[a+'_id'] for a in items[i]]
    ev=[x['evidence'],x['source_evidence'],x['observed_evidence']]+[x[a+'_evidence'] for a in items[i]]
    if len(set(ids))!=len(ids) or len(set(ev))!=len(ev) or any(x[a+'_'+k]!=x[k] for a in ('source','observed') for k in ('scope_alias','revision','unit')):return None
    if any(any(c in v for c in '*?[]') for v in x.values() if isinstance(v,str)):return None
    if i==0:
        s,A,G,F,C=[x[k] for k in ('s','A','G','F','C')]
        end=s+A+G+F+C
        return dict(gap_start=s+A,gap_end=s+A+G,end=end,station=end-s,staff=end-s-G,released=G)
    if i==1:
        a,b,c,d,D,g,o=[x[k] for k in ('staff0','staff1','station0','station1','D','g','o')]
        if a>=b or c>=d:return None
        lo=max(a,c);hi=min(b,d);starts=[z for z in range(o,hi+1,g) if z>=lo and z+D<=hi]
        return dict(lo=lo,hi=hi,count=len(starts),earliest=starts[0] if starts else None,latest=starts[-1] if starts else None)
    if i==2:
        req=[x['request'+a] for a in 'ABC'];stations=[x['station'+a] for a in 'XYZ'];claim=[x['claim'+a] for a in 'ABC']
        if len(set(req+stations))!=6 or len(set(claim))!=3 or set(claim)!=set(stations):return None
        matrix={a:{b:x[a+c] for b,c in zip(stations,'XYZ')} for a in 'ABC'}
        choices=[list(t) for t in permutations(stations) if all(matrix[a][b] for a,b in zip('ABC',t))]
        return dict(count=len(choices),permutations=choices,first=choices[0] if choices else None,eligible=claim in choices)
    if i==3:
        if x['AB_resource']==x['C_resource']:return None
        s,A,B,C=[x[k] for k in ('s','A','B','C')];Ae=s+A;Be=Ae+B;Ce=s+C
        return dict(Aend=Ae,Bstart=Ae,Bend=Be,Cend=Ce,elapsed=max(Be,Ce)-s,sum=A+B+C,overlap=min(Be,Ce)-s,observed_match=x['observed_Bstart']==Ae)
    if i==4:
        if x['historical_revision']==x['current_revision'] or x['current_revision']!=x['revision']:return None
        for k in ('provider','appointment'):
            if x[k+'_present'] != isinstance(x[k+'_minutes'],int):return None
        chosen=next((k for k in ('appointment','provider') if x[k+'_present']),'default');n=x[chosen+'_minutes'];h=x['historical_minutes']
        return dict(selected=n,source=chosen,history=h,delta=n-h)
    extras=[];selected=included=0
    for j in ('1','2','3'):
        e,i,q,u=[x[k+j] for k in ('e','i','q','u')]
        if not e and q:return None
        extras.append(0 if i else q*u);selected+=q;included+=q*i
    added=sum(extras);return dict(extras=extras,added=added,total=x['B']+added,selected=selected,included=included)
n=0
for i,s in enumerate(slugs):
    d=base/s;fx=json.loads((d/'fixtures.json').read_text());ins=Draft202012Validator(json.loads((d/'input.schema.json').read_text()));outs=Draft202012Validator(json.loads((d/'output.schema.json').read_text()))
    for c in [fx['valid_example']]+fx['additional_valid_examples']:
        x,y=c['input'],c['expected_output'];ins.validate(x);outs.validate(y);z=calc(x,i)
        if z is None:assert all(y[k] is None for k in x['claims']) and y['status']=='blocked' and not y['claims_match']
        else:
            assert all(y[k]==v for k,v in z.items()),(s,z,y)
            match=z==x['claims'];assert y['claims_match']==match and y['status']==('ready' if match and z.get('eligible',True) and z.get('observed_match',True) else 'needs_information')
        n+=1
    for c in fx['invalid_input_examples']:assert not ins.is_valid(c['input'])
    for c in fx['invalid_output_examples']:assert not outs.is_valid(c['output'])
for s in base.parent.rglob('*.svg'):ET.parse(s)
for room in (base.parent/'obsidian-vaults').glob('*-room'):
    for note in room.rglob('*.md'):
        for link in re.findall(r'\[\[([^\]|]+)',note.read_text()):
            p=room/link
            assert (p if p.suffix else p.with_suffix('.md')).exists(),(note,link)
print(f'{n} semantic fixtures and schema/graphics/wiki links checked; no model/native execution')

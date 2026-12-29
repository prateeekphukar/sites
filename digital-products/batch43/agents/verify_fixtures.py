from pathlib import Path
import json,re,xml.etree.ElementTree as ET
from jsonschema import Draft202012Validator
base=Path(__file__).resolve().parent
slugs=["booklet-fixed-vs-minimal-signature-padding-audit","booklet-saddle-sheet-four-position-claim-audit","booklet-three-section-side-parity-offset-audit","booklet-three-leaf-two-pass-permutation-audit","booklet-three-signature-complete-set-yield-audit","booklet-six-position-visible-folio-prefix-audit"]
items=[["page_count","signature_rule"],["front_left","front_right","back_left","back_right"],["section1","section2","section3"],["first1","first2","first3","second1","second2","second3"],["signature1","signature2","signature3","target"],["position1","position2","position3","position4","position5","position6"]]
def calc(x,i):
    ids=[x['admin_id'],x['source_id'],x['observed_id']]+[x[a+'_id'] for a in items[i]]
    ev=[x['evidence'],x['source_evidence'],x['observed_evidence']]+[x[a+'_evidence'] for a in items[i]]
    if len(set(ids))!=len(ids) or len(set(ev))!=len(ev) or any(x[a+'_'+k]!=x[k] for a in ('source','observed') for k in ('scope_alias','revision','unit')):return None
    if any(any(c in v for c in '*?[]') for v in x.values() if isinstance(v,str)):return None
    if i==0:
        P,S=x['P'],x['S']
        if S%4:return None
        full,rem=divmod(P,S);minimal=(P+3)//4*4;fixed=(full+bool(rem))*S
        return dict(q=full,r=rem,sig=full+int(bool(rem)),minimal=minimal,minimal_blanks=minimal-P,minimal_sheets=minimal//4,fixed=fixed,fixed_blanks=fixed-P,fixed_sheets=fixed//4)
    if i==1:
        L,N,k=x['L'],x['N'],x['k']
        if N%4 or k>N//4 or len({x['oFL'],x['oFR'],x['oBL'],x['oBR']})!=4:return None
        seq=list(range(L,L+N));j=2*(k-1);z=dict(FL=seq[-1-j],FR=seq[j],BL=seq[j+1],BR=seq[-2-j]);z['mismatch']=sum(z[a]!=x['o'+a] for a in ('FL','FR','BL','BR'));return z
    if i==2:
        cursor=x['p'];z={};total=0
        for j in ('1','2','3'):
            blank=int(cursor%2 != (1 if x['t'+j]=='odd' else 0));start=cursor+blank;end=start+x['l'+j]-1;cursor=end+1;total+=blank;z.update({'s'+j:start,'e'+j:end,'b'+j:blank})
        return {**z,'total':total,'next':cursor}
    if i==3:
        a=[x['f'+str(j)] for j in (1,2,3)];b=[x['s'+str(j)] for j in (1,2,3)]
        if len(set(a))!=3 or set(a)!=set(b):return None
        if x['mode']=='reverse':a=a[::-1]
        count=sum(a[j]==b[j] for j in range(3));return dict(matches=count,mismatch=3-count,**{'expected'+str(j+1):v for j,v in enumerate(a)})
    if i==4:
        us=[x['t'+str(j)]-x['h'+str(j)] for j in (1,2,3)]
        if min(us)<0:return None
        complete=min(us);return {**{'u'+str(j+1):u for j,u in enumerate(us)},'complete':complete,'short':max(0,x['T']-complete),**{'left'+str(j+1):u-complete for j,u in enumerate(us)},**{'def'+str(j+1):max(0,x['T']-u) for j,u in enumerate(us)}}
    flags=[x['f'+str(j)] for j in range(1,7)]; expected=[x['start']+sum(flags[:i]) if flag else 'BLANK' for i,flag in enumerate(flags)]
    return dict(numbered=sum(flags),next=x['start']+sum(flags),mismatch=sum(x['o'+str(i+1)]!=v for i,v in enumerate(expected)),**{'expected'+str(j+1):v for j,v in enumerate(expected)})
n=0
for i,s in enumerate(slugs):
    d=base/s;fx=json.loads((d/'fixtures.json').read_text());ins=Draft202012Validator(json.loads((d/'input.schema.json').read_text()));outs=Draft202012Validator(json.loads((d/'output.schema.json').read_text()))
    for c in [fx['valid_example']]+fx['additional_valid_examples']:
        x,y=c['input'],c['expected_output'];ins.validate(x);outs.validate(y);z=calc(x,i)
        if z is None:assert all(y[k] is None for k in x['claims']) and y['status']=='blocked' and not y['claims_match']
        else:
            assert all(y[k]==v for k,v in z.items()),(s,z,y)
            match=z==x['claims']; assert y['claims_match']==match and y['status']==('ready' if match and not z.get('mismatch',0) and not z.get('short',0) else 'needs_information')
        n+=1
    for c in fx['invalid_input_examples']:assert not ins.is_valid(c['input'])
    for c in fx['invalid_output_examples']:assert not outs.is_valid(c['output'])
for s in base.parent.rglob('*.svg'):ET.parse(s)
for room in (base.parent/'obsidian-vaults').glob('*-room'):
    for note in room.rglob('*.md'):
        for link in re.findall(r'\[\[([^\]|]+)',note.read_text()):
            p=room/link
            assert (p if p.suffix else p.with_suffix('.md')).exists(),(note,link)
print(f'{n} semantic fixtures, schemas, graphics and links checked; no actual model/native execution')

from pathlib import Path
import json,re,xml.etree.ElementTree as ET
from fractions import Fraction
from jsonschema import Draft202012Validator
base=Path(__file__).resolve().parent
slugs=["timecode-2997-drop-label-index-audit","timecode-24h-single-rollover-duration-audit","timecode-three-segment-rational-rounding-drift-audit","timecode-preserve-count-vs-duration-ratio-audit","timecode-ndf-nominal-clock-drift-audit","timecode-frame-to-sample-boundary-rational-audit"]
items=[["label","rate","observed_index"],["start_label","end_label","wrap_evidence"],["source_rate","destination_rate","segment1","segment2","segment3"],["source_rate","destination_rate","frame_count"],["nominal_rate","actual_rate","frame_count"],["frame_count","rational_rate","symbolic_sample_rate"]]
def rnd(n,d):
    return (Fraction(n,d)+Fraction(1,2)).__floor__()
def calc(x,i):
    ids=[x['admin_id'],x['source_id'],x['observed_id']]+[x[a+'_id'] for a in items[i]]
    ev=[x['evidence'],x['source_evidence'],x['observed_evidence']]+[x[a+'_evidence'] for a in items[i]]
    if len(set([x['scope_alias']]+ids+ev))!=1+len(ids)+len(ev) or any(x[a+'_'+k]!=x[k] for a in ('source','observed') for k in ('scope_alias','revision','unit')):return None
    if any(any(c in v for c in '*?[]') for v in x.values() if isinstance(v,str)):return None
    if i==0:
        h,m,s,f=[x[k] for k in ('h','m','s','f')]
        if s==0 and m%10!=0 and f<2:return None
        # Count omitted labels by earlier/current elapsed minute numbers.
        skips=2*sum(1 for t in range(1,h*60+m+1) if t%10);nom=(h*3600+m*60+s)*30+f
        return dict(nominal_index=nom,skip=skips,index=nom-skips)
    if i==1:
        start,end,wrap=x['start'],x['end'],x['wrap']
        if wrap!=(end<start):return None
        norm=end+(24*3600*24 if wrap else 0)
        return dict(normalized_end=norm,exclusive=norm-start,inclusive=norm-start+1)
    if i==2:
        a=x['src_D']*x['dst_N'];b=x['src_N']*x['dst_D'];fs=[x['F'+str(j)] for j in (1,2,3)]
        rounded=[rnd(F*a,b) for F in fs];s=sum(rounded);agg=rnd(sum(fs)*a,b);return dict(rounded=rounded,sum=s,aggregate=agg,delta=s-agg)
    if i==3:
        F,ns,ds,nd,dd=[x[k] for k in ('F','src_N','src_D','dst_N','dst_D')]
        ms=rnd(F*ds*1000,ns);unchanged=rnd(F*dd*1000,nd)
        return dict(target=rnd(F*ds*nd,ns*dd),src_ms=ms,unchanged_ms=unchanged,delta=unchanged-ms)
    if i==4:
        F,r=x['F'],x['r']
        if x['actual_N']!=r*1000:return None
        nom=rnd(F*1000,r);act=rnd(F*1001,r);return dict(nominal_ms=nom,actual_ms=act,drift=act-nom)
    F,N,D,S=[x[k] for k in ('F','N','D','S')];n=F*D*S;q,rem=divmod(n,N)
    return dict(denom=N,floor=q,rem=rem,ceil=q+int(rem>0),nearest=rnd(n,N))
n=0
for i,s in enumerate(slugs):
    d=base/s;fx=json.loads((d/'fixtures.json').read_text());ins=Draft202012Validator(json.loads((d/'input.schema.json').read_text()));outs=Draft202012Validator(json.loads((d/'output.schema.json').read_text()))
    for c in [fx['valid_example']]+fx['additional_valid_examples']:
        x,y=c['input'],c['expected_output'];ins.validate(x);outs.validate(y);z=calc(x,i)
        if z is None:assert all(y[k] is None for k in x['claims']) and y['status']=='blocked' and not y['claims_match']
        else:
            assert all(y[k]==v for k,v in z.items()),(s,z,y)
            match=z==x['claims'];assert y['claims_match']==match and y['status']==('ready' if match else 'needs_information')
        n+=1
    for c in fx['invalid_input_examples']:assert not ins.is_valid(c['input'])
    for c in fx['invalid_output_examples']:assert not outs.is_valid(c['output'])
for s in base.parent.rglob('*.svg'):ET.parse(s)
for room in (base.parent/'obsidian-vaults').glob('*-room'):
    for note in room.rglob('*.md'):
        for link in re.findall(r'\[\[([^\]|]+)',note.read_text()):
            p=room/link
            assert p.exists() or (room/(link+'.md')).exists(),(note,link)
print(f'{n} semantic fixtures, schemas, graphics and links verified; no model/native execution')

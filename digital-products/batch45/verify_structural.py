"""Independent structural and arithmetic example checks; no model or native app execution."""
from pathlib import Path
from collections import Counter
import csv,json,re,xml.etree.ElementTree as ET
from jsonschema import Draft202012Validator,FormatChecker
from novelty_reference import drop,rollover,rounding,preserve,ndf,sample
root=Path(__file__).resolve().parent
checks=links=csvs=svgs=prompts=rows=agent_cases=agent_malformed=prompt_cases=malformed=0
def unique(xs):
    return len(xs)==len(set(xs)) and all(isinstance(x,str) and x.strip()==x and x and not re.search(r'[*?\[\]]',x) for x in xs)
def required(s):
    global checks
    if isinstance(s,dict):
        if 'required' in s:
            assert all(k in s.get('properties',{}) for k in s['required']);checks+=len(s['required'])
        for v in s.values():required(v)
    elif isinstance(s,list):
        for v in s:required(v)
for d in sorted((root/'agents').iterdir()):
    if not d.is_dir():continue
    f=json.loads((d/'fixtures.json').read_text());ins=json.loads((d/'input.schema.json').read_text());outs=json.loads((d/'output.schema.json').read_text())
    for s in [ins,outs]:
        Draft202012Validator.check_schema(s);required(s)
    iv=Draft202012Validator(ins,format_checker=FormatChecker());ov=Draft202012Validator(outs,format_checker=FormatChecker())
    for c in [f['valid_example']]+f.get('additional_valid_examples',[]):
        iv.validate(c['input']);ov.validate(c['expected_output']);agent_cases+=1
    for c in f.get('invalid_input_examples',[]):
        assert not iv.is_valid(c['input']),(d,c['name']);agent_malformed+=1
    for c in f.get('invalid_output_examples',[]):
        assert not ov.is_valid(c['output']),(d,c['name']);agent_malformed+=1
for v in (root/'obsidian-vaults').iterdir():
    if not v.is_dir():continue
    names={x.stem for x in v.rglob('*.md')};paths={str(x.relative_to(v).with_suffix('')) for x in v.rglob('*.md')}
    for p in v.rglob('*.md'):
        for t in re.findall(r'\[\[([^\]]+)\]\]',p.read_text()):
            t=t.split('|')[0].split('#')[0].strip()
            if t:assert t in names or t in paths or (v/t).is_file(),(p,t)
            links+=1
for p in (root/'notion').rglob('*.csv'):
    with p.open(newline='',encoding='utf-8') as f:r=list(csv.reader(f))
    assert len(r)>=2 and len(set(r[0]))==len(r[0]) and all(len(x)==len(r[0]) for x in r),p
    csvs+=1;rows+=len(r)-1
for p in root.rglob('*.svg'):ET.parse(p);svgs+=1
def calc(a,slug):
    r=a['records'];nested=[z for w in r.values() if isinstance(w,list) for z in w if isinstance(z,dict)]+[w for w in r.values() if isinstance(w,dict) and 'id' in w]
    assert all(z['scope']==a['scope'] and z['unit']==a['unit'] and z['version']==a['version'] for z in nested)
    ev=[a['claimsEvidence']]+[v for k,v in r.items() if 'evidence' in k.lower() and isinstance(v,str)]+[v for z in nested for k,v in z.items() if 'evidence' in k.lower()]
    assert unique(ev+[a['groupId'],a['scope']]+[z['id'] for z in nested])
    if 'drop-label' in slug:
        assert (r['nominal'],r['numerator'],r['denominator'],r['mode'])==(30,30000,1001,'DF')
        x=r['label'];n=drop(*(x[k] for k in ('h','m','s','f')))
        return dict(zip(('totalMinutes','nominalIndex','skip','index'),[60*x['h']+x['m'],*n]))
    if 'rollover' in slug:
        assert r['mode']=='NDF24';x={z['kind']:z['index'] for z in r['records']};n=rollover(x['start'],x['end'],r['wrap'])
        return dict(zip(('normalizedEnd','exclusive','inclusive'),n))
    if 'rounding' in slug:
        n=rounding([z['F'] for z in r['segments']],r['src']['N'],r['src']['D'],r['dst']['N'],r['dst']['D'])
        return dict(zip(('roundedA','roundedB','roundedC','sumRounded','aggregateRounded','delta'),[*n[0],*n[1:]]))
    if 'preserve' in slug:
        n=preserve(r['frameRecord']['F'],r['src']['N'],r['src']['D'],r['dst']['N'],r['dst']['D'])
        return dict(zip(('target','source_ms','unchanged_ms','delta_ms'),n))
    if 'ndf-' in slug:
        assert r['mode']=='NDF' and r['actual']['N']==r['nominal']['rate']*1000 and r['actual']['D']==1001
        n=ndf(r['count']['F'],r['nominal']['rate'])
        return dict(zip(('nominal_ms','actual_ms','drift_ms'),n))
    if 'sample-boundary' in slug:
        n=sample(r['frameRecord']['F'],r['rate']['N'],r['rate']['D'],r['sampleRate']['S'])
        return dict(zip(('denominator','floor','remainder','ceil','nearest'),n))
    raise AssertionError(slug)
for p in (root/'prompts').rglob('output.schema.json'):
    s=json.loads(p.read_text());Draft202012Validator.check_schema(s);required(s)
    v=Draft202012Validator(s,format_checker=FormatChecker())
    a=json.loads((p.parent/'example.input.json').read_text());b=json.loads((p.parent/'example.output.json').read_text());v.validate(b);prompts+=1
    for x in [dict(b,unexpected='bad'),{k:w for k,w in b.items() if k!='derived'},dict(b,external_action_taken=True)]:
        assert not v.is_valid(x),(p,x);malformed+=1
    ts=json.loads((p.parent/'tests.json').read_text());assert len(ts)>=8 and all(c['model_executed'] is False for c in ts)
    cases=[(a,b)]+[(c['input_fixture'],c['expected_output_fixture']) for c in ts if 'input_fixture' in c]
    for x,y in cases:
        v.validate(y);assert y['scope']==x['scope'] and y['groupId']==x['groupId'] and y['logicalRequiredGroups']==1 and y['external_action_taken'] is False
        try:z=calc(x,p.parent.name)
        except AssertionError:
            assert y['status']=='hold' and all(w is None for w in y['derived'].values()),(p,y)
        else:
            assert z==y['derived'],(p,z,y)
            want='mismatch' if z!=x['claims'] else 'verified'
            assert y['status']==want,(p,want,y)
        prompt_cases+=1
print({'agent_required_schema_properties':checks,'agent_schema_fixture_examples':agent_cases,'agent_malformed_rejected':agent_malformed,'vault_links':links,'notion_csv':csvs,'notion_rows':rows,'svg':svgs,'prompt_schemas':prompts,'prompt_malformed_rejected':malformed,'prompt_independent_examples':prompt_cases,'prompt_written_cases':sum(len(json.loads(p.read_text())) for p in (root/'prompts').rglob('tests.json'))})

"""Independent structural and arithmetic example checks; no model or native app execution."""
from pathlib import Path
from collections import Counter
import csv,json,re,xml.etree.ElementTree as ET
from jsonschema import Draft202012Validator,FormatChecker
from novelty_reference import pad,saddle,parity,pass_order,complete,folio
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
    x=a['records']
    nested=[z for w in x.values() if isinstance(w,list) for z in w]
    assert all(z['scope']==a['scope'] and z['unit']==a['unit'] and z['version']==a['version'] for z in nested)
    ev=[val for k,val in x.items() if 'evidence' in k.lower()]+[val for z in nested for k,val in z.items() if 'evidence' in k.lower()]
    assert unique(ev+[a['groupId']]+[z['id'] for z in nested])
    if 'fixed-vs-minimal' in slug:
        v=pad(x['pageCount'],x['signatureSize'])
        return dict(zip(('full','remainder','signatures','minimalPages','minimalBlank','minimalSheets','fixedPages','fixedBlank','fixedSheets'),v))
    if 'saddle' in slug:
        o={z['id']:z['value'] for z in x['observations']};assert set(o)=={'FL','FR','BL','BR'}
        e,m=saddle(x['L'],x['N'],x['k'],x['orientation'],[o[k] for k in ('FL','FR','BL','BR')])
        return dict(zip(('FL','FR','BL','BR','mismatches'),[*e,m]))
    if 'parity' in slug:
        q=x['sections'];starts,ends,blanks,total,nxt=parity(x['p'],[z['length'] for z in q],[z['target'] for z in q])
        return dict(zip(('startA','startB','startC','endA','endB','endC','blankA','blankB','blankC','totalBlank','next'),[*starts,*ends,*blanks,total,nxt]))
    if 'permutation' in slug:
        exp,m,miss=pass_order([z['leaf'] for z in x['first']],x['rule'],[z['leaf'] for z in x['second']])
        return dict(zip(('expected1','expected2','expected3','matches','mismatches'),[*exp,m,miss]))
    if 'yield' in slug:
        q=x['rows'];us,c,sh,left,deficits=complete(x['target'],[z['total'] for z in q],[z['held'] for z in q])
        return dict(zip(('usableA','usableB','usableC','complete','short','leftoverA','leftoverB','leftoverC','deficitA','deficitB','deficitC'),[*us,c,sh,*left,*deficits]))
    if 'folio' in slug:
        q=x['rows'];exp,n,nxt,mis=folio(x['start'],[z['flag'] for z in q],[z['observed'] for z in q])
        return dict(zip(('numbered','next','mismatches',*[f'expectedP{i}' for i in range(1,7)]),[n,nxt,mis,*exp]))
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
        v.validate(y)
        assert y['scope']==x['scope'] and y['groupId']==x['groupId'] and y['logicalRequiredGroups']==1 and y['external_action_taken'] is False
        try:z=calc(x,p.parent.name)
        except AssertionError:
            assert y['status']=='hold' and all(w is None for w in y['derived'].values()),(p,y)
        else:
            assert z==y['derived'],(p,z,y)
            want='mismatch' if z!=x['claims'] or z.get('mismatches',0)>0 else 'hold' if z.get('short',0)>0 else 'verified'
            assert y['status']==want,(p,want,y)
        prompt_cases+=1
    if 'folio' in p.parent.name:
        for x in [dict(b,derived={k:w for k,w in b['derived'].items() if k!='expectedP1'}),dict(b,derived=dict(b['derived'],expectedP1=0))]:
            assert not v.is_valid(x);malformed+=1
print({'agent_required_schema_properties':checks,'agent_schema_fixture_examples':agent_cases,'agent_malformed_rejected':agent_malformed,'vault_links':links,'notion_csv':csvs,'notion_rows':rows,'svg':svgs,'prompt_schemas':prompts,'prompt_malformed_rejected':malformed,'prompt_independent_examples':prompt_cases,'prompt_written_cases':sum(len(json.loads(p.read_text())) for p in (root/'prompts').rglob('tests.json'))})

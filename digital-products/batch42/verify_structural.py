"""Independent structural and arithmetic example checks; no model or native app execution."""
from pathlib import Path
from collections import Counter
import csv,json,re,xml.etree.ElementTree as ET
from jsonschema import Draft202012Validator,FormatChecker
from novelty_reference import custody,crosswalk,receipts,reserves,lineage,wait_minutes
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
for p in (root/'prompts').rglob('output.schema.json'):
    s=json.loads(p.read_text());Draft202012Validator.check_schema(s);required(s)
    v=Draft202012Validator(s,format_checker=FormatChecker())
    a=json.loads((p.parent/'example.input.json').read_text());b=json.loads((p.parent/'example.output.json').read_text());v.validate(b);prompts+=1
    for x in [dict(b,unexpected='bad'),{k:w for k,w in b.items() if k!='derived'},dict(b,external_action_taken=True)]:
        assert not v.is_valid(x),(p,x);malformed+=1
    slug=p.parent.name;x=a['records']
    assert b['scope']==a['scope'] and b['groupId']==a['groupId'] and b['unclassified']==0 and b['logicalRequiredGroups']==1 and b['external_action_taken'] is False
    nested=[z for w in x.values() if isinstance(w,list) for z in w]
    assert all(z['scope']==a['scope'] and z['unit']==a['unit'] and z['version'] in (a['version'],x.get('priorVersion')) for z in nested)
    ev=[val for k,val in x.items() if 'evidence' in k.lower()]+[val for z in nested for k,val in z.items() if 'evidence' in k.lower()]
    assert unique(ev)
    if 'custody' in slug:
        r=x['rows'];assert len(r)==3 and unique([z['id'] for z in r]);o,e,_,_=custody([(z['intake'],z['returned'],z['retained']) for z in r])
        nn=[o[i]-e[i]-z['outstanding'] for i,z in enumerate(r)]
        want=dict(zip(('balanceA','balanceB','balanceC'),nn));want.update(totalIntake=sum(z['intake'] for z in r),totalOutstanding=sum(z['outstanding'] for z in r))
        assert all(z==0 for z in nn)
    elif 'crosswalk' in slug:
        assert x['priorVersion']!=a['version'] and all(z['version']==x['priorVersion'] for z in x['prior']) and all(z['version']==a['version'] for z in x['current'])
        n=crosswalk([(z['id'],z['fingerprint']) for z in x['current']],[(z['id'],z['fingerprint'],z['decision']) for z in x['prior']])
        want=dict(zip(('unchangedAccepted','changed','unmatched','nonaccepted'),n))
    elif 'receipt' in slug:
        r=x['rows'];assert unique([z['id'] for z in r])
        n=receipts(x['order'],x['cancel'],[tuple(z[k] for k in ('gross','accepted','held','rejected','release')) for z in r])
        want=dict(zip(('outstanding','acceptedPlusReleased','remainingHeld','rejected'),n[:4]))
    elif 'reservation' in slug:
        r=x['rows'];assert unique([z['id'] for z in r]);n=reserves(x['opening'],[tuple(z[k] for k in ('reserve','issue','release')) for z in r])
        want=dict(onhand=n[0],held=n[1]+n[2],unreserved=n[3])
    elif 'lineage' in slug:
        assert unique([z['id'] for z in nested]);ids=[z['id'] for z in x['items']]
        assert lineage(ids,[(z['from'],z['to']) for z in x['links']],x['declaredTerminal']) and ids[0]==x['declaredStart']
        want=dict(first=ids[0],middle=ids[1],terminal=ids[2],linkCount=2)
    elif 'clock' in slug:
        assert unique([z['id'] for z in nested]);rs={z['reason']:(z['start'],z['end']) for z in nested}
        n=wait_minutes(x['horizon'],rs['approval'],rs['parts'])
        want=dict(zip(('approvalOnly','partsOnly','both','neither','union'),n));want['partition']=sum(n[:4])
    else:raise AssertionError(slug)
    assert b['status']=='verified' and b['derived']==a['claims']==want,(slug,b,want)
    f=json.loads((p.parent/'tests.json').read_text());assert len(f)>=8 and all(c['model_executed'] is False for c in f)
    prompt_cases+=len(f)
print({'agent_required_schema_properties':checks,'agent_schema_fixture_examples':agent_cases,'agent_malformed_rejected':agent_malformed,'vault_links':links,'notion_csv':csvs,'notion_rows':rows,'svg':svgs,'prompt_schemas':prompts,'prompt_malformed_rejected':malformed,'prompt_independent_examples':prompts,'prompt_written_cases':prompt_cases})

"""Independent local synthetic fixture and structure checks; no model/native imports."""
from pathlib import Path
from collections import Counter
import csv,json,re,xml.etree.ElementTree as ET
from jsonschema import Draft202012Validator,FormatChecker
from novelty_reference import drift,backward,mask,fifo,week,sequence
root=Path(__file__).resolve().parent
checks=links=csvs=svgs=prompts=rows=agent_cases=prompt_cases=malformed=0
def unique(xs):return len(xs)==len(set(xs)) and all(isinstance(x,str) and x.strip()==x and x for x in xs)
for d in sorted((root/'agents').iterdir()):
 if not d.is_dir():continue
 f=json.loads((d/'fixtures.json').read_text());ins=json.loads((d/'input.schema.json').read_text());outs=json.loads((d/'output.schema.json').read_text())
 for s in [ins,outs]:
  Draft202012Validator.check_schema(s);checks+=1
  assert all(k in s['properties'] for k in s.get('required',[])),(d,s['title'])
 iv=Draft202012Validator(ins,format_checker=FormatChecker());ov=Draft202012Validator(outs,format_checker=FormatChecker())
 iv.validate(f['valid_example']['input']);ov.validate(f['valid_example']['expected_output']);checks+=2
 for case in f.get('invalid_input_examples',[]):assert not iv.is_valid(case['input']),(d,case['name']);checks+=1
 for case in f.get('invalid_output_examples',[]):assert not ov.is_valid(case['output']),(d,case['name']);checks+=1
 agent_cases+=1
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
 s=json.loads(p.read_text());Draft202012Validator.check_schema(s);v=Draft202012Validator(s,format_checker=FormatChecker())
 a=json.loads((p.parent/'example.input.json').read_text());b=json.loads((p.parent/'example.output.json').read_text());v.validate(b);prompts+=1
 for x in [dict(b,unexpected='bad'),{k:w for k,w in b.items() if k!='metrics'},dict(b,results='bad')]:
  assert not v.is_valid(x);malformed+=1
 slug=p.parent.name
 assert b['metrics']['logical_required_keys']==len(a['expected'])==len(b['results'])
 assert b['metrics']['verified']==sum(r['status']=='verified' for r in b['results'])
 for result in b['results']:
  e=next(z for z in a['expected'] if z['key']==result['key'])
  if 'six-position' in slug:
   recs=[z for z in a['observations'] if z.get('key')==result['key']]
   pos=sorted([z for z in recs if z['type']=='position'],key=lambda z:z['position'])
   claims=[z for z in recs if z['type']=='claim']
   valid=len(pos)==6 and len(claims)==1 and unique([z['id'] for z in recs]) and unique([z['ref'] for z in recs]) and all(z['version']==e['version'] and z['unit']==a['scope']['unit'] for z in recs) and [z['position'] for z in pos]==e['positions'] and unique(e['roles']) and all(z['role'] in e['roles'] for z in pos)
   keys=('countA','countB','transitions','longest_run','within')
   if valid:
    r=sequence([('A' if z['role']==e['roles'][0] else 'B') for z in pos],claims[0]['bound']);x={'claim':claims[0]}
   else:r=None;x={'claim':{}}
  else:
   x=next(x for x in a['observations'] if x.get('key')==result['key'])
   valid=bool(x['id'] and x['ref'] and x['version']==e['version'] and x['unit']==a['scope']['unit'])
   if 'anchor-review' in slug:
    plan=x['plan'];actual=x['actual']
    valid=valid and unique([plan['alias'],actual['alias']]) and unique([x['ref'],plan['evidence'],actual['evidence']]) and plan['alias']==e['plan'] and actual['alias']==e['actual']
    keys=('F','N','R','drift')
    try:r=drift(plan['D0'],plan['i1'],plan['i2'],actual['C'])
    except AssertionError:valid=False;r=None
   elif 'backward-spacing' in slug:
    keys=('r1','r2','r3','slack','feasible');r=backward(*(x[k] for k in ('E','S','b','g1','g2')))
   elif 'indivisible-capacity' in slug:
    items=sorted(x['items'],key=lambda z:z['position'])
    valid=valid and unique([x['ref'],*(z['evidence'] for z in items)]) and unique([z['alias'] for z in items]) and [z['alias'] for z in items]==e['items'] and [z['position'] for z in items]==[1,2,3]
    keys=('mask','priority','count','minutes');r=mask([z['minutes'] for z in items],[z['priority'] for z in items],x['cap'])
   elif 'fifo-review' in slug:
    z=[x['opening'],x['day1'],x['day2']]
    valid=valid and unique([x['ref'],*(p['evidence'] for p in z)]) and unique([p['alias'] for p in z]) and [p['alias'] for p in z]==[e[k] for k in ('opening','day1','day2')]
    keys=('oldRem','A1Rem','A2Rem','endDay1','endDay2','unused1','unused2')
    r=fifo(z[0]['B'],z[1]['arrivals'],z[2]['arrivals'],z[1]['capacity'],z[2]['capacity'])
   elif 'week-mask' in slug:
    keys=('m','q','r','elapsed','due')
    try:r=week(x['D'],x['mask'],x['K'])
    except AssertionError:valid=False;r=None
    if valid:assert result['h']==r[3]-7*r[1]
   else:raise AssertionError(slug)
  if not valid:
   assert result['status']=='hold' and result['claims_match'] is None
   assert all(result[k] is None or result[k]==[] for k in keys)
  else:
   assert r==tuple(result[k] for k in keys),(slug,result,r)
   assert result['claims_match']==(r==tuple(x['claim'][k] for k in keys))
   assert (result['status']=='verified')==(result['claims_match'] and ('six-position' not in slug or result['within']) and ('backward-spacing' not in slug or result['feasible']))
  prompt_cases+=1
print({'agent_schema_fixture_checks':checks,'agent_valid_fixture_examples':agent_cases,'vault_links':links,'notion_csv':csvs,'notion_rows':rows,'svg':svgs,'prompt_schemas':prompts,'prompt_malformed_rejected':malformed,'prompt_independent_examples':prompt_cases})

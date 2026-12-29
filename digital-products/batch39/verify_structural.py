"""Independent local synthetic fixture and structure checks; no model/native imports."""
from pathlib import Path
from collections import Counter
import csv,json,re,xml.etree.ElementTree as ET
from jsonschema import Draft202012Validator,FormatChecker
from novelty_reference import loss,cover,cycle,ratio,balanced,flex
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
  x=next(x for x in a['observations'] if x.get('key')==result['key']); e=next(z for z in a['expected'] if z['key']==result['key'])
  valid=bool(x['id'] and x['ref'] and x['version']==e['version'] and x['unit']==a['scope']['unit'])
  if 'loss-basis' in slug:
   keys=('additive','grossup','gap');r=loss(x['N'],x['p'])
  elif 'bounded-cover' in slug:
   z=x['packs']; valid=valid and unique([x['ref'],*(p['evidence'] for p in z)]) and unique([p['alias'] for p in z]) and [p['alias'] for p in z]==e['pack_ids']
   keys=('i','j','total','excess','feasible');r=cover(z[0]['size'],z[1]['size'],z[0]['cap'],z[1]['cap'],x['D'])
  elif 'zero-remainder' in slug:
   z=x['varieties'];valid=valid and unique([x['ref'],*(p['evidence'] for p in z)]) and unique([p['alias'] for p in z]) and [p['alias'] for p in z]==e['varieties']
   keys=('c1','c2','L','bunch1','bunch2');r=cycle(z[0]['a'],z[0]['b'],z[1]['a'],z[1]['b'])
  elif 'substitution' in slug:
   valid=valid and unique([x['original'],x['substitute']]) and unique([x['ref'],x['original_evidence'],x['substitute_evidence']]) and x['original']==e['original'] and x['substitute']==e['substitute']
   keys=('k','equivalent','used','unmet','unused');r=ratio(*(x[k] for k in ('N','P','A','r','s')))
  elif 'balanced' in slug:
   keys=('q','r','low','high','max','within');r=balanced(*(x[k] for k in ('T','N','lo','hi')))
  elif 'flex-pool' in slug:
   valid=valid and unique([x['roleA'],x['roleB'],x['pool']]) and unique([x['ref'],x['roleA_evidence'],x['roleB_evidence'],x['pool_evidence']]) and [x['roleA'],x['roleB']]==e['roles'] and x['pool']==e['pool']
   keys=('a','b','U','V','C');r=flex(*(x[k] for k in ('dA','dB','xA','xB','S')))
  else:raise AssertionError(slug)
  if not valid:
   assert result['status']=='hold' and result['claims_match'] is None
   assert all(result[k] is None or result[k]==[] for k in keys)
  else:
   assert r==tuple(result[k] for k in keys),(slug,result,r)
   assert result['claims_match']==(r==tuple(x['claim'][k] for k in keys))
   assert (result['status']=='verified')==(result['claims_match'] and ('balanced' not in slug or result['within']) and ('bounded-cover' not in slug or result['feasible']) and ('flex-pool' not in slug or result['U']==0))
  prompt_cases+=1
print({'agent_schema_fixture_checks':checks,'agent_valid_fixture_examples':agent_cases,'vault_links':links,'notion_csv':csvs,'notion_rows':rows,'svg':svgs,'prompt_schemas':prompts,'prompt_malformed_rejected':malformed,'prompt_independent_examples':prompt_cases})

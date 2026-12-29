"""Independent local fixture and structure checks; no model or native import execution."""
from pathlib import Path
from collections import Counter
from datetime import date,timedelta
import csv,json,re,xml.etree.ElementTree as ET,copy
from jsonschema import Draft202012Validator,FormatChecker
root=Path(__file__).resolve().parent
checks=links=csvs=svgs=prompts=rows=agent_cases=prompt_cases=malformed=0
for d in sorted((root/'agents').iterdir()):
 if not d.is_dir():continue
 f=json.loads((d/'fixtures.json').read_text());ins=json.loads((d/'input.schema.json').read_text());outs=json.loads((d/'output.schema.json').read_text())
 for s in [ins,outs]:Draft202012Validator.check_schema(s);checks+=1
 iv=Draft202012Validator(ins,format_checker=FormatChecker());ov=Draft202012Validator(outs,format_checker=FormatChecker())
 a=f['valid_example']['input'];b=f['valid_example']['expected_output'];iv.validate(a);ov.validate(b);checks+=2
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
 e=a['expected'][0];o=[x for x in a['observations'] if x.get('key')==e['key']];r=b['results'][0];slug=p.parent.name
 if 'path-collision' in slug:
  obs={x['key']:x['path'] for x in a['observations'] if x.get('path')}
  assert obs['F1']!=obs['F2'] and obs['F1'].lower()==obs['F2'].lower()==r['canonical']
  assert obs['F4'].lower().startswith(obs['F3'].lower()+'/') and not obs['F6'].lower().startswith(obs['F3'].lower()+'/')
  assert b['results'][2]['collision_type']=='prefix'
 elif 'byte-budget' in slug:
  assert sum(x['packed'] for x in o)==r['packed_total']==18<=e['max_total'] and max(x['packed'] for x in o)>e['max_per_slot']
  assert r['slot_results'][0]['delta']==o[0]['packed']-e['slots'][0]['raw']==-3 and r['per_slot_gate'] is False
 elif 'logical-item' in slug:
  got=Counter((x['base'],x['format']) for x in o);required={(x['base'],f) for x in e['items'] for f in x['formats']}
  assert sum(got.values())==len(required)==r['raw_file_records']==4 and sum(got[k]==1 for k in required)==r['exact_once_combinations']==2 and r['complete_items']==0
 elif 'blank-demo' in slug:
  assert e['role']=='INPUT_SAMPLE' and o[0]['state']=='EMPTY' and o[1]['state']=='SAMPLE' and r['status']=='verified'
  assert b['results'][1]['sample_leak'] is True and b['results'][2]['structural_mismatch'] is True
 elif 'reachability' in slug:
  edges=[(x['from'],x['to']) for x in o];nodes=set(e['nodes'])
  def reached(seed,ed):
   found={seed}
   for _ in nodes:found|={v for u,v in ed if u in found}
   return found
  raw=reached(e['start'],edges);via=reached(e['guide'],edges) if e['guide'] in raw else set();bypass=reached(e['start'],[(u,v) for u,v in edges if e['guide'] not in (u,v)])
  assert set(r['raw_reachable_required'])==raw&set(e['required'])=={'B'} and set(r['via_guide_required'])==via&set(e['required'])==set()
  assert set(r['bypass_only_required'])==(bypass-via)&set(e['required'])=={'B'} and r['disconnected_cycle_members']==['D']
  assert 'B' in reached(e['guide'],edges+[('C','B')])
 else:
  rs=[{x['capability'] for x in o if x['route']==k and x['status']=='SUPPORTED'} for k in e['routes']]
  required=set(e['required']);assert set.union(*rs)==required and not any(required<=x for x in rs) and r['eligible_routes']==0
 prompt_cases+=1
print({'agent_schema_fixture_checks':checks,'agent_valid_fixture_examples':agent_cases,'vault_links':links,'notion_csv':csvs,'notion_rows':rows,'svg':svgs,'prompt_schemas':prompts,'prompt_malformed_rejected':malformed,'prompt_independent_examples':prompt_cases})

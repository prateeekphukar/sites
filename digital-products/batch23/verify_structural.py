"""Independent local fixture and structure checks; no model or native import execution."""
from pathlib import Path
from collections import Counter
from decimal import Decimal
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
 # independently evaluate sample evidence populations and arithmetic
 assert len(b['results'])==b['known_required_count']==3
 slug=d.name
 if slug.startswith('video-ingest'):
  assert sum(x['status']=='required' for x in a['expected_clips'])==3
  valid=[x for x in a['expected_clips'] if x['status']=='required' and x['requirement_id']]
  assert sum(any(o['clip']==x['clip'] and o['state']=='copied' for o in a['ingest_records']) for x in valid)==b['copied_count']==1
 elif slug.startswith('video-edit'):
  pair=[(o['out_ms']-o['in_ms'],o['out_ms']-o['in_ms']-o['reported_duration_ms']) for k,o in zip(a['expected_segments'],a['observed_ranges']) if k['requirement_id']]
  assert pair==[(x['calculated_duration_ms'],x['difference_ms']) for x in b['results'][:2]]
 elif 'binder-pocket' in slug:
  assert len({(r['page'],r['pocket']) for r in a['expected_pockets']})==3
  assert sum(x['copy']==y['copy'] and x['requirement_id'] is not None for x,y in zip(a['expected_pockets'],a['observed_pockets']))==1
 elif 'set-variant' in slug:
  assert len({x['copy'] for x in a['copy_records'] if x['base_card']=='CARD-A' and x['variant']=='PLAIN' and x['ownership']=='owned'})==b['results'][0]['owned_count']==2
  assert not any(x['base_card']=='CARD-A' and x['variant']=='VAR-A' for x in a['copy_records']) and b['results'][1]['owned_count']==0
 elif 'rubric' in slug:
  assert [x['recorded_score'] for x in a['score_records'][:2]]==[0,3] and b['scored_count']==2 and b['complete_recorded_points'] is None
 else:
  total=sum(int(Decimal(x['weight_percent'])*100) for x in a['expected_categories'] if x['status']=='required')
  assert total==b['total_basis_points']==10000 and b['signed_gap_basis_points']==total-10000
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
 required=[x for x in a['expected'] if x.get('required',True)]
 assert len(required)==b['metrics']['logical_required_keys']
 assert sum(x['status']=='verified' for x in b['results'] if x['key'] in {z['key'] for z in required})==b['metrics']['verified']
 slug=p.parent.name
 if slug.startswith('video-ingest'):
  assert b['metrics']['recorded_copied']==1 and b['metrics']['recorded_failed']==1
 elif slug.startswith('video-edit'):
  o=a['observations'][1];assert o['out_ms']-o['in_ms']-o['reported_ms']==b['results'][1]['difference_ms']==50
 elif 'binder-pocket' in slug:
  assert Counter(x.get('copy') for x in a['observations'])['COPY-D']==b['metrics']['competing_copy_keys']==2
 elif 'set-variant' in slug:
  assert len({x['copy'] for x in a['observations'] if x.get('key')=='K1' and x.get('state')=='owned'})==b['results'][0]['owned_count']==2
 elif 'rubric' in slug:
  assert sum(x['maximum'] for x in required)==b['metrics']['total_declared_maximum']==15 and b['metrics']['complete_recorded_sum'] is None
 else:
  total=sum(int(Decimal(x['weight'])*100) for x in required)
  assert total==b['metrics']['required_weight_total_bp']==10000
 prompt_cases+=1
print({'agent_schema_fixture_checks':checks,'agent_independent_examples':agent_cases,'vault_links':links,'notion_csv':csvs,'notion_rows':rows,'svg':svgs,'prompt_schemas':prompts,'prompt_malformed_rejected':malformed,'prompt_independent_examples':prompt_cases})

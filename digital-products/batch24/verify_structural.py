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
 # independently evaluate sample evidence populations and arithmetic
 assert len(b['results'])==b['known_required_count']
 slug=d.name
 if 'selection-order' in slug:
  e=a['expected_selections'][0];o=a['order_observations'][0]
  assert e['quantity']==o['quantity']==0 and o['state']=='confirmed' and b['matched_count']==1
 elif 'allowance' in slug:
  assert a['chosen_lines'][0]['chosen_cents']-a['expected_lines'][0]['allowance_cents']==b['results'][0]['difference_cents']==200
  assert b['complete_difference_cents'] is None and b['results'][1]['difference_cents']==0
 elif 'booth' in slug:
  counts=Counter((x['session'],x['vendor']) for x in a['assignment_observations'] if x['state']=='assigned' and x['session'])
  assert counts['SES-A','VEN-A']==2 and counts['SES-B','VEN-A']==1 and b['assigned_count']==1
 elif 'carryback' in slug:
  line=a['stock_lines'][0];q=sum(x['quantity'] for x in a['disposition_events'] if x['sku']==line['sku'])
  closing=line['opening_count']+line['restock_count']-q
  assert closing==b['results'][0]['calculated_closing']==5 and closing-line['closing_count']==b['results'][0]['difference_count']==1
  assert b['results'][1]['calculated_closing']==0
 elif 'copy-loan' in slug:
  aa,bb,cc=a['loan_observations'][:3]
  assert aa['copy']==bb['copy'] and aa['checkout']<a['cutoff'] and bb['checkout']<aa['actual_return']
  assert b['results'][0]['state']==b['results'][1]['state']=='held_overlap'
  assert (date.fromisoformat(a['cutoff'])+timedelta(days=1)).isoformat()==b['results'][2]['interval_end_exclusive']
 else:
  final=a['opening_due']
  for o in a['renewal_observations'][:3]:
   assert o['prior_due']==final
   if o['state']=='approved':final=o['new_due']
   else:assert o['new_due'] is None
  assert final==a['reported_final_due']==b['calculated_final_due'] and b['final_matches']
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
 if 'selection-order' in slug:
  assert a['expected'][1]['quantity']==a['observations'][1]['quantity']==0 and b['metrics']['confirmed_exact']==2
 elif 'allowance' in slug:
  assert sum(x['allowance_cents'] for x in required)==b['metrics']['declared_group_allowance_cents']==2300
  assert b['results'][0]['difference_cents']==100 and b['results'][1]['difference_cents']==-100 and b['metrics']['group_difference_cents'] is None
 elif 'booth' in slug:
  obs=a['observations'];assert obs[1]['vendor']==obs[2]['vendor'] and obs[1]['session']==obs[2]['session']
  assert b['metrics']['conflicting_keys']==2 and b['metrics']['matched_assignments']==2
 elif 'carryback' in slug:
  e=a['expected'][0];r=b['results'][0];assert e['opening']+e['restock']-r['disposition_count']==r['calculated_carryback']==7
  assert b['results'][1]['difference']==2 and b['results'][2]['calculated_carryback']==0
 elif 'copy-loan' in slug:
  x,y=b['results'][:2];assert x['interval_end_exclusive']==y['interval_start']
  assert (date.fromisoformat(a['scope']['cutoff'])+timedelta(days=1)).isoformat()==y['interval_end_exclusive'] and b['metrics']['conflicting_loans']==2
 else:
  assert b['results'][0]['calculated_final_due']==a['expected'][0]['reported_final_due']
  assert b['results'][1]['calculated_final_due']!=a['expected'][1]['reported_final_due']
  assert not a['expected'][2]['attempt_keys'] and b['results'][2]['calculated_final_due']==a['expected'][2]['opening_due']
 prompt_cases+=1
print({'agent_schema_fixture_checks':checks,'agent_independent_examples':agent_cases,'vault_links':links,'notion_csv':csvs,'notion_rows':rows,'svg':svgs,'prompt_schemas':prompts,'prompt_malformed_rejected':malformed,'prompt_independent_examples':prompt_cases})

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
 if 'chapter-revision' in slug:
  e=a['expected_chapters'];o=a['count_observations'];assert o[0]['actual_count']-e[0]['planned_count']==b['results'][0]['difference_count']==20
  assert e[1]['planned_count']==o[1]['actual_count']==0 and b['complete_actual_count'] is None
 elif 'cross-reference' in slug:
  t={x['target_id']:x['type'] for x in a['target_inventory']};o=a['resolution_observations'];assert o[0]['resolved_target']==o[1]['resolved_target'] and t[o[0]['resolved_target']]=='figure' and b['matched_count']==2
 elif 'abstract-version' in slug:
  o=a['decision_observations'];assert o[0]['receipt'] and o[1]['receipt'] and o[2]['receipt'] is None and b['accepted_count']==b['declined_count']==b['pending_count']==1
 elif 'poster-board' in slug:
  e=a['expected_boards'];o=a['assignment_observations'];q=o[1];assert q['poster']==e[1]['poster'] and q['board']==e[1]['board'] and q['accepted_abstract_revision']!=e[1]['current_abstract_revision'] and b['results'][1]['state']=='held_stale_abstract'
  assert o[2]['asset_revision']!=e[2]['final_asset_revision'] and b['results'][2]['state']=='held_stale_asset'
  assert o[0]['poster']==o[5]['poster'] and o[0]['session']!=o[5]['session'] and b['confirmed_count']==2 and b['held_count']==7
 elif 'blind-sample' in slug:
  e=a['expected_codes'];o=a['reveal_observations'];assert o[1]['revealed_sample']==e[1]['expected_sample'] and o[1]['reveal_utc']<o[1]['round_close_utc'] and b['results'][1]['state']=='held_chronology'
  assert o[2]['seal_utc']>o[2]['blind_entry_utc'] and b['results'][2]['state']=='held_chronology'
  assert b['matched_count']==2 and b['unrevealed_count']==1 and b['held_count']==6
 else:
  scores=[x['ordinal_score'] for x in a['score_observations'] if x['record_type']=='observation'];assert len(scores)==3 and sum(scores)==b['complete_score_sum']==15 and sum(scores)/len(scores)==b['complete_mean']==5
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
 if 'chapter-revision' in slug:
  assert sum(x['planned'] for x in required)==b['metrics']['declared_plan_total']==2300
  assert a['observations'][0]['actual']-required[0]['planned']==b['results'][0]['difference']==100 and a['observations'][2]['actual']==0 and b['metrics']['actual_total'] is None
 elif 'cross-reference' in slug:
  t={x['id']:x['type'] for x in a['scope']['targets']};o=a['observations'];assert o[0]['resolved']==o[1]['resolved'] and t[o[0]['resolved']]=='figure' and o[2]['resolved'] not in t and b['metrics']['verified_targets']==2
 elif 'abstract-version' in slug:
  o=a['observations'];assert o[0]['decision_receipt'] and o[1]['decision_receipt'] is None and o[2]['revision']!=required[2]['revision'] and b['metrics']['final_receipt_records']==1
 elif 'poster-board' in slug:
  e=a['expected'];o=a['observations'];assert o[1]['poster']==e[1]['poster'] and o[1]['board']==e[1]['board'] and o[1]['decision']['abstract_revision']!=e[1]['abstract_revision']
  assert o[2]['asset']['asset_revision']!=e[2]['asset_revision'] and b['results'][1]['status']=='hold' and b['results'][2]['status']=='hold'
  assert b['metrics']['exact_confirmed_all_gates']==2 and b['metrics']['conflicting_keys']==2
 elif 'blind-sample' in slug:
  e=a['expected'];o=a['observations'];assert o[1]['sample']==e[1]['sample'] and o[1]['reveal']['at']<o[1]['round_close']['at'] and b['results'][1]['status']=='hold'
  assert o[2]['seal']['at']>o[2]['blind_entry']['at'] and b['results'][2]['status']=='hold'
  assert b['metrics']['exact_reveal_all_gates']==2 and b['metrics']['explicit_valid_unrevealed']==1
 else:
  o=a['observations'];assert (o[0]['score']+o[1]['score'])/2==b['results'][0]['mean']==4 and (o[2]['score']+o[3]['score'])/2==b['results'][1]['mean']==6 and o[4]['score']>10 and b['results'][2]['mean'] is None and not o[7]['id'] and b['results'][3]['mean'] is None
 prompt_cases+=1
print({'agent_schema_fixture_checks':checks,'agent_independent_examples':agent_cases,'vault_links':links,'notion_csv':csvs,'notion_rows':rows,'svg':svgs,'prompt_schemas':prompts,'prompt_malformed_rejected':malformed,'prompt_independent_examples':prompt_cases})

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
 from novelty_reference import sub,basis,inverse,residual,ledger,ratio
 slug=p.parent.name
 for result in b['results']:
  x=next(x for x in a['observations'] if x.get('key')==result['key'])
  if 'substitution' in slug:
   try:v=sub(x['old_starter'],x['h1_bps'],x['h2_bps'],x['old_fresh_water'])
   except AssertionError:assert all(result[k] is None for k in ('old_flour','old_water','new_water','new_starter','new_fresh_water','claims_match'))
   else:
    assert v==tuple(result[k] for k in ('old_flour','old_water','new_water','new_starter','new_fresh_water'))
    assert result['claims_match']==(v[3:]==(x['claim_new_starter'],x['claim_new_fresh_water']))
  elif 'basis' in slug:
   if x['F']+x['SF']==0:
    assert result['total_flour']==0 and result['total_water']==x['W']+x['SW'] and result['hydration_bps'] is None and result['salt_bps'] is None and result['claims_match'] is None
   else:
    v=basis(x['F'],x['W'],x['SF'],x['SW'],x['salt'])[:4]
    assert v==tuple(result[k] for k in ('total_flour','total_water','hydration_bps','salt_bps'))
    assert result['claims_match']==(v==tuple(x[k] for k in ('claim_total_flour','claim_total_water','claim_hydration_bps','claim_salt_bps')))
  elif 'inverse' in slug:
   try:v=inverse(x['M'],x['H'],x['S'],x['X'])
   except AssertionError:assert all(result[k] is None for k in ('flour','water','salt','extra','derived_total','claims_match'))
   else:
    assert v==tuple(result[k] for k in ('flour','water','salt','extra')) and sum(v)==result['derived_total']
    assert result['claims_match']==(v==tuple(x[k] for k in ('claim_F','claim_W','claim_salt','claim_extra')))
  elif 'class' in slug:
   v=residual(x['T'],x['A_bps'],x['starter_A'],x['starter_B'])
   assert v[:4]==tuple(result[k] for k in ('target_A','target_B','fresh_A','fresh_B'))
   if min(v[2:4])<0:assert result['fresh_total'] is None and result['claims_match'] is None
   else:
    assert v[4]==result['fresh_total'] and result['claims_match']==(v[2:]==tuple(x[k] for k in ('claim_fresh_A','claim_fresh_B','claim_fresh_total')))
  elif 'two-stage' in slug:
   stage=[tuple(z[k] for k in ('remove_F','remove_W','add_F','add_W')) for z in x['stages']]
   v1=ledger(x['opening_F'],x['opening_W'],stage[:1])[0]
   assert v1==(result['stage1_F'],result['stage1_W'])
   assert result['stage1_match']==(v1==(x['stages'][0]['claim_F'],x['stages'][0]['claim_W']))
   try:v2=ledger(*v1,stage[1:])[0]
   except AssertionError:assert result['stage2_F'] is None and result['stage2_W'] is None and result['stage2_match'] is None
   else:assert v2==(result['stage2_F'],result['stage2_W']) and result['stage2_match']==(v2==(x['stages'][1]['claim_F'],x['stages'][1]['claim_W']))
  else:
   try:v=ratio(x['T'],*x['ratio'],x['use'],x['reserve'])
   except AssertionError:assert result['components']==[] and result['leftover'] is None and result['claims_match'] is None
   else:
    assert list(v[:3])==result['components']
    if v[3]<0:assert result['leftover'] is None and result['claims_match'] is None
    else:assert v[3]==result['leftover'] and result['claims_match']==(list(v[:3])==x['claim_components'] and v[3]==x['claim_leftover'])
  prompt_cases+=1
print({'agent_schema_fixture_checks':checks,'agent_valid_fixture_examples':agent_cases,'vault_links':links,'notion_csv':csvs,'notion_rows':rows,'svg':svgs,'prompt_schemas':prompts,'prompt_malformed_rejected':malformed,'prompt_independent_examples':prompt_cases})

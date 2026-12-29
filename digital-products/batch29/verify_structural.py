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
 if 'drop-normalized' in slug:
  x=[z for z in o if z.get('type')=='assessment'];assert x[0]['earned']<x[1]['earned'] and x[0]['earned']*x[1]['max']>x[1]['earned']*x[0]['max']
  assert r['selected_drop']==x[1]['assessment'] and (r['after_earned'],r['after_possible'])==(3,5)
 elif 'remaining-point' in slug:
  final=e['possible']+e['remaining'];threshold=(e['target_bps']*final+9999)//10000
  assert threshold==r['threshold_numerator']==96 and threshold-e['earned']==r['minimum_required']==23>e['remaining']
 elif 'attempt-selection' in slug:
  from fractions import Fraction
  graded=[z for z in o if z.get('state')=='GRADED'];sel=max(graded,key=lambda z:(Fraction(z['earned'],z['max']),z['sequence']))
  assert sel['attempt']==r['selected'] and min(e['cap_bps'],sel['earned']*10000//sel['max'])==r['capped_bps']==7500
 elif 'status-conditioned' in slug:
  current=[z for z in o if z['state'] in ('GRADED','MISSING_ZERO')];pending=sum(z['max'] for z in o if z['state']=='NOT_GRADED')
  earned=sum(z['earned'] for z in current);possible=sum(z['max'] for z in current)
  assert (earned,possible,pending,possible+pending,earned+pending)==(r['current_earned'],r['current_possible'],r['pending_max'],r['final_possible'],r['final_max_earned'])==(8,20,10,30,18)
 elif 'late-step' in slug:
  delay=max(0,e['submitted']-e['due']-e['grace']);steps=(delay+e['step']-1)//e['step'];adjusted=min(e['original'],max(e['floor'],e['original']-steps*e['deduction']))
  assert (delay,steps,adjusted,e['original']-adjusted)==(r['post_grace_delay'],r['steps'],r['adjusted'],r['actual_deduction'])==(1,1,6,2)
 else:
  credits=sum(z['credits'] for z in o);quality=sum(z['credits']*z['quality_points_per_credit'] for z in o if z['include_quality']=='YES');claimed=sum(z['credits'] for z in o if z['earned_credit']=='YES')
  assert credits==r['attempted_credits']==6 and quality==r['quality_numerator']==18 and claimed-e['earned_cap']==r['excess']==3 and r['verified_earned'] is None
 prompt_cases+=1
print({'agent_schema_fixture_checks':checks,'agent_valid_fixture_examples':agent_cases,'vault_links':links,'notion_csv':csvs,'notion_rows':rows,'svg':svgs,'prompt_schemas':prompts,'prompt_malformed_rejected':malformed,'prompt_independent_examples':prompt_cases})

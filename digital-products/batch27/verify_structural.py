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
 if 'boundary' in slug:
  total=set(range(e['start'],e['end']));paused=set().union(*(set(range(x['start'],x['end'])) for x in o if x.get('type')=='pause'))
  net=total-paused;before=sum(i<e['boundary'] for i in net);after=len(net)-before
  assert (before,after,len(net))==(r['net_before'],r['net_after'],r['net_total'])==(20,20,40)
 elif 'overlap' in slug:
  x,y=[set(range(z['start'],z['end'])) for z in o]
  assert (len(x&y),len(x-y),len(y-x),len(x|y))==(r['contested'],r['first_exclusive'],r['second_exclusive'],r['unique_union'])==(30,30,30,90)
 elif 'rounding' in slug:
  m=[x['minutes'] for x in o if x.get('type')=='duration'];inc=e['increment'];up=lambda z:((z+inc-1)//inc)*inc
  assert (sum(m),sum(map(up,m)),up(sum(m)))==(r['exact'],r['per_session'],r['pooled'])==(14,30,15)
 elif 'rate-version' in slug:
  win=[(set(range(x['start'],x['end']))&set(range(e['start'],e['end'])),x['points_per_minute']) for x in o if x.get('type')=='rate_window']
  assert len(win[0][0]|win[1][0])==r['covered']==60 and not win[0][0]&win[1][0] and sum(len(z)*v for z,v in win)==r['total_points']==150
 elif 'retainer' in slug:
  c=[x for x in o if x.get('type')=='cohort'];eligible=sum(x['remainder'] for x in c if x['expiry_day']>e['cutoff_day']);expired=sum(x['remainder'] for x in c if x['expiry_day']<=e['cutoff_day'])
  assert eligible==r['eligible_prior']==40 and expired==r['expired']==40 and min(eligible,e['carry_cap'])+e['fresh']-90==r['remaining']==10
 else:
  total=sum(x['minutes'] for x in o if x.get('type')=='segment')
  assert total==r['replacement_minutes']==55 and total-e['old_minutes']==r['expected_delta']==-5
 prompt_cases+=1
print({'agent_schema_fixture_checks':checks,'agent_valid_fixture_examples':agent_cases,'vault_links':links,'notion_csv':csvs,'notion_rows':rows,'svg':svgs,'prompt_schemas':prompts,'prompt_malformed_rejected':malformed,'prompt_independent_examples':prompt_cases})

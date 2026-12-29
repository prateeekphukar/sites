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
 from novelty_reference import parity,sashing,border,backing,binding,precut
 slug=p.parent.name
 for result in b['results']:
  x=next(x for x in a['observations'] if x.get('key')==result['key'])
  if 'checkerboard' in slug:
   v=parity(x['R'],x['C'],x['top_left'])
   assert v==(result['expected_A'],result['expected_B']) and sum(v)==result['total']
   assert result['claims_match']==(v==(x['claimed_A'],x['claimed_B']))
  elif 'sashing' in slug:
   v=sashing(x['R'],x['C'])
   assert v==tuple(result[k] for k in ('horizontal','vertical','corners'))
   assert result['claims_match']==(v==tuple(x[k] for k in ('claim_H','claim_V','claim_corners')))
  elif 'border' in slug:
   v=border(x['baseW'],x['baseH'],[tuple(t[k] for k in ('L','R','T','B')) for t in x['tiers']])
   for i,(w,h) in enumerate(v,1):
    assert (w,h)==(result[f'tier{i}_W'],result[f'tier{i}_H'])
    assert result[f'tier{i}_match']==((w,h)==(x['tiers'][i-1]['claimW'],x['tiers'][i-1]['claimH']))
  elif 'backing' in slug:
   if sum(x['overlaps'])>=x['widths'][1]:
    assert all(result[k] is None for k in ('netW','netH','width_delta','height_delta','claims_match','target_met'))
   else:
    w,h=backing(x['widths'],x['heights'],x['overlaps'])
    assert (w,h,w-x['targetW'],h-x['targetH'])==tuple(result[k] for k in ('netW','netH','width_delta','height_delta'))
    assert result['claims_match']==((w,h)==(x['claimW'],x['claimH']))
    assert result['target_met']==(w>=x['targetW'] and h>=x['targetH'])
  elif 'binding' in slug:
   v=binding(x['W'],x['H'],x['n'],x['length'],x['overlap'])
   assert v==tuple(result[k] for k in ('net_closed','net_open_diagnostic','perimeter','surplus'))
   assert result['claims_match']==((v[0],v[2])==(x['claim_net'],x['claim_perimeter']))
   assert result['perimeter_met']==(v[3]>=0)
  else:
   c=x['components'];f,n,l=precut([z['stock'] for z in c],[z['required'] for z in c])
   assert result['components']==[{'alias':z['alias'],'floor_capacity':fc,'leftover':lf} for z,fc,lf in zip(c,f,l)]
   assert result['capacity']==n and result['claims_match']==(n==x['claim_capacity'] and l==[z['claim_leftover'] for z in c])
   assert result['target_met']==(n>=x['target'])
  prompt_cases+=1
print({'agent_schema_fixture_checks':checks,'agent_valid_fixture_examples':agent_cases,'vault_links':links,'notion_csv':csvs,'notion_rows':rows,'svg':svgs,'prompt_schemas':prompts,'prompt_malformed_rejected':malformed,'prompt_independent_examples':prompt_cases})

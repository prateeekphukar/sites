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
 from novelty_reference import grid,pivot,rotate,bounds_overlap,nine,ping
 slug=p.parent.name
 for result in b['results']:
  x=next(x for x in a['observations'] if x.get('key')==result['key'])
  if 'row-major' in slug:
   args=[x[k] for k in ('W','H','cellW','cellH','L','R','T','B','gapX','gapY','index')]
   try:v=grid(*args)
   except AssertionError:
    v=grid(*args[:-1],0);assert v[:3]==tuple(result[k] for k in ('cols','rows','capacity'))
    assert all(result[k] is None for k in ('row','col','x','y','claims_match'))
   else:
    keys=('cols','rows','capacity','row','col','x','y');assert v==tuple(result[k] for k in keys)
    assert result['claims_match']==(v==tuple(x['claim'][k] for k in keys))
  elif 'trim-pivot' in slug:
   try:v=pivot(*(x[k] for k in ('sourceW','sourceH','cropW','cropH','offsetX','offsetY','sourceX','sourceY')))
   except AssertionError:assert all(result[k] is None for k in ('expected_localX','expected_localY','reconstructed_sourceX','reconstructed_sourceY','outside_crop','claims_match'))
   else:
    recon=(x['offsetX']+x['localX'],x['offsetY']+x['localY'])
    assert v==(result['expected_localX'],result['expected_localY']) and recon==(result['reconstructed_sourceX'],result['reconstructed_sourceY'])
    assert result['outside_crop']==(not(0<=v[0]<x['cropW'] and 0<=v[1]<x['cropH']))
    assert result['claims_match']==(v==(x['localX'],x['localY']) and recon==(x['sourceX'],x['sourceY']))
  elif 'quarter-turn' in slug:
   v=rotate(*(x[k] for k in ('w','h','u','v','originX','originY')))
   assert v==tuple(result[k] for k in ('packedW','packedH','absX','absY'))
   claim=x['claim'];inv=(claim['absY']-x['originY'],x['h']-1-(claim['absX']-x['originX']))
   assert inv==(result['inverseU'],result['inverseV'])
   assert (result['localX'],result['localY'])==(v[2]-x['originX'],v[3]-x['originY'])
   assert result['claims_match']==(v==tuple(claim[k] for k in ('packedW','packedH','absX','absY')) and inv==(x['u'],x['v'])==(claim['inverseU'],claim['inverseV']))
  elif 'padded' in slug:
   a1,b1=[tuple(x[n][k] for k in ('x','y','w','h','p')) for n in ('A','B')]
   af,bf,area=bounds_overlap(x['atlasW'],x['atlasH'],a1,b1)
   def box(a):
    x,y,w,h,p=a;return [x-p,y-p,x+w+p,y+h+p]
   assert box(a1)==result['A_bounds'] and box(b1)==result['B_bounds'] and area==result['overlap_area'] and (af and bf)==result['both_in_bounds']
   c=x['claim'];assert result['claims_match']==(box(a1)==c['A_bounds'] and box(b1)==c['B_bounds'] and area==c['area'] and af==c['A_fits'] and bf==c['B_fits'] and (area==0)==c['disjoint'])
  elif 'nine-slice' in slug:
   v=nine(*(x[k] for k in ('sourceW','sourceH','targetW','targetH','L','R','T','B')));keys=('source_centerW','source_centerH','target_centerW','target_centerH')
   assert v==tuple(result[k] for k in keys)
   if min(v[:2])<=0 or min(v[2:])<0:assert result['claims_match'] is None
   else:assert result['claims_match']==(v==tuple(x['claim'][k] for k in keys))
  else:
   v=ping([z['alias'] for z in x['frames']],[z['duration'] for z in x['frames']])
   assert v==tuple(result[k] for k in ('expected_order','expected_count','expected_duration'))
   assert result['order_match']==(v[0]==x['claim_order']) and result['count_match']==(v[1]==x['claim_count']) and result['duration_match']==(v[2]==x['claim_duration'])
  prompt_cases+=1
print({'agent_schema_fixture_checks':checks,'agent_valid_fixture_examples':agent_cases,'vault_links':links,'notion_csv':csvs,'notion_rows':rows,'svg':svgs,'prompt_schemas':prompts,'prompt_malformed_rejected':malformed,'prompt_independent_examples':prompt_cases})

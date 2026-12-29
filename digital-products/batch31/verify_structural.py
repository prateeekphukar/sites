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
 from novelty_reference import fit,deficits,remnants,area_union,center,lot
 from math import ceil
 from fractions import Fraction
 slug=p.parent.name
 for result in b['results']:
  o=[x for x in a['observations'] if x.get('key')==result['key']]
  if 'deficit' in slug:
   valid=[x for x in o if x['id']]
   for x,output in zip(o,result['colors']):
    if not x['id']:assert output['required'] is None and output['deficit'] is None
    else:
     required=x['requiredP1']+x['requiredP2'];d=max(required-x['unreservedStock'],0)
     assert (required,d,ceil(Fraction(d,x['capacity'])))==(output['required'],output['deficit'],output['pack_equivalents'])
   if len(valid)==2:
    d,pk,tot,pool=deficits([(x['requiredP1'],x['requiredP2'],x['unreservedStock'],x['capacity']) for x in valid])
    assert (tot,pool)==(result['separate_pack_total'],result['pooled_lower_bound'])
   else:assert result['separate_pack_total'] is None and result['pooled_lower_bound'] is None
  else:
   x=o[0]
   if 'fabric-count' in slug:
    if not x['id']:assert result['requiredW'] is None and result['requiredH'] is None
    else:
     w,h,fw,fh=fit(x['W'],x['H'],x['count'],x['over'],x['L'],x['R'],x['T'],x['B'],x['pieceW'],x['pieceH'])
     assert (w,h,x['pieceW']-w,x['pieceH']-h)==(result['requiredW'],result['requiredH'],result['width_delta'],result['height_delta'])
     assert (result['baseW_num'],result['baseH_num'],result['denom'])==(x['W']*x['over']*254,x['H']*x['over']*254,x['count']*10)
   elif 'remnant' in slug:
    if not x['id']:assert result['bundle_capacity'] is None
    else:
     counts,left,cap,pooled=remnants([z['length'] for z in x['remnants']],x['continuous_length'],x['bundle_size'])
     assert ([z['segments'] for z in result['remnants']],[z['leftover'] for z in result['remnants']],result['bundle_capacity'],result['pooled_bundle_diagnostic'])==(counts,left,cap,pooled)
     assert result['segments_total']==sum(counts) and result['request_met']==(cap>=x['request'])
   elif 'rectangular' in slug:
    a1,a2,inter,u,gap=area_union(x['W'],x['H'],*(tuple(x[y][k] for k in ('x1','y1','x2','y2')) for y in ('rect1','rect2')))
    assert (a1,a2,inter,u,gap,x['claimed_union']==u,gap==0)==(result['area1'],result['area2'],result['intersection'],result['union'],result['uncovered'],result['claimed_match'],result['full_coverage'])
   elif 'half-cell' in slug:
    if not x['id']:assert result['expected_x2'] is None and result['expected_y2'] is None
    else:assert center(x['W'],x['H'],x['x2'],x['y2'])==tuple(result[k] for k in ('expected_x2','expected_y2','x_parity','y_parity','offset_x2','offset_y2'))
   else:
    if not x['id']:assert result['policy_pass'] is None
    else:
     largest,combined,eligible,policy=lot(*[z['length'] for z in x['lots']],x['need'],x['single_source']=='YES')
     assert (largest,combined,eligible,policy)==(result['largest'],result['combined'],len(result['single_candidates']),result['policy_pass'])
     assert result['single_candidates']==[z['alias'] for z in x['lots'] if z['length']>=x['need']]
  prompt_cases+=1
print({'agent_schema_fixture_checks':checks,'agent_valid_fixture_examples':agent_cases,'vault_links':links,'notion_csv':csvs,'notion_rows':rows,'svg':svgs,'prompt_schemas':prompts,'prompt_malformed_rejected':malformed,'prompt_independent_examples':prompt_cases})

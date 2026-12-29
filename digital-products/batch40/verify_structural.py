"""Independent local synthetic fixture and structure checks; no model/native imports."""
from pathlib import Path
from collections import Counter
import csv,json,re,xml.etree.ElementTree as ET
from jsonschema import Draft202012Validator,FormatChecker
from novelty_reference import strip,circles,scale,union,anchor,turn
root=Path(__file__).resolve().parent
checks=links=csvs=svgs=prompts=rows=agent_cases=prompt_cases=malformed=0
def unique(xs):return len(xs)==len(set(xs)) and all(isinstance(x,str) and x.strip()==x and x for x in xs)
for d in sorted((root/'agents').iterdir()):
 if not d.is_dir():continue
 f=json.loads((d/'fixtures.json').read_text());ins=json.loads((d/'input.schema.json').read_text());outs=json.loads((d/'output.schema.json').read_text())
 for s in [ins,outs]:
  Draft202012Validator.check_schema(s);checks+=1
  assert all(k in s['properties'] for k in s.get('required',[])),(d,s['title'])
 iv=Draft202012Validator(ins,format_checker=FormatChecker());ov=Draft202012Validator(outs,format_checker=FormatChecker())
 iv.validate(f['valid_example']['input']);ov.validate(f['valid_example']['expected_output']);checks+=2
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
 slug=p.parent.name
 assert b['metrics']['logical_required_keys']==len(a['expected'])==len(b['results'])
 assert b['metrics']['verified']==sum(r['status']=='verified' for r in b['results'])
 for result in b['results']:
  x=next(x for x in a['observations'] if x.get('key')==result['key']); e=next(z for z in a['expected'] if z['key']==result['key'])
  valid=bool(x['id'] and x['ref'] and x['version']==e['version'] and x['unit']==a['scope']['unit'])
  if 'mixed-orientation' in slug:
   keys=('YN','YR','i','j','total');r=strip(*(x[k] for k in ('W','H','a','b','g')))
   if valid:
    assert result['cN']==(x['W']+x['g'])//(x['a']+x['g']) and result['cR']==(x['W']+x['g'])//(x['b']+x['g'])
  elif 'staggered-circle' in slug:
   keys=('A','B','R','total')
   try:r=circles(*(x[k] for k in ('W','H','d','g','p','v','o')))
   except AssertionError:valid=False;r=None
  elif 'anisotropy' in slug:
   h=x['horizontal'];v=x['vertical'];valid=valid and unique([h['alias'],v['alias']]) and unique([x['ref'],h['evidence'],v['evidence']]) and h['alias']==e['horizontal'] and v['alias']==e['vertical']
   keys=('xb','yb','cross','denom','within');r=scale(h['target'],v['target'],h['measured'],v['measured'],x['t'])
  elif 'overlap-union' in slug:
   z=x['rects'];valid=valid and unique([x['ref'],*(p['evidence'] for p in z)]) and unique([p['alias'] for p in z]) and [p['alias'] for p in z]==e['rects']
   keys=('iw','ih','overlap','union','uncovered')
   try:r=union(x['W'],x['H'],*([p[k] for k in ('x0','y0','x1','y1')] for p in z))
   except AssertionError:valid=False;r=None
  elif 'anchor' in slug:
   z=x['anchors'];valid=valid and unique([x['ref'],*(p['evidence'] for p in z)]) and unique([p['alias'] for p in z]) and [p['alias'] for p in z]==e['anchors']
   keys=('dxA','dyA','dxB','dyB','maxDifference','within')
   try:r=anchor(x['W'],x['H'],(z[0]['source'],z[0]['observed']),(z[1]['source'],z[1]['observed']),x['t'])
   except AssertionError:valid=False;r=None
  elif 'quarter-turn' in slug:
   src=x['source'];o=x['observed'];valid=valid and unique([src['alias'],o['alias']]) and unique([x['ref'],src['evidence'],o['evidence']]) and src['alias']==e['source'] and o['alias']==e['observed']
   keys=('newW','newH','rx','ry','rw','rh')
   try:r=turn(*(src[k] for k in ('W','H','x','y','w','h')))
   except AssertionError:valid=False;r=None
   x=dict(x,claim=o)
  else:raise AssertionError(slug)
  if not valid:
   assert result['status']=='hold' and result['claims_match'] is None
   assert all(result[k] is None or result[k]==[] for k in keys)
  else:
   assert r==tuple(result[k] for k in keys),(slug,result,r)
   assert result['claims_match']==(r==tuple(x['claim'][k] for k in keys))
   assert (result['status']=='verified')==(result['claims_match'] and (not ('anchor' in slug or 'anisotropy' in slug) or result['within']))
  prompt_cases+=1
print({'agent_schema_fixture_checks':checks,'agent_valid_fixture_examples':agent_cases,'vault_links':links,'notion_csv':csvs,'notion_rows':rows,'svg':svgs,'prompt_schemas':prompts,'prompt_malformed_rejected':malformed,'prompt_independent_examples':prompt_cases})

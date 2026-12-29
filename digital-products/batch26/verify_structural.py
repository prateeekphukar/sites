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
 slug=p.parent.name; e=a['expected']; o=a['observations']; r=b['results']
 if slug.startswith('archive-accession'):
  counts=[sum(x.get('type')=='observation' and x.get('key')==e[0]['key'] and bool(x.get('id')) and x['start']<=n<=x['end'] for x in o) for n in range(e[0]['start'],e[0]['end']+1)]
  assert counts==[x['covering'] for x in r[0]['numbers']]==[1,1,2,1,1]
  assert sum(x>1 for x in counts)==r[0]['overlaps']==1
 elif slug.startswith('archive-multipart'):
  seen=Counter(x['ordinal'] for x in o if x.get('key')==e[0]['key'] and x.get('type')=='observation')
  assert sum(seen.values())==e[0]['required_count']==2
  assert [x for x in range(1,3) if not seen[x]]==r[0]['missing_ordinals']==[2]
  assert [x for x in seen if seen[x]>1]==r[0]['duplicate_ordinals']==[1]
 elif slug.startswith('archive-finding'):
  assert o[1]['current']==e[1]['new_location'] and o[1]['move']['old_location']!=e[1]['old_location']
  assert r[1]['status']=='hold'
 elif slug.startswith('genealogy-source'):
  group=[x for x in o if x.get('key')==e[0]['key'] and x.get('kind')=='DERIVATIVE']
  assert len(group)==r[0]['valid_citations']==2 and len({x['root'] for x in group})==r[0]['distinct_roots']==1<e[0]['minimum_roots']
 elif slug.startswith('genealogy-search'):
  group=[x for x in o if x.get('key')==e[0]['key'] and x.get('type')=='observation']
  done={y for x in group if x['outcome'] in ('FOUND','NO_RESULT') for y in range(x['start'],x['end']+1)}
  assert sorted(done)==r[0]['covered_years']==[1800,1801,1802,1803]
  assert set(range(e[0]['start'],e[0]['end']+1))-done==set(r[0]['inaccessible_only_years'])=={1804}
 else:
  group=[x for x in o if x.get('key')==e[0]['key'] and x.get('state')=='REVIEWED']
  assert len(group)==r[0]['reviewed']==3 and len({x['value'] for x in group})==r[0]['distinct_values']==2 and r[0]['conflict'] is True
 prompt_cases+=1
print({'agent_schema_fixture_checks':checks,'agent_valid_fixture_examples':agent_cases,'vault_links':links,'notion_csv':csvs,'notion_rows':rows,'svg':svgs,'prompt_schemas':prompts,'prompt_malformed_rejected':malformed,'prompt_independent_examples':prompt_cases})

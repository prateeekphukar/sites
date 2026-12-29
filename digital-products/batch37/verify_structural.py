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
 from novelty_reference import periodic,airtime,nested,partition,phase,delta
 slug=p.parent.name
 for result in b['results']:
  x=next(x for x in a['observations'] if x.get('key')==result['key'])
  if 'periodic' in slug:
   v=periodic(*(x[k] for k in ('epoch','L','o','d','a','b')))
   assert v==tuple(result[k] for k in ('count','first','last')) and result['claims_match']==(v==tuple(x[k] for k in ('claim_count','claim_first','claim_last')))
  elif 'airtime' in slug:
   z=x['slots']; dur=[k['duration'] for k in z]; count=[k['count'] for k in z]
   if sum(count)==0:
    assert result['target_duration']==result['total_duration']==result['target_count']==result['total_count']==0 and result['airtime_bps'] is result['count_share_bps'] is result['claims_match'] is None
   else:
    v=airtime(dur,count)
    assert v==tuple(result[k] for k in ('target_duration','total_duration','airtime_bps','count_share_bps')) and result['target_count']==count[0] and result['total_count']==sum(count)
    assert result['claims_match']==(v[:3]==tuple(x[k] for k in ('claim_num','claim_den','claim_bps')))
  elif 'nested' in slug:
   child=x['child'];z=x['A'];B=child['B'];C=child['C']
   v=nested(z['duration'],z['count'],B['duration'],B['count'],C['duration'],C['count'],child['repeat'])
   keys=('child_duration','child_count','root_duration','root_count')
   assert v==tuple(result[k] for k in keys) and result['claims_match']==(v==tuple(x['claim'][k] for k in keys))
  elif 'daypart' in slug:
   B=x['B'];C=x['C'];v=partition(x['horizon'],B['start'],B['end'],B['priority'],C['start'],C['end'],C['priority'])
   keys=('A','B','C','conflict','total');assert v==tuple(result[k] for k in keys)
   assert result['claims_match']==(v==tuple(x['claim'][k] for k in keys))
   assert (result['status']=='verified')==(result['claims_match'] and v[3]==0)
  elif 'phase' in slug:
   e=next(z for z in a['expected'] if z['key']==result['key'])
   A=x['screenA'];B=x['screenB'];refs=[x['ref'],A['evidence'],B['evidence']]
   valid=(A['alias']!=B['alias'] and A['alias']==e['screenA_alias'] and B['alias']==e['screenB_alias'] and A['version']==B['version']==e['version'] and len(set(refs))==len(refs) and 0<=x['tol']<=x['L']//2)
   keys=('phaseA','phaseB','raw','circular','within')
   if valid:
    v=phase(x['L'],A['elapsed'],B['elapsed'],x['tol']);assert v==tuple(result[k] for k in keys)
    assert result['claims_match']==(v==tuple(x['claim'][k] for k in keys))
   else:assert result['status']=='hold' and result['evidence_gate']!='valid' and all(result[k] is None for k in (*keys,'claims_match'))
  else:
   pr=x['prior'];cu=x['current'];reset=x['reset']
   try:
    if pr['generation']==cu['generation']:assert reset is None;v=delta(pr['count'],cu['count'])
    else:
     assert reset and reset['old_generation']==pr['generation'] and reset['new_generation']==cu['generation'] and pr['sequence']<reset['sequence']<cu['sequence']
     v=delta(pr['count'],cu['count'],reset['old_terminal'],reset['new_opening'])
   except AssertionError:assert all(result[k] is None for k in ('pre','post','total','claims_match'))
   else:
    keys=('pre','post','total');assert v==tuple(result[k] for k in keys) and result['claims_match']==(v==tuple(x['claim'][k] for k in keys))
  prompt_cases+=1
print({'agent_schema_fixture_checks':checks,'agent_valid_fixture_examples':agent_cases,'vault_links':links,'notion_csv':csvs,'notion_rows':rows,'svg':svgs,'prompt_schemas':prompts,'prompt_malformed_rejected':malformed,'prompt_independent_examples':prompt_cases})

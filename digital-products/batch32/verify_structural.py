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
 from novelty_reference import aggregate,mini,ranks,winner,bye_check,mixer
 from itertools import combinations
 from collections import Counter
 slug=p.parent.name
 for result in b['results']:
  o=[x for x in a['observations'] if x.get('key')==result['key']]
  e=next(x for x in a['expected'] if x['key']==result['key'])
  if 'shared-competition' in slug:
   if not all(x['id'] for x in o):assert result['ranks']==[] and result['claims_match'] is None
   else:
    d=ranks([(x['alias'],x['points'],x['for'],x['against']) for x in o])
    assert result['ranks']==[{'alias':x['alias'],'diff':x['for']-x['against'],'rank':d[x['alias']]} for x in o]
    assert result['claims_match']==all(x['claimed']==d[x['alias']] for x in o)
  else:
   x=o[0]
   if 'two-leg' in slug:
    d=aggregate([(z['home'],z['away'],z['home_score'],z['away_score']) for z in x['legs']])
    assert (result['aggregate_A'],result['aggregate_B'])==(d[e['A']],d[e['B']])
    assert result['claim_matches']==(d==x['claimed']) and result['tied']==(d[e['A']]==d[e['B']])
   elif 'tied-trio' in slug:
    g=[(z['home'],z['away'],z['hs'],z['as']) for z in x['games']]
    if len({tuple(sorted(z[:2])) for z in g})!=3:assert result['table']==[] and result['claim_matches'] is None
    else:
     v=mini(e['teams'],g)
     assert result['table']==[dict(zip(('team','points','for','against','diff'),(k,*v[k]))) for k in e['teams']]
     assert result['claim_matches']==all(z['points']==v[z['team']][0] and z['diff']==v[z['team']][3] for z in x['claimed'])
   elif 'semifinal' in slug:
    wins=[winner(*(x[k][field] for field in ('home','away','hs','as'))) for k in ('semi1','semi2')]
    assert wins==[result['semi1_winner'],result['semi2_winner']]
    assert [None if v is None else v==x['final_slots'][i] for i,v in enumerate(wins)]==[result['slot1_match'],result['slot2_match']]
   elif 'bye-round' in slug:
    rr=[(*z['played'],z['bye']) for z in x['rounds']]
    partitions,pairs,byes,_,_=bye_check(e['aliases'],rr)
    assert result['invalid_partition_rounds']==[i+1 for i,z in enumerate(rr) if set(z)!=set(e['aliases'])]
    assert result['pair_counts']==[{'pair':'/'.join(z),'count':pairs[z]} for z in combinations(e['aliases'],2)]
    assert result['bye_counts']==[{'alias':k,'count':byes[k]} for k in e['aliases']]
   else:
    rr=[(tuple(z['pair1']),tuple(z['pair2'])) for z in x['rounds']]
    invalid=[i+1 for i,z in enumerate(rr) if set(z[0]+z[1])!=set(e['aliases'])]
    valid=[z for i,z in enumerate(rr) if i+1 not in invalid]
    _,pairs,opp,_,_=mixer(e['aliases'],valid)
    cs=list(combinations(e['aliases'],2))
    assert result['invalid_partition_rounds']==invalid
    assert result['partnership_counts']==[{'pair':'/'.join(z),'count':pairs[z]} for z in cs]
    assert result['opponent_counts']==[{'pair':'/'.join(z),'count':opp[z]} for z in cs]
    assert result['missing_partnerships']==['/'.join(z) for z in cs if pairs[z]==0]
    assert result['repeated_partnerships']==['/'.join(z) for z in cs if pairs[z]>1]
    assert result['underrepresented_opponents']==['/'.join(z) for z in cs if opp[z]<2] and result['overrepresented_opponents']==['/'.join(z) for z in cs if opp[z]>2]
  prompt_cases+=1
print({'agent_schema_fixture_checks':checks,'agent_valid_fixture_examples':agent_cases,'vault_links':links,'notion_csv':csvs,'notion_rows':rows,'svg':svgs,'prompt_schemas':prompts,'prompt_malformed_rejected':malformed,'prompt_independent_examples':prompt_cases})

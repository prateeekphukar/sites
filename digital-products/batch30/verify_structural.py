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
 from novelty_reference import ranks,intersection,occurrences
 from itertools import product
 from collections import Counter
 import string
 slug=p.parent.name
 for result in b['results']:
  o=[x for x in a['observations'] if x.get('key')==result['key']]
  if 'shared-start' in slug:
   starts=[(x['row'],x['col'],x['direction']) for x in o]
   assert result['distinct_starts']==len({(r,c) for r,c,d in starts})
   if len(set(starts))<len(starts):
    assert result['expected_numbers']==[] and result['duplicate_directions']
   else:assert [x['number'] for x in result['expected_numbers']]==ranks(starts)
  elif 'intersection' in slug:
   A,D=[(x['row'],x['col'],x['letters']) for x in o]
   v=intersection(A,D)
   assert result['crossing']==(v is not None)
   if v:
    (ao,do),al,dl=v
    assert (ao,do,al,dl)==(result['across_offset'],result['down_offset'],result['across_letter'],result['down_letter'])
   else:assert result['cross_row'] is None and result['cross_col'] is None
  elif 'wordsearch' in slug:
   x=o[0];m=occurrences(x['grid'],x['target']);d={(-1,0):'N',(-1,1):'NE',(0,1):'E',(1,1):'SE',(1,0):'S',(1,-1):'SW',(0,-1):'W',(-1,-1):'NW'}
   matches=[{'row':r,'col':c,'direction':d[(dr,dc)]} for r,c,dr,dc in m]
   assert result['enumerated_paths']==48 and result['occurrence_count']==len(m) and result['matches']==matches and result['claim_matches']==(x['claimed'] in matches)
  elif 'scramble' in slug:
   x=o[0]
   if not x['id']:assert result['source_histogram']==[] and result['different_order'] is None
   else:
    aa,bb=Counter(x['source']),Counter(x['candidate']);letters=string.ascii_uppercase
    assert result['source_histogram']==[aa[z] for z in letters] and result['candidate_histogram']==[bb[z] for z in letters]
    assert result['mismatched_letters']==[z for z in letters if aa[z]!=bb[z]] and result['different_order']==(x['source']!=x['candidate'])
  elif 'bingo' in slug:
   x=o[0]
   if 'FREE' in x['card_a'] or 'FREE' in x['card_b']:assert result['overlap_count'] is None
   else:
    inter=sorted(set(x['card_a'])&set(x['card_b']))
    assert result['overlap_aliases']==inter and result['overlap_count']==len(inter) and result['within_cap']==(len(inter)<=x['cap'])
  else:
   x=o[0];s=x['solution'];cl=x['clues'];target=set('1234')
   srows=[list(z) for z in s];cols=list(zip(*srows));boxes=[[s[r+i][c+j] for i,j in product(range(2),repeat=2)] for r,c in product((0,2),repeat=2)]
   bad=lambda groups:[i+1 for i,g in enumerate(groups) if set(g)!=target]
   assert result['invalid_rows']==bad(srows) and result['invalid_columns']==bad(cols) and result['invalid_boxes']==bad(boxes)
   assert result['clue_conflicts']==[{'row':r+1,'col':c+1,'clue':int(cl[r][c]),'solution':int(s[r][c])} for r,c in product(range(4),repeat=2) if cl[r][c]!='0' and cl[r][c]!=s[r][c]]
  prompt_cases+=1
print({'agent_schema_fixture_checks':checks,'agent_valid_fixture_examples':agent_cases,'vault_links':links,'notion_csv':csvs,'notion_rows':rows,'svg':svgs,'prompt_schemas':prompts,'prompt_malformed_rejected':malformed,'prompt_independent_examples':prompt_cases})

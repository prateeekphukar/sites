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
 from novelty_reference import apport,cumulative,tender,comp,cohort,costs
 slug=p.parent.name
 for result in b['results']:
  o=[x for x in a['observations'] if x.get('key')==result['key']]
  e=next(x for x in a['expected'] if x['key']==result['key'])
  if 'original-sale' in slug:
   v=cohort([(x['sale_day'],x['sold'],x['return_day'],x['returned']) for x in o],e['start'],e['end'],e['cutoff'])
   assert v==tuple(result[k] for k in ('denominator','numerator','rate_bps','outside_cohort_return_units','after_cutoff_cohort_units'))
   c=e['recorded_claim'];assert result['claim_matches']==(v[:3]==(c['denominator'],c['numerator'],c['rate_bps']))
  else:
   x=o[0]
   if 'largest-remainder' in slug:
    ls=x['lines'];g=[z['gross'] for z in ls];p=[z['priority'] for z in ls];D=x['discount'];floor,alloc,net=apport(g,D,p)
    assert result['gross_total']==sum(g) and result['discount_total']==D and result['leftover_units']==D-sum(floor)
    assert result['lines']==[{'alias':z['alias'],'base':fl,'remainder':D*z['gross']%sum(g),'allocated':aa,'net':n} for z,fl,aa,n in zip(ls,floor,alloc,net)]
    assert result['claim_matches']==all(z['claim_discount']==aa and z['claim_net']==n for z,aa,n in zip(ls,alloc,net))
   elif 'partial-quantity' in slug:
    q1,q2=x['events'];v=cumulative(x['N'],x['Q'],q1['quantity'],q2['quantity'])
    assert (v[0],v[1],sum(v[:2]),x['Q']-q1['quantity']-q2['quantity'])==tuple(result[k] for k in ('first_allocated','second_allocated','cumulative_allocated','remaining_quantity'))
    assert result['claim_matches']==(v[:2]==(q1['claim'],q2['claim']))
   elif 'split-tender' in slug:
    if not x['id']:assert result['all_tender_gate'] is None and result['tenders']==[]
    else:
     z=x['tenders'];rem,ex,pool,later,valid=tender([q['capture'] for q in z],[q['prior_settled'] for q in z],[q['later_recorded'] for q in z])
     assert result['tenders']==[{'alias':q['alias'],'remaining_before':r,'excess':e,'within_cap':e==0} for q,r,e in zip(z,rem,ex)]
     assert (pool,later,pool>=later,valid)==tuple(result[k] for k in ('pooled_remaining','pooled_later','pooled_gate','all_tender_gate'))
   elif 'linked-ledger' in slug:
    orig={z['alias']:z['amount'] for z in x['settled']};c=x['comp']
    if c['amount']>orig[c['linked']]:assert result['nets']==[] and result['total_net'] is None
    else:
     v=comp(orig,c['linked'],c['amount']);assert result['nets']==[{'alias':k,'net':n} for k,n in v.items()] and result['total_net']==sum(v.values())
     assert result['claims_match']==({**v,'total':sum(v.values())}==x['claimed'])
   else:
    v=costs(*(x[k] for k in ('refund','freight','processing','cash_credit','noncash_recovery')));assert v==(result['cash'],result['adjusted'])
    assert result['claims_match']==(v==(x['claim_cash'],x['claim_adjusted']))
  prompt_cases+=1
print({'agent_schema_fixture_checks':checks,'agent_valid_fixture_examples':agent_cases,'vault_links':links,'notion_csv':csvs,'notion_rows':rows,'svg':svgs,'prompt_schemas':prompts,'prompt_malformed_rejected':malformed,'prompt_independent_examples':prompt_cases})

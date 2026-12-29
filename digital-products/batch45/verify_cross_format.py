"""Shared synthetic frame metadata fixtures normalized across six output formats."""
from pathlib import Path
import json,subprocess
from openpyxl import load_workbook
from novelty_reference import drop,rollover,rounding,preserve,ndf,sample
root=Path(__file__).resolve().parent
slugs=['timecode-2997-drop-label-index-audit','timecode-24h-single-rollover-duration-audit','timecode-three-segment-rational-rounding-drift-audit','timecode-preserve-count-vs-duration-ratio-audit','timecode-ndf-nominal-clock-drift-audit','timecode-frame-to-sample-boundary-rational-audit']
rr=rounding([2,2,2],24,1,30,1)
good=[drop(0,10,0,0),rollover(2073599,1,True),(*rr[0],*rr[1:]),preserve(24000,24000,1001,25,1),ndf(108000,30),sample(3,30000,1001,48000)]
bad=[None,None,good[2],preserve(24000,24000,1001,30,1),good[4],good[5]]
def take(d,*ks):return tuple(d[k] for k in ks)
def normalize(d,i,kind):
    if d is None:return None
    if kind=='code':
        if 'reason'in d:return None
        x=d['actual'];keys=[('nominal','dropped','index'),('normEnd','exclusive','inclusive'),(),('targetCount','sourceMs','unchangedMs','delta'),('nominalMs','actualMs','drift'),('denominator','floor','remainder','ceil','nearest')]
        return (*x['counts'],*take(x,'individual','aggregate','delta')) if i==2 else take(x,*keys[i])
    if kind=='python':
        keys=[('nominal_index','skipped','index'),('normalized_end','exclusive','inclusive'),(),('target_count','source_ms','unchanged_ms','delta'),('nominal_ms','actual_ms','delta'),('denominator','floor','remainder','ceil','nearest')]
        return (*[z['rounded'] for z in d['segments']],*take(d,'individual','aggregate','delta')) if i==2 else take(d,*keys[i])
    if kind=='n8n':
        keys=[('N','dropped','index'),('normEnd','exclusive','inclusive'),(),('converted','srcMs','unchangedMs','delta'),('nominalMs','actualMs','driftMs'),('denom','floor','rem','ceil','nearest')]
        return (*d['per'],*take(d,'sum','aggregate','delta')) if i==2 else take(d,*keys[i])
    if kind=='prompt':
        if all(z is None for z in d.values()):return None
        keys=[('nominalIndex','skip','index'),('normalizedEnd','exclusive','inclusive'),('roundedA','roundedB','roundedC','sumRounded','aggregateRounded','delta'),('target','source_ms','unchanged_ms','delta_ms'),('nominal_ms','actual_ms','drift_ms'),('denominator','floor','remainder','ceil','nearest')]
        return take(d,*keys[i])
    if kind=='agent':
        if d['status']=='blocked':return None
        keys=[('nominal_index','skip','index'),('normalized_end','exclusive','inclusive'),(),('target','src_ms','unchanged_ms','delta'),('nominal_ms','actual_ms','drift'),('denom','floor','rem','ceil','nearest')]
        return (*d['rounded'],*take(d,'sum','aggregate','delta')) if i==2 else take(d,*keys[i])
    raise AssertionError(kind)
def load(p):return json.loads(p.read_text())
def n8n_run(i,slug,adverse):
    script=r"""const fs=require('fs'),vm=require('vm');let w=JSON.parse(fs.readFileSync(process.argv[1],'utf8'));const run=(c,x)=>JSON.parse(JSON.stringify(vm.runInNewContext('(function(){'+c+'\n})()',{$input:{all:()=>x}},{timeout:3000})));let f=run(w.nodes[1].parameters.jsCode,[{json:{}}])[0].json;const i=+process.argv[2];if(process.argv[3]==='yes'){if(i===0)f.records[0].m=1;if(i===1)f.records[0].wrap=false;if(i===2)f.claims[0].aggregate=9;if(i===3)f.rates[1].N=30;if(i===4)f.claims[0].driftMs=0;if(i===5)f.claims[0].nearest=4804}let x=run(w.nodes[2].parameters.jsCode,[{json:f}])[0].json.results[0];console.log(JSON.stringify(x.metrics));"""
    return json.loads(subprocess.check_output(['node','-e',script,str(root/'n8n'/slug/'workflow.json'),str(i),'yes' if adverse else 'no'],text=True))
def sheet(i,slug,adverse):
    sh=load_workbook(root/'sheets'/(slug+'.xlsx'),data_only=True)['Tracker'];ranges=[('AE','AG'),('AD','AF'),('AM','AR'),('AE','AH'),('AB','AD'),('AE','AI')];row=8 if adverse and i in (0,1) else 7 if adverse else 6
    s,e=ranges[i];v=tuple(c.value for c in sh[f'{s}{row}:{e}{row}'][0])
    return None if all(x is None or x=='' for x in v) else v
n=0
for i,slug in enumerate(slugs):
    for adverse,expected in [(False,good[i]),(True,bad[i])]:
        c=load(root/'code'/slug/('adversarial-expected.json' if adverse else 'expected.json'))
        p=load(root/'python'/'samples'/(slug+('.adversarial' if adverse else '')+'.expected.json'))['scopes'][0]['result']
        d=root/'prompts'/slug;f=load(d/'tests.json')
        pr=next(x['expected_output_fixture'] for x in f if 'expected_output_fixture'in x) if adverse else load(d/'example.output.json')
        a=load(root/'agents'/slug/'fixtures.json')
        if adverse:
            cs=[normalize(x['expected_output'],i,'agent') for x in a['additional_valid_examples']];assert expected in cs,(slug,cs,expected)
        else:assert normalize(a['valid_example']['expected_output'],i,'agent')==expected
        n+=1
        for kind,value in [('code',c),('python',p),('prompt',pr['derived']),('n8n',n8n_run(i,slug,adverse))]:
            assert normalize(value,i,kind)==expected,(slug,adverse,kind,normalize(value,i,kind),expected)
            n+=1
        assert sheet(i,slug,adverse)==expected,(slug,adverse,sheet(i,slug,adverse),expected);n+=1
print(f'{n} normalized canonical/adversarial calculations across six output formats. Actual media not used; no model execution or native n8n implied.')

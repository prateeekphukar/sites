"""Shared synthetic canonical and adversarial outcomes normalized across six source formats."""
from pathlib import Path
import json,subprocess
from openpyxl import load_workbook
from novelty_reference import occupancy,grid,matching,parallel,snapshot,addons
root=Path(__file__).resolve().parent
slugs=['salon-three-phase-staff-vs-station-occupancy-audit','salon-two-resource-grid-slot-intersection-audit','salon-three-request-distinct-station-matching-audit','salon-three-service-precedence-parallel-span-audit','salon-duration-snapshot-override-precedence-audit','salon-three-addon-included-minute-closure-audit']
def flat(v):return tuple(x for a in v for x in (a if isinstance(a,(tuple,list)) else (a,)))
M=[[1,1,0],[0,1,1],[1,0,1]]
good=[occupancy(10,15,30,10,5),grid(10,90,25,100,30,15,0),flat(matching(M,['X','Y','Z'])),parallel(10,20,35,40,30,['A','A','B']),snapshot(45,60,'NONE',45,'R1','R2'),flat(addons(40,[1,1,1],[1,0,0],[1,2,0],[10,5,8]))]
bad=[None,grid(10,90,25,100,70,15,0),flat(matching(M,['Y','X','Z'])),parallel(10,20,35,40,29,['A','A','B']),good[4],None]
def take(d,*ks):return tuple(d[k] for k in ks)
def normalize(d,i,kind):
    if d is None:return None
    if kind=='code':
        if 'reason'in d:return None
        if i==2:return (d['validCount'],*d['lexFirst'],d['eligible'])
        x=d['actual']
        if i==0:return take(x,'gapStart','gapEnd','end','station','staff','released')
        if i==1:return take(x,'start','end','count','earliest','latest')
        if i==3:return (*take(x,'Aend','Bstart','Bend','Cend','elapsed','sum','overlap'),int('Bstart'in d['mismatches']))
        if i==4:return (x['resolved'],x['source'].lower(),x['historical'],x['delta'])
        return (*x['extras'],*take(x,'added','total','selected','included'))
    if kind=='python':
        if i==0:return take(d,'gap_start','gap_end','end','station','staff','released')
        if i==1:return take(d,'lo','hi','count','first','last')
        if i==2:return (d['count'],*d['lex_first'],d['claim_eligible'])
        if i==3:return (*take(d,'a_end','b_start','b_end','c_end','elapsed','sum','overlap'),int(d['b_start']!=d['claimed_b_start']))
        if i==4:return (d['effective'],d['source'].lower(),d['historic'],d['delta'])
        return (*[z['extra'] for z in d['addons']],*take(d,'added','total','selected','included'))
    if kind=='n8n':
        if i==0:return take(d,'gapStart','gapEnd','end','station','staff','released')
        if i==1:return take(d,'lo','hi','count','earliest','latest')
        if i==2:return (d['count'],*d['lexFirst'],d['eligible'])
        if i==3:return (*take(d,'Aend','Bstart','Bend','Cend','elapsed','sum','overlap'),d['_observedMismatch'])
        if i==4:return take(d,'resolved','source','historical','delta')
        return (*d['extras'],*take(d,'added','total','selected','included'))
    if kind=='prompt':
        if all(z is None for z in d.values()):return None
        ks=[('gapStart','gapEnd','end','station','staff','released'),('lo','hi','count','earliest','latest'),('count','firstA','firstB','firstC','eligible'),('Aend','Bstart','Bend','Cend','elapsed','sum','overlap','observedBStartMismatches'),('effective','basis','historical','delta'),('extraA','extraB','extraC','added','total','selected','included')]
        return take(d,*ks[i])
    if kind=='agent':
        if d['status']=='blocked':return None
        if i==0:return take(d,'gap_start','gap_end','end','station','staff','released')
        if i==1:return take(d,'lo','hi','count','earliest','latest')
        if i==2:return (d['count'],*(d['first'] or ['NONE']*3),d['eligible'])
        if i==3:return (*take(d,'Aend','Bstart','Bend','Cend','elapsed','sum','overlap'),int(not d['observed_match']))
        if i==4:return take(d,'selected','source','history','delta')
        return (*d['extras'],*take(d,'added','total','selected','included'))
    raise AssertionError(kind)
def load(p):return json.loads(p.read_text())
def n8n_run(i,slug,adverse):
    script=r"""const fs=require('fs'),vm=require('vm');const w=JSON.parse(fs.readFileSync(process.argv[1],'utf8'));const run=(c,x)=>JSON.parse(JSON.stringify(vm.runInNewContext('(function(){'+c+'\n})()',{$input:{all:()=>x}},{timeout:3000})));let f=run(w.nodes[1].parameters.jsCode,[{json:{}}])[0].json;const i=+process.argv[2];if(process.argv[3]==='yes'){if(i===0)f.phases[1].duration=-1;if(i===1){f.records[0].duration=70;Object.assign(f.claims[0],{count:0,earliest:null,latest:null})}if(i===2){f.observed[0].stationAlias='Y';f.observed[1].stationAlias='X';f.claims[0].eligible=false}if(i===3)f.observations[1].value=29;if(i===4)f.claims[0].historical=60;if(i===5)f.addons[1].eligible=0}let y=run(w.nodes[2].parameters.jsCode,[{json:f}])[0].json.results[0];if(i===3&&y.metrics)y.metrics._observedMismatch=Number(y.route==='held');console.log(JSON.stringify(y.metrics));"""
    return json.loads(subprocess.check_output(['node','-e',script,str(root/'n8n'/slug/'workflow.json'),str(i),'yes' if adverse else 'no'],text=True))
def sheet(i,slug,adverse):
    sh=load_workbook(root/'sheets'/(slug+'.xlsx'),data_only=True)['Tracker']
    ranges=[('AL','AQ'),('AH','AL'),('AZ','BD'),('AL','AR'),('AJ','AM'),('AU','BA')]
    row=8 if adverse and i in (0,5) else 7 if adverse else 6
    start,end=ranges[i];v=tuple(c.value for c in sh[f'{start}{row}:{end}{row}'][0])
    if all(x is None or x=='' for x in v):return None
    if i==1:return tuple(None if x=='' else x for x in v)
    if i==2:return (*v[:4],bool(v[4]))
    if i==3:return (*v,int(sh[f'Y{row}'].value!=v[1]))
    return v
n=0
for i,slug in enumerate(slugs):
    for adverse,expected in [(False,good[i]),(True,bad[i])]:
        c=load(root/'code'/slug/('adversarial-expected.json' if adverse else 'expected.json'))
        p=load(root/'python'/'samples'/(slug+('.adversarial' if adverse else '')+'.expected.json'))['scopes'][0]['result']
        d=root/'prompts'/slug;f=load(d/'tests.json')
        pr=(next(x['expected_output_fixture'] for x in f if x.get('scenario')=='Historical rewritten') if i==4 else next(x['expected_output_fixture'] for x in f if 'expected_output_fixture' in x)) if adverse else load(d/'example.output.json')
        a=load(root/'agents'/slug/'fixtures.json')
        if adverse:
            cs=[normalize(x['expected_output'],i,'agent') for x in a['additional_valid_examples']];assert expected in cs,(slug,cs,expected)
        else:assert normalize(a['valid_example']['expected_output'],i,'agent')==expected
        n+=1
        for kind,value in [('code',c),('python',p),('prompt',pr['derived']),('n8n',n8n_run(i,slug,adverse))]:
            assert normalize(value,i,kind)==expected,(slug,adverse,kind,normalize(value,i,kind),expected)
            n+=1
        assert sheet(i,slug,adverse)==expected,(slug,adverse,sheet(i,slug,adverse),expected);n+=1
print(f'{n} normalized canonical/adversarial calculations across six output formats. Separate status/claim gates tested at entry points; zero no-slot distinguished from invalid record.')

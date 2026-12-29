"""Normalize the same canonical numeric examples across tested local source formats."""
from pathlib import Path
import json,csv,subprocess
from openpyxl import load_workbook
from novelty_reference import pad,saddle,parity,pass_order,complete,folio
root=Path(__file__).resolve().parent
slugs=['booklet-fixed-vs-minimal-signature-padding-audit','booklet-saddle-sheet-four-position-claim-audit','booklet-three-section-side-parity-offset-audit','booklet-three-leaf-two-pass-permutation-audit','booklet-three-signature-complete-set-yield-audit','booklet-six-position-visible-folio-prefix-audit']
def flatten(v):
    return tuple(x for a in v for x in (a if isinstance(a,(tuple,list)) else (a,)))
canonical=[pad(37,16),flatten(saddle(17,12,2,'LTR',[26,19,20,25])),flatten(parity(2,[3,2,4],['odd','even','odd'])),flatten(pass_order(['A','B','C'],'reverse',['C','B','A'])),flatten(complete(5,[7,5,5],[1,1,0])),flatten(folio(7,[1,0,1,1,0,1],[7,'BLANK',8,9,'BLANK',10]))]
adv=[None,flatten(saddle(17,12,2,'LTR',[19,26,20,25])),None,flatten(pass_order(['A','B','C'],'reverse',['C','A','B'])),None,flatten(folio(7,[1,0,1,1,0,1],[7,'BLANK',8,8,'BLANK',10]))]
def take(d,*keys):return tuple(d[k] for k in keys)
def normalize(d,i,kind):
    if d is None:return None
    if kind=='code':
        if 'reason' in d:return None
        if i==0:return take(d['actual'],'q','r','sig','minimal','minimalBlank','minimalSheets','fixed','fixedBlank','fixedSheets')
        if i==1:return (*[z['expected'] for z in d['rows']],d['mismatches'])
        if i==2:return (*[z['start'] for z in d['rows']],*[z['end'] for z in d['rows']],*[z['blank'] for z in d['rows']],d['totalBlank'],d['next'])
        if i==3:return (*[z['expected'] for z in d['rows']],d['matches'],d['mismatches'])
        if i==4:return (*[z['usable'] for z in d['rows']],d['complete'],d['shortfall'],*[z['leftover'] for z in d['rows']],*[z['deficit'] for z in d['rows']])
        return (*[z['expected'] for z in d['rows']],d['numbered'],d['next'],d['mismatches'])
    if kind=='python':
        if i==0:return take(d,'q','r','signatures','minimal_total','minimal_blank','minimal_sheets','fixed_total','fixed_blank','fixed_sheets')
        if i==1:return (*take(d['expected'],'FL','FR','BL','BR'),d['mismatches'])
        if i==2:return (*[z['start'] for z in d['sections']],*[z['end'] for z in d['sections']],*[z['blank'] for z in d['sections']],d['total_blanks'],d['next'])
        if i==3:return (*d['expected_second'],d['matches'],d['mismatches'])
        if i==4:return (*[z['usable'] for z in d['signatures']],d['complete'],d['short'],*[z['leftover'] for z in d['signatures']],*[z['deficit'] for z in d['signatures']])
        return (*[z['expected'] for z in d['positions']],d['numbered'],d['next'],d['mismatches'])
    if kind=='n8n':
        if i==0:return take(d,'q','r','sig','minimal','minimalBlank','minimalSheets','fixed','fixedBlank','fixedSheets')
        if i==1:return (*d['expected'],d['mismatches'])
        if i==2:return (*d['starts'],*d['ends'],*d['blanks'],d['total'],d['next'])
        if i==3:return (*d['expected'],d['matches'],d['mismatches'])
        if i==4:return (*d['usable'],d['complete'],d['short'],*d['leftovers'],*d['deficits'])
        return (*d['expected'],d['numbered'],d['next'],d['mismatches'])
    if kind=='prompt':
        if all(z is None for z in d.values()):return None
        if i==0:return take(d,'full','remainder','signatures','minimalPages','minimalBlank','minimalSheets','fixedPages','fixedBlank','fixedSheets')
        if i==1:return take(d,'FL','FR','BL','BR','mismatches')
        if i==2:return take(d,'startA','startB','startC','endA','endB','endC','blankA','blankB','blankC','totalBlank','next')
        if i==3:return take(d,'expected1','expected2','expected3','matches','mismatches')
        if i==4:return take(d,'usableA','usableB','usableC','complete','short','leftoverA','leftoverB','leftoverC','deficitA','deficitB','deficitC')
        return take(d,'expectedP1','expectedP2','expectedP3','expectedP4','expectedP5','expectedP6','numbered','next','mismatches')
    if kind=='agent':
        if d['status']=='blocked':return None
        if i==0:return take(d,'q','r','sig','minimal','minimal_blanks','minimal_sheets','fixed','fixed_blanks','fixed_sheets')
        if i==1:return take(d,'FL','FR','BL','BR','mismatch')
        if i==2:return take(d,'s1','s2','s3','e1','e2','e3','b1','b2','b3','total','next')
        if i==3:return take(d,'expected1','expected2','expected3','matches','mismatch')
        if i==4:return take(d,'u1','u2','u3','complete','short','left1','left2','left3','def1','def2','def3')
        return take(d,'expected1','expected2','expected3','expected4','expected5','expected6','numbered','next','mismatch')
    raise AssertionError(kind)
def load(p):return json.loads(p.read_text())
def n8n_run(i,slug,adversarial):
    # Directly execute actual inactive built-in Code nodes in bounded VM; no credentials/network.
    path=root/'n8n'/slug/'workflow.json'
    script=r"""const fs=require('fs'),vm=require('vm');const w=JSON.parse(fs.readFileSync(process.argv[1],'utf8'));const run=(c,x)=>JSON.parse(JSON.stringify(vm.runInNewContext('(function(){'+c+'\n})()',{$input:{all:()=>x}},{timeout:3000})));let f=run(w.nodes[1].parameters.jsCode,[{json:{}}])[0].json;const i=+process.argv[2];if(process.argv[3]==='yes'){if(i===0)f.limits[0].S=10;if(i===1)f.observations.forEach((z,i)=>z.value=[19,26,20,25][i]);if(i===2)f.sections[1].length=0;if(i===3)f.second.forEach((z,i)=>z.value=['C','A','B'][i]);if(i===4)f.signatures[1].held=6;if(i===5)f.observations.forEach((z,i)=>z.value=[7,'BLANK',8,8,'BLANK',10][i])}console.log(JSON.stringify(run(w.nodes[2].parameters.jsCode,[{json:f}])[0].json.results[0].metrics));"""
    return json.loads(subprocess.check_output(['node','-e',script,str(path),str(i),'yes' if adversarial else 'no'],text=True))
def sheet(i,slug,adversarial):
    sh=load_workbook(root/'sheets'/(slug+'.xlsx'),data_only=True)['Tracker']
    ranges=[('AE','AM'),('AJ','AO'),('AP','BA'),('AK','AO'),('AS','BC'),('AT','BC')]
    # Rows 6/7 contain the shared valid and numeric mismatch cases; malformed
    # shared alternatives for padding/parity/yield are in row 8.
    row=8 if adversarial and i in (0,2,4) else 7 if adversarial else 6
    start,end=ranges[i];v=tuple(c.value for c in sh[f'{start}{row}:{end}{row}'][0])
    if all(x is None or x=='' for x in v):return None
    if i==1:return v[:5]
    if i==2:return (v[1],v[4],v[7],v[2],v[5],v[8],v[0],v[3],v[6],v[9],v[10])
    if i==5:return v[:9]
    return v
passes=0
for i,slug in enumerate(slugs):
    for adversarial,expected in [(False,canonical[i]),(True,adv[i])]:
        # Code/Python entry point assertions were executed against these fixture outputs.
        c=load(root/'code'/slug/('adversarial-expected.json' if adversarial else 'expected.json'))
        p=load(root/'python'/'samples'/(slug+('.adversarial' if adversarial else '')+'.expected.json'))['scopes'][0]['result']
        d=root/'prompts'/slug;f=load(d/'tests.json')
        pr=next(x['expected_output_fixture'] for x in f if 'expected_output_fixture'in x) if adversarial else load(d/'example.output.json')
        # Agent has explicit canonical and adversarial fixtures, find independently
        # normalized adversarial value; its verifier checks every case, not just this one.
        a=load(root/'agents'/slug/'fixtures.json')
        if adversarial:
            cs=[normalize(x['expected_output'],i,'agent') for x in a['additional_valid_examples']]
            assert expected in cs,(slug,'agent missing canonical adversarial',cs)
        else:assert normalize(a['valid_example']['expected_output'],i,'agent')==expected
        passes+=1
        for kind,value in [('code',c),('python',p),('prompt',pr['derived']),('n8n',n8n_run(i,slug,adversarial))]:
            assert normalize(value,i,kind)==expected,(slug,adversarial,kind,normalize(value,i,kind),expected)
            passes+=1
        assert sheet(i,slug,adversarial)==expected,(slug,adversarial,'sheet',sheet(i,slug,adversarial),expected)
        passes+=1
print(f'{passes} normalized canonical/adversarial comparisons across six output formats; Notion/Obsidian use documented shared worked examples, native/model execution not implied')

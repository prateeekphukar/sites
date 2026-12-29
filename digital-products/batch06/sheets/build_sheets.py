#!/usr/bin/env python3
"""Six original spreadsheet templates by Peedeefff; requires XlsxWriter."""
from pathlib import Path
from xlsxwriter.utility import xl_col_to_name
from datetime import date, datetime
import json
import xlsxwriter
OUT=Path(__file__).resolve().parent
START, END=6,205
def rng(c):return "Tracker!$"+c+"$6:$"+c+"$205"
D=date
def safe(a,b):return a/b if b else 0
def dateval():return {"validate":"date","criteria":"between","minimum":datetime(2000,1,1),"maximum":datetime(2100,12,31)}
def positive(n=1e12):return {"validate":"decimal","criteria":"between","minimum":0,"maximum":n}
def integer(n):return {"validate":"integer","criteria":"between","minimum":0,"maximum":n}
def options(values):return {"validate":"list","source":list(values)}
def guard(expr):
    return lambda r:f'=IF(A{r}="","",{expr(r)})'
def repaired_guard(slug, column, row, formula, last_input):
    """Keep existing business rules; expose missing administrative alias, preserve wholly empty rows."""
    prefix = f'=IF(A{row}="","",'
    assert formula.startswith(prefix) and formula.endswith(')')
    rest = formula[len(prefix):-1]
    empty = f'COUNTA(A{row}:{last_input}{row})=0'
    missing = f'LEN(TRIM(A{row}))=0'
    if slug == 'scope-baseline-delta-review' and column in ('K','L','M'):
        # K is recorded numeric delta; L/M are controlled exclusively by N's approval gate.
        return f'=IF({empty},"",{rest})'
    outcome = 'Missing current evidence' if slug == 'acceptance-defect-retest-coverage' and column == 'H' else 'Review missing row ID'
    return f'=IF({empty},"",IF({missing},"{outcome}",{rest}))'
def total(rows,c):return sum(x[c] for x in rows)
def cnt():return f'=COUNTA({rng("A")})'
def metric(label,formula,value,kind="n"):return label,formula,value,kind

def make(title,slug,description,headers,rows,formulas,validation,types,metrics,groups,series,gs,gv,instructions,asof=None,chart_title="At a glance",chart_pct=False):
    wb=xlsxwriter.Workbook(OUT/(slug+'.xlsx'))
    wb.set_properties({'title':title,'author':'Peedeefff','comments':'Original template with fictional example data. No macros.'})
    wb.set_calc_mode('auto')
    navy,teal,ink,light='#122D3B','#087F78','#233849','#E6F5F2'
    title_style=wb.add_format({'font_name':'Aptos Display','font_size':22,'bold':True,'font_color':'#FFFFFF','bg_color':navy,'valign':'vcenter'})
    hint=wb.add_format({'font_size':11,'font_color':'#536E7B','text_wrap':True,'valign':'vcenter'})
    heading=wb.add_format({'font_color':'#FFFFFF','bg_color':teal,'bold':True,'text_wrap':True,'valign':'vcenter'})
    card=wb.add_format({'font_color':navy,'bg_color':light,'bold':True,'valign':'vcenter','text_wrap':True,'font_size':12})
    good=wb.add_format({'bg_color':'#D6F1E4','font_color':'#175E43','bold':True})
    attention=wb.add_format({'bg_color':'#FFE1D7','font_color':'#932D20','bold':True})
    kpi_fmt={k:wb.add_format({'font_name':'Aptos','font_size':16,'bold':True,'font_color':teal,'bg_color':'#E6F5F2','num_format':n,'valign':'vcenter','bottom':1,'bottom_color':'#D0E6E2'}) for k,n in {'t':'@','n':'0.00','i':'0','a':'#,##0.00;[Red]-#,##0.00','p':'0.0%','d':'yyyy-mm-dd'}.items()}
    text_style=wb.add_format({'font_size':12,'font_color':ink,'text_wrap':True,'valign':'vcenter'})
    styles={}
    for k,numfmt in {'t':'@','n':'0.00','i':'0','a':'#,##0.00;[Red]-#,##0.00','p':'0%','d':'yyyy-mm-dd'}.items():
        for mode,bg in (('input','#FFFFFF'),('calc',light)):
            styles[k,mode]=wb.add_format({'font_name':'Aptos','font_size':11,'font_color':ink,'num_format':numfmt,'bg_color':bg,'bottom':1,'bottom_color':'#E0EBED','valign':'vcenter'})
    intro=wb.add_worksheet('Start Here');intro.hide_gridlines(2);intro.set_tab_color(navy)
    intro.set_column('A:A',4);intro.set_column('B:G',18);intro.set_row(1,45)
    intro.merge_range('B2:G2',title,title_style);intro.merge_range('B4:G5',description,hint)
    intro.merge_range('B7:G7','QUICK START',heading)
    generic=['Open in Excel or upload the XLSX to Google Drive and use Open with Google Sheets.',
        'Replace or delete fictional sample input cells in Tracker (white). Keep the teal calculated cells, including formulas in preallocated blank rows.',
        'The Dashboard summarizes all records through row 205. Extend formulas, filters, validation and totals together if adding more rows.']
    for i,inst in enumerate(generic+instructions,7):
        intro.merge_range(i,1,i,6,f'{i-6}. {inst}',text_style);intro.set_row(i,40)
    intro.merge_range(i+2,1,i+3,6,'General-purpose organizer only. Fictional examples. Not accounting, tax, financial, health or legal advice. Use one currency consistently in monetary templates.',hint)
    tracker=wb.add_worksheet('Tracker');tracker.hide_gridlines(2);tracker.set_tab_color(teal)
    n=len(headers);tracker.set_row(0,44);tracker.merge_range(0,0,0,n-1,title,title_style)
    tracker.merge_range(2,0,2,n-1,'WHITE: input   |   SEAFOAM: calculated   |   Sample records are fictional',hint)
    tracker.set_row(START-2,32);tracker.write_row(START-2,0,headers,heading)
    for j,h in enumerate(headers):tracker.set_column(j,j,max(17,min(len(h)+6,31),24 if j==0 else 0))
    for r in range(START,END+1):
        row=rows[r-START] if r-START<len(rows) else None
        tracker.set_row(r-1,22)
        for j in range(n):
            typ=types.get(j,'t')
            if j in formulas:
                fn,v=formulas[j]
                formula=repaired_guard(slug,xl_col_to_name(j),r,fn(r),xl_col_to_name(min(formulas)-1))
                tracker.write_formula(r-1,j,formula,styles[typ,'calc'],v(row) if row else '')
            elif row is None:
                tracker.write_blank(r-1,j,None,styles[typ,'input'])
            elif isinstance(row[j],date):
                tracker.write_datetime(r-1,j,datetime.combine(row[j],datetime.min.time()),styles[typ,'input'])
            else:tracker.write(r-1,j,row[j],styles[typ,'input'])
    tracker.autofilter(START-2,0,END-1,n-1);tracker.freeze_panes(START-1,1)
    for j,rule in validation.items():
        tracker.data_validation(START-1,j,END-1,j,{'error_type':'stop','error_title':'Check input','error_message':'Choose an allowed value.',**rule})
    for j in formulas:
        if types.get(j)=='p':
            tracker.conditional_format(START-1,j,END-1,j,{'type':'data_bar','bar_color':'#29B5AA'})
        elif types.get(j,'t')=='t':
            for word in ('Review','Breach','Open','Overdue','Short','Held','Blocked','Escalate','Failed','Missing current evidence','Awaiting retest'):
                tracker.conditional_format(START-1,j,END-1,j,{'type':'text','criteria':'containing','value':word,'format':attention})
            for word in ('OK','Met','Verified closed','Published','Approval recorded','Cleared evidence recorded','Grounding recorded','Decision evidence recorded','Readiness evidence recorded','Passed evidence recorded'):
                tracker.conditional_format(START-1,j,END-1,j,{'type':'text','criteria':'containing','value':word,'format':good})
    if slug=='event-expense-forecast-variance':
        tracker.conditional_format('G6:G205',{'type':'formula','criteria':'=AND(ISNUMBER(G6),G6<0)','format':attention})
        tracker.conditional_format('G6:G205',{'type':'formula','criteria':'=AND(ISNUMBER(G6),G6>=0)','format':good})
    if slug=='equipment-downtime-impact-estimator':
        tracker.conditional_format('H6:H205',{'type':'data_bar','bar_color':'#F3AC58'})
    if slug=='accessibility-qa-severity-closure-metrics':
        tracker.conditional_format('B6:B205',{'type':'formula','criteria':'=OR(B6="Critical",B6="High")','format':attention})
    if slug=='purchase-request-threshold-review':
        tracker.conditional_format('I6:I205',{'type':'text','criteria':'containing','value':'Above threshold','format':attention})
    if slug=='sop-competency-signoff-evidence-matrix':
        tracker.conditional_format('J6:J205',{'type':'text','criteria':'containing','value':'Evidence-backed sign-off','format':good})
    if slug=='packaging-fit-unit-cost-comparison':
        tracker.conditional_format('K6:K205',{'type':'text','criteria':'containing','value':'Fits dimensionally','format':good})
    if slug=='recurring-contract-renewal-decision-dashboard':
        tracker.conditional_format('K6:K205',{'type':'text','criteria':'containing','value':'Notice due','format':attention})
    dash=wb.add_worksheet('Dashboard');dash.hide_gridlines(2);dash.set_tab_color('#F3AC58')
    dash.set_column('A:A',4);dash.set_column('B:B',37);dash.set_column('C:E',19);dash.set_column('F:L',13);dash.set_row(1,44)
    dash.merge_range('B2:L2',title+'  |  Dashboard',title_style)
    if asof:
        dash.write('B3','Reporting as of',hint);dash.write_datetime('C3',datetime.combine(asof,datetime.min.time()),styles['d','input'])
    else:dash.merge_range('B3:L3','Live snapshot based on all rows in Tracker',hint)
    dash.write_row('B5',['KEY METRIC','VALUE'],heading)
    for i,(label,formula,value,kind) in enumerate(metrics,5):
        dash.write(i,1,label,card);dash.write_formula(i,2,formula,kpi_fmt[kind],value);dash.set_row(i,36)
    gr=11;dash.write_row(gr-1,1,['BREAKDOWN',*series],heading)
    for i,g in enumerate(groups,gr):
        dash.write(i,1,g,styles['t','input'])
        for c in range(len(series)):
            dash.write_formula(i,c+2,gs(i+1,c),styles['p' if chart_pct else 'n','calc'],gv(g,c))
    chart=wb.add_chart({'type':'column'})
    for j in range(len(series)):
        chart.add_series({'name':['Dashboard',gr-1,j+2],'categories':['Dashboard',gr,1,gr+len(groups)-1,1],
            'values':['Dashboard',gr,j+2,gr+len(groups)-1,j+2],'fill':{'color':[teal,'#F3AC58','#617E93'][j]},'border':{'none':True}})
    chart.set_title({'name':chart_title,'name_font':{'color':navy,'size':13}});
    chart.set_y_axis({'num_format':'0%' if chart_pct else '0.##','major_gridlines':{'visible':True,'line':{'color':'#D6E9E5'}},'num_font':{'color':ink}});chart.set_legend({'position':'bottom'} if len(series)>1 else {'none':True})
    chart.set_chartarea({'border':{'none':True},'fill':{'color':'#FFFFFF'}})
    chart.set_plotarea({'border':{'none':True},'fill':{'color':'#F3FAF8'}})
    chart.set_size({'width':610,'height':345});dash.insert_chart('F5',chart)
    dash.freeze_panes(4,2);wb.close()
    return {'slug':slug,'title':title,'file':slug+'.xlsx','sample_rows':len(rows),'ready_rows':200,'formula_columns':len(formulas),'has_chart':True,'native_google_sheets':False,'metrics':{x[0]:x[2] for x in metrics}}
def breakdown(rows, groupcol, valuecol, group, j=0):
    return sum(x[valuecol+j] for x in rows if x[groupcol]==group)
def avg_rate(rows,groupcol,group,fn):
    match=[fn(x) for x in rows if x[groupcol]==group]
    return safe(sum(match),len(match))
def scope():
    rows=[
      ('SC-DEMO-01','Web','base-v1','prop-v2',8,12,'Approved','REF-A','base-v1','prop-v2',None,None,None,None),
      ('SC-DEMO-02','Data','base-v1','prop-v2',6,10,'Held','','','',None,None,None,None),
      ('SC-DEMO-03','Design','base-v2','prop-v3',10,8,'Approved','REF-B','base-v2','prop-v3',None,None,None,None),
      ('SC-DEMO-04','Web','base-v1','prop-v2',4,9,'Approved','','base-v1','prop-v2',None,None,None,None),
      ('SC-DEMO-05','Data','base-v1','prop-v2',3,7,'Rejected','','','',None,None,None,None),
      ('SC-DEMO-06','Design','base-v1','prop-v3',5,9,'Approved','REF-C','base-v1','prop-v2',None,None,None,None),
      ('SC-DEMO-07','Web','v4','v4',2,4,'Approved','REF-D','v4','v4',None,None,None,None),
    ]
    groups=['Web','Data','Design','Other']
    delta=lambda x:x[5]-x[4]
    def state(x):
        if x[6]=='Rejected':return 'Rejected'
        if not x[2].strip() or not x[3].strip() or x[2]==x[3]:return 'Review version pin'
        if x[6]!='Approved':return x[6]
        if not x[7].strip():return 'Review missing approval'
        if not x[8].strip() or not x[9].strip() or x[8]!=x[2] or x[9]!=x[3]:return 'Review approval version'
        return 'Approval recorded'
    approved=lambda x:delta(x) if state(x)=='Approval recorded' else 0
    held=lambda x:delta(x) if state(x) not in ['Approval recorded','Rejected'] else 0
    return make('Scope Baseline Delta Review','scope-baseline-delta-review','Separate pinned baseline/proposal versions, documented approved changes, and unapproved changes held outside the baseline.',
      ['Change line alias','Workstream','Baseline version','Proposed version','Baseline hours','Proposed hours','Manual disposition','Approval reference alias','Approved baseline version','Approved proposal version','Signed proposed delta','Approved delta','Held/Pending delta','Review outcome'],rows,
      {10:(guard(lambda r:f'IF(COUNT(E{r}:F{r})<2,"",F{r}-E{r})'),delta),
       11:(guard(lambda r:f'IF(OR(K{r}="",N{r}=""),"",IF(N{r}="Approval recorded",K{r},0))'),approved),
       12:(guard(lambda r:f'IF(OR(K{r}="",N{r}=""),"",IF(OR(N{r}="Approval recorded",N{r}="Rejected"),0,K{r}))'),held),
       13:(guard(lambda r:f'IF(OR(K{r}="",G{r}=""),"",IF(G{r}="Rejected","Rejected",IF(OR(LEN(TRIM(C{r}))=0,LEN(TRIM(D{r}))=0,EXACT(C{r},D{r})),"Review version pin",IF(G{r}<>"Approved",G{r},IF(LEN(TRIM(H{r}))=0,"Review missing approval",IF(OR(LEN(TRIM(I{r}))=0,LEN(TRIM(J{r}))=0,NOT(EXACT(C{r},I{r})),NOT(EXACT(D{r},J{r}))),"Review approval version","Approval recorded"))))))'),state)},
      {1:options(groups),4:positive(10000000),5:positive(10000000),6:options(['Approved','Held','Pending','Rejected'])},{4:'n',5:'n',10:'n',11:'n',12:'n'},
      [metric('Baseline line hours',f'=SUM({rng("E")})',total(rows,4),'n'),metric('Signed approved change hours',f'=SUM({rng("L")})',sum(map(approved,rows)),'n'),metric('Signed held/pending delta hours',f'=SUM({rng("M")})',sum(map(held,rows)),'n')],
      groups,['Approved delta','Held/pending delta'],lambda r,j:f'=SUMIF({rng("B")},B{r},{rng("L" if j==0 else "M")})',lambda g,j:sum((approved(x) if j==0 else held(x)) for x in rows if x[1]==g),
      ['Use a non-overlapping scope line against a pinned baseline and proposed version; do not duplicate change history. Version labels are case-sensitive and must differ. Enter numeric rates as hours; reductions are negative.','Approved without evidence or with nonmatching approved-baseline/proposal version pins stays held. Verify the approval evidence manually under actual authority process. This sheet is not billing entitlement, legal authorization, client consent or actual work completed.'],chart_title='Version-pinned Approved vs Held Change Hours')
def handoff():
    rows=[('HO-DEMO-01','Documentation','Critical','release-v2','Retested','release-v2','Pass','TEST-01',None),('HO-DEMO-02','Access','High','release-v3','Retested','release-v2','Pass','TEST-02',None),('HO-DEMO-03','Deployment','High','release-v1','Retested','release-v1','Fail','TEST-03',None),('HO-DEMO-04','Training','Medium','release-v1','Ready for retest','','Not run','',None),('HO-DEMO-05','Documentation','Low','release-v1','Open','','Not run','',None)]
    groups=['Documentation','Access','Deployment','Training','Other']
    def gate(x):
        if x[4]=='Open':return 'Blocked: remediation pending'
        if x[4]=='Ready for retest':return 'Ready for retest'
        if x[4]=='Retested' and (not x[5].strip() or x[5]!=x[3] or not x[7].strip() or x[6]=='Not run'):return 'Review version/evidence'
        return 'Cleared evidence recorded' if x[6]=='Pass' else 'Blocked: retest failed'
    return make('Handoff Exception Remediation Gate','handoff-exception-remediation-gate','Manage unresolved delivery handoff exceptions and explicitly record successful rechecks before claiming that an exception has been cleared.',
      ['Exception alias','Handoff area','Severity','Target version','Remediation state','Recheck version','Recheck outcome','Evidence reference alias','Exception gate'],rows,
      {8:(guard(lambda r:f'IF(OR(B{r}="",C{r}="",D{r}="",E{r}=""),"",IF(E{r}="Open","Blocked: remediation pending",IF(E{r}="Ready for retest","Ready for retest",IF(OR(F{r}="",NOT(EXACT(F{r},D{r})),LEN(TRIM(H{r}))=0,G{r}="",G{r}="Not run"),"Review version/evidence",IF(G{r}="Pass","Cleared evidence recorded","Blocked: retest failed")))))'),gate)},
      {1:options(groups),2:options(['Critical','High','Medium','Low']),4:options(['Open','Ready for retest','Retested']),6:options(['Not run','Pass','Fail'])},{},
      [metric('Exceptions reported with gate',f'=COUNTIF({rng("I")},"?*")',len(rows),'i'),metric('Unresolved / needs review',f'=COUNTIF({rng("I")},"?*")-COUNTIF({rng("I")},"Cleared evidence recorded")',sum(gate(x)!='Cleared evidence recorded' for x in rows),'i'),metric('Critical / high unresolved',f'=COUNTIFS({rng("C")},"Critical",{rng("I")},"?*")+COUNTIFS({rng("C")},"High",{rng("I")},"?*")-COUNTIFS({rng("C")},"Critical",{rng("I")},"Cleared evidence recorded")-COUNTIFS({rng("C")},"High",{rng("I")},"Cleared evidence recorded")',sum(x[2] in ['Critical','High'] and gate(x)!='Cleared evidence recorded' for x in rows),'i')],
      groups,['Cleared with evidence','Unresolved / review'],lambda r,j:f'=COUNTIFS({rng("B")},B{r},{rng("I")},"Cleared evidence recorded")' if j==0 else f'=COUNTIFS({rng("B")},B{r},{rng("I")},"?*")-COUNTIFS({rng("B")},B{r},{rng("I")},"Cleared evidence recorded")',lambda g,j:sum(x[1]==g and (gate(x)=='Cleared evidence recorded')==(j==0) for x in rows),
      ['Enter one delivery handoff exception per row, with the target artifact/version. Record recheck outcome, precise matching version and evidence reference after an actual recheck. Use aliases for sensitive evidence.','A successful recheck of an older version, missing evidence or failed retest does not clear the blocker. A recorded clear does not establish production safety, acceptance, compliance or authorization to ship.'],chart_title='Cleared vs Unresolved Handoff Exceptions by Area')
def support_policy():
    rows=[('SUP-DEMO-01','Refunds','KB-01','v3','v3','No','No','REF-01',None),('SUP-DEMO-02','Exchanges','KB-02','v4','v3','No','No','REF-02',None),('SUP-DEMO-03','Accounts','KB-03','v2','v2','Yes','No','REF-03',None),('SUP-DEMO-04','Delivery','KB-04','v2','v2','No','Yes','REF-04',None),('SUP-DEMO-05','Other','KB-05','v1','v1','No','No','',None)]
    groups=['Refunds','Exchanges','Accounts','Delivery','Other']
    def state(x):
        if not all(v.strip() for v in [x[2],x[3],x[4],x[7]]):return 'Review source evidence'
        if x[5]=='Yes':return 'Escalate contradiction'
        if x[3]!=x[4]:return 'Escalate outdated version'
        if x[6]=='Yes':return 'Escalate exception'
        return 'Grounding recorded'
    return make('Support Policy Evidence & Escalation Review','support-policy-evidence-escalation-review','Check manually identified policy sources and version conflicts before a support draft is considered grounded enough for human review.',
      ['Case alias','Topic','Policy ID','Current policy version','Cited version','Contradictory policies?','Exception requested?','Source evidence alias','Policy review outcome'],rows,
      {8:(guard(lambda r:f'IF(OR(B{r}="",F{r}="",G{r}=""),"",IF(OR(LEN(TRIM(C{r}))=0,LEN(TRIM(D{r}))=0,LEN(TRIM(E{r}))=0,LEN(TRIM(H{r}))=0),"Review source evidence",IF(F{r}="Yes","Escalate contradiction",IF(NOT(EXACT(D{r},E{r})),"Escalate outdated version",IF(G{r}="Yes","Escalate exception","Grounding recorded")))))'),state)},
      {1:options(groups),5:options(['Yes','No']),6:options(['Yes','No'])},{},
      [metric('Policy cases with outcome',f'=COUNTIF({rng("I")},"?*")',len(rows),'i'),metric('Cases needing escalation/review',f'=COUNTIF({rng("I")},"?*")-COUNTIF({rng("I")},"Grounding recorded")',sum(state(x)!='Grounding recorded' for x in rows),'i'),metric('Flagged policy contradictions',f'=COUNTIF({rng("I")},"Escalate contradiction")',sum(state(x)=='Escalate contradiction' for x in rows),'i')],
      groups,['Source grounding recorded','Human review / escalation'],lambda r,j:f'=COUNTIFS({rng("B")},B{r},{rng("I")},"Grounding recorded")' if j==0 else f'=COUNTIFS({rng("B")},B{r},{rng("I")},"?*")-COUNTIFS({rng("B")},B{r},{rng("I")},"Grounding recorded")',lambda g,j:sum(x[1]==g and (state(x)=='Grounding recorded')==(j==0) for x in rows),
      ['Enter only aliases and human-verified IDs for current approved policy versions, the version cited in the draft and evidence reference. Assess contradiction and exception flags manually.','Grounding recorded is not permission to send a message, approve refunds or amend policy. Conflicting sources, mismatched version, missing evidence and exceptions require human review. No support-ticket content, customer information, AI or external send integration.'],chart_title='Source Grounding vs Escalation by Support Topic')
def feedback():
    rows=[
      ('FB-DEMO-01','Layout','v2','v2','NOTE-A1','Confirmed','NOTE-B1','Unverified','A','v2','DEC-01',None),
      ('FB-DEMO-02','Copy','v1','v2','NOTE-A2','Confirmed','NOTE-B2','Confirmed','A','v2','DEC-02',None),
      ('FB-DEMO-03','Layout','v2','v2','NOTE-A3','Confirmed','NOTE-B3','Confirmed','Deferred','','',None),
      ('FB-DEMO-04','Behavior','v3','v3','NOTE-A4','Confirmed','NOTE-B4','Unverified','B','v3','DEC-04',None),
      ('FB-DEMO-05','Copy','v2','v2','NOTE-A5','Confirmed','NOTE-B5','Confirmed','B','v2','',None),
      ('FB-DEMO-06','Behavior','v2','v2','NOTE-A6','Confirmed','NOTE-B6','Confirmed','B','v1','DEC-06',None),
    ]
    groups=['Layout','Copy','Behavior','Other']
    def state(x):
        if not all(v.strip() for v in [x[2],x[3],x[4],x[6]]):return 'Review source/version'
        if x[2]!=x[3]:return 'Review stale feedback'
        if x[8] in ['Deferred','None']:return 'Held pending resolution'
        if not x[9].strip() or x[9]!=x[3]:return 'Review decision version'
        authority=x[5] if x[8]=='A' else x[7]
        return 'Decision evidence recorded' if authority=='Confirmed' and bool(x[10].strip()) else 'Review authority/evidence'
    return make('Client Feedback Conflict Resolution Log','client-feedback-conflict-resolution-log','Track competing instructions against a current deliverable version and version-pinned manually recorded authority/decision evidence, without arbitrating automatically.',
      ['Conflict alias','Deliverable area','Feedback version','Current target version','Instruction A reference','A authority check','Instruction B reference','B authority check','Manual choice','Decision version','Decision evidence alias','Conflict outcome'],rows,
      {11:(guard(lambda r:f'IF(OR(B{r}="",F{r}="",H{r}="",I{r}=""),"",IF(OR(LEN(TRIM(C{r}))=0,LEN(TRIM(D{r}))=0,LEN(TRIM(E{r}))=0,LEN(TRIM(G{r}))=0),"Review source/version",IF(NOT(EXACT(C{r},D{r})),"Review stale feedback",IF(OR(I{r}="Deferred",I{r}="None"),"Held pending resolution",IF(OR(LEN(TRIM(J{r}))=0,NOT(EXACT(J{r},D{r}))),"Review decision version",IF(AND(LEN(TRIM(K{r}))>0,OR(AND(I{r}="A",F{r}="Confirmed"),AND(I{r}="B",H{r}="Confirmed"))),"Decision evidence recorded","Review authority/evidence"))))))'),state)},
      {1:options(groups),5:options(['Confirmed','Unverified']),7:options(['Confirmed','Unverified']),8:options(['A','B','Deferred','None'])},{},
      [metric('Conflicts with outcome',f'=COUNTIF({rng("L")},"?*")',len(rows),'i'),metric('Decision evidence recorded',f'=COUNTIF({rng("L")},"Decision evidence recorded")',sum(state(x)=='Decision evidence recorded' for x in rows),'i'),metric('Unresolved / held conflicts',f'=COUNTIF({rng("L")},"?*")-COUNTIF({rng("L")},"Decision evidence recorded")',sum(state(x)!='Decision evidence recorded' for x in rows),'i')],
      groups,['Decision recorded','Unresolved / held'],lambda r,j:f'=COUNTIFS({rng("B")},B{r},{rng("L")},"Decision evidence recorded")' if j==0 else f'=COUNTIFS({rng("B")},B{r},{rng("L")},"?*")-COUNTIFS({rng("B")},B{r},{rng("L")},"Decision evidence recorded")',lambda g,j:sum(x[1]==g and (state(x)=='Decision evidence recorded')==(j==0) for x in rows),
      ['One conflict between two competing instructions per row. Enter source aliases, version to which both apply, target version and the version covered by the recorded decision (exact and case-sensitive).','Verify authority and chosen resolution manually. Both source refs, matching feedback/target/decision version, confirmed chosen source and decision reference are required for recorded status. The sheet neither adjudicates nor changes work.'],chart_title='Documented vs Open Conflicts by Deliverable Area')
def impact():
    rows=[
      ('CH-DEMO-01','IT','DEP-DEMO-A','High','v2','v2','Yes','Yes','MIT-01','Accepted','v2','DEC-01',None),
      ('CH-DEMO-02','Data','DEP-DEMO-B','Critical','v2','v2','Yes','No','MIT-02','Accepted','v2','DEC-02',None),
      ('CH-DEMO-03','Design','DEP-DEMO-C','Medium','v3','v3','No','Yes','MIT-03','Accepted','v3','DEC-03',None),
      ('CH-DEMO-04','Operations','DEP-DEMO-D','High','v1','v1','Yes','Yes','','Accepted','v1','DEC-04',None),
      ('CH-DEMO-05','Web','DEP-DEMO-E','Low','v2','v2','Yes','Yes','','Held','','',None),
      ('CH-DEMO-06','IT','DEP-DEMO-F','High','v3','v2','Yes','Yes','MIT-06','Accepted','v3','DEC-06',None),
      ('CH-DEMO-07','Data','DEP-DEMO-G','Critical','v4','v4','Yes','Yes','MIT-07','Accepted','v3','DEC-07',None),
    ]
    groups=['IT','Data','Design','Operations','Web','Other']
    def state(x):
        if not x[2].strip():return 'Review dependency reference'
        if not x[4].strip() or not x[5].strip() or x[4]!=x[5]:return 'Review assessment version'
        if x[6]!='Yes':return 'Review impact assessment'
        if x[7]!='Yes':return 'Review dependency owner'
        if x[3] in ['Critical','High'] and not x[8].strip():return 'Review mitigation evidence'
        if x[9]!='Accepted':return 'Held for decision'
        if not x[10].strip() or x[10]!=x[4]:return 'Review decision version'
        return 'Readiness evidence recorded' if x[11].strip() else 'Review decision evidence'
    return make('Change Impact Dependency Review Matrix','change-impact-dependency-review-matrix','Capture downstream dependency effects for a specifically versioned proposed change and distinguish matching-version review evidence from outstanding checks.',
      ['Change line alias','Downstream area','Dependency reference alias','Criticality','Proposed change version','Assessed version','Impact assessed?','Owner acknowledged?','Mitigation reference alias','Manual decision','Decision version','Decision evidence alias','Dependency outcome'],rows,
      {12:(guard(lambda r:f'IF(OR(B{r}="",D{r}="",G{r}="",H{r}="",J{r}=""),"",IF(LEN(TRIM(C{r}))=0,"Review dependency reference",IF(OR(LEN(TRIM(E{r}))=0,LEN(TRIM(F{r}))=0,NOT(EXACT(E{r},F{r}))),"Review assessment version",IF(G{r}<>"Yes","Review impact assessment",IF(H{r}<>"Yes","Review dependency owner",IF(AND(OR(D{r}="Critical",D{r}="High"),LEN(TRIM(I{r}))=0),"Review mitigation evidence",IF(J{r}<>"Accepted","Held for decision",IF(OR(LEN(TRIM(K{r}))=0,NOT(EXACT(E{r},K{r}))),"Review decision version",IF(LEN(TRIM(L{r}))>0,"Readiness evidence recorded","Review decision evidence")))))))))'),state)},
      {1:options(groups),3:options(['Critical','High','Medium','Low']),6:options(['Yes','No']),7:options(['Yes','No']),9:options(['Accepted','Held','Pending'])},{},
      [metric('Dependency lines with outcome',f'=COUNTIF({rng("M")},"?*")',len(rows),'i'),metric('Readiness review recorded',f'=COUNTIF({rng("M")},"Readiness evidence recorded")',sum(state(x)=='Readiness evidence recorded' for x in rows),'i'),metric('High/critical unresolved',f'=COUNTIFS({rng("D")},"High",{rng("M")},"?*")+COUNTIFS({rng("D")},"Critical",{rng("M")},"?*")-COUNTIFS({rng("D")},"High",{rng("M")},"Readiness evidence recorded")-COUNTIFS({rng("D")},"Critical",{rng("M")},"Readiness evidence recorded")',sum(x[3] in ['High','Critical'] and state(x)!='Readiness evidence recorded' for x in rows),'i')],
      groups,['Review recorded','Outstanding / held'],lambda r,j:f'=COUNTIFS({rng("B")},B{r},{rng("M")},"Readiness evidence recorded")' if j==0 else f'=COUNTIFS({rng("B")},B{r},{rng("M")},"?*")-COUNTIFS({rng("B")},B{r},{rng("M")},"Readiness evidence recorded")',lambda g,j:sum(x[1]==g and (state(x)=='Readiness evidence recorded')==(j==0) for x in rows),
      ['Record one change/dependency pair per row with the proposed version, assessed version and version covered by a manual decision (exact, case-sensitive). Counts refer to rows, not unique changes.','Manually verify dependency impacts and owner acknowledgement. High/critical items need mitigation evidence; mismatched assessment or decision versions fail closed. Recorded readiness is not automated risk scoring, architecture validation, deployment authorization or proof of safety.'],chart_title='Completed vs Outstanding Dependency Reviews by Area')
def acceptance():
    rows=[('AC-DEMO-01','UI','v3','Retested','v3','Pass','TEST-01',None,None),('AC-DEMO-02','API','v2','Retested','v2','Fail','TEST-02',None,None),('AC-DEMO-03','Export','v4','Fix ready','v3','Pass','TEST-03',None,None),('AC-DEMO-04','UI','v3','Retested','v3','Pass','',None,None),('AC-DEMO-05','API','v2','Defect open','','Not run','',None,None),('AC-DEMO-06','Export','v4','Not run','','Not run','',None,None)]
    groups=['UI','API','Export','Other']
    coverage=lambda x:'Current evidence' if x[3] in ['Retested','Defect open'] and x[4] and x[4]==x[2] and x[5] in ['Pass','Fail'] and bool(x[6].strip()) else 'Missing current evidence'
    def gate(x):
        if x[3]=='Defect open':return 'Defect open'
        if x[3]=='Fix ready':return 'Awaiting retest'
        if x[3]=='Not run':return 'Not run'
        if coverage(x)!='Current evidence':return 'Review version/evidence'
        return 'Passed evidence recorded' if x[5]=='Pass' else 'Failed retest'
    return make('Acceptance Defect Retest Coverage','acceptance-defect-retest-coverage','Track criteria-specific test evidence against the exact current target release version, without equating coverage with pass or acceptance.',
      ['Criterion/defect alias','Feature area','Target release version','Manual defect/test state','Retested version','Retest result','Evidence reference alias','Coverage outcome','Defect gate'],rows,
      {7:(guard(lambda r:f'IF(OR(B{r}="",C{r}="",D{r}=""),"",IF(AND(OR(D{r}="Retested",D{r}="Defect open"),LEN(TRIM(E{r}))>0,EXACT(E{r},C{r}),OR(F{r}="Pass",F{r}="Fail"),LEN(TRIM(G{r}))>0),"Current evidence","Missing current evidence"))'),coverage),
       8:(guard(lambda r:f'IF(H{r}="","",IF(D{r}="Defect open","Defect open",IF(D{r}="Fix ready","Awaiting retest",IF(D{r}="Not run","Not run",IF(H{r}<>"Current evidence","Review version/evidence",IF(F{r}="Pass","Passed evidence recorded","Failed retest"))))))'),gate)},
      {1:options(groups),3:options(['Not run','Defect open','Fix ready','Retested']),5:options(['Not run','Pass','Fail'])},{},
      [metric('Criteria / defects with gate',f'=COUNTIF({rng("I")},"?*")',len(rows),'i'),metric('Current-version evidence coverage',f'=IFERROR(COUNTIF({rng("H")},"Current evidence")/COUNTIF({rng("I")},"?*"),0)',safe(sum(coverage(x)=='Current evidence' for x in rows),len(rows)),'p'),metric('Unresolved / unpassed gates',f'=COUNTIF({rng("I")},"?*")-COUNTIF({rng("I")},"Passed evidence recorded")',sum(gate(x)!='Passed evidence recorded' for x in rows),'i')],
      groups,['Current evidence','Missing current evidence'],lambda r,j:f'=COUNTIFS({rng("B")},B{r},{rng("H")},"{"Current evidence" if j==0 else "Missing current evidence"}")',lambda g,j:sum(x[1]==g and (coverage(x)=='Current evidence')==(j==0) for x in rows),
      ['Use one current target criterion/defect row and enter exact release version labels (case-sensitive). Record the version actually tested, outcome and evidence alias. Do not carry evidence across releases without an appropriate retest.','Current evidence includes pass and fail. A failed retest can count as covered but remains unresolved. A fix-ready or open defect never becomes passed unless the state and current-version retest/evidence are verified. Sheet does not run tests or establish release or client acceptance.'],chart_title='Current Release Retest Evidence by Feature Area')
if __name__=='__main__':
    records=[fn() for fn in (scope,handoff,support_policy,feedback,impact,acceptance)]
    families=['scope-baseline-delta','handoff-exception-remediation','support-policy-escalation','client-feedback-conflict-resolution','change-impact-dependency-review','acceptance-defect-retest-coverage']
    refs=['https://www.etsy.com/listing/4559090784/freelancer-scope-creep-tracker','https://www.notion.com/templates/client-project-handover-kit','https://n8n.io/workflows/17988-triage-support-tickets-and-draft-safe-replies-with-openai-gmail-and-data-tables/']
    for m,f in zip(records,families):m['workflow_family']=f;m['dedup_note']='Treat same workflow in Notion/Obsidian as a format variant, not an additional unique family.'
    records[0]['demand_reference']=refs[0];records[1]['demand_reference']=refs[1];records[2]['demand_reference']=refs[2]
    (OUT/'manifest.json').write_text(json.dumps(records,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
    print('Generated',len(records),'formula-bearing workbooks')

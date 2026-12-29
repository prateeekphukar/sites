#!/usr/bin/env python3
"""Seven original spreadsheet templates by Peedeefff; requires XlsxWriter."""
from pathlib import Path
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
def status_guard(expr,last_input,missing_id):
    # Only a wholly empty input record is invisible; partial rows join review.
    return lambda r:f'=IF(COUNTA(A{r}:{last_input}{r})=0,"",IF(LEN(TRIM(A{r}&""))=0,"{missing_id}",{expr(r)}))'
def dependent(expr):
    # Depend on the upstream status, not the raw ID.
    return lambda r:'='+expr(r)
def total(rows,c):return sum(x[c] for x in rows)
def cnt():return f'=COUNTA({rng("A")})'
def metric(label,formula,value,kind="n"):return label,formula,value,kind

def make(title,slug,description,headers,rows,formulas,validation,types,metrics,groups,series,gs,gv,instructions,asof=None,chart_title="At a glance",chart_pct=False,period=None):
    wb=xlsxwriter.Workbook(OUT/(slug+'.xlsx'))
    # Fixed original creation timestamps keep unrelated package parts byte-identical.
    created={
      'appointment-attendance-outcome-audit':datetime(2026,12,29,2,37,42),
      'appointment-buffer-conflict-check':datetime(2026,12,29,2,35,42),
      'appointment-confirmation-evidence-gate':datetime(2026,12,29,2,35,43),
      'appointment-reschedule-state-reconcile':datetime(2026,12,29,2,35,42),
      'cancelled-slot-waitlist-match':datetime(2026,12,29,2,35,42),
      'service-session-credit-reconcile':datetime(2026,12,29,2,35,43)}[slug]
    wb.set_properties({'title':title,'author':'Peedeefff','comments':'Original template with fictional example data. No macros.','created':created})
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
                tracker.write_formula(r-1,j,fn(r),styles[typ,'calc'],v(row) if row else '')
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
            for word in ('OK','Met','Verified closed','Published','Approval recorded','Cleared evidence recorded','Grounding recorded','Decision evidence recorded','Readiness evidence recorded','Passed evidence recorded','Evidence ready for review','Enough entered hours','Evidence checklist ready','Scope match recorded for review','Completeness recorded for review','Completed recorded','Matched for human review','No overlap in valid rows','Reschedule evidence reconciled','Allowance reconciled','Confirmation evidence recorded'):
                tracker.conditional_format(START-1,j,END-1,j,{'type':'text','criteria':'containing','value':word,'format':good,'stop_if_true':True})
            for word in ('Review','Breach','Open','Overdue','Short','Held','Blocked','Escalate','Failed','Missing current evidence','Awaiting retest','Recorded date passed','Recorded date ≤7 days','Shortfall','No-show recorded','Overlap detected','Cancelled recorded','Excluded period'):
                tracker.conditional_format(START-1,j,END-1,j,{'type':'text','criteria':'containing','value':word,'format':attention})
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
        dash.write('B3','Reporting as of',hint);dash.write_datetime('C3',datetime.combine(asof,datetime.min.time()),styles['d','input']);dash.data_validation('C3',dateval())
    else:dash.merge_range('B3:L3','Live snapshot based on all rows in Tracker',hint)
    if period:
        dash.set_row(2,32);dash.write('E3','Period start (UTC)',hint);dash.write_datetime('F3',datetime.combine(period[0],datetime.min.time()),styles['d','input']);dash.data_validation('F3',dateval());dash.write('G3','Period end (UTC)',hint);dash.write_datetime('H3',datetime.combine(period[1],datetime.min.time()),styles['d','input']);dash.data_validation('H3',dateval())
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
    chart.set_x_axis({'label_position':'low','num_font':{'color':ink}});chart.set_y_axis({'num_format':'0%' if chart_pct else '0.##','major_gridlines':{'visible':True,'line':{'color':'#D6E9E5'}},'num_font':{'color':ink}});chart.set_legend({'position':'bottom'} if len(series)>1 else {'none':True})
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
# Formula-building helpers: nested IFs avoid mismatched parentheses and ensure
# Excel type tests precede arithmetic on optional/potentially invalid inputs.
def q(s):return '"'+s.replace('"','""')+'"'
def call(fn,*args):return fn+'('+','.join(args)+')'
def xif(test,yes,no):return call('IF',test,yes,no)
def blank(c):return 'LEN(TRIM('+c+'&""))=0'
def missing(*cs):return call('OR',*(blank(c) for c in cs))
def neg(expr):return call('NOT',expr)
def exact(a,b):return call('EXACT',a,b)
def anyx(*xs):return call('OR',*xs)
def allx(*xs):return call('AND',*xs)
def valid_num(c,lo='0',hi='100000000',whole=False):
    tests=[c+'>='+lo,c+'<='+hi]
    if whole:tests.append(c+'=INT('+c+')')
    return xif('ISNUMBER('+c+')',allx(*tests),'FALSE')
def valid_date(c):return valid_num(c,'DATE(2000,1,1)','DATE(2100,12,31)',True)
def valid_choice(c,choices):return anyx(*(exact(c,q(v)) for v in choices))
def ladder(pairs,default):
    result=q(default)
    for test,outcome in reversed(pairs):result=xif(test,q(outcome),result)
    return result
def review_chart(groupcol, statuscol, success):
    def g(r,j):
        achieved=f'COUNTIFS({rng(groupcol)},B{r},{rng(statuscol)},"{success}")'
        return '='+achieved if j==0 else f'=COUNTIFS({rng(groupcol)},B{r},{rng(statuscol)},"?*")-'+achieved
    return g
def review_metrics(statuscol,rows,state,success,names=('Records assessed','Evidence ready (recorded)','Held for review')):
    n=sum(state(x)==success for x in rows)
    return [metric(names[0],f'=COUNTIF({rng(statuscol)},"?*")',len(rows),'i'),metric(names[1],f'=COUNTIF({rng(statuscol)},"{success}")',n,'i'),metric(names[2],f'=COUNTIF({rng(statuscol)},"?*")-COUNTIF({rng(statuscol)},"{success}")',len(rows)-n,'i')]
def crit(c):
    # COUNTIF criteria use literal escaped identifiers (not wildcard patterns).
    return '"="&SUBSTITUTE(SUBSTITUTE(SUBSTITUTE('+c+',"~","~~"),"*","~*"),"?","~?")'
def countid(column,c):return 'COUNTIF('+rng(column)+','+crit(c)+')'
def asof_ok():return valid_date('Dashboard!$C$3')
def valid_minutes(c,lo='0',hi='1440'):return valid_num(c,lo,hi,True)
SERVICES=['Salon','Tutoring','Consultation','Other']
def eligible_no_show_rate(outcomes):
    denominator=sum(v in ('Completed recorded','No-show recorded') for v in outcomes)
    return denominator, (sum(v=='No-show recorded' for v in outcomes)/denominator if denominator else '')
def attendance():
    asof=D(2027,1,31);period=(D(2027,1,1),D(2027,1,30))
    rows=[
       ('APT-DEMO-01','Salon',D(2027,1,10),60,'Completed','EVT-1',None,None),
       ('APT-DEMO-02','Tutoring',D(2027,1,11),30,'No-show','EVT-2',None,None),
       ('APT-DEMO-03','Salon',D(2027,1,12),45,'Cancelled','EVT-3',None,None),
       ('APT-DEMO-D','Consultation',D(2027,1,15),60,'Completed','EVT-D1',None,None),
       ('APT-DEMO-D','Consultation',D(2027,1,16),60,'No-show','EVT-D2',None,None),
       ('APT-DEMO-05','Salon',D(2027,2,2),60,'Completed','EVT-5',None,None),
       ('APT-DEMO-06','Tutoring',D(2027,1,20),45,'Unknown','EVT-6',None,None),
       ('APT-DEMO-07','Other',D(2026,12,30),20,'Completed','EVT-7',None,None),
       ('APT-DEMO-08','Tutoring',D(2027,1,20),45,'Completed','',None,None),
       ('APT-DEMO-09','Salon',D(2027,1,22),90,'Completed','EVT-9',None,None),
    ]
    def state(x):
        if not x[0] or not str(x[0]).strip():return 'Held missing booking ID'
        if sum(y[0].casefold()==x[0].casefold() for y in rows)>1:return 'Held duplicate booking ID'
        if not x[5].strip():return 'Held missing evidence'
        if x[2]>=asof:return 'Held not past date'
        if not period[0]<=x[2]<=period[1]:return 'Excluded period'
        return {'Completed':'Completed recorded','No-show':'No-show recorded','Cancelled':'Cancelled recorded'}.get(x[4],'Held unknown outcome')
    completed=lambda x:x[3] if state(x)=='Completed recorded' else 0
    def expr(r):
        A,B,C0,D0,E,F=[f'{c}{r}' for c in 'ABCDEF']
        return ladder([(anyx(neg(asof_ok()),neg(valid_date('Dashboard!$F$3')),neg(valid_date('Dashboard!$H$3')),'Dashboard!$F$3>Dashboard!$H$3'),'Held invalid reporting dates'),
          (countid('A',A)+'>1','Held duplicate booking ID'),
          (missing(B,F),'Held missing evidence'),(neg(valid_choice(B,SERVICES)),'Held invalid service'),(anyx(neg(valid_date(C0)),neg(valid_minutes(D0,'1'))),'Held invalid booked date or minutes'),
          (C0+'>=Dashboard!$C$3','Held not past date'),(anyx(C0+'<Dashboard!$F$3',C0+'>Dashboard!$H$3'),'Excluded period'),
          (exact(E,q('Completed')),'Completed recorded'),(exact(E,q('No-show')),'No-show recorded'),(exact(E,q('Cancelled')),'Cancelled recorded')],'Held unknown outcome')
    denom, cached_rate=eligible_no_show_rate([state(x) for x in rows])
    denomf=f'COUNTIF({rng("G")},"Completed recorded")+COUNTIF({rng("G")},"No-show recorded")'
    return make('Appointment Attendance Outcome Audit','appointment-attendance-outcome-audit','Audit uniquely recorded past booked appointments in an explicit UTC date range, separating cancellations, attendance denominator, held data and booked service minutes.',
      ['Booked ID alias','Service','Booked UTC date','Booked duration minutes','Recorded outcome','Outcome evidence alias','Audit outcome','Completed booked minutes'],rows,
      {6:(status_guard(expr,'F','Held missing booking ID'),state),7:(dependent(lambda r:f'IF(G{r}="","",IF(G{r}="Completed recorded",D{r},0))'),completed)},
      {1:options(SERVICES),2:dateval(),3:integer(1440),4:options(['Completed','No-show','Cancelled','Unknown'])},{2:'d',3:'i',7:'i'},
      [metric('Attendance denominator (not cancellations)','='+denomf,denom,'i'),metric('No-show fraction (eligible)',f'=IF(({denomf})=0,"",COUNTIF({rng("G")},"No-show recorded")/({denomf}))',cached_rate,'p'),metric('Cancelled bookings in period',f'=COUNTIF({rng("G")},"Cancelled recorded")',sum(state(x)=='Cancelled recorded' for x in rows),'i'),metric('Completed booked minutes',f'=SUM({rng("H")})',sum(map(completed,rows)),'i'),metric('Held input records (exclude review)',f'=COUNTIF({rng("G")},"Held*")',sum(state(x).startswith('Held') for x in rows),'i')],
      SERVICES,['Completed','No-show','Cancelled'],lambda r,j:f'=COUNTIFS({rng("B")},B{r},{rng("G")},"{["Completed recorded","No-show recorded","Cancelled recorded"][j]}")',lambda g,j:sum(x[1]==g and state(x)==['Completed recorded','No-show recorded','Cancelled recorded'][j] for x in rows),
      ['One row per booked ID; duplicate IDs are excluded from outcomes even if outcomes disagree. Enter UTC booked date, minutes booked, actual recorded outcome and human-verified outcome evidence alias. Change report start/end inclusive and reporting as-of date on Dashboard. Only dates strictly prior to as-of count.','No-show denominator = uniquely eligible completed + no-show records only, not cancelled/held/outside dates. A zero denominator leaves the rate blank (not assessable), never 0%. Completed booked minutes are scheduled minutes, not actual labor minutes or revenue. Evidence aliases are manually entered, not proof. No account, calendar, booking or payment actions.'],asof,chart_title='Recorded Outcomes by Service: Completed / No-show / Cancelled',period=period)
def waitlist():
    asof=D(2027,1,31)
    # one candidate/slot comparison per record; slot and availability UTC.
    rows=[
       ('MATCH-DEMO-01','SL-1','Cancelled','CANCEL-1','Salon','PROV-A',D(2027,2,5),600,60,'WAIT-1','Salon','PROV-A',D(2027,2,5),570,660,45,'Yes','OPT-1','PREF-1',None),
       ('MATCH-DEMO-02','SL-1','Cancelled','CANCEL-1','Salon','PROV-A',D(2027,2,5),600,60,'WAIT-2','Salon','PROV-A',D(2027,2,5),570,660,45,'No','OPT-2','PREF-2',None),
       ('MATCH-DEMO-03','SL-2','Cancelled','CANCEL-2','Tutoring','PROV-B',D(2027,2,6),720,60,'WAIT-3','Tutoring','PROV-C',D(2027,2,6),700,800,45,'Yes','OPT-3','PREF-3',None),
       ('MATCH-DEMO-04','SL-3','Cancelled','CANCEL-3','Consultation','PROV-D',D(2027,2,6),800,30,'WAIT-4','Consultation','PROV-D',D(2027,2,6),780,880,45,'Yes','OPT-4','PREF-4',None),
       ('MATCH-DEMO-05','SL-4','Cancelled','CANCEL-4','Salon','PROV-A',D(2027,2,7),600,60,'WAIT-5','Salon','PROV-A',D(2027,2,7),610,680,40,'Yes','OPT-5','PREF-5',None),
       ('MATCH-DEMO-06','SL-5','Cancelled','','Salon','PROV-A',D(2027,2,7),600,60,'WAIT-6','Salon','PROV-A',D(2027,2,7),580,680,40,'Yes','OPT-6','PREF-6',None),
       ('MATCH-DEMO-07','SL-6','Cancelled','CANCEL-6','Tutoring','PROV-C',D(2027,1,30),600,60,'WAIT-7','Tutoring','PROV-C',D(2027,1,30),580,680,40,'Yes','OPT-7','PREF-7',None),
       ('MATCH-DEMO-08','SL-7','Cancelled','CANCEL-7','Tutoring','PROV-C',D(2027,2,8),600,60,'WAIT-8','Salon','PROV-C',D(2027,2,8),580,680,40,'Yes','OPT-8','PREF-8',None),
       ('MATCH-DEMO-09','SL-8','Cancelled','CANCEL-8','Salon','PROV-A',D(2027,2,9),600,60,'WAIT-9','Salon','PROV-A',D(2027,2,9),580,680,40,'Yes','OPT-9','',None),
       ('MATCH-DEMO-10','SL-9','Cancelled','CANCEL-9','Salon','PROV-A',D(2027,2,9),600,60,'WAIT-10','Salon','PROV-A',D(2027,2,9),580,680,40,'Yes','OPT-10','PREF-10',None),
       ('MATCH-DEMO-11','SL-9','Cancelled','CANCEL-9','Salon','PROV-A',D(2027,2,9),600,45,'WAIT-11','Salon','PROV-A',D(2027,2,9),580,680,40,'Yes','OPT-11','PREF-11',None),
    ]
    success='Matched for human review'
    def state(x):
        if not x[0] or not str(x[0]).strip():return 'Held missing comparison alias'
        if x[2]!='Cancelled' or not x[3].strip():return 'Held cancellation evidence'
        if x[16]!='Yes' or not x[17].strip():return 'Held opt-in evidence'
        if not x[18].strip():return 'Held candidate requirement evidence'
        if any(y[1].casefold()==x[1].casefold() and y[2:9]!=x[2:9] for y in rows):return 'Held conflicting slot facts'
        if x[6]<=asof:return 'Held slot not future date'
        if x[4]!=x[10] or x[5]!=x[11]:return 'Held service/provider mismatch'
        if x[15]>x[8]:return 'Held duration mismatch'
        if x[6]!=x[12] or x[7]<x[13] or x[7]+x[15]>x[14]:return 'Held availability mismatch'
        return success
    def expr(r):
        A,B,C0,D0,E,F,G,H,I,J,K,L,M,N,O,P,Q,R,S=[f'{c}{r}' for c in 'ABCDEFGHIJKLMNOPQRS']
        paircount=f'COUNTIFS({rng("B")},{crit(B)},{rng("J")},{crit(J)})'
        slot_facts_count='COUNTIFS('+','.join(rng(c)+','+crit(f'{c}{r}') for c in 'BCDEFGHI')+')'
        return ladder([(neg(asof_ok()),'Held invalid reporting date'),(missing(B,J),'Held missing slot/candidate ID'),
          (paircount+'>1','Held duplicate candidate pair'),
          (anyx(neg(exact(C0,q('Cancelled'))),blank(D0)),'Held cancellation evidence'),
          (anyx(neg(exact(Q,q('Yes'))),blank(R)),'Held opt-in evidence'),(blank(S),'Held candidate requirement evidence'),
          (missing(E,F,K,L),'Held missing service/provider'),
          (anyx(neg(valid_date(G)),neg(valid_date(M)),neg(valid_minutes(H,'0','1439')),neg(valid_minutes(I,'1')),neg(valid_minutes(N,'0','1439')),neg(valid_minutes(O,'1')),neg(valid_minutes(P,'1'))),'Held invalid date/minute window'),
          (anyx(H+'+'+I+'>1440',N+'>='+O),'Held invalid date/minute window'),(countid('B',B)+'<>'+slot_facts_count,'Held conflicting slot facts'),
          (G+'<=Dashboard!$C$3','Held slot not future date'),
          (anyx(neg(valid_choice(E,SERVICES)),neg(valid_choice(K,SERVICES)),neg(exact(E,K)),neg(exact(F,L))),'Held service/provider mismatch'),
          (P+'>'+I,'Held duration mismatch'),
          (anyx(G+'<>'+M,H+'<'+N,H+'+'+P+'>'+O),'Held availability mismatch')],success)
    return make('Cancelled Slot Waitlist Match','cancelled-slot-waitlist-match','Compare a recorded cancelled slot against one explicitly opted-in candidate with a service, provider, UTC date, availability and duration requirement.',
      ['Comparison alias','Cancelled slot ID','Slot status','Cancellation evidence alias','Slot service','Slot provider alias','Slot UTC date','Slot start minute UTC','Slot duration min','Waitlist candidate alias','Candidate service','Candidate provider alias','Available UTC date','Available start min UTC','Available end min UTC','Required duration min','Opt-in recorded?','Opt-in evidence alias','Requirement evidence alias','Match gate'],rows,
      {19:(status_guard(expr,'S','Held missing comparison alias'),state)},
      {2:options(['Cancelled','Active','Unknown']),4:options(SERVICES),6:dateval(),7:integer(1439),8:integer(1440),10:options(SERVICES),12:dateval(),13:integer(1439),14:integer(1440),15:integer(1440),16:options(['Yes','No'])},{6:'d',7:'i',8:'i',12:'d',13:'i',14:'i',15:'i'},
      review_metrics('T',rows,state,success,('Candidate/slot pairs reviewed','Matched facts for review','Held comparisons')),SERVICES,['Matched facts','Held'],review_chart('E','T',success),lambda g,j:sum(x[4]==g and (state(x)==success)==(j==0) for x in rows),
      ['UTC only: all start/end times are whole minutes since midnight on the stated UTC date (600 = 10:00 UTC, 1440 = exclusive midnight). Same-day slots relative to as-of are deliberately held. Candidate must be available from slot start through required duration; duration must fit. Use exact service/provider aliases; compare one candidate and slot per row; repeated pairs are held.','Record cancellation/slot-facts evidence, explicit opt-in evidence and separate candidate requirement/availability evidence manually. A repeated slot ID with conflicting supplied facts is held. Multiple matched candidates do not reserve a slot, establish priority, verify permission or justify contacting a candidate. Recheck current availability/opt-in in authorized source. No booking or sending.'],asof,chart_title='Candidate/Slot Matches vs Holds by Service')
def buffer():
    asof=D(2027,1,31)
    rows=[
       ('SLOT-DEMO-01','Salon','P1','R1',D(2027,2,1),600,60,15,10,None,None,None,None,None),
       ('SLOT-DEMO-02','Salon','P1','R2',D(2027,2,1),665,30,0,5,None,None,None,None,None),
       ('SLOT-DEMO-03','Tutoring','P2','R1',D(2027,2,1),660,20,5,5,None,None,None,None,None),
       ('SLOT-DEMO-04','Consultation','P3','R3',D(2027,2,1),700,30,0,0,None,None,None,None,None),
       ('SLOT-DEMO-D','Salon','P4','R4',D(2027,2,1),500,30,0,0,None,None,None,None,None),
       ('SLOT-DEMO-D','Salon','P4','R4',D(2027,2,1),800,30,0,0,None,None,None,None,None),
       ('SLOT-DEMO-05','Tutoring','P5','R5',D(2027,2,1),1430,20,0,0,None,None,None,None,None),
       ('SLOT-DEMO-06','Consultation','P3','R3',D(2027,2,1),730,30,0,0,None,None,None,None,None),
    ]
    def valid(x):
        if not x[0] or not str(x[0]).strip():return 'Held missing slot ID'
        if sum(y[0].casefold()==x[0].casefold() for y in rows)>1:return 'Held duplicate slot ID'
        if x[4]<=asof:return 'Held not future date'
        if x[5]-x[7]<0 or x[5]+x[6]+x[8]>1440:return 'Held cross-midnight buffer'
        return 'Input ready'
    def start(x):return x[5]-x[7] if valid(x)=='Input ready' else ''
    def end(x):return x[5]+x[6]+x[8] if valid(x)=='Input ready' else ''
    def conflicts(x):
        if valid(x)!='Input ready':return ''
        return sum(y is not x and valid(y)=='Input ready' and y[4]==x[4] and (y[2].casefold()==x[2].casefold() or y[3].casefold()==x[3].casefold()) and start(y)<end(x) and end(y)>start(x) for y in rows)
    def state(x):
        if valid(x)!='Input ready':return 'Held invalid interval'
        return 'Overlap detected' if conflicts(x)>0 else 'No overlap in valid rows'
    def expr(r):
        A,B,C0,D0,E,F,G,H,I=[f'{c}{r}' for c in 'ABCDEFGHI']
        return ladder([(neg(asof_ok()),'Held invalid reporting date'),(countid('A',A)+'>1','Held duplicate slot ID'),
          (missing(B,C0,D0),'Held missing resource/provider'),(neg(valid_choice(B,SERVICES)),'Held invalid service'),
          (anyx(neg(valid_date(E)),neg(valid_minutes(F,'0','1439')),neg(valid_minutes(G,'1')),neg(valid_minutes(H)),neg(valid_minutes(I))),'Held invalid date/minutes'),
          (E+'<=Dashboard!$C$3','Held not future date'),
          (anyx(F+'-'+H+'<0',F+'+'+G+'+'+I+'>1440'),'Held cross-midnight buffer')],'Input ready')
    def cf(r,shared):
        common=f'{rng("L")},"Input ready",{rng("E")},E{r},{rng("J")},"<"&K{r},{rng("K")},">"&J{r}'
        terms=common+''.join(','+rng(c)+','+crit(f'{c}{r}') for c in shared)
        return 'COUNTIFS('+terms+')'
    conflict_formula=lambda r:f'IF(L{r}="Input ready",{cf(r,"C")}+{cf(r,"D")}-{cf(r,"CD")}-1,"")'
    return make('Appointment Buffer Conflict Check','appointment-buffer-conflict-check','Check supplied appointment intervals including setup/cleanup against every valid row on the same UTC date with a shared provider OR resource.',
      ['Slot ID alias','Service','Provider alias','Resource alias','UTC date','Start minute UTC','Duration minutes','Setup minutes','Cleanup minutes','Buffered start UTC','Buffered end UTC','Input gate','Other overlapping slots','Conflict outcome'],rows,
      {9:(dependent(lambda r:f'IF(L{r}="Input ready",F{r}-H{r},"")'),start),10:(dependent(lambda r:f'IF(L{r}="Input ready",F{r}+G{r}+I{r},"")'),end),
       11:(status_guard(expr,'I','Held missing slot ID'),valid),12:(dependent(conflict_formula),conflicts),
       13:(dependent(lambda r:f'IF(L{r}="","",IF(L{r}<>"Input ready","Held invalid interval",IF(M{r}>0,"Overlap detected","No overlap in valid rows")))'),state)},
      {1:options(SERVICES),4:dateval(),5:integer(1439),6:integer(1440),7:integer(1440),8:integer(1440)},{4:'d',5:'i',6:'i',7:'i',8:'i',9:'i',10:'i',12:'i'},
      [metric('Valid rows with detected overlap',f'=COUNTIF({rng("N")},"Overlap detected")',sum(state(x)=='Overlap detected' for x in rows),'i'),metric('No overlap among valid rows',f'=COUNTIF({rng("N")},"No overlap in valid rows")',sum(state(x)=='No overlap in valid rows' for x in rows),'i'),metric('Held invalid rows (unknown conflicts)',f'=COUNTIF({rng("N")},"Held invalid interval")',sum(state(x)=='Held invalid interval' for x in rows),'i')],
      SERVICES,['Detected overlap','No overlap in valid rows','Held invalid'],lambda r,j:f'=COUNTIFS({rng("B")},B{r},{rng("N")},"{["Overlap detected","No overlap in valid rows","Held invalid interval"][j]}")',lambda g,j:sum(x[1]==g and state(x)==['Overlap detected','No overlap in valid rows','Held invalid interval'][j] for x in rows),
      ['Enter UTC dates and integer minutes since UTC midnight (start 0–1439, end 1–1440 exclusive), positive duration and nonnegative buffers. Cross-midnight padded intervals and same/past day appointments are held. Shared provider OR resource overlaps are counted once per other valid slot. Identifiers are treated case-insensitively for conflict matching. Exactly adjacent buffered intervals do not overlap.','Only checks provided valid intervals; invalid or omitted rows may hide conflicts. A "No overlap in valid rows" result is not real calendar availability or permission to book. Resolve held inputs and reconcile the complete authorized resource schedule separately.'],asof,chart_title='Buffered Interval Checks by Service')
def reschedule():
    rows=[
       ('MOVE-DEMO-1','Salon','OLD-1','v1','Superseded','NEW-1','v2','Active','LINK-1','OLD-1','v1','NEW-1','v2',None),
       ('MOVE-DEMO-2','Tutoring','OLD-2','v1','Active','NEW-2','v2','Active','LINK-2','OLD-2','v1','NEW-2','v2',None),
       ('MOVE-DEMO-3','Consultation','OLD-3','v1','Cancelled','NEW-3','v3','Active','LINK-3','OLD-3','v1','NEW-3','v2',None),
       ('MOVE-DEMO-4','Salon','OLD-4','v1','Superseded','NEW-4','v2','Pending','LINK-4','OLD-4','v1','NEW-4','v2',None),
       ('MOVE-DEMO-5','Tutoring','OLD-5','v1','Cancelled','NEW-5','v1','Active','','OLD-5','v1','NEW-5','v1',None),
       ('MOVE-DEMO-6','Salon','OLD-6','v1','Cancelled','NEW-6','v2','Active','LINK-6','OLD-6','v1','NEW-6','v2',None),
       ('MOVE-DEMO-7','Other','NEW-6','v2','Superseded','NEW-7','v3','Active','LINK-7','NEW-6','v2','NEW-7','v3',None),
    ]
    success='Reschedule evidence reconciled'
    def idcount(v):return sum(y[2].casefold()==v.casefold() for y in rows)+sum(y[5].casefold()==v.casefold() for y in rows)
    def state(x):
        if not x[0] or not str(x[0]).strip():return 'Held missing review alias'
        if x[2].casefold()==x[5].casefold() or idcount(x[2])>1 or idcount(x[5])>1:return 'Held duplicate or linked chain'
        if not x[8].strip():return 'Held missing linkage evidence'
        if (x[2],x[3],x[5],x[6])!=(x[9],x[10],x[11],x[12]):return 'Held stale linkage ID/version'
        if x[4]=='Active' and x[7]=='Active':return 'Held two active records'
        if x[4] not in ['Cancelled','Superseded'] or x[7]!='Active':return 'Held no confirmed single active'
        return success
    def expr(r):
        A,B,C0,D0,E,F,G,H,I,J,K,L,M=[f'{c}{r}' for c in 'ABCDEFGHIJKLM']
        return ladder([(missing(B,C0,D0,F,G),'Held missing record/version'),(neg(valid_choice(B,SERVICES)),'Held invalid service'),
          (anyx('LOWER('+C0+')=LOWER('+F+')',countid('C',C0)+'+'+countid('F',C0)+'>1',countid('C',F)+'+'+countid('F',F)+'>1'),'Held duplicate or linked chain'),
          (missing(I,J,K,L,M),'Held missing linkage evidence'),
          (anyx(neg(exact(C0,J)),neg(exact(D0,K)),neg(exact(F,L)),neg(exact(G,M))),'Held stale linkage ID/version'),
          (allx(exact(E,q('Active')),exact(H,q('Active'))),'Held two active records'),
          (anyx(neg(valid_choice(E,['Cancelled','Superseded'])),neg(exact(H,q('Active')))),'Held no confirmed single active')],success)
    return make('Appointment Reschedule State Reconcile','appointment-reschedule-state-reconcile','Check a versioned old/new appointment pair against supplied linkage evidence and exactly one active new record.',
      ['Review alias','Service','Old record ID','Old record version','Old recorded status','New record ID','New record version','New recorded status','Linkage evidence alias','Linked old ID','Linked old version','Linked new ID','Linked new version','Reconciliation outcome'],rows,
      {13:(status_guard(expr,'M','Held missing review alias'),state)},
      {1:options(SERVICES),4:options(['Active','Cancelled','Superseded','Pending','Unknown']),7:options(['Active','Cancelled','Superseded','Pending','Unknown'])},{},
      review_metrics('N',rows,state,success,('Pair reviews recorded','Single active linked pairs','Held pairs')),SERVICES,['Reconciled evidence','Held'],review_chart('B','N',success),lambda g,j:sum(x[1]==g and (state(x)==success)==(j==0) for x in rows),
      ['Enter one isolated old/new pair; exact version and linked record identifiers must match the human-verified linkage evidence. Old must be Cancelled or Superseded and new Active. Duplicate or reused IDs (case-insensitive) across all pair rows, including chains, are held for manual reconciliation rather than assumed independent.','A pending or two-active state never qualifies. This is a snapshot of supplied records, not live calendar state, cancellation or rescheduling authorization. Chains and conflicts require manually reviewing complete source history. No scheduling action.'],chart_title='Single-active Linked Pairs vs Held Pairs')
def credits():
    rows=[
       ('CR-DEMO-01','Salon','ALLOW-1',5,'SES-1','Completed',2,'SES-2','Pending',1,'SES-3','Voided',1,None,None,None,None),
       ('CR-DEMO-02','Tutoring','ALLOW-2',3,'SES-4','Completed',3,'','',None,'','',None,None,None,None,None),
       ('CR-DEMO-03','Consultation','ALLOW-3',2,'SES-5','Completed',3,'','',None,'','',None,None,None,None,None),
       ('CR-DEMO-04','Salon','ALLOW-4',4,'SES-6','Completed',1,'SES-6','Completed',1,'','',None,None,None,None,None),
       ('CR-DEMO-05','Other','ALLOW-5',4,'SES-7','',2,'','',None,'','',None,None,None,None,None),
       ('CR-DEMO-06','Tutoring','ALLOW-6',4,'SES-8','Voided',2,'SES-9','Pending',1,'','',None,None,None,None,None),
       ('CR-DEMO-07','Consultation','',4,'SES-10','Completed',1,'','',None,'','',None,None,None,None,None),
       ('CR-DEMO-08','Other','ALLOW-8',4,'SES-DUP','Completed',1,'','',None,'','',None,None,None,None,None),
       ('CR-DEMO-09','Other','ALLOW-9',4,'SES-DUP','Pending',2,'','',None,'','',None,None,None,None,None),
       ('CR-DEMO-DUP','Other','ALLOW-10',4,'SES-11','Completed',1,'','',None,'','',None,None,None,None,None),
       ('CR-DEMO-DUP','Other','ALLOW-11',4,'SES-12','Completed',1,'','',None,'','',None,None,None,None,None),
    ]
    def sess(x):return [(x[i],x[i+1],x[i+2]) for i in (4,7,10)]
    def scount(v):return sum(a.casefold()==v.casefold() for y in rows for a,b,c in sess(y) if a)
    def gate(x):
        if not x[0] or not str(x[0]).strip():return 'Held missing allowance ID'
        if not x[2].strip():return 'Held missing owner allowance'
        if sum(y[0].casefold()==x[0].casefold() for y in rows)>1:return 'Held duplicate allowance ID'
        nonempty=[(a,b,c) for a,b,c in sess(x) if any(v not in ('',None) for v in (a,b,c))]
        if any(a in ('',None) or b in ('',None) or c is None for a,b,c in nonempty):return 'Held incomplete session line'
        if any(scount(a)>1 for a,b,c in nonempty):return 'Held duplicate session ID'
        return 'Input ready'
    def used(x):return sum(c for a,b,c in sess(x) if b=='Completed') if gate(x)=='Input ready' else ''
    def state(x):return 'Held input facts' if gate(x)!='Input ready' else ('Held overage' if used(x)>x[3] else 'Allowance reconciled')
    def remain(x):return x[3]-used(x) if state(x)=='Allowance reconciled' else ''
    def expr(r):
        A,B,C0,D0,E,F,G,H,I,J,K,L,M=[f'{c}{r}' for c in 'ABCDEFGHIJKLM']
        triples=[(E,F,G),(H,I,J),(K,L,M)]
        complete=[allx(neg(allx(*(blank(c) for c in t))),missing(*t)) for t in triples]
        invalid=[allx(neg(blank(a)),anyx(neg(valid_choice(b,['Completed','Pending','Voided'])),neg(valid_num(c,'0','100000000',True)),allx(exact(b,q('Completed')),c+'<=0'))) for a,b,c in triples]
        dups=[allx(neg(blank(a)),('+'.join(countid(col,a) for col in ['E','H','K']))+'>1') for a,b,c in triples]
        return ladder([(missing(B,C0,D0),'Held missing owner allowance'),(neg(valid_choice(B,SERVICES)),'Held invalid service'),(neg(valid_num(D0,'0','100000000',True)),'Held invalid allowance'),
          (countid('A',A)+'>1','Held duplicate allowance ID'),(anyx(*complete),'Held incomplete session line'),(anyx(*invalid),'Held invalid session facts'),(anyx(*dups),'Held duplicate session ID')],'Input ready')
    def useform(r):return f'IF(N{r}="Input ready",IF(F{r}="Completed",G{r},0)+IF(I{r}="Completed",J{r},0)+IF(L{r}="Completed",M{r},0),"")'
    eligible = [x for x in rows if state(x)=='Allowance reconciled']
    return make('Service Session Credit Reconcile','service-session-credit-reconcile','One row per owner-supplied allowance, with up to three supplied unique session records; only recorded completed units count, pending and voided are excluded.',
      ['Allowance ID alias','Service','Owner allowance evidence alias','Allowance units','Session 1 ID','Session 1 state','Session 1 units','Session 2 ID','Session 2 state','Session 2 units','Session 3 ID','Session 3 state','Session 3 units','Input gate','Recorded completed units','Reconciled remaining units','Reconciliation outcome'],rows,
      {13:(status_guard(expr,'M','Held missing allowance ID'),gate),14:(dependent(useform),used),15:(dependent(lambda r:f'IF(Q{r}="Allowance reconciled",D{r}-O{r},"")'),remain),
       16:(dependent(lambda r:f'IF(N{r}="","",IF(N{r}<>"Input ready","Held input facts",IF(O{r}>D{r},"Held overage","Allowance reconciled")))'),state)},
      {1:options(SERVICES),3:integer(100000000),5:options(['Completed','Pending','Voided']),6:integer(100000000),8:options(['Completed','Pending','Voided']),9:integer(100000000),11:options(['Completed','Pending','Voided']),12:integer(100000000)},{3:'i',6:'i',9:'i',12:'i',14:'i',15:'i'},
      [metric('Allowances reconciled',f'=COUNTIF({rng("Q")},"Allowance reconciled")',len(eligible),'i'),metric('Reconciled completed units',f'=SUMIF({rng("Q")},"Allowance reconciled",{rng("O")})',sum(used(x) for x in eligible),'i'),metric('Reconciled remaining units',f'=SUM({rng("P")})',sum(remain(x) for x in eligible),'i'),metric('Held input or overage rows',f'=COUNTIF({rng("Q")},"Held*")',len(rows)-len(eligible),'i')],
      SERVICES,['Reconciled completed units','Reconciled remaining units'],lambda r,j:f'=SUMIFS({rng("O" if j==0 else "P")},{rng("B")},B{r},{rng("Q")},"Allowance reconciled")',lambda g,j:sum((used(x) if j==0 else remain(x)) for x in eligible if x[1]==g),
      ['One allowance ID per row with explicit owner-verified starting units AND evidence reference, and complete session ID/state/unit triples (up to three). All required source sessions must fit; do not split one allowance across rows. Repeated allowance/session IDs across all rows are held. Only Completed states with positive unit counts enter used units; Pending and Voided contribute zero.','Overage keeps remaining balance blank and is held; only reconciled allowances enter completed/remaining dashboard sums. Incomplete source history can invalidate balances. Reconcile to authorized session/owner records. Nothing validates payment, creates credits, delivers services or refunds money.'],chart_title='Reconciled Completed vs Remaining Session Units by Service')
def confirmation():
    asof=D(2027,1,31);channels=['Email','SMS','Phone','Portal','Other'];success='Confirmation evidence recorded'
    rows=[
       ('CONF-DEMO-1','Salon','SL-1','v2',D(2027,2,5),600,'Confirmed','EV-1','SL-1','v2','Email','PERM-1','Email',D(2027,1,28),None),
       ('CONF-DEMO-2','Tutoring','SL-2','v3',D(2027,2,5),720,'Pending','EV-2','SL-2','v3','SMS','PERM-2','SMS',D(2027,1,28),None),
       ('CONF-DEMO-3','Consultation','SL-3','v3',D(2027,2,6),800,'Confirmed','EV-3','SL-3','v2','Email','PERM-3','Email',D(2027,1,29),None),
       ('CONF-DEMO-4','Salon','SL-4','v1',D(2027,2,6),700,'Confirmed','EV-4','SL-4','v1','Email','PERM-4','SMS',D(2027,1,29),None),
       ('CONF-DEMO-5','Tutoring','SL-5','v2',D(2027,2,7),620,'Confirmed','','SL-5','v2','Portal','PERM-5','Portal',D(2027,1,30),None),
       ('CONF-DEMO-6','Salon','SL-6','v1',D(2027,2,7),800,'Confirmed','EV-6','SL-6','v1','Phone','','Phone',D(2027,1,30),None),
       ('CONF-DEMO-7','Other','SL-7','v1',D(2027,2,8),850,'Confirmed','EV-7','SL-7','v1','Email','PERM-7','Email',D(2027,2,1),None),
       ('CONF-DEMO-8','Consultation','SL-8','v1',D(2027,2,8),850,'Confirmed','EV-8','SL-9','v1','Email','PERM-8','Email',D(2027,1,31),None),
    ]
    def state(x):
        if not x[0] or not str(x[0]).strip():return 'Held missing review alias'
        if x[6]!='Confirmed':return 'Held status not confirmed'
        if not x[7].strip() or not x[8].strip() or not x[9].strip():return 'Held missing confirmation evidence'
        if x[2]!=x[8] or x[3]!=x[9]:return 'Held stale slot ID/version'
        if not x[10].strip() or not x[11].strip() or not x[12].strip():return 'Held missing channel permission'
        if x[10]!=x[12]:return 'Held channel mismatch'
        if x[13]>asof or x[4]<=asof:return 'Held confirmation/slot date'
        return success
    def expr(r):
        A,B,C0,D0,E,F,G,H,I,J,K,L,M,N=[f'{c}{r}' for c in 'ABCDEFGHIJKLMN']
        return ladder([(neg(asof_ok()),'Held invalid reporting date'),(missing(B,C0,D0),'Held missing current slot/version'),(neg(valid_choice(B,SERVICES)),'Held invalid service'),
          (countid('C',C0)+'>1','Held duplicate current slot'),
          (anyx(neg(valid_date(E)),neg(valid_minutes(F,'0','1439'))),'Held invalid slot date/minute'),
          (neg(exact(G,q('Confirmed'))),'Held status not confirmed'),
          (missing(H,I,J),'Held missing confirmation evidence'),
          (anyx(neg(exact(C0,I)),neg(exact(D0,J))),'Held stale slot ID/version'),
          (missing(K,L,M),'Held missing channel permission'),
          (anyx(neg(valid_choice(K,channels)),neg(valid_choice(M,channels)),neg(exact(K,M))),'Held channel mismatch'),
          (anyx(neg(valid_date(N)),N+'>Dashboard!$C$3',E+'<=Dashboard!$C$3'),'Held confirmation/slot date')],success)
    return make('Appointment Confirmation Evidence Gate','appointment-confirmation-evidence-gate','Check a manually recorded confirmed status and evidence reference tied to the exact current slot ID/version and explicitly supplied permitted channel.',
      ['Review alias','Service','Current slot ID','Current slot version','Current UTC date','Current start minute UTC','Recorded confirmation status','Confirmation evidence alias','Evidence slot ID','Evidence slot version','Permitted channel','Channel permission evidence','Evidence channel','Confirmation UTC date','Confirmation gate'],rows,
      {14:(status_guard(expr,'N','Held missing review alias'),state)},
      {1:options(SERVICES),4:dateval(),5:integer(1439),6:options(['Confirmed','Pending','Declined','Unknown']),10:options(channels),12:options(channels),13:dateval()},{4:'d',5:'i',13:'d'},
      review_metrics('O',rows,state,success,('Confirmation records reviewed','Evidence recorded','Held records')),SERVICES,['Evidence recorded','Held'],review_chart('B','O',success),lambda g,j:sum(x[1]==g and (state(x)==success)==(j==0) for x in rows),
      ['One current slot ID/version per record; duplicates held. UTC date and integer minutes since midnight required. Evidence must record explicit Confirmed status for exact current slot ID AND version, supplied permissible channel and matching evidence channel; manually verify the references. Evidence UTC date must be no later than as-of, and target slot must be on a strictly later UTC date.','Recorded confirmation is not legal consent, real-time availability, successful delivery or a booking assertion. Pending/declined/unknown or stale evidence never qualify. Recheck source and current channel permission with authorized human. No messages, booking or payment actions.'],asof,chart_title='Version-matched Confirmation Evidence vs Holds')
if __name__=='__main__':
    records=[fn() for fn in (attendance,waitlist,buffer,reschedule,credits,confirmation)]
    families=['appointment-attendance-outcome-audit','cancelled-slot-waitlist-match','appointment-buffer-conflict-check','appointment-reschedule-state-reconcile','service-session-credit-reconcile','appointment-confirmation-evidence-gate']
    refs=['https://www.etsy.com/listing/4514550857/salon-appointment-booking-calendar-excel','https://www.etsy.com/listing/4583181195/tutoring-business-tracker-session-log','https://creatortree.gumroad.com/l/gmfdd','https://n8n.io/workflows/21340-fill-cancelled-appointment-slots-from-a-google-sheets-waitlist-via-gmail/']
    for m,f,ref in zip(records,families,[refs[0],refs[3],refs[0],refs[2],refs[1],refs[2]]):
        m['workflow_family']=f;m['demand_reference']=ref;m['dedup_note']='Treat matching workflows in other formats as format variants, not additional unique families.'
    records[0]['zero_eligible_denominator']='blank/not assessable; verified static formula and logic fixture'
    (OUT/'manifest.json').write_text(json.dumps(records,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
    print('Generated',len(records),'formula-bearing workbooks')
